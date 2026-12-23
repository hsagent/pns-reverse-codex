from __future__ import annotations

import json
from collections import Counter, deque
from dataclasses import dataclass
from pathlib import Path
from time import monotonic
from typing import Any, Hashable, Mapping, Sequence


Color = Hashable
BottleState = tuple[Color, ...]
PuzzleState = tuple[BottleState, ...]

UNKNOWN_COLOR: int = 0

# Default palette recovered from modules/flask/flask_color_menu_widget.pyc
WATER_SORT_PALETTE: dict[int, tuple[str, tuple[int, int, int]]] = {
    0: ("?", (30, 46, 54)),
    1: ("RED", (229, 98, 125)),
    2: ("PINK", (202, 50, 43)),
    3: ("GREEN", (121, 77, 29)),
    4: ("BROWN", (117, 32, 54)),
    5: ("VIOLET", (234, 134, 36)),
    6: ("RED_PURPLE", (23, 93, 35)),
    7: ("ORANGE", (162, 8, 124)),
    8: ("DARK_ORCHID", (63, 214, 120)),
    9: ("BLUE", (71, 60, 198)),
    10: ("L_BLUE", (93, 166, 228)),
    11: ("L_GREEN", (135, 49, 206)),
    12: ("LIGHT_PLUM", (214, 150, 214)),
    13: ("BEIGE_RED", (199, 134, 109)),
    14: ("SILVER", (112, 112, 112)),
    15: ("YELLOW", (87, 216, 241)),
    16: ("ID_16", (255, 105, 180)),
    17: ("ID_17", (75, 0, 130)),
    18: ("ID_18", (255, 215, 0)),
    19: ("ID_19", (128, 0, 128)),
}


def is_unknown_color(color: Color) -> bool:
    """True only for explicit hidden-layer placeholders (0, '?', None), never bool."""
    return color is None or color == "?" or (type(color) is int and color == 0)


def count_unknown_layers(state: PuzzleState) -> int:
    return sum(1 for bottle in state for color in bottle if is_unknown_color(color))


def count_exposed_unknown_bottles(state: PuzzleState) -> int:
    return sum(1 for bottle in state if bottle and is_unknown_color(bottle[-1]))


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
    bottle_ids: tuple[int, ...] | None = None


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


@dataclass(frozen=True, slots=True)
class WaterSortPlanResult:
    outcome: str
    solved: bool
    moves: tuple[WaterSortMove, ...]
    final_state: PuzzleState
    termination: str
    visited_nodes: int
    unknown_layers: int
    newly_exposed_unknowns: int
    message: str

    def to_dict(self) -> dict[str, Any]:
        return {
            "outcome": self.outcome,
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
            "final_state": [
                ["?" if is_unknown_color(layer) else layer for layer in bottle]
                for bottle in self.final_state
            ],
            "termination": self.termination,
            "visited_nodes": self.visited_nodes,
            "unknown_layers": self.unknown_layers,
            "newly_exposed_unknowns": self.newly_exposed_unknowns,
            "message": self.message,
            "assistant_only": True,
        }


def _top_run(bottle: BottleState) -> int:
    if not bottle:
        return 0
    color = bottle[-1]
    if is_unknown_color(color):
        return 0
    count = 0
    for value in reversed(bottle):
        if is_unknown_color(value) or value != color:
            break
        count += 1
    return count


def _is_complete_known_bottle(bottle: BottleState, capacity: int) -> bool:
    return (
        len(bottle) == capacity
        and not any(is_unknown_color(color) for color in bottle)
        and len(set(bottle)) == 1
    )


def _is_complete(bottle: BottleState, capacity: int) -> bool:
    return not bottle or _is_complete_known_bottle(bottle, capacity)


def _is_solved(state: PuzzleState, capacities: tuple[int, ...]) -> bool:
    return all(_is_complete(bottle, capacities[index]) for index, bottle in enumerate(state))


def _canonical_state_key(state: PuzzleState, capacities: tuple[int, ...]) -> Hashable:
    try:
        return tuple(sorted(zip(capacities, state)))
    except TypeError:
        return tuple(
            sorted(
                zip(capacities, state),
                key=lambda item: (
                    item[0],
                    len(item[1]),
                    tuple((0 if is_unknown_color(c) else 1, type(c).__qualname__, repr(c)) for c in item[1]),
                ),
            )
        )


def _validate_state_and_capacities(
    bottles: Sequence[Sequence[Color]],
    capacities: Sequence[int] | None,
) -> tuple[PuzzleState, tuple[int, ...]]:
    state = tuple(tuple(bottle) for bottle in bottles)
    if not state:
        raise ValueError("Water Sort needs at least one bottle")
    for bottle in state:
        for color in bottle:
            if type(color) is bool:
                raise ValueError("Bottle layer color cannot be boolean")
    if capacities is None:
        resolved_capacities = tuple(max(4, len(bottle)) for bottle in state)
    else:
        if any(type(value) is bool for value in capacities):
            raise ValueError("Bottle capacity cannot be boolean")
        resolved_capacities = tuple(int(value) for value in capacities)
    if len(resolved_capacities) != len(state):
        raise ValueError("capacities must match the bottle count")
    if any(capacity <= 0 for capacity in resolved_capacities):
        raise ValueError("Bottle capacities must be positive")
    if any(len(bottle) > resolved_capacities[index] for index, bottle in enumerate(state)):
        raise ValueError("Bottle content exceeds its capacity")
    return state, resolved_capacities


def legal_water_sort_pour(
    state: PuzzleState,
    capacities: Sequence[int],
    source: int,
    destination: int,
) -> WaterSortMove | None:
    """Checks actual gameplay pour legality (CheckAction), without search heuristics."""
    if len(capacities) != len(state):
        raise ValueError("capacities must match the bottle count")
    if source < 0 or source >= len(state) or destination < 0 or destination >= len(state):
        return None
    if source == destination:
        return None
    src = state[source]
    dst = state[destination]
    if not src or is_unknown_color(src[-1]):
        return None
    dst_capacity = capacities[destination]
    if len(dst) >= dst_capacity:
        return None
    color = src[-1]
    if dst and (is_unknown_color(dst[-1]) or dst[-1] != color):
        return None
    run = _top_run(src)
    count = min(run, dst_capacity - len(dst))
    if count <= 0:
        return None
    return WaterSortMove(source=source, destination=destination, count=count, color=color)


def legal_water_sort_moves(
    state: PuzzleState,
    capacities: Sequence[int],
) -> tuple[WaterSortMove, ...]:
    """Returns all gameplay-legal pours without solver pruning."""
    moves: list[WaterSortMove] = []
    for source_index in range(len(state)):
        for destination_index in range(len(state)):
            move = legal_water_sort_pour(state, capacities, source_index, destination_index)
            if move is not None:
                moves.append(move)
    return tuple(moves)


def _volumes_fit(state: PuzzleState, capacities: tuple[int, ...]) -> bool:
    """Each known color must fill some subset of whole bottles in a solved state."""
    totals = Counter(color for bottle in state for color in bottle)
    if not totals or any(is_unknown_color(color) for color in totals):
        return True
    if len(totals) > len(capacities):
        return False
    largest = max(totals.values())
    # Bit n is set if some subset of the capacities sums to n.
    reachable = 1
    mask = (1 << (largest + 1)) - 1
    for capacity in capacities:
        if capacity <= largest:
            reachable |= (reachable << capacity) & mask
    return all(reachable & (1 << amount) for amount in totals.values())


def _possible_moves(state: PuzzleState, capacities: tuple[int, ...]) -> tuple[WaterSortMove, ...]:
    """Search-pruned candidate moves over currently known top layers."""
    moves: list[tuple[tuple[Any, ...], WaterSortMove]] = []
    # A completed bottle may need to move to free a differently sized slot.
    uniform = len(set(capacities)) == 1
    # A run covering the entire bottle also proves every layer is known and identical.
    runs = tuple(_top_run(bottle) for bottle in state)
    # Equal contents and equal capacity are interchangeable in the canonical key.
    # Keep a second copy for pours between two identical bottles.
    first: dict[tuple[int, BottleState], int] = {}
    second: dict[int, int] = {}
    destinations: dict[Color, list[int]] = {}
    empty: list[int] = []
    for index, bottle in enumerate(state):
        capacity = capacities[index]
        representative = first.setdefault((capacity, bottle), index)
        if not bottle:
            if representative == index:
                empty.append(index)
        elif runs[index] and len(bottle) < capacity:
            if representative == index:
                destinations.setdefault(bottle[-1], []).append(index)
            else:
                second.setdefault(representative, index)
    for source_index, source in enumerate(state):
        run = runs[source_index]
        if run <= 0 or first[capacities[source_index], source] != source_index:
            continue
        color = source[-1]
        source_is_pure_known = run == len(source)
        if uniform and run == capacities[source_index]:
            continue
        unknown_below_run = len(source) > run and is_unknown_color(source[-run - 1])
        for destination_index in (*destinations.get(color, ()), *empty):
            if source_index == destination_index:
                if source_index not in second:
                    continue
                destination_index = second[source_index]
            destination = state[destination_index]
            dst_capacity = capacities[destination_index]
            if not destination and source_is_pure_known and dst_capacity == capacities[source_index]:
                continue
            count = min(run, dst_capacity - len(destination))
            if not count:
                continue
            dst_pure_known = runs[destination_index] == len(destination)
            completes_dst = dst_pure_known and (len(destination) + count == dst_capacity)
            exposes_unknown = count == run and unknown_below_run
            moves.append(
                (
                    (
                        not completes_dst,
                        not exposes_unknown,
                        count < run,
                        len(destination) == 0,
                        -count,
                        source_index,
                        destination_index,
                    ),
                    WaterSortMove(source_index, destination_index, count, color),
                )
            )
    moves.sort(key=lambda item: item[0])
    return tuple(move for _priority, move in moves)


def _transfer_unchecked(state: PuzzleState, move: WaterSortMove) -> PuzzleState:
    mutable = [list(bottle) for bottle in state]
    transferred = mutable[move.source][-move.count :]
    del mutable[move.source][-move.count :]
    mutable[move.destination].extend(transferred)
    return tuple(tuple(bottle) for bottle in mutable)


def apply_water_sort_move(
    state: PuzzleState,
    capacities: Sequence[int],
    move: WaterSortMove,
) -> PuzzleState:
    """Applies a move validated against actual gameplay legality (not search pruning)."""
    expected = legal_water_sort_pour(state, capacities, move.source, move.destination)
    if expected != move or is_unknown_color(move.color):
        raise ValueError("Illegal Water Sort move")
    return _transfer_unchecked(state, move)


def apply_water_sort_pour(
    state: PuzzleState,
    capacities: Sequence[int],
    source: int,
    destination: int,
) -> tuple[PuzzleState, WaterSortMove]:
    move = legal_water_sort_pour(state, capacities, source, destination)
    if move is None:
        raise ValueError("Illegal Water Sort pour")
    return _transfer_unchecked(state, move), move


def replay_water_sort_moves(
    state: PuzzleState,
    capacities: Sequence[int],
    moves: Sequence[WaterSortMove],
) -> PuzzleState:
    current, resolved_capacities = _validate_state_and_capacities(state, capacities)
    for move in moves:
        current = apply_water_sort_move(current, resolved_capacities, move)
    return current


def solve_water_sort(
    bottles: Sequence[Sequence[Color]],
    capacities: Sequence[int] | None = None,
    *,
    time_limit_seconds: float = 5.0,
    node_limit: int = 500_000,
) -> WaterSortResult:
    state, resolved_capacities = _validate_state_and_capacities(bottles, capacities)
    if time_limit_seconds <= 0 or node_limit <= 0:
        raise ValueError("Search limits must be positive")

    deadline = monotonic() + time_limit_seconds
    if not _volumes_fit(state, resolved_capacities):
        return WaterSortResult(False, (), state, "exhausted", 1)
    visited: set[Hashable] = set()
    path: list[WaterSortMove] = []
    solution: tuple[WaterSortMove, ...] | None = None
    final_state = state
    termination = "exhausted"

    def search(current: PuzzleState, key: Hashable) -> bool:
        nonlocal solution, final_state, termination
        if monotonic() >= deadline:
            termination = "timeout"
            return False
        if len(visited) >= node_limit:
            termination = "node_limit"
            return False
        visited.add(key)
        if _is_solved(current, resolved_capacities):
            solution = tuple(path)
            final_state = current
            termination = "solved"
            return True
        for move in _possible_moves(current, resolved_capacities):
            next_state = _transfer_unchecked(current, move)
            next_key = _canonical_state_key(next_state, resolved_capacities)
            if next_key in visited:
                continue
            path.append(move)
            if search(next_state, next_key):
                return True
            path.pop()
            if termination in {"timeout", "node_limit"}:
                return False
        return False

    search(state, _canonical_state_key(state, resolved_capacities))
    return WaterSortResult(
        solved=solution is not None,
        moves=solution or (),
        final_state=final_state,
        termination=termination,
        visited_nodes=len(visited),
    )


def _known_adjacent_pairs(state: PuzzleState) -> int:
    pairs = 0
    for bottle in state:
        for index in range(1, len(bottle)):
            lower = bottle[index - 1]
            upper = bottle[index]
            if not is_unknown_color(lower) and not is_unknown_color(upper) and lower == upper:
                pairs += 1
    return pairs


def plan_water_sort_progress(
    bottles: Sequence[Sequence[Color]],
    capacities: Sequence[int] | None = None,
    *,
    time_limit_seconds: float = 5.0,
    node_limit: int = 200_000,
) -> WaterSortPlanResult:
    """Plans either a full solve (all colors known) or known-color progress toward hidden reveals."""
    state, resolved_capacities = _validate_state_and_capacities(bottles, capacities)
    if time_limit_seconds <= 0 or node_limit <= 0:
        raise ValueError("Search limits must be positive")

    unknown_layers = count_unknown_layers(state)
    if unknown_layers == 0:
        result = solve_water_sort(
            state,
            resolved_capacities,
            time_limit_seconds=time_limit_seconds,
            node_limit=node_limit,
        )
        if result.solved:
            return WaterSortPlanResult(
                outcome="full_solution",
                solved=True,
                moves=result.moves,
                final_state=result.final_state,
                termination="solved",
                visited_nodes=result.visited_nodes,
                unknown_layers=0,
                newly_exposed_unknowns=0,
                message="Полное решение найдено.",
            )
        if result.termination in {"timeout", "node_limit"}:
            return WaterSortPlanResult(
                outcome="limit_reached",
                solved=False,
                moves=(),
                final_state=state,
                termination=result.termination,
                visited_nodes=result.visited_nodes,
                unknown_layers=0,
                newly_exposed_unknowns=0,
                message="Поиск остановлен по лимиту без полного решения.",
            )
        return WaterSortPlanResult(
            outcome="no_solution",
            solved=False,
            moves=(),
            final_state=state,
            termination="exhausted",
            visited_nodes=result.visited_nodes,
            unknown_layers=0,
            newly_exposed_unknowns=0,
            message="Допустимое решение из текущего положения не найдено.",
        )

    deadline = monotonic() + time_limit_seconds
    initial_exposed = count_exposed_unknown_bottles(state)
    initial_completed = sum(
        _is_complete_known_bottle(bottle, resolved_capacities[index])
        for index, bottle in enumerate(state)
    )
    initial_empty = sum(1 for bottle in state if not bottle)
    initial_pairs = _known_adjacent_pairs(state)

    def candidate_score(current: PuzzleState, depth: int) -> tuple[int, int, int, int] | None:
        newly_exposed = max(0, count_exposed_unknown_bottles(current) - initial_exposed)
        completed = sum(
            _is_complete_known_bottle(bottle, resolved_capacities[index])
            for index, bottle in enumerate(current)
        )
        empty = sum(1 for bottle in current if not bottle)
        pairs = _known_adjacent_pairs(current)
        if newly_exposed > 0:
            return (
                2,
                3 * completed + 2 * newly_exposed + 3 * empty + pairs,
                newly_exposed,
                -depth,
            )
        # Only accept a non-reveal fallback if it consolidates/completes without losing empty tubes.
        if depth > 0 and empty >= initial_empty and (completed > initial_completed or pairs > initial_pairs):
            return (
                1,
                3 * completed + 3 * empty + pairs,
                0,
                -depth,
            )
        return None

    start_key = _canonical_state_key(state, resolved_capacities)
    visited: set[Hashable] = {start_key}
    queue: deque[tuple[PuzzleState, tuple[WaterSortMove, ...]]] = deque([(state, ())])
    best_score: tuple[int, int, int, int] | None = None
    best_moves: tuple[WaterSortMove, ...] = ()
    best_state: PuzzleState = state
    first_reveal_depth: int | None = None
    reveal_followup_budget = 4_000
    termination = "exhausted"

    while queue:
        if monotonic() >= deadline:
            termination = "timeout"
            break
        if len(visited) >= node_limit:
            termination = "node_limit"
            break
        current, path = queue.popleft()
        depth = len(path)
        if first_reveal_depth is not None:
            if depth > first_reveal_depth + 3 or reveal_followup_budget <= 0:
                termination = "reveal_ready"
                break
            reveal_followup_budget -= 1
        for move in _possible_moves(current, resolved_capacities):
            next_state = _transfer_unchecked(current, move)
            next_key = _canonical_state_key(next_state, resolved_capacities)
            if next_key in visited:
                continue
            visited.add(next_key)
            next_path = (*path, move)
            score = candidate_score(next_state, len(next_path))
            if score is not None and (best_score is None or score > best_score):
                best_score = score
                best_moves = next_path
                best_state = next_state
                if score[0] == 2 and first_reveal_depth is None:
                    first_reveal_depth = len(next_path)
            if len(visited) >= node_limit:
                termination = "node_limit"
                break
            queue.append((next_state, next_path))
        if termination == "node_limit":
            break

    if best_moves:
        newly_exposed = max(0, count_exposed_unknown_bottles(best_state) - initial_exposed)
        return WaterSortPlanResult(
            outcome="reveal_required",
            solved=False,
            moves=best_moves,
            final_state=best_state,
            termination="reveal_ready" if newly_exposed > 0 else termination,
            visited_nodes=len(visited),
            unknown_layers=unknown_layers,
            newly_exposed_unknowns=newly_exposed,
            message=(
                "Найден маршрут до раскрытия скрытого слоя."
                if newly_exposed > 0
                else "Собраны доступные цвета; для продолжения раскройте скрытый слой."
            ),
        )

    if termination in {"timeout", "node_limit"}:
        return WaterSortPlanResult(
            outcome="limit_reached",
            solved=False,
            moves=(),
            final_state=state,
            termination=termination,
            visited_nodes=len(visited),
            unknown_layers=unknown_layers,
            newly_exposed_unknowns=0,
            message="Поиск остановлен по лимиту до раскрытия скрытого слоя.",
        )

    return WaterSortPlanResult(
        outcome="no_solution",
        solved=False,
        moves=(),
        final_state=state,
        termination="exhausted",
        visited_nodes=len(visited),
        unknown_layers=unknown_layers,
        newly_exposed_unknowns=0,
        message="Ходов для раскрытия скрытых слоёв не найдено.",
    )


def _normalize_payload_color(raw: Any) -> Color:
    if type(raw) is bool:
        raise ValueError("Bottle layer color cannot be boolean")
    if raw is None or raw == "?":
        return UNKNOWN_COLOR
    if type(raw) is int:
        return raw
    if isinstance(raw, str) and raw:
        return raw
    raise ValueError(f"Unsupported Water Sort color: {raw!r}")


def parse_water_sort_payload(payload: Mapping[str, Any]) -> WaterSortInput:
    if not isinstance(payload, Mapping):
        raise ValueError("Water Sort root must be an object")
    allowed = {"bottles", "capacities", "bottle_ids", "limits"}
    unknown = set(payload) - allowed
    if unknown:
        raise ValueError(f"Unknown Water Sort fields: {sorted(unknown)}")
    bottles = payload.get("bottles")
    if not isinstance(bottles, list):
        raise ValueError("bottles must be a list")
    parsed_bottles: list[BottleState] = []
    for raw_bottle in bottles:
        if not isinstance(raw_bottle, list):
            raise ValueError("Each bottle must be a list of layers")
        parsed_bottles.append(tuple(_normalize_payload_color(item) for item in raw_bottle))
    capacities = payload.get("capacities")
    if capacities is None:
        resolved_capacities = tuple(max(4, len(bottle)) for bottle in parsed_bottles)
    elif isinstance(capacities, list):
        if any(type(value) is bool for value in capacities):
            raise ValueError("capacities cannot contain booleans")
        resolved_capacities = tuple(int(value) for value in capacities)
    else:
        raise ValueError("capacities must be a list")
    raw_bottle_ids = payload.get("bottle_ids")
    bottle_ids: tuple[int, ...] | None = None
    if raw_bottle_ids is not None:
        if not isinstance(raw_bottle_ids, list) or len(raw_bottle_ids) != len(parsed_bottles):
            raise ValueError("bottle_ids must be a list matching bottle count")
        if any(type(value) is not int or value < 0 for value in raw_bottle_ids):
            raise ValueError("bottle_ids must contain non-negative integers")
        if len(set(raw_bottle_ids)) != len(raw_bottle_ids):
            raise ValueError("bottle_ids must be unique")
        bottle_ids = tuple(raw_bottle_ids)
    limits = payload.get("limits") or {}
    if not isinstance(limits, Mapping):
        raise ValueError("limits must be an object")
    if set(limits) - {"time_limit_seconds", "node_limit"}:
        raise ValueError("Unknown Water Sort limit field")
    time_limit = limits.get("time_limit_seconds", 5.0)
    node_limit = limits.get("node_limit", 500_000)
    if type(time_limit) is bool or type(node_limit) is bool:
        raise ValueError("limits cannot contain booleans")
    return WaterSortInput(
        bottles=tuple(parsed_bottles),
        capacities=resolved_capacities,
        time_limit_seconds=float(time_limit),
        node_limit=int(node_limit),
        bottle_ids=bottle_ids,
    )


def load_water_sort(path: Path) -> WaterSortInput:
    with path.open("r", encoding="utf-8") as stream:
        payload = json.load(stream)
    if not isinstance(payload, Mapping):
        raise ValueError("Water Sort root must be an object")
    return parse_water_sort_payload(payload)
