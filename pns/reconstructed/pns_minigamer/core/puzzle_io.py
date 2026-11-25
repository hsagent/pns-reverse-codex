from __future__ import annotations

import json
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Mapping

from .blockudoku import Board, Piece, SolveResult


@dataclass(frozen=True, slots=True)
class PuzzleInput:
    board: Board
    pieces: tuple[Piece, ...]
    time_limit_seconds: float | None = None
    node_limit: int | None = None


def parse_puzzle_payload(payload: Mapping[str, Any]) -> PuzzleInput:
    allowed = {"board", "pieces", "limits"}
    unknown = set(payload) - allowed
    if unknown:
        raise ValueError(f"Unknown puzzle fields: {sorted(unknown)}")
    if "board" not in payload or "pieces" not in payload:
        raise ValueError("Puzzle needs board and pieces")

    board = Board.from_rows(payload["board"])
    raw_pieces = payload["pieces"]
    if not isinstance(raw_pieces, list):
        raise ValueError("pieces must be a list")
    pieces = tuple(
        Piece.from_cells(str(raw_piece["id"]), raw_piece["cells"])
        for raw_piece in raw_pieces
    )
    limits = payload.get("limits") or {}
    if not isinstance(limits, Mapping):
        raise ValueError("limits must be an object")
    unknown_limits = set(limits) - {"time_limit_seconds", "node_limit"}
    if unknown_limits:
        raise ValueError(f"Unknown limit fields: {sorted(unknown_limits)}")
    return PuzzleInput(
        board=board,
        pieces=pieces,
        time_limit_seconds=limits.get("time_limit_seconds"),
        node_limit=limits.get("node_limit"),
    )


def load_puzzle(path: Path) -> PuzzleInput:
    with path.open("r", encoding="utf-8") as stream:
        payload = json.load(stream)
    if not isinstance(payload, Mapping):
        raise ValueError("Puzzle root must be an object")
    return parse_puzzle_payload(payload)


def result_to_dict(result: SolveResult) -> dict[str, Any]:
    return {
        "moves": [
            {
                "piece_index": move.piece_index,
                "piece_id": move.piece_id,
                "row": move.row,
                "column": move.column,
                "cleared_cells": move.cleared_cells,
            }
            for move in result.moves
        ],
        "remaining_piece_ids": list(result.remaining_piece_ids),
        "final_board": result.final_board.to_lists(),
        "cleared_cells": result.cleared_cells,
        "termination": result.termination,
        "optimal": result.optimal,
        "visited_nodes": result.visited_nodes,
    }
