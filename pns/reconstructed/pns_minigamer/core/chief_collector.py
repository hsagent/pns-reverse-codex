"""Chief Collector rules recovered statically from match3_solver/draw_board.

The live board is 6 rows by 7 columns (wire row zero is at the top).
Scores are heuristic priorities, not predicted server points. Refill is unknown.
The classic public API in match3.py intentionally remains independent.
"""
from __future__ import annotations

from dataclasses import dataclass, replace
from typing import Any, Callable, Mapping

from .match3 import Cell, Swap

ROWS, COLS = 6, 7
SPECIAL_TYPES = frozenset((1, 2, 3, 10, 30))
OBSTACLE_TYPES = frozenset((20, 21, 22))  # APK PuzzleCellCollectType: Box, Fence, IronPipe.
LOOKAHEAD_DISCOUNT = 0.65
GOAL_COMPLETE_BONUS = 25000


def _is_obstacle(kind: int) -> bool:
    return kind >= 20 and kind not in SPECIAL_TYPES


def integer(value: Any, *, maximum: int = 1_000_000_000) -> int:
    if type(value) is not int or not 0 <= value <= maximum:
        raise ValueError("Некорректное целое игровое поле")
    return value


def position(raw: Any) -> Cell:
    if not isinstance(raw, Mapping):
        raise ValueError("Ожидались координаты фишки")
    return integer(raw.get("row"), maximum=ROWS - 1), integer(raw.get("col"), maximum=COLS - 1)


@dataclass(frozen=True, slots=True)
class CollectorElement:
    row: int
    col: int
    color: int = 0
    kind: int = 0
    state: int = 1

    @property
    def cell(self) -> Cell:
        return self.row, self.col

    def to_dict(self) -> dict[str, int]:
        return {"row": self.row, "col": self.col, "colorId": self.color,
                "elemType": self.kind, "state": self.state}


@dataclass(frozen=True, slots=True)
class CollectorShape:
    shape_id: int
    cells: tuple[Cell, ...]
    kind: int = 20
    state: int = 1
    color: int = 0

    def to_dict(self) -> dict[str, Any]:
        return {"id": self.shape_id, "posList": [{"row": r, "col": c} for r, c in self.cells],
                "elemType": self.kind, "state": self.state, "colorId": self.color}


@dataclass(frozen=True, slots=True)
class CollectorState:
    elements: tuple[CollectorElement, ...]
    shapes: tuple[CollectorShape, ...] = ()
    count: int = 0
    max_count: int = 10
    targets: tuple[tuple[str, int], ...] = ()
    clears: tuple[tuple[str, int], ...] = ()
    target_types: tuple[tuple[str, int], ...] = ()
    collect_types: tuple[tuple[str, int], ...] = ()

    def to_dict(self) -> dict[str, Any]:
        return {"elems": [item.to_dict() for item in self.elements],
                "shapes": [item.to_dict() for item in self.shapes],
                "count": self.count, "maxCount": self.max_count,
                "targets": dict(self.targets), "clears": dict(self.clears),
                "targetTypes": dict(self.target_types), "collectTypes": dict(self.collect_types)}

    def grid(self) -> dict[Cell, CollectorElement]:
        grid = {item.cell: item for item in self.elements}
        for shape in self.shapes:
            if shape.state:
                for row, col in shape.cells:
                    grid[row, col] = CollectorElement(row, col, shape.color, shape.kind, shape.state)
        return grid


def parse_element(raw: Any) -> CollectorElement:
    row, col = position(raw)
    return CollectorElement(row, col, integer(raw.get("colorId", 0), maximum=1000),
                            integer(raw.get("elemType", 0), maximum=1000),
                            integer(raw.get("state", 1), maximum=1000))


def parse_shape(raw: Any) -> CollectorShape:
    if not isinstance(raw, Mapping):
        raise ValueError("Некорректная фигура")
    cells = raw.get("posList")
    if not isinstance(cells, list) or not 1 <= len(cells) <= ROWS * COLS:
        raise ValueError("Некорректные клетки фигуры")
    positions = tuple(position(cell) for cell in cells)
    if len(set(positions)) != len(positions):
        raise ValueError("Повтор клетки фигуры")
    return CollectorShape(integer(raw.get("id")), positions,
                          integer(raw.get("elemType", 20), maximum=1000),
                          integer(raw.get("state", 1), maximum=1000),
                          integer(raw.get("colorId", 0), maximum=1000))


def counters(raw: Any) -> tuple[tuple[str, int], ...]:
    if raw is None:
        return ()
    if not isinstance(raw, Mapping) or len(raw) > 64:
        raise ValueError("Некорректный список целей")
    result = []
    for key, value in raw.items():
        # Only numeric game categories; no arbitrary strings or identifiers survive.
        name = str(key)
        if not name.isascii() or not name.isdecimal() or len(name) > 6:
            raise ValueError("Некорректный тип цели")
        result.append((name, integer(value)))
    return tuple(sorted(result))


def parse_collector_payload(raw: Any) -> CollectorState:
    if not isinstance(raw, Mapping):
        raise ValueError("Ожидался объект поля Главного Коллекционера")
    elements, shapes = raw.get("elems"), raw.get("shapes", [])
    if not isinstance(elements, list) or len(elements) > ROWS * COLS:
        raise ValueError("Поле должно содержать список elems, не более 42 фишек")
    if not isinstance(shapes, list) or len(shapes) > ROWS * COLS:
        raise ValueError("Некорректный список shapes")
    parsed = tuple(sorted((parse_element(item) for item in elements), key=lambda item: item.cell))
    if len({item.cell for item in parsed}) != len(parsed):
        raise ValueError("Две фишки занимают одну клетку")
    parsed_shapes = tuple(sorted((parse_shape(item) for item in shapes), key=lambda item: item.shape_id))
    if len({item.shape_id for item in parsed_shapes}) != len(parsed_shapes):
        raise ValueError("Повтор фигуры")
    occupied = [cell for shape in parsed_shapes if shape.state for cell in shape.cells]
    if len(set(occupied)) != len(occupied):
        raise ValueError("Пересекающиеся фигуры")
    return CollectorState(parsed, parsed_shapes, integer(raw.get("count", 0)),
                          integer(raw.get("maxCount", 10)), counters(raw.get("targets")),
                          counters(raw.get("clears")), counters(raw.get("targetTypes")),
                          counters(raw.get("collectTypes")))


def _match_groups(grid: Mapping[Cell, CollectorElement], *, squares: bool) -> list[set[Cell]]:
    colors = {cell: item.color for cell, item in grid.items() if not _is_obstacle(item.kind) and item.color > 0}
    groups: list[set[Cell]] = []
    for dr, dc in ((0, 1), (1, 0)):
        for (r, c), color in sorted(colors.items()):
            if colors.get((r - dr, c - dc)) == color:
                continue
            run = set()
            y, x = r, c
            while colors.get((y, x)) == color:
                run.add((y, x))
                y, x = y + dr, x + dc
            if len(run) >= 3:
                groups.append(run)
    if squares:
        for r in range(ROWS - 1):
            for c in range(COLS - 1):
                value = colors.get((r, c))
                square = {(r, c), (r + 1, c), (r, c + 1), (r + 1, c + 1)}
                if value and all(colors.get(cell) == value for cell in square):
                    groups.append(square)
    merged: list[set[Cell]] = []
    for group in groups:
        overlapping = [old for old in merged if old & group]
        merged = [old for old in merged if not old & group]
        merged.append(group.union(*overlapping))
    return merged


def _max_run(group: set[Cell], dr: int, dc: int) -> int:
    best = 0
    for r, c in group:
        if (r - dr, c - dc) in group:
            continue
        length = 1
        while (r + length * dr, c + length * dc) in group:
            length += 1
        if length > best:
            best = length
    return best


def _created_kind(group: set[Cell]) -> int:
    if len(group) < 4:
        return 0
    max_h = _max_run(group, 0, 1)
    max_v = _max_run(group, 1, 0)
    if max_h >= 5 or max_v >= 5 or (max_h >= 3 and max_v >= 3):
        return 2  # Stun grenade: 5+-line or intersecting 3+-lines (L/T/+).
    if max_h == 4 or max_v == 4:
        return 1  # Blast grenade: straight 4-line.
    if any((r + 1, c) in group and (r, c + 1) in group and (r + 1, c + 1) in group for r, c in group):
        return 3  # Defense grenade: 2x2 square (including 2x2 + 3-line overlap).
    return 0


def collector_matches(grid: Mapping[Cell, CollectorElement], *, squares: bool) -> tuple[set[Cell], int]:
    groups = _match_groups(grid, squares=squares)
    return set().union(*groups), sum(10000 if _created_kind(group) == 2 else
                                    5000 if _created_kind(group) else 0 for group in groups)


def collector_moves(state: CollectorState, *, squares: bool = True) -> tuple[Swap, ...]:
    # APK PuzzleServerReportControler.OpenBombFusion = false: legal actions are
    # tapping SPECIAL_TYPES or swapping adjacent non-obstacle tiles into a match.
    grid = state.grid()
    result = []
    for cell, item in sorted(grid.items()):
        if item.kind in SPECIAL_TYPES:
            result.append((cell, cell))
        if _is_obstacle(item.kind):
            continue
        r, c = cell
        for other in ((r, c + 1), (r + 1, c)):
            neighbor = grid.get(other)
            if neighbor is None or _is_obstacle(neighbor.kind):
                continue
            swapped = dict(grid)
            swapped[cell], swapped[other] = neighbor, item
            if {cell, other} & collector_matches(swapped, squares=squares)[0]:
                result.append((cell, other))
    return tuple(result)


def _compact_column_cells(grid: Mapping[Cell, CollectorElement], tracked: dict[Cell, int]) -> dict[Cell, int]:
    if not tracked:
        return tracked
    remapped: dict[Cell, int] = {}
    for c in range(COLS):
        movable = [r for r in range(ROWS) if (r, c) in grid and not _is_obstacle(grid[r, c].kind)]
        slots = [r for r in range(ROWS) if (r, c) not in grid or not _is_obstacle(grid[r, c].kind)]
        for old_r, new_r in zip(movable, slots):
            if (old_r, c) in tracked:
                remapped[new_r, c] = tracked[old_r, c]
    return remapped


def _gravity(grid: dict[Cell, CollectorElement]) -> None:
    # Live Level 12 replay + APK SupplyNewCell: wire row zero is at the top,
    # stationary obstacles keep their cells, and movable tiles rise past fixed
    # obstacles to occupy the topmost non-obstacle rows in each column.
    for c in range(COLS):
        movable = [grid[r, c] for r in range(ROWS) if (r, c) in grid and not _is_obstacle(grid[r, c].kind)]
        slots = [r for r in range(ROWS) if (r, c) not in grid or not _is_obstacle(grid[r, c].kind)]
        for r in slots:
            grid.pop((r, c), None)
        for r, item in zip(slots, movable):
            grid[r, c] = item if item.row == r and item.col == c else replace(item, row=r, col=c)


@dataclass(frozen=True, slots=True)
class CollectorMoveResult:
    swap: Swap | None
    score: int = 0
    cleared_cells: int = 0
    cascades: int = 0
    obstacle_hits: int = 0
    obstacles_destroyed: int = 0
    created_specials: tuple[CollectorElement, ...] = ()
    final_elements: tuple[CollectorElement, ...] = ()


def _remaining_goals(state: CollectorState) -> int:
    clears = dict(state.clears)
    collected = dict(state.collect_types)
    return (
        sum(max(0, need - clears.get(key, 0)) for key, need in state.targets)
        + sum(max(0, need - collected.get(key, 0)) for key, need in state.target_types)
    )


def _pace_penalty(state: CollectorState) -> int:
    moves_left = state.max_count - state.count
    if moves_left <= 0 or not state.target_types:
        return 0
    collected = dict(state.collect_types)
    by_kind: dict[str, list[int]] = {}
    covered: set[Cell] = set()
    for shape in state.shapes:
        if shape.state > 0:
            by_kind.setdefault(str(shape.kind), []).append(shape.state)
            covered.update(shape.cells)
    for item in state.elements:
        if item.cell not in covered and item.kind in OBSTACLE_TYPES and item.state > 0:
            by_kind.setdefault(str(item.kind), []).append(item.state)
    penalty = 0
    for key, goal in state.target_types:
        need = goal - collected.get(key, 0)
        if need <= 0:
            continue
        for hp in sorted(by_kind.get(key, ()))[:need]:
            if hp > moves_left:
                penalty += (hp - moves_left) * 12000
    return penalty


def _feeder_max_rows(
    shapes: Mapping[int, CollectorShape],
    type_progress: Mapping[str, int],
    target_types_map: Mapping[str, int],
) -> dict[int, int]:
    occupied = {cell for shape in shapes.values() for cell in shape.cells}
    max_rows: dict[int, int] = {}
    for shape in shapes.values():
        if shape.kind not in (20, 21):
            continue
        if type_progress.get(str(shape.kind), 0) >= target_types_map.get(str(shape.kind), 0):
            continue
        for r, c in shape.cells:
            for dr, dc in ((0, 1), (1, 0), (0, -1), (-1, 0)):
                nr, nc = r + dr, c + dc
                if 0 <= nr < ROWS and 0 <= nc < COLS and (nr, nc) not in occupied:
                    if nr > max_rows.get(nc, -1):
                        max_rows[nc] = nr
    return max_rows


def _special_asset_value(state: CollectorState, item: CollectorElement) -> int:
    clears = dict(state.clears)
    targets = dict(state.targets)
    collected = dict(state.collect_types)
    has_goals = bool(state.targets or state.target_types)
    rem_colors = sum(max(0, need - clears.get(k, 0)) for k, need in state.targets)
    needed_obs = {
        int(k) for k, need in state.target_types
        if int(k) in OBSTACLE_TYPES and collected.get(k, 0) < need
    }
    needed_sp = {
        int(k) for k, need in state.target_types
        if int(k) in SPECIAL_TYPES and collected.get(k, 0) < need
    }
    if has_goals and rem_colors == 0 and bool(needed_obs) and not needed_sp:
        if item.kind == 2:
            return 0 if needed_obs == {22} else 2000
        return 2000
    if item.kind == 2:
        needed_color = (not has_goals) or clears.get(str(item.color), 0) < targets.get(str(item.color), 0)
        return 7500 if needed_color else 5000
    return 3750


def _consumed_special_cost(before: CollectorState, after: CollectorState) -> int:
    if after.count >= after.max_count:
        return 0
    before_counts: dict[tuple[int, int], int] = {}
    for item in before.elements:
        if item.kind in SPECIAL_TYPES:
            key = (item.kind, item.color if item.kind == 2 else 0)
            before_counts[key] = before_counts.get(key, 0) + 1
    if not before_counts:
        return 0
    after_counts: dict[tuple[int, int], int] = {}
    for item in after.elements:
        if item.kind in SPECIAL_TYPES:
            key = (item.kind, item.color if item.kind == 2 else 0)
            after_counts[key] = after_counts.get(key, 0) + 1
    cost = 0
    for (kind, color), count in before_counts.items():
        spent = count - after_counts.get((kind, color), 0)
        if spent > 0:
            probe = CollectorElement(0, 0, color, kind)
            cost += spent * _special_asset_value(before, probe)
    return cost


def _simulate_step(
    state: CollectorState, move: Swap, *, squares: bool = True,
) -> tuple[CollectorMoveResult, CollectorState]:
    grid = state.grid()
    first, second = move
    tap = first == second
    if first not in grid or second not in grid or (
        not tap and any(_is_obstacle(grid[cell].kind) for cell in move)
    ):
        raise ValueError("Недоступная клетка хода")
    if tap and grid[first].kind not in SPECIAL_TYPES:
        raise ValueError("Нажатие доступно только для специальной фишки")
    if not tap and sum(abs(a - b) for a, b in zip(first, second)) != 1:
        raise ValueError("Обмен возможен только между соседними фишками")
    grid[first], grid[second] = replace(grid[second], row=first[0], col=first[1]), replace(
        grid[first], row=second[0], col=second[1])
    score, cleared, cascades = 0, 0, 0
    obstacle_hits, obstacles_destroyed = 0, 0
    created_specials: list[CollectorElement] = []
    target_colors, target_types_map = dict(state.targets), dict(state.target_types)
    color_progress, type_progress = dict(state.clears), dict(state.collect_types)
    moves_left = max(0, state.max_count - state.count)
    final_move = state.max_count > 0 and moves_left == 1
    turn_urgency = (5 - moves_left) * 300 if 1 <= moves_left <= 4 else 0
    unactivated_bonus: dict[Cell, int] = {}

    def progress(category: int, *, special: bool = False) -> int:
        goals, counts = (target_types_map, type_progress) if special else (target_colors, color_progress)
        key = str(category)
        remaining_need = goals.get(key, 0) - counts.get(key, 0)
        counts[key] = counts.get(key, 0) + 1
        if remaining_need <= 0:
            return 0
        deficit_bonus = (
            min(2400, (remaining_need - moves_left) * 350)
            if moves_left >= 1 and remaining_need > moves_left
            else 0
        )
        return 1000 + turn_urgency + deficit_bonus

    shapes = {shape.shape_id: shape for shape in state.shapes if shape.state}
    covered = {cell for shape in shapes.values() for cell in shape.cells}
    # Some snapshots describe a one-cell crate only in elems. Grouped shapes
    # remain authoritative so their cells never receive multiple damage hits.
    next_shape_id = max(shapes, default=0) + 1
    for cell, item in grid.items():
        if cell not in covered and item.kind in OBSTACLE_TYPES and item.state:
            shapes[next_shape_id] = CollectorShape(next_shape_id, (cell,), item.kind, item.state, item.color)
            next_shape_id += 1
    for step in range(1, 6):
        rem_color_need = sum(max(0, need - color_progress.get(k, 0)) for k, need in state.targets)
        needed_obs_kinds = {
            int(k) for k, need in state.target_types
            if int(k) in OBSTACLE_TYPES and type_progress.get(k, 0) < need
        }
        needed_sp_kinds = {
            int(k) for k, need in state.target_types
            if int(k) in SPECIAL_TYPES and type_progress.get(k, 0) < need
        }
        obstacle_only = bool(needed_obs_kinds) and rem_color_need == 0 and not needed_sp_kinds
        feeder_rows = _feeder_max_rows(shapes, type_progress, target_types_map) if obstacle_only else {}
        needed_obs_cells = (
            {cell for s in shapes.values() if s.kind in needed_obs_kinds for cell in s.cells}
            if obstacle_only else set()
        )
        matched, bonus = collector_matches(grid, squares=squares)
        creations: list[tuple[CollectorElement, int]] = []
        if obstacle_only:
            bonus = 0
        for group in _match_groups(grid, squares=squares):
            kind = _created_kind(group)
            if kind and group:
                # Step 1 spawns on the moved tile inside group; cascades (including
                # groups whose min cell held an activated special) spawn at min(group).
                anchor = next((cell for cell in (second, first) if step == 1 and cell in group), min(group))
                created = CollectorElement(*anchor, grid[anchor].color, kind)
                if obstacle_only:
                    if kind == 2:
                        item_bonus = 0 if needed_obs_kinds == {22} else 2500
                    else:
                        ar, ac = anchor
                        blast = (
                            {(y, x) for y in range(max(0, ar - 1), min(ROWS, ar + 2))
                             for x in range(max(0, ac - 1), min(COLS, ac + 2))}
                            if kind in (1, 10)
                            else {(ar, ac), (ar - 1, ac), (ar + 1, ac), (ar, ac - 1), (ar, ac + 1)}
                        )
                        item_bonus = 3700 if (blast & needed_obs_cells) else 2200
                    bonus += item_bonus
                else:
                    item_bonus = 10000 if kind == 2 else 5000
                creations.append((created, item_bonus))
        match_clears = set(matched)
        blast_cells: set[Cell] = set()
        blast_by_color: list[tuple[set[Cell], int]] = []
        if step == 1 and tap:
            matched.add(first)
        if not matched:
            break
        cascades += 1
        destroyed = set(matched)
        pending = {cell for cell in matched if cell in grid and grid[cell].kind in SPECIAL_TYPES}
        activated: set[Cell] = set()
        while pending - activated:
            cell = min(pending - activated)
            activated.add(cell)
            item = grid[cell]
            r, c = cell
            if item.kind == 2:
                affected = {pos for pos, tile in grid.items()
                            if item.color > 0 and tile.color == item.color
                            and not _is_obstacle(tile.kind)}
                match_clears.update(pos for pos in affected if pos in grid and not _is_obstacle(grid[pos].kind))
            elif item.kind in (1, 10):
                affected = {(y, x) for y in range(max(0, r - 1), min(ROWS, r + 2))
                            for x in range(max(0, c - 1), min(COLS, c + 2))}
            else:
                # Defense grenade: four orthogonal neighbors, never a full cross.
                affected = {(r, c), (r - 1, c), (r + 1, c), (r, c - 1), (r, c + 1)}
            if item.kind != 2:
                blast_cells.update(affected)
                blast_by_color.append((affected, item.color))
            destroyed.update(affected)
            pending.update(pos for pos in affected if pos in grid and grid[pos].kind in SPECIAL_TYPES)
        for cell in activated:
            unactivated_bonus.pop(cell, None)
        # Live wave verification (59/59 server waves):
        # - Ordinary tiles blown up by bombs never emit secondary adjacency hits outside blast_cells.
        # - Box (20): 1 hit per wave from adjacent match_clears or direct blast_cells of matching color.
        # - Fence (21): 1 hit per adjacent match_clears cell + 1 hit per cell inside matching blast_cells.
        # - IronPipe (22): 1 hit per wave from direct blast_cells only.
        for shape_id, shape in tuple(shapes.items()):
            if shape.kind not in OBSTACLE_TYPES:
                continue
            cells = set(shape.cells)
            if shape.kind == 21:
                adj_hits = sum(
                    1 for r, c in match_clears
                    if (r, c) in grid
                    and (not shape.color or grid[r, c].color == shape.color)
                    and any((r + dr, c + dc) in cells for dr, dc in ((0, 1), (1, 0), (0, -1), (-1, 0)))
                )
                direct_hits = sum(
                    1 for cell in cells
                    if any(cell in b_cells and (not shape.color or b_color == shape.color)
                           for b_cells, b_color in blast_by_color)
                )
                hits = min(shape.state, adj_hits + direct_hits)
            elif shape.kind == 20:
                adjacent = any((r + dr, c + dc) in cells and
                               (not shape.color or grid[r, c].color == shape.color)
                               for r, c in match_clears if (r, c) in grid
                               for dr, dc in ((0, 1), (1, 0), (0, -1), (-1, 0)))
                direct_blast = any((cells & b_cells) and (not shape.color or b_color == shape.color)
                                   for b_cells, b_color in blast_by_color)
                hits = 1 if (adjacent or direct_blast) else 0
            else:
                hits = 1 if (cells & blast_cells) else 0
            if not hits:
                continue
            obstacle_hits += hits
            has_goals = bool(target_colors or target_types_map)
            needed_obstacle = type_progress.get(str(shape.kind), 0) < target_types_map.get(str(shape.kind), 0)
            for hit_index in range(hits):
                cur_state = shape.state - hit_index
                if needed_obstacle or not has_goals:
                    score += (5000 if cur_state == 1 else 3000 if cur_state == 2 else 1500)
                    score += 2000 if shape.color else 0
                    if needed_obstacle and obstacle_only:
                        score += 2500
                    if cur_state > 1 and needed_obstacle:
                        gap = moves_left - cur_state if moves_left >= 1 else 99
                        extra = 2500 if gap <= 0 else 1600 if gap == 1 else 800 if gap == 2 else 0
                        score += 1500 + extra
                elif not final_move:
                    score += 600 if cur_state == 1 else 250
            remaining = shape.state - hits
            for cell in shape.cells:
                if remaining:
                    grid[cell] = replace(grid[cell], state=remaining)
                else:
                    grid.pop(cell, None)
            if remaining:
                shapes[shape_id] = replace(shape, state=remaining)
            else:
                del shapes[shape_id]
                obstacles_destroyed += 1
                score += progress(shape.kind, special=True)
        removed = {cell for cell in destroyed if cell in grid and not _is_obstacle(grid[cell].kind)}
        if removed:
            average_row = sum(r for r, _c in removed) / len(removed)
            score += int(((ROWS - 1 - average_row) ** 1.5) * 10 * step)
            score += len({c for _r, c in removed}) * 5
        # A separate priority estimate; server target/config multipliers remain unverified.
        if obstacle_only:
            feeder_clears = sum(1 for r, c in removed if r <= feeder_rows.get(c, -1))
            score += bonus + len(removed) * 25 + feeder_clears * 220 + len(activated) * 250
        else:
            score += bonus + len(removed) * 100 * step + len(activated) * 2500
        for cell in removed:
            unactivated_bonus.pop(cell, None)
            item = grid.pop(cell)
            score += progress(item.color)
        cleared += len(removed)
        for item, item_bonus in creations:
            grid[item.cell] = item
            created_specials.append(item)
            goal_delta = progress(item.kind, special=True)
            score += goal_delta
            if final_move and not goal_delta:
                unactivated_bonus[item.cell] = item_bonus
        unactivated_bonus = _compact_column_cells(grid, unactivated_bonus)
        _gravity(grid)
    if unactivated_bonus:
        score -= sum(unactivated_bonus.values())
    final_elements = tuple(grid[cell] for cell in sorted(grid))
    next_shapes = tuple(sorted(shapes.values(), key=lambda item: item.shape_id))
    next_state = CollectorState(
        final_elements,
        next_shapes,
        state.count + 1,
        state.max_count,
        state.targets,
        tuple(sorted(color_progress.items())),
        state.target_types,
        tuple(sorted(type_progress.items())),
    )
    return (
        CollectorMoveResult(move, score, cleared, cascades, obstacle_hits, obstacles_destroyed,
                            tuple(created_specials), final_elements),
        next_state,
    )


def simulate_collector_move(state: CollectorState, move: Swap, *, squares: bool = True) -> CollectorMoveResult:
    return _simulate_step(state, move, squares=squares)[0]


def _best_future_value(
    state: CollectorState,
    depth: int,
    *,
    squares: bool,
    beam_width: int,
    cancel_check: Callable[[], bool],
) -> int | None:
    if depth <= 0 or state.count >= state.max_count:
        return 0
    initial_goals = _remaining_goals(state)
    base_pace = _pace_penalty(state)
    candidates: list[tuple[int, int, CollectorState, bool]] = []
    for move in collector_moves(state, squares=squares):
        if cancel_check():
            return None
        result, next_state = _simulate_step(state, move, squares=squares)
        won = initial_goals > 0 and _remaining_goals(next_state) == 0
        pace_delta = 0 if won else (base_pace - _pace_penalty(next_state))
        spent_cost = 0 if won else _consumed_special_cost(state, next_state)
        immediate = result.score + pace_delta - spent_cost + (GOAL_COMPLETE_BONUS if won else 0)
        candidates.append((immediate, result.cleared_cells, next_state, won))
    if not candidates:
        return 0
    candidates.sort(key=lambda item: (item[0], item[1]), reverse=True)
    if depth == 1:
        return candidates[0][0]
    best = candidates[0][0]
    for immediate, _cleared, next_state, won in candidates[:beam_width]:
        if cancel_check():
            return None
        if won or next_state.count >= next_state.max_count:
            total = immediate
        else:
            future = _best_future_value(
                next_state, depth - 1, squares=squares, beam_width=beam_width, cancel_check=cancel_check,
            )
            if future is None:
                return None
            total = immediate + int(LOOKAHEAD_DISCOUNT * future)
        if total > best:
            best = total
    return best


def solve_collector(
    state: CollectorState,
    *,
    squares: bool = True,
    lookahead: int = 2,
    beam_width: int = 8,
    cancel_check: Callable[[], bool] = lambda: False,
) -> CollectorMoveResult:
    if lookahead < 1 or beam_width < 1:
        raise ValueError("Параметры глубины и ширины поиска должны быть положительными")
    if state.count >= state.max_count:
        return CollectorMoveResult(None)
    depth = min(lookahead, state.max_count - state.count)
    initial_goals = _remaining_goals(state)
    base_pace = _pace_penalty(state)
    candidates: list[tuple[int, int, CollectorMoveResult, CollectorState, bool]] = []
    for move in collector_moves(state, squares=squares):
        if cancel_check():
            return CollectorMoveResult(None)
        result, next_state = _simulate_step(state, move, squares=squares)
        won = initial_goals > 0 and _remaining_goals(next_state) == 0
        pace_delta = 0 if won else (base_pace - _pace_penalty(next_state))
        spent_cost = 0 if won else _consumed_special_cost(state, next_state)
        immediate = result.score + pace_delta - spent_cost + (GOAL_COMPLETE_BONUS if won else 0)
        candidates.append((immediate, result.cleared_cells, result, next_state, won))
    if not candidates:
        return CollectorMoveResult(None)
    candidates.sort(key=lambda item: (item[0], item[1]), reverse=True)
    if depth == 1:
        return candidates[0][2]
    best_key: tuple[int, int, int] | None = None
    best_result = candidates[0][2]
    for idx, (immediate, cleared, result, next_state, won) in enumerate(candidates):
        if idx < beam_width:
            if cancel_check():
                return CollectorMoveResult(None)
            if won or next_state.count >= next_state.max_count:
                total = immediate
            else:
                future = _best_future_value(
                    next_state, depth - 1, squares=squares, beam_width=beam_width, cancel_check=cancel_check,
                )
                if future is None:
                    return CollectorMoveResult(None)
                total = immediate + int(LOOKAHEAD_DISCOUNT * future)
        else:
            total = immediate
        key = (total, immediate, cleared)
        if best_key is None or key > best_key:
            best_key = key
            best_result = result
    return best_result
