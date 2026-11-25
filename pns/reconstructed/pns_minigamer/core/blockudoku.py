from __future__ import annotations

from dataclasses import dataclass
from time import monotonic
from typing import Callable, Iterable, Sequence


BOARD_SIZE = 9
BLOCK_SIZE = 3
Cell = tuple[int, int]


@dataclass(frozen=True, slots=True)
class Board:
    rows: tuple[tuple[int, ...], ...]

    def __post_init__(self) -> None:
        if len(self.rows) != BOARD_SIZE:
            raise ValueError("Board must have 9 rows")
        if any(len(row) != BOARD_SIZE for row in self.rows):
            raise ValueError("Each board row must have 9 cells")
        if any(cell not in (0, 1) for row in self.rows for cell in row):
            raise ValueError("Board cells must be 0 or 1")

    @classmethod
    def empty(cls) -> "Board":
        return cls(tuple(tuple(0 for _ in range(BOARD_SIZE)) for _ in range(BOARD_SIZE)))

    @classmethod
    def from_rows(cls, rows: Sequence[Sequence[int]]) -> "Board":
        return cls(tuple(tuple(int(cell) for cell in row) for row in rows))

    def to_lists(self) -> list[list[int]]:
        return [list(row) for row in self.rows]


@dataclass(frozen=True, slots=True)
class Piece:
    piece_id: str
    cells: tuple[Cell, ...]

    def __post_init__(self) -> None:
        if not self.piece_id:
            raise ValueError("piece_id cannot be empty")
        if not self.cells:
            raise ValueError("A piece needs at least one cell")
        if len(set(self.cells)) != len(self.cells):
            raise ValueError("Piece cells must be unique")
        if any(row < 0 or column < 0 for row, column in self.cells):
            raise ValueError("Normalized piece cells cannot be negative")
        if min(row for row, _ in self.cells) != 0 or min(column for _, column in self.cells) != 0:
            raise ValueError("Piece cells must be normalized to row 0 and column 0")

    @classmethod
    def from_cells(cls, piece_id: str, cells: Iterable[Sequence[int]]) -> "Piece":
        parsed = tuple((int(cell[0]), int(cell[1])) for cell in cells)
        if not parsed:
            raise ValueError("A piece needs at least one cell")
        min_row = min(row for row, _ in parsed)
        min_column = min(column for _, column in parsed)
        normalized = tuple(sorted((row - min_row, column - min_column) for row, column in parsed))
        return cls(piece_id=piece_id, cells=normalized)


@dataclass(frozen=True, slots=True)
class Move:
    piece_index: int
    piece_id: str
    row: int
    column: int
    cleared_cells: int


@dataclass(frozen=True, slots=True)
class Placement:
    board: Board
    cleared_cells: int


@dataclass(frozen=True, slots=True)
class SearchLimits:
    time_limit_seconds: float | None = None
    node_limit: int | None = None

    def __post_init__(self) -> None:
        if self.time_limit_seconds is not None and self.time_limit_seconds <= 0:
            raise ValueError("time_limit_seconds must be positive")
        if self.node_limit is not None and self.node_limit <= 0:
            raise ValueError("node_limit must be positive")


@dataclass(frozen=True, slots=True)
class SolveResult:
    moves: tuple[Move, ...]
    remaining_piece_ids: tuple[str, ...]
    final_board: Board
    cleared_cells: int
    termination: str
    optimal: bool
    visited_nodes: int


def apply_move(board: Board, piece: Piece, row: int, column: int) -> Placement:
    placed_cells = tuple((row + dy, column + dx) for dy, dx in piece.cells)
    if any(y < 0 or x < 0 or y >= BOARD_SIZE or x >= BOARD_SIZE for y, x in placed_cells):
        raise ValueError("Piece does not fit inside the board")
    if any(board.rows[y][x] for y, x in placed_cells):
        raise ValueError("Piece overlaps an occupied cell")

    mutable = board.to_lists()
    for y, x in placed_cells:
        mutable[y][x] = 1

    to_clear: set[Cell] = set()
    for y in range(BOARD_SIZE):
        if all(mutable[y][x] for x in range(BOARD_SIZE)):
            to_clear.update((y, x) for x in range(BOARD_SIZE))
    for x in range(BOARD_SIZE):
        if all(mutable[y][x] for y in range(BOARD_SIZE)):
            to_clear.update((y, x) for y in range(BOARD_SIZE))
    for block_row in range(0, BOARD_SIZE, BLOCK_SIZE):
        for block_column in range(0, BOARD_SIZE, BLOCK_SIZE):
            cells = {
                (y, x)
                for y in range(block_row, block_row + BLOCK_SIZE)
                for x in range(block_column, block_column + BLOCK_SIZE)
            }
            if all(mutable[y][x] for y, x in cells):
                to_clear.update(cells)

    for y, x in to_clear:
        mutable[y][x] = 0
    return Placement(Board.from_rows(mutable), len(to_clear))


def valid_placements(board: Board, piece: Piece) -> tuple[tuple[int, int], ...]:
    max_row = BOARD_SIZE - max(row for row, _ in piece.cells)
    max_column = BOARD_SIZE - max(column for _, column in piece.cells)
    positions: list[tuple[int, int]] = []
    for row in range(max_row):
        for column in range(max_column):
            try:
                apply_move(board, piece, row, column)
            except ValueError:
                continue
            positions.append((row, column))
    return tuple(positions)


def solve(
    board: Board,
    pieces: Sequence[Piece],
    limits: SearchLimits = SearchLimits(),
    cancelled: Callable[[], bool] | None = None,
) -> SolveResult:
    if not 1 <= len(pieces) <= 3:
        raise ValueError("Blockudoku expects between 1 and 3 pieces")
    if len({piece.piece_id for piece in pieces}) != len(pieces):
        raise ValueError("piece_id values must be unique")

    deadline = None if limits.time_limit_seconds is None else monotonic() + limits.time_limit_seconds
    best_moves: tuple[Move, ...] = ()
    best_board = board
    best_cleared = 0
    visited_nodes = 0
    termination = "exhausted"
    stopped = False

    def path_key(moves: tuple[Move, ...]) -> tuple[tuple[str, int, int], ...]:
        return tuple((move.piece_id, move.row, move.column) for move in moves)

    def is_better(moves: tuple[Move, ...], cleared: int) -> bool:
        score = (len(moves), cleared)
        best_score = (len(best_moves), best_cleared)
        return score > best_score or (score == best_score and path_key(moves) < path_key(best_moves))

    def should_stop() -> str | None:
        if cancelled is not None and cancelled():
            return "cancelled"
        if deadline is not None and monotonic() >= deadline:
            return "timeout"
        if limits.node_limit is not None and visited_nodes >= limits.node_limit:
            return "node_limit"
        return None

    def search(
        current_board: Board,
        remaining: tuple[int, ...],
        moves: tuple[Move, ...],
        cleared: int,
    ) -> None:
        nonlocal best_moves, best_board, best_cleared, visited_nodes, termination, stopped
        if stopped:
            return
        stop_reason = should_stop()
        if stop_reason is not None:
            termination = stop_reason
            stopped = True
            return

        visited_nodes += 1
        if is_better(moves, cleared):
            best_moves = moves
            best_board = current_board
            best_cleared = cleared

        for index in sorted(remaining, key=lambda value: (pieces[value].piece_id, value)):
            piece = pieces[index]
            for row, column in valid_placements(current_board, piece):
                placement = apply_move(current_board, piece, row, column)
                move = Move(index, piece.piece_id, row, column, placement.cleared_cells)
                search(
                    placement.board,
                    tuple(value for value in remaining if value != index),
                    moves + (move,),
                    cleared + placement.cleared_cells,
                )
                if stopped:
                    return

    search(board, tuple(range(len(pieces))), (), 0)
    used = {move.piece_index for move in best_moves}
    return SolveResult(
        moves=best_moves,
        remaining_piece_ids=tuple(piece.piece_id for index, piece in enumerate(pieces) if index not in used),
        final_board=best_board,
        cleared_cells=best_cleared,
        termination=termination,
        optimal=termination == "exhausted",
        visited_nodes=visited_nodes,
    )


def replay_solution(board: Board, pieces: Sequence[Piece], moves: Sequence[Move]) -> Board:
    current = board
    used: set[int] = set()
    for move in moves:
        if move.piece_index in used:
            raise ValueError("A piece cannot be used twice")
        piece = pieces[move.piece_index]
        if piece.piece_id != move.piece_id:
            raise ValueError("Move does not match the referenced piece")
        placement = apply_move(current, piece, move.row, move.column)
        if placement.cleared_cells != move.cleared_cells:
            raise ValueError("Move clear count is inconsistent")
        current = placement.board
        used.add(move.piece_index)
    return current
