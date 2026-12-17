from __future__ import annotations

from dataclasses import dataclass, replace
import json
from pathlib import Path
import time
from typing import Any, Callable, Mapping, Sequence

from .gem_master_data import (
    GAME_OVER_FLOOR,
    GEM_MASTER_REFRESH,
    GRID_HEIGHT,
    GRID_WIDTH,
    MAX_COLOR_ID,
    MAX_COMBO_TIMES,
    WARNING_FLOOR,
    generate_gem_color_id,
    get_block_length,
    get_combo_score,
    get_pass_target_score,
    get_refresh_row_specs,
    is_known_refresh_id,
    is_special_config,
    parse_refresh_pattern,
)


GRAY_CONFIG_ID = 0
DEFAULT_TIME_LIMIT_SECONDS = 5.0
DEFAULT_NODE_LIMIT = 50_000


@dataclass(frozen=True, slots=True)
class GemBlock:
    """One horizontal gem block on the 8x10 Gem Master board (floor 0 = bottom, 9 = top)."""

    block_id: int
    x: int
    floor: int
    length: int
    config_id: int
    special: bool = False
    color_id: int = 1
    is_gray: bool = False

    @property
    def y(self) -> int:
        """Top-down row index (0 = top, 9 = bottom) for SlidrisSolver compatibility."""
        return (GRID_HEIGHT - 1) - self.floor

    @property
    def width(self) -> int:
        return self.length

    def to_dict(self) -> dict[str, Any]:
        return {
            "id": self.block_id,
            "x": self.x,
            "floor": self.floor,
            "length": self.length,
            "configId": self.config_id,
            "special": self.special,
            "colorId": self.color_id,
        }


@dataclass(frozen=True, slots=True)
class GemMasterMove:
    """Horizontal slide of block `block_id` to 0-based column `new_x`."""

    block_id: int
    new_x: int

    def to_dict(self) -> dict[str, int]:
        return {
            "block_id": self.block_id,
            "new_x": self.new_x,
        }


SolverMove = GemMasterMove


@dataclass(frozen=True, slots=True)
class GemMasterInput:
    """Validated offline/live input for Gem Master solver."""

    state: GemMasterState
    time_limit_seconds: float = DEFAULT_TIME_LIMIT_SECONDS
    node_limit: int = DEFAULT_NODE_LIMIT
    early_burn_bonus: bool = False
    strict_height_penalty: bool = False


@dataclass(frozen=True, slots=True)
class GemMasterPlanResult:
    """Result of planning a sequence of Gem Master moves."""

    outcome: str
    # "full_solution" | "queue_horizon" | "gray_horizon" | "limit_reached" | "no_solution"
    termination: str
    # "target_score" | "queue_completed" | "gray_horizon" | "exhausted" | "time_limit" | "node_limit" | "interrupted"
    moves: tuple[GemMasterMove, ...]
    visited_nodes: int
    queue_processed: int
    available_queue_depth: int
    max_height_in_path: int
    final_height: int
    final_pass_score: int
    final_solver_score: int
    has_gray_ahead: bool
    message: str

    @property
    def solved(self) -> bool:
        return bool(self.moves) or self.outcome == "full_solution"

    def to_dict(self) -> dict[str, Any]:
        return {
            "outcome": self.outcome,
            "termination": self.termination,
            "solved": self.solved,
            "moves": [move.to_dict() for move in self.moves],
            "visited_nodes": self.visited_nodes,
            "queue_processed": self.queue_processed,
            "available_queue_depth": self.available_queue_depth,
            "max_height_in_path": self.max_height_in_path,
            "final_height": self.final_height,
            "final_pass_score": self.final_pass_score,
            "final_solver_score": self.final_solver_score,
            "has_gray_ahead": self.has_gray_ahead,
            "message": self.message,
        }


def _sort_blocks(blocks: Sequence[GemBlock]) -> tuple[GemBlock, ...]:
    return tuple(sorted(blocks, key=lambda b: (b.floor, b.x, b.block_id)))


def apply_gravity(blocks: Sequence[GemBlock]) -> tuple[GemBlock, ...]:
    """Drops unsupported blocks downward (sorted bottom-to-top by floor, x), matching GetCanFallGems."""
    if not blocks:
        return ()
    ordered = sorted(blocks, key=lambda b: (b.floor, b.x, b.block_id))
    max_possible_floor = max(GRID_HEIGHT + 2, max(b.floor for b in ordered) + 1)
    occupied = [[False] * GRID_WIDTH for _ in range(max_possible_floor)]
    settled: list[GemBlock] = []

    for block in ordered:
        if block.x < 0 or block.x + block.length > GRID_WIDTH or block.floor < 0:
            continue
        cur_floor = block.floor
        while cur_floor > 0:
            below = cur_floor - 1
            if any(occupied[below][col] for col in range(block.x, block.x + block.length)):
                break
            cur_floor -= 1
        for col in range(block.x, block.x + block.length):
            if 0 <= cur_floor < max_possible_floor:
                occupied[cur_floor][col] = True
        if cur_floor != block.floor:
            settled.append(replace(block, floor=cur_floor))
        else:
            settled.append(block)

    return _sort_blocks(settled)


def find_eliminated_blocks(blocks: Sequence[GemBlock]) -> tuple[set[int], tuple[int, ...]]:
    """
    Finds full rows (8 covered cells, excluding synthetic gray barriers) and expands
    special/rainbow blocks (`special == True`) via orthogonal BFS chain, matching GetCanEliminateGems.
    """
    if not blocks:
        return set(), ()

    by_floor: dict[int, list[GemBlock]] = {}
    by_id: dict[int, GemBlock] = {}
    max_floor = max(GRID_HEIGHT + 2, max(b.floor for b in blocks) + 1)
    cell_owner: list[list[int]] = [[0] * GRID_WIDTH for _ in range(max_floor)]

    for block in blocks:
        if block.is_gray:
            continue
        if block.x < 0 or block.x + block.length > GRID_WIDTH or block.floor < 0:
            continue
        by_floor.setdefault(block.floor, []).append(block)
        by_id[block.block_id] = block
        if block.floor < max_floor:
            for col in range(block.x, block.x + block.length):
                cell_owner[block.floor][col] = block.block_id

    full_rows: list[int] = []
    eliminated_ids: set[int] = set()
    special_queue: list[GemBlock] = []

    for floor in sorted(by_floor):
        if floor >= GRID_HEIGHT:
            continue
        row_blocks = by_floor[floor]
        covered = set()
        for b in row_blocks:
            covered.update(range(b.x, b.x + b.length))
        if len(covered) == GRID_WIDTH:
            full_rows.append(floor)
            for b in row_blocks:
                if b.block_id not in eliminated_ids:
                    eliminated_ids.add(b.block_id)
                    if b.special:
                        special_queue.append(b)

    if not eliminated_ids:
        return set(), ()

    q_idx = 0
    while q_idx < len(special_queue):
        sp = special_queue[q_idx]
        q_idx += 1
        left_col = sp.x
        right_col = sp.x + sp.length - 1
        neighbor_ids: list[int] = []

        # Left & right orthogonal cells on same floor
        if left_col > 0 and sp.floor < max_floor:
            nid = cell_owner[sp.floor][left_col - 1]
            if nid:
                neighbor_ids.append(nid)
        if right_col + 1 < GRID_WIDTH and sp.floor < max_floor:
            nid = cell_owner[sp.floor][right_col + 1]
            if nid:
                neighbor_ids.append(nid)

        # Up & down orthogonal spans across [left_col .. right_col]
        up_floor = sp.floor + 1
        if up_floor < min(GRID_HEIGHT, max_floor):
            for col in range(left_col, right_col + 1):
                nid = cell_owner[up_floor][col]
                if nid:
                    neighbor_ids.append(nid)
        down_floor = sp.floor - 1
        if down_floor >= 0 and down_floor < max_floor:
            for col in range(left_col, right_col + 1):
                nid = cell_owner[down_floor][col]
                if nid:
                    neighbor_ids.append(nid)

        for nid in neighbor_ids:
            if nid not in eliminated_ids and nid in by_id:
                eliminated_ids.add(nid)
                nb = by_id[nid]
                if nb.special:
                    special_queue.append(nb)

    return eliminated_ids, tuple(full_rows)


@dataclass(frozen=True, slots=True)
class GemMasterState:
    """Immutable playable Gem Master board + upcoming refresh queue."""

    blocks: tuple[GemBlock, ...]
    refresh_list: tuple[int, ...] = ()
    queue_index: int = 0
    increase_id: int = 0
    pass_score: int = 0
    solver_score: int = 0
    random_seed: int = 0
    pass_id: int | None = None
    target_score: int | None = None
    has_gray_line_ahead: bool = False
    extra_refresh: Mapping[int, tuple[tuple[int, int], ...]] | None = None

    @property
    def score(self) -> int:
        """Solver heuristic score matching slidris_game scale (100 * lines^2)."""
        return self.solver_score

    @property
    def remaining_refresh(self) -> tuple[int, ...]:
        if self.queue_index >= len(self.refresh_list):
            return ()
        return self.refresh_list[self.queue_index :]

    def get_column_heights(self) -> tuple[int, ...]:
        heights = [0] * GRID_WIDTH
        for block in self.blocks:
            h = block.floor + 1
            for col in range(max(0, block.x), min(GRID_WIDTH, block.x + block.length)):
                if h > heights[col]:
                    heights[col] = h
        return tuple(heights)

    def get_max_height(self) -> int:
        if not self.blocks:
            return 0
        return max(block.floor + 1 for block in self.blocks)

    def is_warning(self) -> bool:
        return any(block.floor == WARNING_FLOOR for block in self.blocks)

    def is_game_over(self) -> bool:
        return any(block.floor >= GAME_OVER_FLOOR for block in self.blocks)

    def is_target_reached(self) -> bool:
        return self.target_score is not None and self.pass_score >= self.target_score

    def get_possible_moves(self) -> list[tuple[int, int]]:
        """Returns all unobstructed horizontal slides `(block_id, new_x)` on the current board."""
        if self.is_game_over():
            return []
        by_floor: dict[int, list[GemBlock]] = {}
        for block in self.blocks:
            if not block.is_gray and 0 <= block.floor < GRID_HEIGHT:
                by_floor.setdefault(block.floor, []).append(block)

        moves: list[tuple[int, int]] = []
        # Deterministic top-to-bottom or bottom-to-top iteration; solver sorts by move_heuristic.
        for block in self.blocks:
            if block.is_gray or not (0 <= block.floor < GRID_HEIGHT):
                continue
            row_occ = [False] * GRID_WIDTH
            for other in by_floor.get(block.floor, ()):
                if other.block_id == block.block_id:
                    continue
                for col in range(max(0, other.x), min(GRID_WIDTH, other.x + other.length)):
                    row_occ[col] = True

            # Slide left
            for nx in range(block.x - 1, -1, -1):
                if row_occ[nx]:
                    break
                moves.append((block.block_id, nx))

            # Slide right
            for nx in range(block.x + 1, GRID_WIDTH - block.length + 1):
                if row_occ[nx + block.length - 1]:
                    break
                moves.append((block.block_id, nx))

        return moves

    def apply_move(self, block_id: int, new_x: int) -> GemMasterState:
        """
        Executes one full Gem Master turn matching APK Lua & slidris_game:
        1. Slide block horizontally to unobstructed `new_x`.
        2. Cascade loop: gravity -> full-row + special BFS elimination -> update APK & solver scores.
        3. Rise next row from `refresh_list[queue_index]` (if unknown ID, insert gray barrier & mark
           `has_gray_line_ahead = True`).
        4. Post-rise cascade loop: gravity -> elimination; if all non-gray blocks wipe to 0 and more
           known refresh rows remain (and win target not yet reached), rise once more per EnterNextRound.
        """
        target: GemBlock | None = None
        others: list[GemBlock] = []
        for b in self.blocks:
            if b.block_id == block_id and not b.is_gray:
                target = b
            else:
                others.append(b)
        if target is None:
            raise ValueError(f"Block id={block_id} not found on board")
        if new_x == target.x or new_x < 0 or new_x + target.length > GRID_WIDTH:
            raise ValueError(f"Illegal destination x={new_x} for block id={block_id}")

        # Verify unobstructed horizontal slide
        step = 1 if new_x > target.x else -1
        for other in others:
            if other.floor != target.floor:
                continue
            cur = target.x
            while cur != new_x:
                cur += step
                if not (cur + target.length <= other.x or cur >= other.x + other.length):
                    raise ValueError(f"Blocked horizontal slide for block id={block_id} to x={new_x}")

        moved_blocks: tuple[GemBlock, ...] = _sort_blocks([*others, replace(target, x=new_x)])
        pass_score = self.pass_score
        solver_score = self.solver_score
        combo_rows_total = 0
        has_fly_score = 0

        def run_cascades(cur_blocks: tuple[GemBlock, ...]) -> tuple[GemBlock, ...]:
            nonlocal pass_score, solver_score, combo_rows_total, has_fly_score
            for _ in range(50):
                cur_blocks = apply_gravity(cur_blocks)
                elim_ids, full_rows = find_eliminated_blocks(cur_blocks)
                if not elim_ids:
                    break
                eliminated = [b for b in cur_blocks if b.block_id in elim_ids]
                cur_blocks = tuple(b for b in cur_blocks if b.block_id not in elim_ids)

                gem_score = sum(b.length for b in eliminated)
                row_count = len(full_rows)
                combo_bonus = 0
                if row_count > 0:
                    combo_rows_total += row_count
                    all_combo = min(combo_rows_total - 1, MAX_COMBO_TIMES)
                    real_combo = get_combo_score(all_combo)
                    combo_bonus = max(0, real_combo - has_fly_score)
                    if all_combo < MAX_COMBO_TIMES:
                        has_fly_score += combo_bonus
                    else:
                        has_fly_score = 0
                pass_score += gem_score + combo_bonus

                # Solver score scale matching slidris_game (100 * lines * max(1, lines)) + special chain cells
                extra_cells = max(0, gem_score - row_count * GRID_WIDTH)
                line_pts = 100 * row_count * (row_count if row_count > 1 else 1)
                solver_score += line_pts + extra_cells * 15
            return cur_blocks

        settled_blocks = run_cascades(moved_blocks)

        queue_idx = self.queue_index
        inc_id = self.increase_id
        gray_ahead = self.has_gray_line_ahead
        extra_map = dict(self.extra_refresh) if self.extra_refresh is not None else None

        # Rise from queue (and repeat if board completely wipes to empty per EnterNextRound lines 600-605)
        for rise_pass in range(4):
            if self.target_score is not None and pass_score >= self.target_score and rise_pass > 0:
                break
            if queue_idx >= len(self.refresh_list):
                break
            row_id = self.refresh_list[queue_idx]
            specs = get_refresh_row_specs(row_id, filter_in_bounds=True, extra_refresh=extra_map)
            queue_idx += 1

            risen_existing = [replace(b, floor=b.floor + 1) for b in settled_blocks]
            if specs is None:
                # Unknown ("gray") refresh row: insert non-clearable gray floor barrier and flag horizon
                gray_block = GemBlock(
                    block_id=-(queue_idx),
                    x=0,
                    floor=0,
                    length=GRID_WIDTH,
                    config_id=GRAY_CONFIG_ID,
                    special=False,
                    color_id=0,
                    is_gray=True,
                )
                settled_blocks = apply_gravity([gray_block, *risen_existing])
                gray_ahead = True
                break

            spawned: list[GemBlock] = []
            # Note: APK GenerateTipGems increments tipGemId for every raw token in refresh pattern
            raw_pattern = GEM_MASTER_REFRESH.get(row_id)
            if raw_pattern is None and extra_map is not None:
                raw_pattern = extra_map.get(row_id)
            for x_val, cfg_id in (raw_pattern or specs):
                inc_id += 1
                length = get_block_length(cfg_id)
                if 0 <= x_val and x_val + length <= GRID_WIDTH:
                    spec_flag = is_special_config(cfg_id)
                    color_id = generate_gem_color_id(inc_id, self.random_seed, special=spec_flag)
                    spawned.append(
                        GemBlock(
                            block_id=inc_id,
                            x=x_val,
                            floor=0,
                            length=length,
                            config_id=cfg_id,
                            special=spec_flag,
                            color_id=color_id,
                        )
                    )

            settled_blocks = run_cascades(tuple([*spawned, *risen_existing]))
            playable_remaining = any(not b.is_gray for b in settled_blocks)
            if playable_remaining:
                break

        return replace(
            self,
            blocks=settled_blocks,
            queue_index=queue_idx,
            increase_id=inc_id,
            pass_score=pass_score,
            solver_score=solver_score,
            has_gray_line_ahead=gray_ahead,
        )


class SlidrisSolver:
    """
    Reconstructed SlidrisSolver from `modules/slidris_sort/slidris_solver.pyc`
    with fixed edge-hole variable shadowing and cancellation/node-limit support.
    """

    def __init__(
        self,
        game_state: GemMasterState,
        time_limit: float = 30.0,
        early_burn_bonus: bool = False,
        strict_height_penalty: bool = False,
        *,
        node_limit: int = DEFAULT_NODE_LIMIT,
        stop_check: Callable[[], bool] | None = None,
    ) -> None:
        self.initial_state = game_state
        self.time_limit = max(0.05, float(time_limit))
        self.node_limit = max(1, int(node_limit))
        self.early_burn_bonus = bool(early_burn_bonus)
        self.strict_height_penalty = bool(strict_height_penalty)
        self._stop_check = stop_check
        self.start_time = 0.0
        self.stop_requested = False

        self.best_solution: list[SolverMove] | None = None
        self.best_max_height: int = GRID_HEIGHT
        self.best_score: int = -1_000_000_000
        self.best_pass_score: int = game_state.pass_score
        self.best_final_height: int = game_state.get_max_height()
        self.best_queue_processed: int = -1
        self.best_cumulative_height: float = float("inf")
        self.best_has_gray_ahead: bool = False
        self.best_target_reached: bool = False

        self.visited_states: set[tuple[Any, ...]] = set()
        self.failed_states: set[tuple[Any, ...]] = set()
        self.nodes_evaluated: int = 0
        self.max_depth_reached: int = 0
        self.termination: str = "exhausted"
        self._extra_refresh = (
            dict(game_state.extra_refresh) if game_state.extra_refresh is not None else None
        )
        self._initial_queue_depth = self.get_available_queue_depth(game_state)

    def get_state_hash(self, state: GemMasterState) -> tuple[Any, ...]:
        block_sig = tuple((b.block_id, b.x, b.floor) for b in state.blocks)
        return (block_sig, state.queue_index, state.solver_score)

    def get_max_height(self, state: GemMasterState) -> int:
        return state.get_max_height()

    def is_gray_line_in_queue(
        self,
        queue_index: int,
        refresh_list: Sequence[int],
    ) -> bool:
        if queue_index < 0 or queue_index >= len(refresh_list):
            return True
        return not is_known_refresh_id(refresh_list[queue_index], self._extra_refresh)

    def get_available_queue_depth(self, state: GemMasterState) -> int:
        start = state.queue_index
        limit = min(10, max(0, len(state.refresh_list) - start))
        depth = 0
        for offset in range(limit):
            if self.is_gray_line_in_queue(start + offset, state.refresh_list):
                break
            depth += 1
        return depth

    def get_height_penalty(self, height: int) -> int:
        if height <= 5:
            return 0
        if self.strict_height_penalty:
            table = {6: -3000, 7: -7000, 8: -15000, 9: -30000}
            return table.get(height, -30000)
        table = {6: -1000, 7: -2000, 8: -4000, 9: -8000}
        return table.get(height, -8000)

    def evaluate_state(self, state: GemMasterState) -> tuple[int, int]:
        return state.get_max_height(), state.solver_score

    def is_better_solution(
        self,
        new_height: int,
        new_score: int,
        new_path_length: int,
        queue_processed: int,
        cumulative_height: float,
        *,
        target_reached: bool = False,
    ) -> bool:
        if new_height >= GRID_HEIGHT:
            return False
        if self.best_solution is None:
            return True

        # If target_score is reached without game over, prioritize winning solutions
        if target_reached != self.best_target_reached:
            return target_reached
        if target_reached and self.best_target_reached:
            if new_path_length != len(self.best_solution):
                return new_path_length < len(self.best_solution)

        if queue_processed != self.best_queue_processed:
            return queue_processed > self.best_queue_processed

        adj_new_score = new_score + self.get_height_penalty(new_height)
        adj_best_score = self.best_score + self.get_height_penalty(self.best_max_height)

        if new_height != self.best_max_height:
            return new_height < self.best_max_height
        if adj_new_score != adj_best_score:
            return adj_new_score > adj_best_score
        if cumulative_height != self.best_cumulative_height:
            return cumulative_height < self.best_cumulative_height
        return new_path_length < len(self.best_solution)

    def _record_candidate(
        self,
        state: GemMasterState,
        path: list[SolverMove],
        max_height_in_path: int | None,
        cumulative_height: float,
    ) -> bool:
        cur_h, cur_score = self.evaluate_state(state)
        peak_h = cur_h if max_height_in_path is None else max(max_height_in_path, cur_h)
        if state.is_game_over():
            peak_h = max(peak_h, GRID_HEIGHT)
        queue_processed = state.queue_index - self.initial_state.queue_index
        target_hit = state.is_target_reached() and not state.is_game_over()

        if self.is_better_solution(
            peak_h,
            cur_score,
            len(path),
            queue_processed,
            cumulative_height,
            target_reached=target_hit,
        ):
            self.best_solution = path.copy()
            self.best_max_height = peak_h
            self.best_score = cur_score
            self.best_pass_score = state.pass_score
            self.best_final_height = cur_h
            self.best_queue_processed = queue_processed
            self.best_cumulative_height = cumulative_height
            self.best_has_gray_ahead = state.has_gray_line_ahead
            self.best_target_reached = target_hit
            return True
        return False

    def _detect_edge_holes(self, state: GemMasterState) -> list[tuple[int, int]]:
        col_h = state.get_column_heights()
        holes: list[tuple[int, int]] = []
        # Left edge columns 0..1
        for x in (0, 1):
            hole_depth = col_h[x + 1] - col_h[x]
            if hole_depth >= 2:
                holes.append((x, hole_depth))
        # Right edge columns 6..7
        for x in (GRID_WIDTH - 2, GRID_WIDTH - 1):
            hole_depth = col_h[x - 1] - col_h[x]
            if hole_depth >= 2:
                holes.append((x, hole_depth))
        return holes

    def find_solution(
        self,
        state: GemMasterState,
        path: list[SolverMove],
        depth: int = 0,
        max_height_in_path: int | None = None,
        cumulative_height: float = 0.0,
    ) -> bool:
        if self.stop_requested or (self._stop_check is not None and self._stop_check()):
            self.stop_requested = True
            self.termination = "interrupted"
            return False

        if time.monotonic() - self.start_time > self.time_limit:
            self.termination = "time_limit"
            if path:
                self._record_candidate(state, path, max_height_in_path, cumulative_height)
            return False

        if self.nodes_evaluated >= self.node_limit:
            self.termination = "node_limit"
            if path:
                self._record_candidate(state, path, max_height_in_path, cumulative_height)
            return False

        self.nodes_evaluated += 1
        if depth > self.max_depth_reached:
            self.max_depth_reached = depth

        if state.is_game_over():
            return False

        cur_h = state.get_max_height()
        peak_h = cur_h if max_height_in_path is None else max(max_height_in_path, cur_h)

        # Target score achieved cleanly
        if path and state.is_target_reached():
            self._record_candidate(state, path, peak_h, cumulative_height)
            return True

        queue_processed = state.queue_index - self.initial_state.queue_index
        avail_depth = self.get_available_queue_depth(state)

        # Reached target queue horizon (processed initial known queue window or no known rows left)
        if path and (
            avail_depth == 0
            or (self._initial_queue_depth > 0 and queue_processed >= self._initial_queue_depth)
        ):
            self._record_candidate(state, path, peak_h, cumulative_height)
            return True

        max_depth = max(1, self._initial_queue_depth) * 10
        if depth >= max_depth:
            if path:
                self._record_candidate(state, path, peak_h, cumulative_height)
            return False

        state_key = self.get_state_hash(state)
        if state_key in self.failed_states or state_key in self.visited_states:
            return False
        self.visited_states.add(state_key)

        raw_moves = state.get_possible_moves()
        if not raw_moves:
            if path:
                self._record_candidate(state, path, peak_h, cumulative_height)
            self.failed_states.add(state_key)
            return False

        edge_holes = self._detect_edge_holes(state)
        current_score = state.solver_score
        blocks_by_id = {b.block_id: b for b in state.blocks}

        scored_candidates: list[tuple[float, int, int, GemMasterState]] = []
        for block_id, new_x in raw_moves:
            blk = blocks_by_id.get(block_id)
            if blk is None:
                continue
            next_state = state.apply_move(block_id, new_x)
            next_h = next_state.get_max_height()
            next_score = next_state.solver_score
            h_score: float = float(next_score + self.get_height_penalty(next_h))

            if self.early_burn_bonus and next_score > current_score:
                h_score += 3.0 * (next_score - current_score)

            if edge_holes and blk.width >= 2:
                covered_cols = set(range(new_x, new_x + blk.width))
                for hole_col, _hole_depth in edge_holes:
                    if hole_col in covered_cols:
                        h_score += blk.width * (1.0 + (blk.y / GRID_HEIGHT))
                        break

            sort_key = -h_score + (next_h * 10.0)
            scored_candidates.append((sort_key, block_id, new_x, next_state))

        scored_candidates.sort(key=lambda item: item[0])

        found_any = False
        for _sort_key, block_id, new_x, next_state in scored_candidates:
            if self.stop_requested:
                break
            if next_state.is_game_over():
                continue

            next_h = next_state.get_max_height()
            next_peak = max(peak_h, next_h)
            next_cum = cumulative_height + next_h
            path.append(SolverMove(block_id=block_id, new_x=new_x))

            # Always record improving intermediate non-losing prefixes so partial routes remain available
            self._record_candidate(next_state, path, next_peak, next_cum)

            if next_state.has_gray_line_ahead:
                found_any = True
                path.pop()
                continue

            if self.find_solution(
                next_state,
                path,
                depth=depth + 1,
                max_height_in_path=next_peak,
                cumulative_height=next_cum,
            ):
                found_any = True

            path.pop()
            if (
                self.termination in ("time_limit", "node_limit", "interrupted")
                or self.stop_requested
            ):
                break

        if not found_any:
            self.failed_states.add(state_key)
        return found_any

    def solve(self) -> list[SolverMove] | None:
        self.start_time = time.monotonic()
        self.stop_requested = False
        self.best_solution = None
        self.best_max_height = GRID_HEIGHT
        self.best_score = -1_000_000_000
        self.best_pass_score = self.initial_state.pass_score
        self.best_final_height = self.initial_state.get_max_height()
        self.best_queue_processed = -1
        self.best_cumulative_height = float("inf")
        self.best_has_gray_ahead = False
        self.best_target_reached = False
        self.visited_states.clear()
        self.failed_states.clear()
        self.nodes_evaluated = 0
        self.max_depth_reached = 0
        self.termination = "exhausted"
        self._initial_queue_depth = self.get_available_queue_depth(self.initial_state)

        self.find_solution(
            self.initial_state,
            [],
            depth=0,
            max_height_in_path=self.initial_state.get_max_height(),
            cumulative_height=0.0,
        )
        return self.best_solution


def plan_gem_master_progress(
    state: GemMasterState,
    *,
    time_limit_seconds: float = DEFAULT_TIME_LIMIT_SECONDS,
    node_limit: int = DEFAULT_NODE_LIMIT,
    early_burn_bonus: bool = False,
    strict_height_penalty: bool = False,
    stop_check: Callable[[], bool] | None = None,
) -> GemMasterPlanResult:
    """Plans optimal horizontal slide sequence for a live or offline Gem Master board."""
    if state.is_target_reached() and not state.is_game_over():
        h = state.get_max_height()
        return GemMasterPlanResult(
            outcome="full_solution",
            termination="target_score",
            moves=(),
            visited_nodes=0,
            queue_processed=0,
            available_queue_depth=0,
            max_height_in_path=h,
            final_height=h,
            final_pass_score=state.pass_score,
            final_solver_score=state.solver_score,
            has_gray_ahead=False,
            message=f"Целевой счёт уровня уже достигнут ({state.pass_score}/{state.target_score}).",
        )

    if state.is_game_over():
        h = state.get_max_height()
        return GemMasterPlanResult(
            outcome="no_solution",
            termination="exhausted",
            moves=(),
            visited_nodes=0,
            queue_processed=0,
            available_queue_depth=0,
            max_height_in_path=h,
            final_height=h,
            final_pass_score=state.pass_score,
            final_solver_score=state.solver_score,
            has_gray_ahead=False,
            message="Поле уже заполнено до верхнего предела (Game Over).",
        )

    solver = SlidrisSolver(
        state,
        time_limit=time_limit_seconds,
        early_burn_bonus=early_burn_bonus,
        strict_height_penalty=strict_height_penalty,
        node_limit=node_limit,
        stop_check=stop_check,
    )
    moves_list = solver.solve()
    moves = tuple(moves_list or ())
    avail_depth = solver._initial_queue_depth

    if not moves:
        outcome = (
            "limit_reached"
            if solver.termination in ("time_limit", "node_limit", "interrupted")
            else "no_solution"
        )
        msg = (
            "Безопасный ход без переполнения поля не найден."
            if outcome == "no_solution"
            else f"Поиск остановлен ({solver.termination}) до нахождения допустимого хода."
        )
        cur_h = state.get_max_height()
        return GemMasterPlanResult(
            outcome=outcome,
            termination=solver.termination,
            moves=(),
            visited_nodes=solver.nodes_evaluated,
            queue_processed=0,
            available_queue_depth=avail_depth,
            max_height_in_path=cur_h,
            final_height=cur_h,
            final_pass_score=state.pass_score,
            final_solver_score=state.solver_score,
            has_gray_ahead=avail_depth == 0 and len(state.remaining_refresh) > 0,
            message=msg,
        )

    queue_proc = max(0, solver.best_queue_processed)
    if solver.best_target_reached:
        outcome = "full_solution"
        termination = "target_score"
        msg = (
            f"Найдена победная серия: {len(moves)} ходов "
            f"(очки: {solver.best_pass_score}/{state.target_score}, макс. высота: {solver.best_max_height})."
        )
    elif solver.best_has_gray_ahead:
        outcome = "gray_horizon"
        termination = "gray_horizon"
        msg = (
            f"Маршрут до неизвестной строки очереди: {len(moves)} ходов "
            f"(высота: {solver.best_final_height}, макс: {solver.best_max_height})."
        )
    elif solver.termination in ("time_limit", "node_limit", "interrupted") and (
        avail_depth > 0 and queue_proc < avail_depth
    ):
        outcome = "limit_reached"
        termination = solver.termination
        msg = (
            f"Лучший найденный маршрут за лимит ({solver.termination}): {len(moves)} ходов "
            f"(линий очереди: {queue_proc}/{avail_depth}, макс. высота: {solver.best_max_height})."
        )
    elif (
        state.target_score is None
        and len(state.remaining_refresh) > 0
        and queue_proc >= len(state.remaining_refresh)
    ):
        outcome = "full_solution"
        termination = "queue_completed"
        msg = (
            f"Очередь полностью пройдена: {len(moves)} ходов "
            f"(высота: {solver.best_final_height}, очки: {solver.best_pass_score})."
        )
    elif len(state.remaining_refresh) > 0 and queue_proc >= len(state.remaining_refresh):
        outcome = "queue_horizon"
        termination = "queue_completed"
        msg = (
            f"Горизонт известной очереди пройден: {len(moves)} ходов "
            f"(очки: {solver.best_pass_score}/{state.target_score}, высота: {solver.best_final_height})."
        )
    else:
        outcome = "queue_horizon"
        termination = "queue_completed" if solver.termination == "exhausted" else solver.termination
        msg = (
            f"Оптимальный маршрут на {len(moves)} ходов "
            f"(линий очереди: {queue_proc}/{avail_depth}, высота: {solver.best_final_height}, "
            f"макс: {solver.best_max_height})."
        )

    return GemMasterPlanResult(
        outcome=outcome,
        termination=termination,
        moves=moves,
        visited_nodes=solver.nodes_evaluated,
        queue_processed=queue_proc,
        available_queue_depth=avail_depth,
        max_height_in_path=solver.best_max_height,
        final_height=solver.best_final_height,
        final_pass_score=solver.best_pass_score,
        final_solver_score=solver.best_score,
        has_gray_ahead=solver.best_has_gray_ahead,
        message=msg,
    )


def solve_gem_master(
    payload_or_state: GemMasterState | GemMasterInput | Mapping[str, Any],
    *,
    time_limit_seconds: float | None = None,
    node_limit: int | None = None,
    early_burn_bonus: bool | None = None,
    strict_height_penalty: bool | None = None,
) -> GemMasterPlanResult:
    """High-level entry point accepting `GemMasterState`, `GemMasterInput`, or JSON payload dict."""
    if isinstance(payload_or_state, GemMasterState):
        return plan_gem_master_progress(
            payload_or_state,
            time_limit_seconds=time_limit_seconds or DEFAULT_TIME_LIMIT_SECONDS,
            node_limit=node_limit or DEFAULT_NODE_LIMIT,
            early_burn_bonus=bool(early_burn_bonus),
            strict_height_penalty=bool(strict_height_penalty),
        )
    parsed = (
        payload_or_state
        if isinstance(payload_or_state, GemMasterInput)
        else parse_gem_master_payload(payload_or_state)
    )
    return plan_gem_master_progress(
        parsed.state,
        time_limit_seconds=(
            time_limit_seconds if time_limit_seconds is not None else parsed.time_limit_seconds
        ),
        node_limit=node_limit if node_limit is not None else parsed.node_limit,
        early_burn_bonus=(
            early_burn_bonus if early_burn_bonus is not None else parsed.early_burn_bonus
        ),
        strict_height_penalty=(
            strict_height_penalty
            if strict_height_penalty is not None
            else parsed.strict_height_penalty
        ),
    )


def _extract_level_mapping(raw: Mapping[str, Any]) -> Mapping[str, Any]:
    if "blocks" in raw:
        return raw
    for key in ("passDto", "content", "serverData", "data"):
        sub = raw.get(key)
        if isinstance(sub, Mapping):
            if "blocks" in sub:
                return sub
            mini = sub.get("miniGameDto")
            if isinstance(mini, Mapping) and "blocks" in mini:
                return mini
    raise ValueError("Gem Master payload must contain a 'blocks' list (directly or under content/passDto)")


def parse_gem_master_payload(raw: Any) -> GemMasterInput:
    """
    Parses offline solver JSON or raw server JSON (`content` / `passDto`).
    - When `floor_mode == "bottom_up"`, `floor` is used directly as `0..9` (0 = bottom).
    - Otherwise (`floor_mode == "wire"`, default for raw server JSON), wire `floor` is inverted via
      `internal_floor = max_wire_floor - wire_floor` matching APK `CreateOperateGems(..., true)`.
    """
    if not isinstance(raw, Mapping):
        raise ValueError("Gem Master payload must be a JSON object")

    dto = _extract_level_mapping(raw)
    raw_blocks = dto.get("blocks")
    if not isinstance(raw_blocks, list):
        raise ValueError("'blocks' must be a list")

    floor_mode = str(dto.get("floor_mode") or raw.get("floor_mode") or "wire").strip().lower()
    if floor_mode not in ("wire", "bottom_up"):
        raise ValueError("floor_mode must be 'wire' or 'bottom_up'")

    random_seed_val = dto.get("randomSeed", raw.get("randomSeed", 0))
    random_seed = int(random_seed_val) if type(random_seed_val) is int else 0

    pass_id_val = dto.get("passId", raw.get("passId"))
    pass_id = int(pass_id_val) if type(pass_id_val) is int else None

    target_val = dto.get("targetScore", raw.get("targetScore"))
    if type(target_val) is int and target_val > 0:
        target_score: int | None = target_val
    else:
        target_score = get_pass_target_score(pass_id)

    pass_score_val = dto.get("passScore", raw.get("passScore", 0))
    pass_score = int(pass_score_val) if type(pass_score_val) is int and pass_score_val >= 0 else 0

    raw_refresh = dto.get("refresh", raw.get("refresh", []))
    if raw_refresh is None:
        raw_refresh = []
    if not isinstance(raw_refresh, list):
        raise ValueError("'refresh' must be a list of integer row IDs")
    refresh_list: list[int] = []
    for item in raw_refresh:
        if type(item) is not int:
            raise ValueError("Each entry in 'refresh' must be an integer row ID")
        refresh_list.append(item)

    extra_refresh: dict[int, tuple[tuple[int, int], ...]] | None = None
    raw_extra = raw.get("extra_refresh") or dto.get("extra_refresh")
    if isinstance(raw_extra, Mapping):
        extra_refresh = {}
        for k, v in raw_extra.items():
            rid = int(k)
            if isinstance(v, str):
                extra_refresh[rid] = parse_refresh_pattern(v)
            elif isinstance(v, list):
                extra_refresh[rid] = tuple((int(pair[0]), int(pair[1])) for pair in v)

    validated_entries: list[tuple[int, int, int, int, int, int | None]] = []
    for entry in raw_blocks:
        if not isinstance(entry, Mapping):
            raise ValueError("Each block in 'blocks' must be an object")
        bid = entry.get("id")
        bx = entry.get("x")
        bfloor = entry.get("floor")
        cfg = entry.get("configId", entry.get("length", 1))
        if type(bid) is not int or type(bx) is not int or type(bfloor) is not int or type(cfg) is not int:
            raise ValueError("Block fields id, x, floor, configId must be integers")
        length = int(entry["length"]) if type(entry.get("length")) is int else get_block_length(cfg)
        raw_keep = entry.get("keepColorId", entry.get("colorId"))
        keep_cid = int(raw_keep) if type(raw_keep) is int and 1 <= raw_keep <= MAX_COLOR_ID else None
        validated_entries.append((bid, bx, bfloor, cfg, length, keep_cid))

    max_wire_floor = max((item[2] for item in validated_entries), default=0)
    blocks: list[GemBlock] = []
    seen_ids: set[int] = set()
    for bid, bx, bfloor, cfg, length, keep_cid in validated_entries:
        if bid in seen_ids:
            raise ValueError(f"Duplicate block id={bid}")
        seen_ids.add(bid)
        internal_floor = bfloor if floor_mode == "bottom_up" else (max_wire_floor - bfloor)
        if bx < 0 or bx + length > GRID_WIDTH or internal_floor < 0 or internal_floor >= GRID_HEIGHT:
            # Matches Game.initialize_from_json: skip out-of-bounds typo coordinates safely
            continue
        spec_flag = bool(entry_special) if (entry_special := is_special_config(cfg)) else False
        if spec_flag:
            color_id = MAX_COLOR_ID
        elif keep_cid is not None:
            color_id = keep_cid
        else:
            color_id = generate_gem_color_id(bid, random_seed, special=False)
        blocks.append(
            GemBlock(
                block_id=bid,
                x=bx,
                floor=internal_floor,
                length=length,
                config_id=cfg,
                special=spec_flag,
                color_id=color_id,
            )
        )

    inc_raw = dto.get("increaseId", raw.get("increaseId"))
    if type(inc_raw) is int and inc_raw >= 0:
        increase_id = inc_raw
    else:
        increase_id = max((b.block_id for b in blocks), default=0)

    limits = raw.get("limits")
    time_limit = DEFAULT_TIME_LIMIT_SECONDS
    node_limit = DEFAULT_NODE_LIMIT
    early_burn = False
    strict_height = False
    if isinstance(limits, Mapping):
        if isinstance(limits.get("time_limit_seconds"), (int, float)):
            time_limit = float(limits["time_limit_seconds"])
        if type(limits.get("node_limit")) is int:
            node_limit = int(limits["node_limit"])
        if type(limits.get("early_burn_bonus")) is bool:
            early_burn = limits["early_burn_bonus"]
        if type(limits.get("strict_height_penalty")) is bool:
            strict_height = limits["strict_height_penalty"]
        if time_limit <= 0 or node_limit <= 0:
            raise ValueError("Solver limits must be positive")

    state = GemMasterState(
        blocks=_sort_blocks(blocks),
        refresh_list=tuple(refresh_list),
        queue_index=0,
        increase_id=increase_id,
        pass_score=pass_score,
        solver_score=0,
        random_seed=random_seed,
        pass_id=pass_id,
        target_score=target_score,
        extra_refresh=extra_refresh,
    )
    return GemMasterInput(
        state=state,
        time_limit_seconds=time_limit,
        node_limit=node_limit,
        early_burn_bonus=early_burn,
        strict_height_penalty=strict_height,
    )


def load_gem_master(path: Path) -> GemMasterInput:
    """Loads and validates a Gem Master JSON puzzle file."""
    return parse_gem_master_payload(json.loads(Path(path).read_text(encoding="utf-8")))
