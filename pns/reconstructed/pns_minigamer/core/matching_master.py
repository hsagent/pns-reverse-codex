from __future__ import annotations

import json
from collections import Counter
from dataclasses import dataclass
from pathlib import Path
from time import monotonic
from typing import Any, Hashable, Mapping, Sequence


ConfigId = Hashable


@dataclass(frozen=True, slots=True)
class MatchingTile:
    tile_id: int
    config_id: ConfigId
    blockers: frozenset[int] = frozenset()
    x: int | None = None
    y: int | None = None
    pos: int | None = None
    tile_type: int | None = None

    @classmethod
    def from_mapping(cls, value: Mapping[str, Any]) -> "MatchingTile":
        allowed = {"id", "configId", "blockers", "x", "y", "pos", "type"}
        unknown = set(value) - allowed
        if unknown:
            raise ValueError(f"Unknown tile fields: {sorted(unknown)}")
        tile_id = int(value["id"])
        config_id = value.get("configId")
        if config_id in (None, 0, ""):
            raise ValueError("Offline solver requires known configId values")
        blockers = frozenset(int(blocker) for blocker in value.get("blockers", []))
        if tile_id in blockers:
            raise ValueError("A tile cannot block itself")
        return cls(
            tile_id,
            config_id,
            blockers,
            int(value["x"]) if "x" in value else None,
            int(value["y"]) if "y" in value else None,
            int(value["pos"]) if "pos" in value else None,
            int(value["type"]) if "type" in value else None,
        )


@dataclass(frozen=True, slots=True)
class MatchingMasterInput:
    tiles: tuple[MatchingTile, ...]
    buffer: tuple[ConfigId, ...] = ()
    time_limit_seconds: float = 5.0
    node_limit: int = 500_000


@dataclass(frozen=True, slots=True)
class MatchingMasterResult:
    solved: bool
    path: tuple[int, ...]
    final_buffer: tuple[ConfigId, ...]
    termination: str
    visited_nodes: int

    def to_dict(self) -> dict[str, Any]:
        return {
            "solved": self.solved,
            "path": list(self.path),
            "final_buffer": list(self.final_buffer),
            "termination": self.termination,
            "visited_nodes": self.visited_nodes,
            "mode": "explicit_blockers_offline",
            "limitations": ["no screenshot/OABB inference", "known configId values only"],
        }


@dataclass(frozen=True, slots=True)
class MatchingProgressResult:
    path: tuple[int, ...]
    final_buffer: tuple[ConfigId, ...]
    revealed_unknown_ids: tuple[int, ...]
    termination: str
    visited_nodes: int
    search_complete: bool
    search_stop_reason: str | None
    remaining_known_ids: tuple[int, ...]
    remaining_unknown_ids: tuple[int, ...]

    @property
    def outcome(self) -> str:
        if not self.remaining_known_ids and not self.remaining_unknown_ids and not self.final_buffer:
            return "full_solution"
        if self.revealed_unknown_ids:
            return "recapture_required"
        if not self.search_complete:
            return "search_incomplete"
        return "no_solution"

    @property
    def message(self) -> str:
        return {
            "full_solution": "Полное решение найдено: все плитки можно снять.",
            "recapture_required": "Известные ходы исчерпаны: выполните маршрут и запустите новый sniff для раскрытых плиток.",
            "search_incomplete": "Поиск ограничен лимитом; отсутствие полного решения не доказано.",
            "no_solution": "Решение не найдено: нет допустимого варианта снять все плитки.",
        }[self.outcome]

    def to_dict(self) -> dict[str, Any]:
        return {
            "path": list(self.path),
            "final_buffer": list(self.final_buffer),
            "revealed_unknown_ids": list(self.revealed_unknown_ids),
            "termination": self.termination,
            "visited_nodes": self.visited_nodes,
            "search_complete": self.search_complete,
            "search_stop_reason": self.search_stop_reason,
            "requires_recapture": bool(self.revealed_unknown_ids),
            "remaining_known_ids": list(self.remaining_known_ids),
            "remaining_unknown_ids": list(self.remaining_unknown_ids),
            "outcome": self.outcome,
            "message": self.message,
        }


def clear_triples(buffer: Sequence[ConfigId]) -> tuple[ConfigId, ...]:
    mutable = list(buffer)
    while True:
        counts = Counter(mutable)
        triple = next((value for value in mutable if counts[value] >= 3), None)
        if triple is None:
            return tuple(mutable)
        removed = 0
        kept: list[ConfigId] = []
        for value in mutable:
            if value == triple and removed < 3:
                removed += 1
            else:
                kept.append(value)
        mutable = kept


def solve_matching_master(
    tiles: Sequence[MatchingTile],
    buffer: Sequence[ConfigId] = (),
    *,
    time_limit_seconds: float = 5.0,
    node_limit: int = 500_000,
) -> MatchingMasterResult:
    if time_limit_seconds <= 0 or node_limit <= 0:
        raise ValueError("Search limits must be positive")
    by_id = {tile.tile_id: tile for tile in tiles}
    if len(by_id) != len(tiles):
        raise ValueError("Tile identifiers must be unique")
    all_ids = frozenset(by_id)
    if any(not tile.blockers <= all_ids for tile in tiles):
        raise ValueError("Every blocker must reference an existing tile")
    initial_buffer = clear_triples(buffer)
    if len(initial_buffer) >= 7:
        raise ValueError("Initial buffer cannot be full")
    total_counts = Counter(tile.config_id for tile in tiles) + Counter(initial_buffer)
    if any(count % 3 for count in total_counts.values()):
        return MatchingMasterResult(False, (), initial_buffer, "color_imbalance", 0)

    deadline = monotonic() + time_limit_seconds
    visited: set[tuple[frozenset[int], tuple[ConfigId, ...]]] = set()
    path: list[int] = []
    solution: tuple[int, ...] | None = None
    final_buffer = initial_buffer
    termination = "exhausted"

    def search(remaining: frozenset[int], current_buffer: tuple[ConfigId, ...]) -> bool:
        nonlocal solution, final_buffer, termination
        if monotonic() >= deadline:
            termination = "timeout"
            return False
        if len(visited) >= node_limit:
            termination = "node_limit"
            return False
        state = (remaining, current_buffer)
        if state in visited:
            return False
        visited.add(state)
        if not remaining:
            if not current_buffer:
                solution = tuple(path)
                final_buffer = current_buffer
                termination = "solved"
                return True
            return False

        accessible = [
            by_id[tile_id]
            for tile_id in remaining
            if not (by_id[tile_id].blockers & remaining)
        ]
        buffer_counts = Counter(current_buffer)
        accessible.sort(
            key=lambda tile: (
                -(buffer_counts[tile.config_id] == 2),
                -(buffer_counts[tile.config_id] == 1),
                tile.config_id.__class__.__name__,
                repr(tile.config_id),
                tile.tile_id,
            )
        )
        for tile in accessible:
            next_buffer = clear_triples(current_buffer + (tile.config_id,))
            if len(next_buffer) >= 7:
                continue
            path.append(tile.tile_id)
            if search(remaining - {tile.tile_id}, next_buffer):
                return True
            path.pop()
            if termination in {"timeout", "node_limit"}:
                return False
        return False

    search(all_ids, initial_buffer)
    return MatchingMasterResult(
        solved=solution is not None,
        path=solution or (),
        final_buffer=final_buffer,
        termination=termination,
        visited_nodes=len(visited),
    )


def _plan_matching_progress_reference(
    tiles: Sequence[MatchingTile],
    buffer: Sequence[ConfigId] = (),
    *,
    time_limit_seconds: float = 20.0,
    node_limit: int = 1_000_000,
) -> MatchingProgressResult:
    if time_limit_seconds <= 0 or node_limit <= 0:
        raise ValueError("Search limits must be positive")
    by_id = {tile.tile_id: tile for tile in tiles}
    if len(by_id) != len(tiles):
        raise ValueError("Tile identifiers must be unique")
    all_ids = frozenset(by_id)
    if any(not tile.blockers <= all_ids for tile in tiles):
        raise ValueError("Every blocker must reference an existing tile")
    initial_buffer = clear_triples(buffer)
    if len(initial_buffer) >= 7:
        raise ValueError("Initial buffer cannot be full")

    started = monotonic()
    deadline = started + time_limit_seconds
    best_path: tuple[int, ...] = ()
    best_buffer = initial_buffer
    best_revealed: tuple[int, ...] = ()
    best_remaining = all_ids
    best_score = (0, 0, -len(initial_buffer))
    terminal_path: tuple[int, ...] | None = None
    terminal_buffer = initial_buffer
    terminal_revealed: tuple[int, ...] = ()
    terminal_remaining = all_ids
    terminal_score = (-1, -1, -len(initial_buffer))
    stopped_reason: str | None = None
    visited_nodes = 0
    branch_width = 16
    strategy_count = 5
    per_strategy_nodes = max(1, node_limit // strategy_count)
    pruned = False

    dependents: dict[int, set[int]] = {tile_id: set() for tile_id in all_ids}
    for tile in tiles:
        for blocker in tile.blockers:
            dependents[blocker].add(tile.tile_id)

    def move_key(
        strategy: int,
        tile: MatchingTile,
        current_buffer: tuple[ConfigId, ...],
        remaining: frozenset[int],
        accessible: Sequence[MatchingTile],
    ) -> tuple[Any, ...]:
        counts = Counter(current_buffer)
        next_buffer = clear_triples(current_buffer + (tile.config_id,))
        next_remaining = remaining - {tile.tile_id}
        unlocked_known = 0
        revealed_unknown = 0
        for dependent_id in dependents[tile.tile_id]:
            if dependent_id not in next_remaining:
                continue
            if by_id[dependent_id].blockers & next_remaining:
                continue
            if by_id[dependent_id].config_id in (0, None, ""):
                revealed_unknown += 1
            else:
                unlocked_known += 1
        same_accessible = sum(
            other.config_id == tile.config_id and other.tile_id != tile.tile_id
            for other in accessible
        )
        completes = counts[tile.config_id] == 2
        pairs = counts[tile.config_id] == 1
        diversity = len(set(next_buffer))
        tie = (tile.tile_id,)
        keys = (
            (-completes, -pairs, len(next_buffer), -unlocked_known, -same_accessible, *tie),
            (-unlocked_known, -completes, -pairs, -revealed_unknown, len(next_buffer), *tie),
            (len(next_buffer), diversity, -completes, -pairs, -unlocked_known, *tie),
            (-same_accessible, -completes, -pairs, len(next_buffer), -unlocked_known, *tie),
            (-revealed_unknown, -unlocked_known, -completes, len(next_buffer), *tie),
        )
        return keys[strategy]

    for strategy in range(strategy_count):
        strategy_deadline = min(
            deadline,
            started + time_limit_seconds * (strategy + 1) / strategy_count,
        )
        visited: set[tuple[frozenset[int], tuple[ConfigId, ...]]] = set()
        stack: list[tuple[frozenset[int], tuple[ConfigId, ...], tuple[int, ...]]] = [
            (all_ids, initial_buffer, ())
        ]
        strategy_nodes = 0
        while stack:
            if monotonic() >= strategy_deadline:
                stopped_reason = "timeout"
                break
            if strategy_nodes >= per_strategy_nodes or visited_nodes >= node_limit:
                stopped_reason = "node_limit"
                break
            remaining, current_buffer, path = stack.pop()
            state = (remaining, current_buffer)
            if state in visited:
                continue
            visited.add(state)
            strategy_nodes += 1
            visited_nodes += 1

            accessible = [
                by_id[tile_id]
                for tile_id in remaining
                if not (by_id[tile_id].blockers & remaining)
            ]
            revealed = tuple(
                sorted(tile.tile_id for tile in accessible if tile.config_id in (0, None, ""))
            )
            if not remaining and not current_buffer:
                return MatchingProgressResult(
                    path,
                    current_buffer,
                    (),
                    "solved",
                    visited_nodes,
                    True,
                    None,
                    (),
                    (),
                )

            known = [tile for tile in accessible if tile.config_id not in (0, None, "")]
            known.sort(key=lambda tile: move_key(strategy, tile, current_buffer, remaining, accessible))
            legal: list[tuple[MatchingTile, tuple[ConfigId, ...]]] = []
            for tile in known:
                next_buffer = clear_triples(current_buffer + (tile.config_id,))
                if len(next_buffer) < 7:
                    legal.append((tile, next_buffer))

            score = (len(path), len(revealed), -len(current_buffer))
            if score > best_score or (score == best_score and path < best_path):
                best_path = path
                best_buffer = current_buffer
                best_revealed = revealed
                best_remaining = remaining
                best_score = score

            if not legal:
                if score > terminal_score or (
                    score == terminal_score and (terminal_path is None or path < terminal_path)
                ):
                    terminal_path = path
                    terminal_buffer = current_buffer
                    terminal_revealed = revealed
                    terminal_remaining = remaining
                    terminal_score = score
                continue

            if len(legal) > branch_width:
                pruned = True
            for tile, next_buffer in reversed(legal[:branch_width]):
                stack.append((remaining - {tile.tile_id}, next_buffer, path + (tile.tile_id,)))

        if monotonic() >= deadline or visited_nodes >= node_limit:
            break

    if terminal_path is not None:
        selected_path = terminal_path
        selected_buffer = terminal_buffer
        selected_revealed = terminal_revealed
        selected_remaining = terminal_remaining
    else:
        selected_path = best_path
        selected_buffer = best_buffer
        selected_revealed = best_revealed
        selected_remaining = best_remaining

    complete = stopped_reason is None and not pruned
    remaining_known = tuple(
        sorted(
            tile_id
            for tile_id in selected_remaining
            if by_id[tile_id].config_id not in (0, None, "")
        )
    )
    remaining_unknown = tuple(
        sorted(
            tile_id
            for tile_id in selected_remaining
            if by_id[tile_id].config_id in (0, None, "")
        )
    )
    if not selected_remaining and not selected_buffer:
        termination = "solved"
    elif selected_revealed:
        termination = "recapture"
    elif terminal_path is not None:
        termination = "no_solution"
    else:
        termination = "continue"
    return MatchingProgressResult(
        selected_path,
        selected_buffer,
        selected_revealed,
        termination,
        visited_nodes,
        complete,
        None if complete else (stopped_reason or "heuristic_pruning"),
        remaining_known,
        remaining_unknown,
    )


def _plan_matching_progress_bitmask(
    tiles: Sequence[MatchingTile],
    buffer: Sequence[ConfigId] = (),
    *,
    time_limit_seconds: float = 20.0,
    node_limit: int = 1_000_000,
) -> MatchingProgressResult:
    if time_limit_seconds <= 0 or node_limit <= 0:
        raise ValueError("Search limits must be positive")
    by_id = {tile.tile_id: tile for tile in tiles}
    if len(by_id) != len(tiles):
        raise ValueError("Tile identifiers must be unique")
    tile_ids = tuple(sorted(by_id))
    index_by_id = {tile_id: index for index, tile_id in enumerate(tile_ids)}
    if any(not tile.blockers <= by_id.keys() for tile in tiles):
        raise ValueError("Every blocker must reference an existing tile")
    initial_buffer = clear_triples(buffer)
    if len(initial_buffer) >= 7:
        raise ValueError("Initial buffer cannot be full")

    colors = tuple(by_id[tile_id].config_id for tile_id in tile_ids)
    blocker_masks: list[int] = []
    dependents: list[list[int]] = [[] for _ in tile_ids]
    for tile_id in tile_ids:
        mask = 0
        for blocker_id in by_id[tile_id].blockers:
            blocker_index = index_by_id[blocker_id]
            mask |= 1 << blocker_index
            dependents[blocker_index].append(index_by_id[tile_id])
        blocker_masks.append(mask)
    all_mask = (1 << len(tile_ids)) - 1

    started = monotonic()
    deadline = started + time_limit_seconds
    strategy_count = 5
    branch_width = 24
    per_strategy_nodes = max(1, node_limit // strategy_count)
    visited_nodes = 0
    stopped_reason: str | None = None
    pruned = False

    best_path: tuple[int, ...] = ()
    best_buffer = initial_buffer
    best_revealed: tuple[int, ...] = ()
    best_remaining = all_mask
    best_score = (0, 0, -len(initial_buffer))
    terminal_path: tuple[int, ...] | None = None
    terminal_buffer = initial_buffer
    terminal_revealed: tuple[int, ...] = ()
    terminal_remaining = all_mask
    terminal_score = (-1, -1, -len(initial_buffer))

    def iter_indices(mask: int):
        while mask:
            bit = mask & -mask
            yield bit.bit_length() - 1
            mask ^= bit

    def accessible_indices(remaining_mask: int) -> list[int]:
        return [
            index
            for index in iter_indices(remaining_mask)
            if blocker_masks[index] & remaining_mask == 0
        ]

    def advance_buffer(current: tuple[ConfigId, ...], color: ConfigId) -> tuple[ConfigId, ...]:
        values = list(current)
        values.append(color)
        if values.count(color) >= 3:
            removed = 0
            kept: list[ConfigId] = []
            for value in values:
                if value == color and removed < 3:
                    removed += 1
                else:
                    kept.append(value)
            values = kept
        return tuple(values)

    def move_key(
        strategy: int,
        index: int,
        current_buffer: tuple[ConfigId, ...],
        remaining_mask: int,
        accessible: Sequence[int],
    ) -> tuple[Any, ...]:
        color = colors[index]
        count = current_buffer.count(color)
        next_buffer = advance_buffer(current_buffer, color)
        next_remaining = remaining_mask & ~(1 << index)
        unlocked_known = 0
        revealed_unknown = 0
        for dependent in dependents[index]:
            if not (next_remaining & (1 << dependent)):
                continue
            if blocker_masks[dependent] & next_remaining:
                continue
            if colors[dependent] in (0, None, ""):
                revealed_unknown += 1
            else:
                unlocked_known += 1
        same_accessible = sum(
            colors[other] == color and other != index
            for other in accessible
        )
        completes = count == 2
        pairs = count == 1
        diversity = len(set(next_buffer))
        tile_id = tile_ids[index]
        return (
            (-completes, -pairs, len(next_buffer), -unlocked_known, -same_accessible, tile_id),
            (-unlocked_known, -completes, -pairs, -revealed_unknown, len(next_buffer), tile_id),
            (len(next_buffer), diversity, -completes, -pairs, -unlocked_known, tile_id),
            (-same_accessible, -completes, -pairs, len(next_buffer), -unlocked_known, tile_id),
            (-revealed_unknown, -unlocked_known, -completes, len(next_buffer), tile_id),
        )[strategy]

    for strategy in range(strategy_count):
        strategy_deadline = min(
            deadline,
            started + time_limit_seconds * (strategy + 1) / strategy_count,
        )
        visited: set[tuple[int, tuple[ConfigId, ...]]] = set()
        stack: list[tuple[int, tuple[ConfigId, ...], tuple[int, ...]]] = [
            (all_mask, initial_buffer, ())
        ]
        strategy_nodes = 0
        while stack:
            if monotonic() >= strategy_deadline:
                stopped_reason = "timeout"
                break
            if strategy_nodes >= per_strategy_nodes or visited_nodes >= node_limit:
                stopped_reason = "node_limit"
                break
            remaining_mask, current_buffer, path = stack.pop()
            state = (remaining_mask, current_buffer)
            if state in visited:
                continue
            visited.add(state)
            strategy_nodes += 1
            visited_nodes += 1

            accessible = accessible_indices(remaining_mask)
            revealed = tuple(
                tile_ids[index]
                for index in accessible
                if colors[index] in (0, None, "")
            )
            if remaining_mask == 0 and not current_buffer:
                return MatchingProgressResult(
                    path,
                    current_buffer,
                    (),
                    "solved",
                    visited_nodes,
                    True,
                    None,
                    (),
                    (),
                )

            known = [index for index in accessible if colors[index] not in (0, None, "")]
            known.sort(
                key=lambda index: move_key(
                    strategy,
                    index,
                    current_buffer,
                    remaining_mask,
                    accessible,
                )
            )
            legal: list[tuple[int, tuple[ConfigId, ...]]] = []
            for index in known:
                next_buffer = advance_buffer(current_buffer, colors[index])
                if len(next_buffer) < 7:
                    legal.append((index, next_buffer))

            score = (len(path), len(revealed), -len(current_buffer))
            if score > best_score or (score == best_score and path < best_path):
                best_path = path
                best_buffer = current_buffer
                best_revealed = tuple(sorted(revealed))
                best_remaining = remaining_mask
                best_score = score

            if not legal:
                if score > terminal_score or (
                    score == terminal_score and (terminal_path is None or path < terminal_path)
                ):
                    terminal_path = path
                    terminal_buffer = current_buffer
                    terminal_revealed = tuple(sorted(revealed))
                    terminal_remaining = remaining_mask
                    terminal_score = score
                continue

            if len(legal) > branch_width:
                pruned = True
            for index, next_buffer in reversed(legal[:branch_width]):
                stack.append(
                    (
                        remaining_mask & ~(1 << index),
                        next_buffer,
                        path + (tile_ids[index],),
                    )
                )

        if monotonic() >= deadline or visited_nodes >= node_limit:
            break

    if terminal_path is not None:
        selected_path = terminal_path
        selected_buffer = terminal_buffer
        selected_revealed = terminal_revealed
        selected_remaining = terminal_remaining
    else:
        selected_path = best_path
        selected_buffer = best_buffer
        selected_revealed = best_revealed
        selected_remaining = best_remaining

    remaining_known = tuple(
        tile_ids[index]
        for index in iter_indices(selected_remaining)
        if colors[index] not in (0, None, "")
    )
    remaining_unknown = tuple(
        tile_ids[index]
        for index in iter_indices(selected_remaining)
        if colors[index] in (0, None, "")
    )
    complete = stopped_reason is None and not pruned
    if selected_remaining == 0 and not selected_buffer:
        termination = "solved"
    elif selected_revealed:
        termination = "recapture"
    elif terminal_path is not None:
        termination = "no_solution"
    else:
        termination = "continue"
    return MatchingProgressResult(
        selected_path,
        selected_buffer,
        selected_revealed,
        termination,
        visited_nodes,
        complete,
        None if complete else (stopped_reason or "heuristic_pruning"),
        remaining_known,
        remaining_unknown,
    )


def plan_matching_progress(
    tiles: Sequence[MatchingTile],
    buffer: Sequence[ConfigId] = (),
    *,
    time_limit_seconds: float = 20.0,
    node_limit: int = 1_000_000,
) -> MatchingProgressResult:
    numeric = all(
        isinstance(tile.config_id, int) and not isinstance(tile.config_id, bool)
        for tile in tiles
    ) and all(isinstance(value, int) and not isinstance(value, bool) for value in buffer)
    if not numeric:
        return _plan_matching_progress_bitmask(
            tiles,
            buffer,
            time_limit_seconds=time_limit_seconds,
            node_limit=node_limit,
        )

    try:
        from .matching_numba import run_numba_search
    except ImportError:
        return _plan_matching_progress_bitmask(
            tiles,
            buffer,
            time_limit_seconds=time_limit_seconds,
            node_limit=node_limit,
        )

    if time_limit_seconds <= 0 or node_limit <= 0:
        raise ValueError("Search limits must be positive")
    ordered = tuple(sorted(tiles, key=lambda tile: tile.tile_id))
    tile_ids = tuple(tile.tile_id for tile in ordered)
    ids = set(tile_ids)
    if len(ids) != len(tile_ids):
        raise ValueError("Tile identifiers must be unique")
    if any(not tile.blockers <= ids for tile in ordered):
        raise ValueError("Every blocker must reference an existing tile")
    initial_buffer = clear_triples(buffer)
    if len(initial_buffer) >= 7:
        raise ValueError("Initial buffer cannot be full")
    colors = tuple(int(tile.config_id) for tile in ordered)
    search = run_numba_search(
        tile_ids,
        colors,
        tuple(tuple(sorted(tile.blockers)) for tile in ordered),
        tuple(int(value) for value in initial_buffer),
        node_limit=node_limit,
        time_limit_seconds=time_limit_seconds,
    )
    path = tuple(tile_ids[index] for index in search.path_indices)
    remaining = set(tile_ids) - set(path)
    by_id = {tile.tile_id: tile for tile in ordered}
    revealed = tuple(
        sorted(
            tile_id
            for tile_id in remaining
            if by_id[tile_id].config_id in (0, None, "")
            and not (by_id[tile_id].blockers & remaining)
        )
    )
    remaining_known = tuple(
        sorted(tile_id for tile_id in remaining if by_id[tile_id].config_id not in (0, None, ""))
    )
    remaining_unknown = tuple(
        sorted(tile_id for tile_id in remaining if by_id[tile_id].config_id in (0, None, ""))
    )
    if search.solved:
        termination = "solved"
    elif revealed:
        termination = "recapture"
    else:
        termination = "continue"
    return MatchingProgressResult(
        path=path,
        final_buffer=search.final_buffer,
        revealed_unknown_ids=revealed,
        termination=termination,
        visited_nodes=search.visited_nodes,
        search_complete=search.solved,
        search_stop_reason=search.stop_reason,
        remaining_known_ids=remaining_known,
        remaining_unknown_ids=remaining_unknown,
    )


def describe_matching_path(
    tiles: Sequence[MatchingTile],
    path: Sequence[int],
) -> list[dict[str, Any]]:
    by_id = {tile.tile_id: tile for tile in tiles}
    steps: list[dict[str, Any]] = []
    for order, tile_id in enumerate(path, start=1):
        tile = by_id[tile_id]
        step: dict[str, Any] = {
            "order": order,
            "tile_id": tile.tile_id,
            "config_id": tile.config_id,
        }
        if tile.x is not None:
            step["x"] = tile.x
        if tile.y is not None:
            step["y"] = tile.y
        if tile.pos is not None:
            step["pos"] = tile.pos
        steps.append(step)
    return steps


def parse_matching_master_payload(payload: Mapping[str, Any]) -> MatchingMasterInput:
    allowed = {"tiles", "buffer", "limits"}
    unknown = set(payload) - allowed
    if unknown:
        raise ValueError(f"Unknown Matching Master fields: {sorted(unknown)}")
    raw_tiles = payload.get("tiles")
    if not isinstance(raw_tiles, list):
        raise ValueError("tiles must be a list")
    raw_buffer = payload.get("buffer", [])
    if not isinstance(raw_buffer, list):
        raise ValueError("buffer must be a list")
    limits = payload.get("limits") or {}
    if not isinstance(limits, Mapping):
        raise ValueError("limits must be an object")
    if set(limits) - {"time_limit_seconds", "node_limit"}:
        raise ValueError("Unknown Matching Master limit field")
    return MatchingMasterInput(
        tiles=tuple(MatchingTile.from_mapping(tile) for tile in raw_tiles),
        buffer=tuple(raw_buffer),
        time_limit_seconds=float(limits.get("time_limit_seconds", 5.0)),
        node_limit=int(limits.get("node_limit", 500_000)),
    )


def load_matching_master(path: Path) -> MatchingMasterInput:
    with path.open("r", encoding="utf-8") as stream:
        payload = json.load(stream)
    if not isinstance(payload, Mapping):
        raise ValueError("Matching Master root must be an object")
    return parse_matching_master_payload(payload)


def parse_matching_progress_payload(payload: Mapping[str, Any]) -> MatchingMasterInput:
    allowed = {"tiles", "buffer", "limits", "capture_summary"}
    unknown = set(payload) - allowed
    if unknown:
        raise ValueError(f"Unknown Matching Master progress fields: {sorted(unknown)}")
    raw_tiles = payload.get("tiles")
    if not isinstance(raw_tiles, list):
        raise ValueError("tiles must be a list")
    tiles: list[MatchingTile] = []
    for raw_tile in raw_tiles:
        if not isinstance(raw_tile, Mapping):
            raise ValueError("Every tile must be an object")
        allowed_tile = {"id", "configId", "blockers", "x", "y", "pos", "type"}
        if set(raw_tile) - allowed_tile:
            raise ValueError("Unknown tile field")
        tiles.append(
            MatchingTile(
                tile_id=int(raw_tile["id"]),
                config_id=raw_tile.get("configId", 0),
                blockers=frozenset(int(value) for value in raw_tile.get("blockers", [])),
                x=int(raw_tile["x"]) if "x" in raw_tile else None,
                y=int(raw_tile["y"]) if "y" in raw_tile else None,
                pos=int(raw_tile["pos"]) if "pos" in raw_tile else None,
                tile_type=int(raw_tile["type"]) if "type" in raw_tile else None,
            )
        )
    raw_buffer = payload.get("buffer", [])
    if not isinstance(raw_buffer, list):
        raise ValueError("buffer must be a list")
    limits = payload.get("limits") or {}
    if not isinstance(limits, Mapping):
        raise ValueError("limits must be an object")
    return MatchingMasterInput(
        tiles=tuple(tiles),
        buffer=tuple(raw_buffer),
        time_limit_seconds=float(limits.get("time_limit_seconds", 20.0)),
        node_limit=int(limits.get("node_limit", 1_000_000)),
    )


def load_matching_progress(path: Path) -> MatchingMasterInput:
    with path.open("r", encoding="utf-8") as stream:
        payload = json.load(stream)
    if not isinstance(payload, Mapping):
        raise ValueError("Matching Master progress root must be an object")
    return parse_matching_progress_payload(payload)
