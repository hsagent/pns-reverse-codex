from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from .core.blockudoku import SearchLimits, solve
from .core.puzzle_io import load_puzzle, result_to_dict
from .core.registry import default_registry
from .core.match3 import load_match3, solve_match3
from .core.matching_master import (
    load_matching_master,
    load_matching_progress,
    describe_matching_path,
    plan_matching_progress,
    solve_matching_master,
)
from .core.gem_master import load_gem_master, solve_gem_master
from .core.solitaire import load_solitaire, solve_solitaire
from .core.tidy_master import load_tidy_master, solve_tidy_master
from .core.water_sort import load_water_sort, solve_water_sort


def _parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="pns-minigamer")
    action = parser.add_mutually_exclusive_group()
    action.add_argument("--solve", type=Path, metavar="PUZZLE_JSON")
    action.add_argument("--solve-match3", type=Path, metavar="MATCH3_JSON")
    action.add_argument("--solve-matching-master", type=Path, metavar="MATCHING_MASTER_JSON")
    action.add_argument("--plan-matching-progress", type=Path, metavar="CAPTURED_MATCHING_JSON")
    action.add_argument("--solve-solitaire", type=Path, metavar="SOLITAIRE_JSON")
    action.add_argument("--solve-tidy-master", type=Path, metavar="TIDY_MASTER_JSON")
    action.add_argument("--solve-water-sort", type=Path, metavar="WATER_SORT_JSON")
    action.add_argument("--solve-gem-master", type=Path, metavar="GEM_MASTER_JSON")
    action.add_argument("--list-games", action="store_true")
    return parser


def main(argv: list[str] | None = None) -> int:
    args = _parser().parse_args(argv)
    if args.list_games:
        games = [game.to_dict() for game in default_registry()]
        print(json.dumps(games, ensure_ascii=False, indent=2))
        return 0

    if args.solve:
        puzzle = load_puzzle(args.solve)
        result = solve(
            puzzle.board,
            puzzle.pieces,
            SearchLimits(
                time_limit_seconds=puzzle.time_limit_seconds,
                node_limit=puzzle.node_limit,
            ),
        )
        print(json.dumps(result_to_dict(result), ensure_ascii=False, indent=2))
        return 0

    if args.solve_solitaire:
        puzzle = load_solitaire(args.solve_solitaire)
        result = solve_solitaire(
            puzzle.pyramid,
            puzzle.active_card,
            puzzle.deck,
            streak_target=puzzle.streak_target,
            time_limit=puzzle.time_limit_seconds,
        )
        print(json.dumps(result, ensure_ascii=False, indent=2))
        return 0

    if args.solve_tidy_master:
        board, time_limit = load_tidy_master(args.solve_tidy_master)
        result = solve_tidy_master(board, time_limit_seconds=time_limit)
        print(json.dumps(result, ensure_ascii=False, indent=2))
        return 0

    if args.solve_match3:
        puzzle = load_match3(args.solve_match3)
        result = solve_match3(puzzle)
        print(json.dumps(result.to_dict(), ensure_ascii=False, indent=2))
        return 0

    if args.solve_matching_master:
        puzzle = load_matching_master(args.solve_matching_master)
        result = solve_matching_master(
            puzzle.tiles,
            puzzle.buffer,
            time_limit_seconds=puzzle.time_limit_seconds,
            node_limit=puzzle.node_limit,
        )
        print(json.dumps(result.to_dict(), ensure_ascii=False, indent=2))
        return 0

    if args.plan_matching_progress:
        puzzle = load_matching_progress(args.plan_matching_progress)
        result = plan_matching_progress(
            puzzle.tiles,
            puzzle.buffer,
            time_limit_seconds=puzzle.time_limit_seconds,
            node_limit=puzzle.node_limit,
        )
        payload = result.to_dict()
        payload["assistant_only"] = True
        payload["manual_steps"] = describe_matching_path(puzzle.tiles, result.path)
        print(json.dumps(payload, ensure_ascii=False, indent=2))
        return 0

    if args.solve_water_sort:
        puzzle = load_water_sort(args.solve_water_sort)
        result = solve_water_sort(
            puzzle.bottles,
            puzzle.capacities,
            time_limit_seconds=puzzle.time_limit_seconds,
            node_limit=puzzle.node_limit,
        )
        print(json.dumps(result.to_dict(), ensure_ascii=False, indent=2))
        return 0

    if args.solve_gem_master:
        puzzle = load_gem_master(args.solve_gem_master)
        result = solve_gem_master(
            puzzle,
            time_limit_seconds=puzzle.time_limit_seconds,
            node_limit=puzzle.node_limit,
            early_burn_bonus=puzzle.early_burn_bonus,
            strict_height_penalty=puzzle.strict_height_penalty,
        )
        print(json.dumps(result.to_dict(), ensure_ascii=False, indent=2))
        return 0

    try:
        from .app import run_gui
    except ImportError as exc:
        print(
            "GUI requires the optional PySide6 dependency. "
            "Use --solve or --list-games without it.",
            file=sys.stderr,
        )
        return 2
    return run_gui()


if __name__ == "__main__":
    raise SystemExit(main())
