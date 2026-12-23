"""Bounded offline search over the explicitly supported source-model subset.

No game control, capture, automatic config inference or live-optimality claim.
Unsupported transitions are counted and retain one reproducible example.
"""
from __future__ import annotations

from dataclasses import dataclass
import math
from time import monotonic

from .block_stacker import BlockStackerSnapshot, valid_placements
from .block_stacker_score import ScoreConfig
from .block_stacker_solver import (
    InvalidPlacementError, StackStep, UnsupportedSimulationError, simulate_placement,
)


@dataclass(frozen=True, slots=True)
class SearchLimits:
    max_depth: int = 4
    beam_width: int = 16
    max_nodes: int = 5000
    time_limit_seconds: float = 2.0

    def __post_init__(self) -> None:
        for value, maximum in ((self.max_depth, 12), (self.beam_width, 256), (self.max_nodes, 100000)):
            if type(value) is not int or not 1 <= value <= maximum:
                raise ValueError('Invalid search limit')
        if (type(self.time_limit_seconds) not in (int, float)
                or not math.isfinite(self.time_limit_seconds)
                or not 0 < self.time_limit_seconds <= 60):
            raise ValueError('Invalid time limit')


@dataclass(frozen=True, slots=True)
class PlannedMove:
    card_id: int
    cell_id: int
    score_after: int
    steps: tuple[StackStep, ...]


@dataclass(frozen=True, slots=True)
class BlockedBranch:
    prefix: tuple[PlannedMove, ...]
    card_id: int
    cell_id: int
    reason: str


@dataclass(frozen=True, slots=True)
class SearchResult:
    moves: tuple[PlannedMove, ...]
    snapshot: BlockStackerSnapshot
    visited_nodes: int
    stop_reason: str
    beam_pruned: int
    unsupported: tuple[tuple[str, int], ...]
    blocked_examples: tuple[BlockedBranch, ...]
    queue_horizon_reached: bool
    # Always explicit: passing source-model tests is not live validation.
    model_scope: str = 'source_supported_subset_with_explicit_score_config'


def search_supported_plan(
    initial: BlockStackerSnapshot,
    *,
    score_config: ScoreConfig,
    limits: SearchLimits = SearchLimits(),
) -> SearchResult:
    """Return best encountered score/free-space plan, never promise optimality.

    Limits include failed transitions, not just accepted states. Each search
    is isolated and leaves the input untouched. An empty queue is an unknown
    future-data horizon, not proof that a level is solved.
    """
    if not isinstance(score_config, ScoreConfig):
        raise TypeError('Explicit ScoreConfig is required')
    if not initial.score_exact:
        raise ValueError('Exact initial score is required')
    deadline = monotonic() + limits.time_limit_seconds
    frontier = [(initial, ())]
    best_snapshot, best_moves = initial, ()
    nodes = pruned = 0
    unsupported: dict[str, int] = {}
    examples: dict[str, BlockedBranch] = {}
    seen = {initial}
    horizon = False
    stop = 'depth_limit'

    def rank(snapshot: BlockStackerSnapshot) -> tuple[int, int]:
        return snapshot.score, -len(snapshot.cards)

    def finish() -> SearchResult:
        return SearchResult(best_moves, best_snapshot, nodes, stop, pruned,
                            tuple(sorted(unsupported.items())), tuple(examples.values()), horizon)

    for _ in range(limits.max_depth):
        candidates = []
        for snapshot, prefix in frontier:
            if not snapshot.waits:
                horizon = True
                continue
            placements = valid_placements(snapshot)
            for card in snapshot.waits:
                for cell in placements:
                    if nodes >= limits.max_nodes:
                        stop = 'node_limit'
                        return finish()
                    if monotonic() >= deadline:
                        stop = 'time_limit'
                        return finish()
                    nodes += 1
                    try:
                        result = simulate_placement(snapshot, card.card_id, cell,
                                                    score_config=score_config)
                    except (UnsupportedSimulationError, InvalidPlacementError) as error:
                        reason = str(error)
                        unsupported[reason] = unsupported.get(reason, 0) + 1
                        if reason not in examples:
                            examples[reason] = BlockedBranch(prefix, card.card_id, cell, reason)
                        continue
                    path = prefix + (PlannedMove(card.card_id, cell, result.snapshot.score, result.steps),)
                    if rank(result.snapshot) > rank(best_snapshot):
                        best_snapshot, best_moves = result.snapshot, path
                    if result.snapshot not in seen:
                        seen.add(result.snapshot)
                        candidates.append((result.snapshot, path))
        if not candidates:
            stop = 'queue_horizon' if horizon else 'no_supported_moves'
            return finish()
        candidates.sort(key=lambda item: rank(item[0]), reverse=True)
        pruned += max(0, len(candidates) - limits.beam_width)
        frontier = candidates[:limits.beam_width]
    return finish()
