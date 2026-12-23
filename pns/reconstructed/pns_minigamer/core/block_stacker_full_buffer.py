"""Bounded offline whole-buffer search with the installed-APK rules profile.

Only a goal-reaching route or a complete surviving known buffer is selectable.
The best score prefix is diagnostic. Unknown future cards are never generated.
No device access, capture or automatic live-profile activation occurs here.
"""
from __future__ import annotations

from dataclasses import dataclass
from heapq import heappush, heapreplace
import math
from time import monotonic
from collections.abc import Callable

from .block_stacker import BlockStackerSnapshot, valid_placements
from .block_stacker_apk_rules import APK_RULES_ID, require_validated_apk_placement, simulate_apk_placement
from .block_stacker_planner import PlannedMove
from .block_stacker_solver import InvalidPlacementError, UnsupportedSimulationError


@dataclass(frozen=True, slots=True)
class FullBufferLimits:
    beam_width: int = 128
    max_nodes: int = 100_000
    time_limit_seconds: float = 30.0
    max_known_cards: int = 128

    def __post_init__(self):
        for value,maximum in ((self.beam_width,1024),(self.max_nodes,200_000),
                              (self.max_known_cards,128)):
            if type(value) is not int or not 1 <= value <= maximum:
                raise ValueError('Invalid full-buffer search limit')
        if (type(self.time_limit_seconds) not in (int,float)
                or not math.isfinite(self.time_limit_seconds)
                or not 0 < self.time_limit_seconds <= 60):
            raise ValueError('Invalid full-buffer time limit')


@dataclass(frozen=True, slots=True)
class FullBufferResult:
    moves: tuple[PlannedMove, ...]
    snapshot: BlockStackerSnapshot
    best_prefix: tuple[PlannedMove, ...]
    visited_nodes: int
    stop_reason: str
    beam_pruned: int
    unsupported: tuple[tuple[str,int], ...]
    known_buffer_cards: int
    full_buffer_consumed: bool
    goal_reached: bool
    rules_id: str = APK_RULES_ID
    unknown_future_predicted: bool = False
    objective: str = "score"


def _layer_key(state: BlockStackerSnapshot) -> tuple:
    # Cards have unique board positions. The pending group keeps its original order.
    # Board geometry and future groups are identical at a given depth.
    cards = tuple(sorted(state.cards, key=lambda card: card.cell_id))
    return cards, state.waits, state.score, state.lock_score_cells, state.lock_score_cards


def _route_rank(state: BlockStackerSnapshot, objective: str, *, free_cells: int | None = None) -> tuple[int, ...]:
    """Rank completed routes by score or remaining playable cells."""
    if free_cells is None:
        free_cells = len(valid_placements(state))
    if objective == "space":
        return free_cells, state.score, -len(state.cards)
    return state.score, free_cells, -len(state.cards)


def search_full_buffer(initial: BlockStackerSnapshot, *, goal: int = 600,
                       limits: FullBufferLimits = FullBufferLimits(),
                       cancel_check: Callable[[],bool] | None = None,
                       first_cells: frozenset[int] | None = None,
                       objective: str = "score") -> FullBufferResult:
    """Search the whole horizon with a score or free-space objective.

    ``score`` ranks full routes by score. ``space`` ranks them by final playable
    cells, then score. A goal-reaching partial route is a fallback only for the
    score objective when no complete known-buffer route survives.

    A caller may also exclude currently obscured empty cells from the first
    target. Later placements use the evolving board; an empty restriction
    deliberately makes every first action unavailable.
    """
    if type(goal) is not int or goal <= 0 or not initial.score_exact:
        raise ValueError('Positive goal and exact score required')
    if not isinstance(limits,FullBufferLimits):
        raise TypeError('Expected FullBufferLimits')
    if objective not in ("score", "space"):
        raise ValueError('Objective must be score or space')
    if cancel_check is not None and not callable(cancel_check):
        raise TypeError('Expected a cancellation callback')
    if first_cells is not None:
        if not isinstance(first_cells,frozenset) or any(type(c) is not int for c in first_cells):
            raise TypeError('First cells must be a frozenset of integer cell IDs')
        if not first_cells <= set(valid_placements(initial)):
            raise ValueError('First cells must be valid placements in the initial snapshot')
    count=len(initial.waits)+sum(len(group) for group in initial.refreshs)
    if count > limits.max_known_cards or any(not group for group in initial.refreshs):
        raise ValueError('Known buffer exceeds limit or contains an empty group')
    if not initial.waits and initial.refreshs:
        raise ValueError('Future queue without current waits needs a fresh snapshot')
    started=monotonic()
    frontier=[(initial,())]
    selected=None
    selected_rank = None
    fallback_rank = None
    goal_fallback=(initial,()) if initial.score >= goal else None
    best=initial,()
    nodes=pruned=0
    errors={}
    stop=('goal_already_reached' if initial.score >= goal else
          'known_buffer_end' if count == 0 else 'frontier_exhausted')

    def rank(state):
        free_cells=len(valid_placements(state))
        if objective == "space":
            return (free_cells,state.score,-len(state.cards),
                    sum(c.layers[-1].count**2 for c in state.cards))
        return (state.score-18*len(state.cards)-3*sum(len(c.layers) for c in state.cards),
                state.score,free_cells,sum(c.layers[-1].count**2 for c in state.cards))

    def finish():
        chosen=selected if selected is not None else goal_fallback
        state,path=chosen if chosen is not None else (initial,())
        return FullBufferResult(path,state,best[1],nodes,stop,pruned,
            tuple(sorted(errors.items())),count,not state.waits and not state.refreshs,
            state.score >= goal,objective=objective)

    if initial.score >= goal or count == 0:
        return finish()
    for _ in range(count):
        # Each move consumes exactly one card, so duplicates cannot cross depths.
        seen = set()
        candidates=[]
        for state,path in frontier:
            if not path and first_cells is not None:
                # The initial subset was validated above. Keep the usual cell order.
                placements = sorted(first_cells)
            else:
                placements = valid_placements(state)
            for card in state.waits:
                for cell in placements:
                    if cancel_check is not None and cancel_check():
                        stop='cancelled'
                        return finish()
                    if nodes >= limits.max_nodes:
                        stop='node_limit'
                        return finish()
                    if monotonic()-started >= limits.time_limit_seconds:
                        stop='time_limit'
                        return finish()
                    nodes+=1
                    try:
                        outcome=simulate_apk_placement(state,card.card_id,cell)
                        require_validated_apk_placement(outcome)
                    except (UnsupportedSimulationError,InvalidPlacementError) as error:
                        reason=str(error)
                        errors[reason]=errors.get(reason,0)+1
                        continue
                    after=outcome.snapshot
                    improves = (after.score,-len(after.cards)) > (best[0].score,-len(best[0].cards))
                    complete=not after.waits and not after.refreshs
                    won=after.score >= goal
                    entry = None
                    if not complete:
                        key = _layer_key(after)
                        if key not in seen:
                            seen.add(key)
                            # Prefer the earliest candidate on ties, as in the stable sort.
                            priority = rank(after), -nodes
                            if len(candidates) < limits.beam_width or priority > candidates[0][0]:
                                entry = priority
                        if entry is None and not improves and not (won and objective == "score"):
                            continue
                    route=path+(PlannedMove(card.card_id,cell,after.score,outcome.steps),)
                    if improves:
                        best=after,route
                    if complete:
                        free_cells = len(valid_placements(after))
                        if not free_cells and not won:
                            continue
                        route_rank = _route_rank(after, objective, free_cells=free_cells)
                        if selected_rank is None or route_rank > selected_rank:
                            selected_rank = route_rank
                            selected = after, route
                    elif won and objective == "score":
                        route_rank = _route_rank(after, "score")
                        if fallback_rank is None or route_rank > fallback_rank:
                            fallback_rank = route_rank
                            goal_fallback = after, route
                    if entry is not None:
                        candidate = entry, after, route
                        if len(candidates) < limits.beam_width:
                            heappush(candidates, candidate)
                        else:
                            heapreplace(candidates, candidate)
        if not candidates:
            stop='known_buffer_end' if selected is not None or goal_fallback is not None else 'frontier_exhausted'
            return finish()
        pruned += len(seen) - len(candidates)
        frontier = [(state, route) for _, state, route in sorted(candidates, reverse=True)]
    return finish()
