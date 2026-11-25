from __future__ import annotations

from dataclasses import dataclass
from typing import Sequence

import numpy as np
from numba import njit


@dataclass(frozen=True, slots=True)
class NumbaSearchResult:
    path_indices: tuple[int, ...]
    final_buffer: tuple[int, ...]
    visited_nodes: int
    solved: bool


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
def _search_node(
    colors,
    tile_ids,
    blocker_indices,
    blocker_counts,
    dependent_known,
    dependent_unknown,
    removed,
    buffer,
    buffer_length,
    path,
    depth,
    strategy,
    branch_width,
    node_limit,
    nodes,
    transposition_primary,
    transposition_secondary,
    candidate_indices,
    candidate_scores,
    buffer_backups,
    best_path,
    best_buffer,
    best_meta,
    solved,
):
    if nodes[0] >= node_limit or solved[0] == 1:
        return
    nodes[0] += 1
    primary, secondary = _state_hash(removed, buffer, buffer_length)
    slot = int(primary % np.uint64(transposition_primary.shape[0]))
    if transposition_primary[slot] == primary and transposition_secondary[slot] == secondary:
        return
    transposition_secondary[slot] = secondary
    transposition_primary[slot] = primary
    count = 0
    revealed_unknown = 0
    remaining_count = 0
    accessible_flags = np.zeros(colors.shape[0], dtype=np.uint8)
    for index in range(colors.shape[0]):
        if removed[index]:
            continue
        remaining_count += 1
        if not _accessible(index, removed, blocker_indices, blocker_counts):
            continue
        accessible_flags[index] = 1
        if colors[index] == 0:
            revealed_unknown += 1
            continue
        color_count = 0
        for slot in range(buffer_length):
            if buffer[slot] == colors[index]:
                color_count += 1
        next_length = buffer_length - 2 if color_count == 2 else buffer_length + 1
        if next_length >= 7:
            continue
        candidate_indices[depth, count] = index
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
        return

    for position in range(count):
        index = candidate_indices[depth, position]
        color = colors[index]
        color_count = 0
        same_accessible = 0
        for slot in range(buffer_length):
            if buffer[slot] == color:
                color_count += 1
        for other in range(colors.shape[0]):
            if other != index and accessible_flags[other] and colors[other] == color:
                same_accessible += 1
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
        candidate_scores[depth, position] = score

    selected_count = min(count, branch_width)
    for position in range(selected_count):
        best_position = position
        for candidate in range(position + 1, count):
            left_score = candidate_scores[depth, candidate]
            right_score = candidate_scores[depth, best_position]
            left_id = tile_ids[candidate_indices[depth, candidate]]
            right_id = tile_ids[candidate_indices[depth, best_position]]
            if left_score > right_score or (left_score == right_score and left_id < right_id):
                best_position = candidate
        if best_position != position:
            candidate_indices[depth, position], candidate_indices[depth, best_position] = (
                candidate_indices[depth, best_position],
                candidate_indices[depth, position],
            )
            candidate_scores[depth, position], candidate_scores[depth, best_position] = (
                candidate_scores[depth, best_position],
                candidate_scores[depth, position],
            )

    for position in range(selected_count):
        if nodes[0] >= node_limit or solved[0] == 1:
            return
        index = candidate_indices[depth, position]
        for slot in range(7):
            buffer_backups[depth, slot] = buffer[slot]
        next_length = _advance_buffer(buffer, buffer_length, colors[index])
        removed[index] = True
        path[depth] = index
        _search_node(
            colors,
            tile_ids,
            blocker_indices,
            blocker_counts,
            dependent_known,
            dependent_unknown,
            removed,
            buffer,
            next_length,
            path,
            depth + 1,
            strategy,
            branch_width,
            node_limit,
            nodes,
            transposition_primary,
            transposition_secondary,
            candidate_indices,
            candidate_scores,
            buffer_backups,
            best_path,
            best_buffer,
            best_meta,
            solved,
        )
        removed[index] = False
        for slot in range(7):
            buffer[slot] = buffer_backups[depth, slot]


@njit(cache=False)
def _run_strategy(
    colors,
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
):
    count = colors.shape[0]
    removed = np.zeros(count, dtype=np.bool_)
    buffer = np.zeros(7, dtype=np.int64)
    for index in range(initial_buffer_length):
        buffer[index] = initial_buffer[index]
    path = np.zeros(count, dtype=np.int32)
    nodes = np.zeros(1, dtype=np.int64)
    transposition_primary = np.zeros(1 << 20, dtype=np.uint64)
    transposition_secondary = np.zeros(1 << 20, dtype=np.uint64)
    candidate_indices = np.zeros((count + 1, count), dtype=np.int32)
    candidate_scores = np.zeros((count + 1, count), dtype=np.int64)
    buffer_backups = np.zeros((count + 1, 7), dtype=np.int64)
    best_path = np.zeros(count, dtype=np.int32)
    best_buffer = np.zeros(7, dtype=np.int64)
    best_meta = np.array([-1, -1, 8, count], dtype=np.int64)
    solved = np.zeros(1, dtype=np.int8)
    _search_node(
        colors,
        tile_ids,
        blocker_indices,
        blocker_counts,
        dependent_known,
        dependent_unknown,
        removed,
        buffer,
        initial_buffer_length,
        path,
        0,
        strategy,
        branch_width,
        node_limit,
        nodes,
        transposition_primary,
        transposition_secondary,
        candidate_indices,
        candidate_scores,
        buffer_backups,
        best_path,
        best_buffer,
        best_meta,
        solved,
    )
    return best_path, best_buffer, best_meta, nodes[0], solved[0]


def run_numba_search(
    tile_ids: Sequence[int],
    colors: Sequence[int],
    blockers: Sequence[Sequence[int]],
    initial_buffer: Sequence[int],
    *,
    strategy_count: int = 10,
    branch_width: int = 24,
    node_limit: int = 5_000_000,
) -> NumbaSearchResult:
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
    tile_ids_array = np.asarray(tile_ids, dtype=np.int64)
    buffer_array = np.zeros(7, dtype=np.int64)
    for index, value in enumerate(initial_buffer):
        buffer_array[index] = int(value)

    best_path: tuple[int, ...] = ()
    best_buffer: tuple[int, ...] = tuple(int(value) for value in initial_buffer)
    total_nodes = 0
    solved = False
    per_strategy_limit = max(1, node_limit // strategy_count)
    for strategy in range(strategy_count):
        path, final_buffer, meta, nodes, found = _run_strategy(
            colors_array,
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
        )
        total_nodes += int(nodes)
        length = int(meta[0])
        candidate = tuple(int(path[index]) for index in range(max(0, length)))
        if length > len(best_path):
            best_path = candidate
            best_buffer = tuple(int(final_buffer[index]) for index in range(int(meta[2])))
        if found:
            solved = True
            break
    return NumbaSearchResult(best_path, best_buffer, total_nodes, solved)
