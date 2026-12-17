"""Replay an explicit APK-profile whole-buffer candidate before any UI input."""
from dataclasses import asdict, dataclass
import re

from .block_stacker import BlockStackerSnapshot, normalize_snapshot, valid_placements
from .block_stacker_apk_rules import (
    APK_RULES_ID, ApkPlacementResult, require_validated_apk_placement, simulate_apk_placement,
)
from .block_stacker_checkpoint import compare_checkpoint


@dataclass(frozen=True, slots=True)
class ApkPlanCheck:
    first_result: ApkPlacementResult
    terminal: BlockStackerSnapshot
    source_sha256: str
    replayed_placements: int
    known_buffer_cards: int
    goal: int

    def summary(self):
        return {'rules_id':APK_RULES_ID,'source_sha256':self.source_sha256,
                'replayed_placements':self.replayed_placements,
                'known_buffer_cards':self.known_buffer_cards,
                'full_buffer_consumed':not self.terminal.waits and not self.terminal.refreshs,
                'goal_reached':self.terminal.score>=self.goal,
                'terminal_score':self.terminal.score,
                'terminal_free_cells':len(valid_placements(self.terminal)),
                'unknown_future_not_predicted':True}


def validate_apk_plan(initial, plan, *, source_sha256, action, goal=600):
    """Fail closed on stale identity, shortened horizon or any changed endpoint.

    This is a pure offline check. A returned result is not evidence that the
    game is current, that an input was sent or that a level has been won.
    """
    if (not isinstance(initial,BlockStackerSnapshot) or not initial.score_exact
            or type(goal) is not int or goal<=0 or initial.score>=goal
            or not isinstance(source_sha256,str)
            or re.fullmatch('[0-9a-f]{64}',source_sha256) is None):
        raise ValueError('Exact source identity and unfinished goal required')
    if (not isinstance(plan,dict) or plan.get('rules_id')!=APK_RULES_ID
            or plan.get('source_sha256')!=source_sha256 or plan.get('goal')!=goal
            or plan.get('unknown_future_predicted') is not False
            or plan.get('game_input_sent') is not False
            or plan.get('live_profile_activated') is not False
            or plan.get('selected_plan_available') is not True):
        raise ValueError('Plan source, APK profile, goal or offline provenance mismatch')
    count=len(initial.waits)+sum(len(group) for group in initial.refreshs)
    moves=plan.get('selected_plan')
    if (not isinstance(moves,list) or not 1<=len(moves)<=min(count,128)
            or type(plan.get('known_buffer_cards')) is not int
            or plan['known_buffer_cards']!=count
            or type(action) is not tuple or len(action)!=2
            or any(type(value) is not int for value in action)
            or not isinstance(moves[0],dict)
            or moves[0].get('action')!=list(action)):
        raise ValueError('Plan does not cover the current buffer or first action')
    allowed_first=plan.get('first_cells')
    if allowed_first is not None:
        if (not isinstance(allowed_first,list)
                or any(type(cell) is not int for cell in allowed_first)
                or allowed_first!=sorted(set(allowed_first))
                or not set(allowed_first)<=set(valid_placements(initial))
                or action[1] not in allowed_first):
            raise ValueError('Plan first move violates its reviewed target-cell filter')
    state=initial
    first=None
    for move in moves:
        if state.score>=goal:
            raise ValueError('Plan continues past the level goal')
        if not isinstance(move,dict):
            raise ValueError('Invalid planned move')
        selected=move.get('action')
        if (not isinstance(selected,list) or len(selected)!=2
                or any(type(value) is not int for value in selected)):
            raise ValueError('Invalid planned action')
        result=simulate_apk_placement(state,*selected)
        require_validated_apk_placement(result)
        expected=normalize_snapshot(move['expected'])
        comparison=compare_checkpoint(result.snapshot,expected)
        events=[dict(asdict(event),cells=list(event.cells),card_ids=list(event.card_ids))
                for event in result.unlock_events]
        if (not comparison.matches_known_state or comparison.new_preview_groups
                or type(move.get('score_after')) is not int
                or move['score_after']!=result.snapshot.score
                or move.get('source_steps')!=list(result.source_steps)
                or move.get('unlock_events')!=events):
            raise ValueError('Planned mechanics, score, unlocks or endpoint did not replay')
        first=result if first is None else first
        state=result.snapshot
    complete=not state.waits and not state.refreshs
    won=state.score>=goal
    if (not (won or (complete and valid_placements(state)))
            or plan.get('full_buffer_consumed') is not complete
            or plan.get('goal_reached_in_model') is not won
            or type(plan.get('terminal_score')) is not int or plan['terminal_score']!=state.score
            or type(plan.get('terminal_free_cells')) is not int
            or plan['terminal_free_cells']!=len(valid_placements(state))):
        raise ValueError('Only a complete surviving buffer or reached model goal is selectable')
    return ApkPlanCheck(first,state,source_sha256,len(moves),count,goal)


def rebase_apk_plan(previous, *, previous_state, previous_sha256, current_state,
                    current_sha256, completed_action=None):
    """Retain a suffix only across a proven refresh or the one recorded action.

    A newly supplied preview extends the horizon and invalidates old coverage;
    return None so the caller performs a new whole-buffer search instead.
    """
    import copy
    check=validate_apk_plan(previous_state,previous,source_sha256=previous_sha256,
                            action=tuple(previous['selected_plan'][0]['action']))
    moves=previous['selected_plan']
    if completed_action is not None:
        if completed_action!=tuple(moves[0]['action']):
            raise ValueError('Completed action is not the previous route first action')
        expected=check.first_result.snapshot
        moves=moves[1:]
    else:
        expected=previous_state
    comparison=compare_checkpoint(expected,current_state)
    if not comparison.matches_known_state:
        raise ValueError('Actual refreshed state differs from the previous route')
    if comparison.new_preview_groups or not moves:
        return None
    rebased=copy.deepcopy(previous)
    rebased.update(source_sha256=current_sha256,selected_plan=copy.deepcopy(moves),
                   known_buffer_cards=len(current_state.waits)+sum(map(len,current_state.refreshs)))
    # A reviewed-screen filter is bound to the old first move/screenshot. The
    # planner must derive a fresh filter for the new endpoint before selection.
    rebased.pop('first_cells',None)
    validate_apk_plan(current_state,rebased,source_sha256=current_sha256,
                       action=tuple(moves[0]['action']))
    return rebased
