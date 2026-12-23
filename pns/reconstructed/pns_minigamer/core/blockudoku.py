from __future__ import annotations

from dataclasses import dataclass
from functools import lru_cache
from time import monotonic
from typing import Callable, Iterable, Sequence


BOARD_SIZE = 9
BLOCK_SIZE = 3
Cell = tuple[int, int]
_BLOCKS = tuple(
    tuple((y, x) for y in range(top, top + BLOCK_SIZE) for x in range(left, left + BLOCK_SIZE))
    for top in range(0, BOARD_SIZE, BLOCK_SIZE)
    for left in range(0, BOARD_SIZE, BLOCK_SIZE)
)
_LINES = (
    tuple(((1 << BOARD_SIZE) - 1) << (row * BOARD_SIZE) for row in range(BOARD_SIZE))
    + tuple(sum(1 << (row * BOARD_SIZE + col) for row in range(BOARD_SIZE)) for col in range(BOARD_SIZE))
    + tuple(sum(1 << (y * BOARD_SIZE + x) for y, x in block) for block in _BLOCKS)
)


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
    for y, values in enumerate(mutable):
        if all(values):
            to_clear.update((y, x) for x in range(BOARD_SIZE))
    for x, values in enumerate(zip(*mutable)):
        if all(values):
            to_clear.update((y, x) for y in range(BOARD_SIZE))
    for cells in _BLOCKS:
        if all(mutable[y][x] for y, x in cells):
            to_clear.update(cells)

    for y, x in to_clear:
        mutable[y][x] = 0
    return Placement(Board(tuple(map(tuple, mutable))), len(to_clear))


def valid_placements(board: Board, piece: Piece) -> tuple[tuple[int, int], ...]:
    max_row = BOARD_SIZE - max(row for row, _ in piece.cells)
    max_column = BOARD_SIZE - max(column for _, column in piece.cells)
    positions: list[tuple[int, int]] = []
    for row in range(max_row):
        for column in range(max_column):
            if all(not board.rows[row + dy][column + dx] for dy, dx in piece.cells):
                positions.append((row, column))
    return tuple(positions)


@lru_cache(maxsize=128)
def _placement_masks(cells: tuple[Cell, ...]) -> tuple[tuple[int, int, int, tuple[int, ...]], ...]:
    """Row-major placements and the only lines each shape can complete."""
    height = max(y for y, _ in cells) + 1
    width = max(x for _, x in cells) + 1
    if height > BOARD_SIZE or width > BOARD_SIZE:
        return ()
    shape = sum(1 << (y * BOARD_SIZE + x) for y, x in cells)
    placements = []
    for row in range(BOARD_SIZE - height + 1):
        for column in range(BOARD_SIZE - width + 1):
            mask = shape << (row * BOARD_SIZE + column)
            placements.append((row, column, mask, tuple(line for line in _LINES if line & mask)))
    return tuple(placements)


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
    initial = sum(
        1 << (row * BOARD_SIZE + col)
        for row, values in enumerate(board.rows)
        for col, value in enumerate(values) if value
    )
    # Imported boards may already have full lines. Clear them only after a legal move.
    initial_clear = 0
    for line in _LINES:
        if initial & line == line:
            initial_clear |= line
    placements = tuple(_placement_masks(piece.cells) for piece in pieces)
    path: list[tuple[int, int, int, int]] = []
    best_cleared = 0
    visited_nodes = 0
    termination = "exhausted"
    stopped = False

    def should_stop() -> str | None:
        if cancelled is not None and cancelled():
            return "cancelled"
        if deadline is not None and monotonic() >= deadline:
            return "timeout"
        if limits.node_limit is not None and visited_nodes >= limits.node_limit:
            return "node_limit"
        return None

    def search(
        occupied: int,
        remaining: tuple[int, ...],
        cleared: int,
    ) -> None:
        nonlocal best_moves, best_cleared, visited_nodes, termination, stopped
        stop_reason = should_stop()
        if stop_reason is not None:
            termination = stop_reason
            stopped = True
            return

        visited_nodes += 1
        # DFS visits equal-length paths in (piece_id, row, column) order.
        if (len(path), cleared) > (len(best_moves), best_cleared):
            best_moves = tuple(Move(i, pieces[i].piece_id, y, x, n) for i, y, x, n in path)
            best_cleared = cleared

        for index in remaining:
            next_remaining = tuple(value for value in remaining if value != index)
            for row, column, mask, lines in placements[index]:
                if occupied & mask:
                    continue
                placed = occupied | mask
                clear = initial_clear if not path else 0
                for line in lines:
                    if placed & line == line:
                        clear |= line
                removed = clear.bit_count()
                path.append((index, row, column, removed))
                search(placed & ~clear, next_remaining, cleared + removed)
                path.pop()
                if stopped:
                    return

    search(initial, tuple(sorted(range(len(pieces)), key=lambda i: pieces[i].piece_id)), 0)
    used = {move.piece_index for move in best_moves}
    return SolveResult(
        moves=best_moves,
        remaining_piece_ids=tuple(piece.piece_id for index, piece in enumerate(pieces) if index not in used),
        final_board=replay_solution(board, pieces, best_moves),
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
