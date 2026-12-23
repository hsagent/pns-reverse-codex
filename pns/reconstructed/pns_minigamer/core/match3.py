from __future__ import annotations

import json
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Iterator, Mapping, Sequence


Cell = tuple[int, int]
Swap = tuple[Cell, Cell]


@dataclass(frozen=True, slots=True)
class Match3Board:
    rows: tuple[tuple[int, ...], ...]

    def __post_init__(self) -> None:
        if len(self.rows) < 3 or len(self.rows[0]) < 3:
            raise ValueError("Match-3 board must be at least 3x3")
        width = len(self.rows[0])
        if any(len(row) != width for row in self.rows):
            raise ValueError("Match-3 rows must have equal width")
        if any(value < 0 for row in self.rows for value in row):
            raise ValueError("Match-3 values cannot be negative")

    @classmethod
    def from_rows(cls, rows: Sequence[Sequence[int]]) -> "Match3Board":
        return cls(tuple(tuple(int(value) for value in row) for row in rows))

    @property
    def height(self) -> int:
        return len(self.rows)

    @property
    def width(self) -> int:
        return len(self.rows[0])

    def to_lists(self) -> list[list[int]]:
        return [list(row) for row in self.rows]


@dataclass(frozen=True, slots=True)
class MatchInfo:
    cells: frozenset[Cell]
    bonus: int


@dataclass(frozen=True, slots=True)
class Match3MoveResult:
    swap: Swap | None
    score: int
    cleared_cells: int
    cascades: int
    final_board: Match3Board

    def to_dict(self) -> dict[str, Any]:
        return {
            "swap": None
            if self.swap is None
            else [[self.swap[0][0], self.swap[0][1]], [self.swap[1][0], self.swap[1][1]]],
            "score": self.score,
            "cleared_cells": self.cleared_cells,
            "cascades": self.cascades,
            "final_board": self.final_board.to_lists(),
            "mode": "classic_offline",
            "limitations": ["no obstacles", "no boosters", "no random refill"],
        }


def _runs(board: Match3Board) -> tuple[list[frozenset[Cell]], list[frozenset[Cell]]]:
    horizontal: list[frozenset[Cell]] = []
    vertical: list[frozenset[Cell]] = []
    for row in range(board.height):
        start = 0
        while start < board.width:
            value = board.rows[row][start]
            end = start + 1
            while end < board.width and board.rows[row][end] == value:
                end += 1
            if value != 0 and end - start >= 3:
                horizontal.append(frozenset((row, column) for column in range(start, end)))
            start = end
    for column in range(board.width):
        start = 0
        while start < board.height:
            value = board.rows[start][column]
            end = start + 1
            while end < board.height and board.rows[end][column] == value:
                end += 1
            if value != 0 and end - start >= 3:
                vertical.append(frozenset((row, column) for row in range(start, end)))
            start = end
    return horizontal, vertical


def find_all_matches(board: Match3Board) -> MatchInfo:
    horizontal, vertical = _runs(board)
    cells = frozenset().union(*horizontal, *vertical) if horizontal or vertical else frozenset()
    if not cells:
        return MatchInfo(frozenset(), 0)

    intersections = {
        cell
        for horizontal_run in horizontal
        for vertical_run in vertical
        for cell in horizontal_run & vertical_run
        if len(horizontal_run | vertical_run) >= 5
    }
    if intersections:
        bonus = 12_000
    else:
        bonus = 0
        for run in horizontal + vertical:
            if len(run) >= 5:
                bonus += 10_000
            elif len(run) == 4:
                bonus += 5_000
    return MatchInfo(cells, bonus)


def _swap(board: Match3Board, first: Cell, second: Cell) -> Match3Board:
    if abs(first[0] - second[0]) + abs(first[1] - second[1]) != 1:
        raise ValueError("Only orthogonally adjacent cells can be swapped")
    if any(
        row < 0 or column < 0 or row >= board.height or column >= board.width
        for row, column in (first, second)
    ):
        raise ValueError("Swap is outside the board")
    rows = board.to_lists()
    rows[first[0]][first[1]], rows[second[0]][second[1]] = (
        rows[second[0]][second[1]],
        rows[first[0]][first[1]],
    )
    return Match3Board.from_rows(rows)


def _clear_and_gravitate(board: Match3Board, cells: frozenset[Cell]) -> Match3Board:
    rows = board.to_lists()
    for row, column in cells:
        rows[row][column] = 0
    for column in range(board.width):
        values = [rows[row][column] for row in range(board.height) if rows[row][column] != 0]
        values = [0] * (board.height - len(values)) + values
        for row, value in enumerate(values):
            rows[row][column] = value
    return Match3Board.from_rows(rows)


def simulate_swap(board: Match3Board, swap: Swap) -> Match3MoveResult:
    current = _swap(board, swap[0], swap[1])
    score = 0
    cleared = 0
    cascades = 0
    while True:
        match = find_all_matches(current)
        if not match.cells:
            break
        cascades += 1
        cleared += len(match.cells)
        score += len(match.cells) * 100 * cascades + match.bonus
        current = _clear_and_gravitate(current, match.cells)
    return Match3MoveResult(swap, score, cleared, cascades, current)


def _has_match_at(rows: list[list[int]], row: int, column: int) -> bool:
    value = rows[row][column]
    if value == 0:
        return False
    for dy, dx in ((0, 1), (1, 0)):
        length = 1
        for direction in (-1, 1):
            y, x = row + direction * dy, column + direction * dx
            while 0 <= y < len(rows) and 0 <= x < len(rows[0]) and rows[y][x] == value:
                length += 1
                if length == 3:
                    return True
                y += direction * dy
                x += direction * dx
    return False


def _valid_results(board: Match3Board) -> Iterator[Match3MoveResult]:
    # Only a stable board guarantees that a first match touches a swapped cell.
    stable = not find_all_matches(board).cells
    rows = board.to_lists()
    for row in range(board.height):
        for column in range(board.width):
            for dy, dx in ((0, 1), (1, 0)):
                y, x = row + dy, column + dx
                if y >= board.height or x >= board.width:
                    continue
                if stable:
                    if rows[row][column] == rows[y][x]:
                        continue
                    rows[row][column], rows[y][x] = rows[y][x], rows[row][column]
                    matched = _has_match_at(rows, row, column) or _has_match_at(rows, y, x)
                    rows[row][column], rows[y][x] = rows[y][x], rows[row][column]
                    if not matched:
                        continue
                swap = ((row, column), (y, x))
                result = simulate_swap(board, swap)
                if result.cleared_cells:
                    yield result


def valid_moves(board: Match3Board) -> tuple[Swap, ...]:
    return tuple(result.swap for result in _valid_results(board) if result.swap is not None)


def solve_match3(board: Match3Board) -> Match3MoveResult:
    return min(
        _valid_results(board),
        default=Match3MoveResult(None, 0, 0, 0, board),
        key=lambda result: (
            -result.score,
            -result.cleared_cells,
            result.swap,
        ),
    )


def parse_match3_payload(payload: Mapping[str, Any]) -> Match3Board:
    allowed = {"board"}
    unknown = set(payload) - allowed
    if unknown:
        raise ValueError(f"Unknown Match-3 fields: {sorted(unknown)}")
    if "board" not in payload:
        raise ValueError("Match-3 payload needs board")
    return Match3Board.from_rows(payload["board"])


def load_match3(path: Path) -> Match3Board:
    with path.open("r", encoding="utf-8") as stream:
        payload = json.load(stream)
    if not isinstance(payload, Mapping):
        raise ValueError("Match-3 root must be an object")
    return parse_match3_payload(payload)
