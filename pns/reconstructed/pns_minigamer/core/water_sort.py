from __future__ import annotations

import json
from dataclasses import dataclass
from pathlib import Path
from time import monotonic
from typing import Any, Hashable, Mapping, Sequence


Color = Hashable
BottleState = tuple[Color, ...]
PuzzleState = tuple[BottleState, ...]


@dataclass(frozen=True, slots=True)
class WaterSortMove:
    source: int
    destination: int
    count: int
    color: Color


@dataclass(frozen=True, slots=True)
class WaterSortInput:
    bottles: PuzzleState
    capacities: tuple[int, ...]
    time_limit_seconds: float = 5.0
    node_limit: int = 500_000


@dataclass(frozen=True, slots=True)
class WaterSortResult:
    solved: bool
    moves: tuple[WaterSortMove, ...]
    final_state: PuzzleState
    termination: str
    visited_nodes: int

    def to_dict(self) -> dict[str, Any]:
        return {
            "solved": self.solved,
            "moves": [
                {
                    "source": move.source,
                    "destination": move.destination,
                    "count": move.count,
                    "color": move.color,
                }
                for move in self.moves
            ],
            "final_state": [list(bottle) for bottle in self.final_state],
            "termination": self.termination,
            "visited_nodes": self.visited_nodes,
            "mode": "offline_dfs",
        }


def _top_run(bottle: BottleState) -> int:
    if not bottle:
        return 0
    color = bottle[-1]
    count = 0
    for value in reversed(bottle):
        if value != color:
            break
        count += 1
    return count


def _is_complete(bottle: BottleState, capacity: int) -> bool:
    return not bottle or (len(bottle) == capacity and len(set(bottle)) == 1)


def _is_solved(state: PuzzleState, capacities: tuple[int, ...]) -> bool:
    return all(_is_complete(bottle, capacities[index]) for index, bottle in enumerate(state))


def _possible_moves(state: PuzzleState, capacities: tuple[int, ...]) -> tuple[WaterSortMove, ...]:
    moves: list[WaterSortMove] = []
    for source_index, source in enumerate(state):
        if not source or _is_complete(source, capacities[source_index]):
            continue
        run = _top_run(source)
        color = source[-1]
        source_is_uniform = len(set(source)) == 1
        for destination_index, destination in enumerate(state):
            if source_index == destination_index or len(destination) >= capacities[destination_index]:
                continue
            if destination and destination[-1] != color:
                continue
            if not destination and source_is_uniform:
                continue
            count = min(run, capacities[destination_index] - len(destination))
            if count:
                moves.append(WaterSortMove(source_index, destination_index, count, color))
    return tuple(
        sorted(
            moves,
            key=lambda move: (
                state[move.destination] == (),
                -move.count,
                move.source,
                move.destination,
            ),
        )
    )


def apply_water_sort_move(
    state: PuzzleState,
    capacities: tuple[int, ...],
    move: WaterSortMove,
) -> PuzzleState:
    if move not in _possible_moves(state, capacities):
        raise ValueError("Illegal Water Sort move")
    mutable = [list(bottle) for bottle in state]
    transferred = mutable[move.source][-move.count :]
    del mutable[move.source][-move.count :]
    mutable[move.destination].extend(transferred)
    return tuple(tuple(bottle) for bottle in mutable)


def solve_water_sort(
    bottles: Sequence[Sequence[Color]],
    capacities: Sequence[int] | None = None,
    *,
    time_limit_seconds: float = 5.0,
    node_limit: int = 500_000,
) -> WaterSortResult:
    state = tuple(tuple(bottle) for bottle in bottles)
    if not state:
        raise ValueError("Water Sort needs at least one bottle")
    resolved_capacities = (
        tuple(int(value) for value in capacities)
        if capacities is not None
        else tuple(max(4, len(bottle)) for bottle in state)
    )
    if len(resolved_capacities) != len(state):
        raise ValueError("capacities must match the bottle count")
    if any(capacity <= 0 for capacity in resolved_capacities):
        raise ValueError("Bottle capacities must be positive")
    if any(len(bottle) > resolved_capacities[index] for index, bottle in enumerate(state)):
        raise ValueError("Bottle content exceeds its capacity")
    if time_limit_seconds <= 0 or node_limit <= 0:
        raise ValueError("Search limits must be positive")

    deadline = monotonic() + time_limit_seconds
    visited: set[PuzzleState] = set()
    path: list[WaterSortMove] = []
    solution: tuple[WaterSortMove, ...] | None = None
    final_state = state
    termination = "exhausted"

    def search(current: PuzzleState) -> bool:
        nonlocal solution, final_state, termination
        if monotonic() >= deadline:
            termination = "timeout"
            return False
        if len(visited) >= node_limit:
            termination = "node_limit"
            return False
        if current in visited:
            return False
        visited.add(current)
        if _is_solved(current, resolved_capacities):
            solution = tuple(path)
            final_state = current
            termination = "solved"
            return True
        for move in _possible_moves(current, resolved_capacities):
            next_state = apply_water_sort_move(current, resolved_capacities, move)
            if next_state in visited:
                continue
            path.append(move)
            if search(next_state):
                return True
            path.pop()
            if termination in {"timeout", "node_limit"}:
                return False
        return False

    search(state)
    return WaterSortResult(
        solved=solution is not None,
        moves=solution or (),
        final_state=final_state,
        termination=termination,
        visited_nodes=len(visited),
    )


def parse_water_sort_payload(payload: Mapping[str, Any]) -> WaterSortInput:
    allowed = {"bottles", "capacities", "limits"}
    unknown = set(payload) - allowed
    if unknown:
        raise ValueError(f"Unknown Water Sort fields: {sorted(unknown)}")
    bottles = payload.get("bottles")
    if not isinstance(bottles, list):
        raise ValueError("bottles must be a list")
    capacities = payload.get("capacities")
    if capacities is None:
        resolved_capacities = tuple(max(4, len(bottle)) for bottle in bottles)
    elif isinstance(capacities, list):
        resolved_capacities = tuple(int(value) for value in capacities)
    else:
        raise ValueError("capacities must be a list")
    limits = payload.get("limits") or {}
    if not isinstance(limits, Mapping):
        raise ValueError("limits must be an object")
    if set(limits) - {"time_limit_seconds", "node_limit"}:
        raise ValueError("Unknown Water Sort limit field")
    return WaterSortInput(
        bottles=tuple(tuple(bottle) for bottle in bottles),
        capacities=resolved_capacities,
        time_limit_seconds=float(limits.get("time_limit_seconds", 5.0)),
        node_limit=int(limits.get("node_limit", 500_000)),
    )


def load_water_sort(path: Path) -> WaterSortInput:
    with path.open("r", encoding="utf-8") as stream:
        payload = json.load(stream)
    if not isinstance(payload, Mapping):
        raise ValueError("Water Sort root must be an object")
    return parse_water_sort_payload(payload)
