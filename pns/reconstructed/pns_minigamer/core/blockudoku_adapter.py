from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Mapping

from .blockudoku import Board, Piece
from .blockudoku_capture import SHAPE_CATALOG_XY, normalize_shape_id


@dataclass(frozen=True, slots=True)
class BlockudokuPuzzle:
    board: Board
    pieces: tuple[Piece, ...]
    shape_ids: tuple[int, ...]
    pass_score: int
    axis_order: str
    slots: tuple[int, ...] = ()


def _integer(value: Any, minimum: int, maximum: int, message: str) -> int:
    if type(value) is int:
        result = value
    elif isinstance(value, str) and len(value) <= 10 and value.isascii() and value.isdecimal():
        result = int(value)
    else:
        raise ValueError(message)
    if not minimum <= result <= maximum:
        raise ValueError(message)
    return result


def board_from_payload(board_payload: Mapping[str, Any], axis_order: str) -> Board:
    """Читает занятые клетки 9x9; вход: карта и оси, выход: проверенное поле."""
    if not isinstance(axis_order, str) or axis_order not in {"xy", "rc"}:
        raise ValueError("axis_order must be xy or rc")
    if not isinstance(board_payload, Mapping):
        raise ValueError("Captured state does not contain an authoritative board")
    if type(board_payload.get("size", 9)) is not int or board_payload.get("size", 9) != 9:
        raise ValueError("Captured board must be 9x9")
    occupied = board_payload.get("occupied_pairs")
    if not isinstance(occupied, list) or len(occupied) > 81:
        raise ValueError("Captured board lacks occupied_pairs")
    rows = [[0] * 9 for _ in range(9)]
    seen_cells: set[tuple[int, int]] = set()
    for pair in occupied:
        if not isinstance(pair, list) or len(pair) != 2:
            raise ValueError("Invalid occupied pair")
        first = _integer(pair[0], 0, 8, "Occupied coordinate outside 9x9")
        second = _integer(pair[1], 0, 8, "Occupied coordinate outside 9x9")
        row, column = (second, first) if axis_order == "xy" else (first, second)
        if (row, column) in seen_cells:
            raise ValueError("Captured board has duplicate coordinates")
        seen_cells.add((row, column))
        rows[row][column] = 1
    return Board.from_rows(rows)


def state_to_puzzle(
    state: Mapping[str, Any],
    axis_order: str,
    *,
    confirmed_board: Mapping[str, Any] | None = None,
) -> BlockudokuPuzzle:
    """Строит задачу из снимка; вход: состояние/оси/поле, выход: поле и фигуры."""
    if confirmed_board is None:
        if state.get("kind") == "pieces_update" or (
            "board_current" in state and state["board_current"] is not True
        ):
            raise ValueError("Captured board is last-known only; an explicitly confirmed board is required")
        board_payload = state.get("board")
    else:
        board_payload = confirmed_board
    board = board_from_payload(board_payload, axis_order)

    if "pieces_current" in state and state["pieces_current"] is not True:
        raise ValueError("Captured state does not contain current pieces")
    unknown_shape_ids = state.get("unknown_shape_ids", [])
    if not isinstance(unknown_shape_ids, list) or unknown_shape_ids:
        raise ValueError("Captured state contains unknown shapes")
    raw_pieces = state.get("pieces")
    if not isinstance(raw_pieces, list) or not 1 <= len(raw_pieces) <= 3:
        raise ValueError("Captured state must contain between one and three known pieces")
    recovered: list[tuple[int, int, Piece]] = []
    slots: set[int] = set()
    for raw_piece in raw_pieces:
        if not isinstance(raw_piece, Mapping):
            raise ValueError("Captured piece must be an object")
        slot = _integer(raw_piece.get("slot"), 1, 3, "Piece slot must be between one and three")
        if slot in slots:
            raise ValueError("Piece slots must be unique")
        slots.add(slot)
        shape_id = _integer(raw_piece.get("shape_id"), 1, 111, "Invalid recovered shape id")
        expected = SHAPE_CATALOG_XY.get(shape_id)
        if expected is None:
            raise ValueError("Piece shape id is not in the recovered catalog")
        if "wire_shape_id" in raw_piece:
            wire_shape_id = _integer(raw_piece["wire_shape_id"], 1, (1 << 31) - 1, "Invalid wire shape id")
            if normalize_shape_id(wire_shape_id) != shape_id:
                raise ValueError("Wire shape id does not match the recovered shape")
        cells_xy = raw_piece.get("cells_xy_unconfirmed")
        if not isinstance(cells_xy, list) or len(cells_xy) != len(expected):
            raise ValueError("Piece lacks recovered cells")
        coordinates: list[tuple[int, int]] = []
        for cell in cells_xy:
            if not isinstance(cell, (list, tuple)) or len(cell) != 2:
                raise ValueError("Invalid piece coordinate")
            first = _integer(cell[0], 0, 8, "Piece coordinate outside 9x9")
            second = _integer(cell[1], 0, 8, "Piece coordinate outside 9x9")
            coordinates.append((first, second))
        if sorted(coordinates) != sorted(expected):
            raise ValueError("Piece coordinates do not match the recovered shape")
        cells_rc = [(second, first) for first, second in coordinates]
        recovered.append((slot, shape_id, Piece.from_cells(f"slot-{slot}-shape-{shape_id}", cells_rc)))
    recovered.sort(key=lambda piece: piece[0])
    return BlockudokuPuzzle(
        board=board,
        pieces=tuple(piece for _, _, piece in recovered),
        shape_ids=tuple(shape_id for _, shape_id, _ in recovered),
        pass_score=_integer(state.get("passScore", 0), 0, (1 << 31) - 1, "Invalid pass score"),
        axis_order=axis_order,
        slots=tuple(slot for slot, _, _ in recovered),
    )
