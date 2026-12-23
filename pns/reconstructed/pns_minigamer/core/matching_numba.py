from __future__ import annotations

from dataclasses import dataclass
from time import perf_counter
from typing import Sequence

import numpy as np
from numba import njit, objmode


@dataclass(frozen=True, slots=True)
class NumbaSearchResult:
    path_indices: tuple[int, ...]
    final_buffer: tuple[int, ...]
    visited_nodes: int
    solved: bool
    stop_reason: str | None


@njit(cache=False)
def _now():
    with objmode(value="float64"):
        value = perf_counter()
    return value


@njit(cache=False)
def _accessible(index, removed, blocker_indices, blocker_counts):
    for offset in range(blocker_counts[index]):
        if not removed[blocker_indices[index, offset]]:
            return False
    return True


@njit(cache=False)
def _advance_buffer(buffer, buffer_length, color):
    count = 0
    for index in range(buffer_length):
        if buffer[index] == color:
            count += 1
    buffer[buffer_length] = color
    next_length = buffer_length + 1
    if count == 2:
        write = 0
        removed = 0
        for read in range(next_length):
            value = buffer[read]
            if value == color and removed < 3:
                removed += 1
            else:
                buffer[write] = value
                write += 1
        for index in range(write, 7):
            buffer[index] = 0
        return write
    return next_length


@njit(cache=False)
def _mix64(value):
    value = np.uint64(value + np.uint64(0x9E3779B97F4A7C15))
    value = np.uint64((value ^ (value >> np.uint64(30))) * np.uint64(0xBF58476D1CE4E5B9))
    value = np.uint64((value ^ (value >> np.uint64(27))) * np.uint64(0x94D049BB133111EB))
    return np.uint64(value ^ (value >> np.uint64(31)))


@njit(cache=False)
def _state_hash(removed, buffer, buffer_length):
    primary = np.uint64(0x243F6A8885A308D3)
    secondary = np.uint64(0x13198A2E03707344)
    for index in range(removed.shape[0]):
        if not removed[index]:
            token = np.uint64(index + 1)
            primary = _mix64(primary ^ token)
            secondary = _mix64(secondary ^ np.uint64(token * np.uint64(0x9E3779B185EBCA87)))
    ordered = np.zeros(7, dtype=np.int64)
    for index in range(buffer_length):
        ordered[index] = buffer[index]
    for left in range(buffer_length):
        best = left
        for right in range(left + 1, buffer_length):
            if ordered[right] < ordered[best]:
                best = right
        if best != left:
            ordered[left], ordered[best] = ordered[best], ordered[left]
    primary = _mix64(primary ^ np.uint64(buffer_length))
    secondary = _mix64(secondary ^ np.uint64(buffer_length + 0x452821E6))
    for index in range(buffer_length):
        token = np.uint64(ordered[index] + 1)
        primary = _mix64(primary ^ token)
        secondary = _mix64(secondary ^ np.uint64(token + np.uint64(0xC0AC29B7C97C50DD)))
    if primary == 0:
        primary = np.uint64(0x9E3779B97F4A7C15)
    return primary, secondary


@njit(cache=False)
def _expand_node(
    colors, color_groups, accessible_counts, tile_ids, blocker_indices, blocker_counts,
    dependent_known, dependent_unknown, removed, buffer, buffer_length, path, depth,
    strategy, branch_width, transposition_primary, transposition_secondary, generations,
    candidate_indices, candidate_scores, best_path, best_buffer, best_meta, solved,
):
    primary, secondary = _state_hash(removed, buffer, buffer_length)
    slot = int(primary % np.uint64(transposition_primary.shape[0]))
    if (generations[slot] == strategy + 1 and transposition_primary[slot] == primary
            and transposition_secondary[slot] == secondary):
        return 0
    generations[slot] = strategy + 1
    transposition_secondary[slot] = secondary
    transposition_primary[slot] = primary
    count = 0
    revealed_unknown = 0
    remaining_count = 0
    # Only used while scoring this node, so children can reuse the same counters.
    accessible_counts.fill(0)
    for index in range(colors.shape[0]):
        if removed[index]:
            continue
        remaining_count += 1
        if not _accessible(index, removed, blocker_indices, blocker_counts):
            continue
        if colors[index] == 0:
            revealed_unknown += 1
            continue
        accessible_counts[color_groups[index]] += 1
        color_count = 0
        for slot in range(buffer_length):
            if buffer[slot] == colors[index]:
                color_count += 1
        next_length = buffer_length - 2 if color_count == 2 else buffer_length + 1
        if next_length >= 7:
            continue
        candidate_indices[depth, count] = index
        candidate_scores[count] = color_count
        count += 1

    if count == 0:
        if (
            depth > best_meta[0]
            or (depth == best_meta[0] and revealed_unknown > best_meta[1])
            or (
                depth == best_meta[0]
                and revealed_unknown == best_meta[1]
                and buffer_length < best_meta[2]
            )
        ):
            best_meta[0] = depth
            best_meta[1] = revealed_unknown
            best_meta[2] = buffer_length
            best_meta[3] = remaining_count
            for index in range(depth):
                best_path[index] = path[index]
            for index in range(7):
                best_buffer[index] = buffer[index]
        if remaining_count == 0 and buffer_length == 0:
            solved[0] = 1
        return 0

    for position in range(count):
        index = candidate_indices[depth, position]
        color_count = candidate_scores[position]
        same_accessible = accessible_counts[color_groups[index]] - 1
        completes = 1 if color_count == 2 else 0
        pairs = 1 if color_count == 1 else 0
        next_length = buffer_length - 2 if completes else buffer_length + 1
        mode = strategy % 5
        if mode == 0:
            score = completes * 1000000 + pairs * 100000 + dependent_known[index] * 10000 + same_accessible * 100 - next_length * 10
        elif mode == 1:
            score = dependent_known[index] * 1000000 + completes * 100000 + pairs * 10000 + dependent_unknown[index] * 1000 - next_length * 10
        elif mode == 2:
            score = -next_length * 100000 + completes * 10000 + pairs * 1000 + dependent_known[index] * 100
        elif mode == 3:
            score = same_accessible * 100000 + completes * 10000 + pairs * 1000 + dependent_known[index] * 100 - next_length * 10
        else:
            score = dependent_unknown[index] * 1000000 + dependent_known[index] * 100000 + completes * 10000 - next_length * 10
        if strategy >= 5:
            jitter = ((tile_ids[index] * 1103515245 + strategy * 12345) & 0x7FFFFFFF) % 50000
            score += jitter
        candidate_scores[position] = score

    selected_count = min(count, branch_width)
    for position in range(selected_count):
        best_position = position
        for candidate in range(position + 1, count):
            left_score = candidate_scores[candidate]
            right_score = candidate_scores[best_position]
            left_id = tile_ids[candidate_indices[depth, candidate]]
            right_id = tile_ids[candidate_indices[depth, best_position]]
            if left_score > right_score or (left_score == right_score and left_id < right_id):
                best_position = candidate
        if best_position != position:
            candidate_indices[depth, position], candidate_indices[depth, best_position] = (
                candidate_indices[depth, best_position],
                candidate_indices[depth, position],
            )
            candidate_scores[position], candidate_scores[best_position] = (
                candidate_scores[best_position],
                candidate_scores[position],
            )

    return selected_count


@njit(cache=True)
def _run_strategy(
    colors,
    color_groups,
    accessible_counts,
    transposition_primary,
    transposition_secondary,
    generations,
    tile_ids,
    blocker_indices,
    blocker_counts,
    dependent_known,
    dependent_unknown,
    initial_buffer,
    initial_buffer_length,
    strategy,
    branch_width,
    node_limit,
    deadline,
    time_limit_seconds,
):
    # Start inside compiled code so cold JIT compilation does not consume the search budget.
    if strategy == 0:
        deadline[0] = _now() + time_limit_seconds
    count = colors.shape[0]
    removed = np.zeros(count, dtype=np.bool_)
    path = np.empty(count, dtype=np.int32)
    candidate_indices = np.empty((count + 1, count), dtype=np.int32)
    candidate_scores = np.empty(count, dtype=np.int64)
    best_path = np.zeros(count, dtype=np.int32)
    best_buffer = np.zeros(7, dtype=np.int64)
    best_meta = np.array([-1, -1, 8, count], dtype=np.int64)
    solved = np.zeros(1, dtype=np.int8)

    # An explicit DFS stack keeps the compiled entry point free of recursive calls.
    # Each frame retains its buffer and next choice while a child is being explored.
    buffers = np.empty((count + 1, 7), dtype=np.int64)
    lengths = np.empty(count + 1, dtype=np.int32)
    choices = np.empty(count + 1, dtype=np.int32)
    cursor = np.empty(count + 1, dtype=np.int32)
    for slot in range(7):
        buffers[0, slot] = initial_buffer[slot]
    lengths[0] = initial_buffer_length
    depth = 0
    nodes = 0
    timed_out = False
    while nodes < node_limit:
        if nodes % 256 == 0 and _now() >= deadline[0]:
            timed_out = True
            break
        nodes += 1
        choices[depth] = _expand_node(
            colors, color_groups, accessible_counts, tile_ids, blocker_indices, blocker_counts,
            dependent_known, dependent_unknown, removed, buffers[depth], lengths[depth], path, depth,
            strategy, branch_width, transposition_primary, transposition_secondary, generations,
            candidate_indices, candidate_scores, best_path, best_buffer, best_meta, solved,
        )
        if solved[0] or nodes >= node_limit:
            break
        cursor[depth] = 0
        while depth >= 0 and cursor[depth] == choices[depth]:
            depth -= 1
            if depth >= 0:
                removed[path[depth]] = False
        if depth < 0:
            break
        index = candidate_indices[depth, cursor[depth]]
        cursor[depth] += 1
        path[depth] = index
        removed[index] = True
        for slot in range(7):
            buffers[depth + 1, slot] = buffers[depth, slot]
        lengths[depth + 1] = _advance_buffer(buffers[depth + 1], lengths[depth], colors[index])
        depth += 1
    return best_path, best_buffer, best_meta, nodes, solved[0], timed_out


def run_numba_search(
    tile_ids: Sequence[int],
    colors: Sequence[int],
    blockers: Sequence[Sequence[int]],
    initial_buffer: Sequence[int],
    *,
    strategy_count: int = 10,
    branch_width: int = 24,
    node_limit: int = 5_000_000,
    time_limit_seconds: float = 20.0,
) -> NumbaSearchResult:
    if min(strategy_count, branch_width, node_limit, time_limit_seconds) <= 0:
        raise ValueError("Search limits must be positive")
    count = len(tile_ids)
    index_by_id = {tile_id: index for index, tile_id in enumerate(tile_ids)}
    blocker_counts = np.array([len(values) for values in blockers], dtype=np.int32)
    blocker_indices = np.zeros((count, max(1, max(blocker_counts, default=0))), dtype=np.int32)
    dependent_known = np.zeros(count, dtype=np.int32)
    dependent_unknown = np.zeros(count, dtype=np.int32)
    for index, values in enumerate(blockers):
        for offset, blocker_id in enumerate(values):
            blocker_index = index_by_id[blocker_id]
            blocker_indices[index, offset] = blocker_index
            if int(colors[index]) == 0:
                dependent_unknown[blocker_index] += 1
            else:
                dependent_known[blocker_index] += 1
    colors_array = np.asarray(colors, dtype=np.int64)
    groups = {color: i for i, color in enumerate(dict.fromkeys(colors))}
    color_groups = np.asarray([groups[color] for color in colors], dtype=np.int32)
    accessible_counts = np.empty(len(groups), dtype=np.int32)
    # Preserve the original hash slots but isolate strategies without clearing 16 MiB each time.
    transposition_primary = np.empty(1 << 20, dtype=np.uint64)
    transposition_secondary = np.empty(1 << 20, dtype=np.uint64)
    generations = np.zeros(1 << 20, dtype=np.int32)
    tile_ids_array = np.asarray(tile_ids, dtype=np.int64)
    buffer_array = np.zeros(7, dtype=np.int64)
    for index, value in enumerate(initial_buffer):
        buffer_array[index] = int(value)

    best_path: tuple[int, ...] = ()
    best_buffer: tuple[int, ...] = tuple(int(value) for value in initial_buffer)
    total_nodes = 0
    solved = False
    deadline = np.zeros(1, dtype=np.float64)
    stop_reason = "numba_heuristic_limit"
    for strategy in range(strategy_count):
        if strategy and perf_counter() >= deadline[0]:
            stop_reason = "timeout"
            break
        remaining = node_limit - total_nodes
        # Give short searches enough budget to reach at least one leaf.
        per_strategy_limit = min(remaining, max(count + 1, remaining // (strategy_count - strategy)))
        path, final_buffer, meta, nodes, found, timed_out = _run_strategy(
            colors_array,
            color_groups,
            accessible_counts,
            transposition_primary,
            transposition_secondary,
            generations,
            tile_ids_array,
            blocker_indices,
            blocker_counts,
            dependent_known,
            dependent_unknown,
            buffer_array,
            len(initial_buffer),
            strategy,
            branch_width,
            per_strategy_limit,
            deadline,
            float(time_limit_seconds),
        )
        total_nodes += int(nodes)
        length = int(meta[0])
        candidate = tuple(int(path[index]) for index in range(max(0, length)))
        if length > len(best_path):
            best_path = candidate
            best_buffer = tuple(int(final_buffer[index]) for index in range(int(meta[2])))
        if found:
            solved = True
            stop_reason = None
            break
        if timed_out or perf_counter() >= deadline[0]:
            stop_reason = "timeout"
            break
        if total_nodes >= node_limit:
            stop_reason = "node_limit"
            break
    return NumbaSearchResult(best_path, best_buffer, total_nodes, solved, stop_reason)
