"""Bounded case search: a profitable prefix is not a surviving continuation.

Importing this helper performs no capture, game input or file writes.
Exhaustion proves a dead end only within the explicit simulation profile,
with no pruned, filtered, unsupported or unknown branch.
"""
import argparse
from dataclasses import asdict
import hashlib
import json
from pathlib import Path
import sys
import time

ROOT = Path(__file__).resolve().parents[4] / 'reconstructed'
sys.path.insert(0, str(ROOT))
from pns_minigamer.core.block_stacker import normalize_snapshot, valid_placements
from pns_minigamer.core.block_stacker_checkpoint import compare_checkpoint
from pns_minigamer.core.block_stacker_score import ScoreConfig
from pns_minigamer.core.block_stacker_solver import BurnStep, UnsupportedSimulationError, simulate_placement


def state_rank(state, rank):
    if rank == 'space':
        return (state.score - len(state.cards) * 18 - sum(len(c.layers) for c in state.cards) * 3,
                state.score, sum(c.layers[-1].count ** 2 for c in state.cards))
    return state.score, -len(state.cards), sum(c.layers[-1].count ** 2 for c in state.cards)


def analyze_continuation(initial, *, ceiling=449, prepare_ceiling=0, known_burns=1,
                         max_depth=12, beam_width=160, max_nodes=45000,
                         time_limit_seconds=35, goal=600, rank='score',
                         recheck_exposed_donors=False, full_buffer=False):
    """Search exact known queues; distinguish a complete route from a score prefix.

    Full-buffer mode searches every supplied card, refilling only through the
    simulator. A truncated search returns no selected plan unless a complete
    route (or the goal) has actually been reached. This is never a claim about
    unknown future cards or about search optimality.
    """
    for value, maximum in ((max_depth, 36), (beam_width, 1024), (max_nodes, 200000)):
        if type(value) is not int or not 1 <= value <= maximum:
            raise ValueError('Invalid bounded search limit')
    if type(time_limit_seconds) not in (int, float) or not 0 < time_limit_seconds <= 60:
        raise ValueError('Invalid search time limit')
    if type(known_burns) is not int or known_burns not in (1, 2):
        raise ValueError('Only one or two verified burns may be selected')
    if (rank not in ('score', 'space') or type(recheck_exposed_donors) is not bool
            or type(full_buffer) is not bool):
        raise ValueError('Invalid explicit search profile')
    if not initial.score_exact:
        raise ValueError('Exact starting score is required')
    known_cards = len(initial.waits) + sum(map(len, initial.refreshs))
    requested_depth = max_depth
    if full_buffer:
        # DTO validation allows larger buffers than the old 36-ply CLI limit.
        # Resource limits still apply; never silently shorten the horizon.
        max_depth = max(1, known_cards)
    selected = (initial, []) if initial.score >= goal or (known_cards == 0 and valid_placements(initial)) else None
    progress = initial, []
    frontier = [(initial, [])]
    best = initial, []
    seen = {initial}
    nodes = pruned = dead_ends = max_placed = 0
    errors = {}
    rejected = {'burn_count': 0, 'score_ceiling': 0}
    probe = None
    horizon = not initial.waits and not initial.refreshs
    levels = []
    started = time.monotonic()
    stop = 'goal_reached' if initial.score >= goal else None
    depth = 0

    def rank_state(state):
        return state_rank(state, rank)

    for depth in range(1, max_depth + 1):
        if stop:
            break
        candidates = []
        attempted = dead_this_level = 0
        for state, path in frontier:
            if not state.waits:
                horizon |= not state.refreshs
                continue
            placements = valid_placements(state)
            if not placements:
                dead_this_level += 1
            for card in state.waits:
                for cell in placements:
                    if nodes >= max_nodes:
                        stop = 'node_limit'
                        break
                    if time.monotonic() - started >= time_limit_seconds:
                        stop = 'time_limit'
                        break
                    nodes += 1
                    attempted += 1
                    try:
                        result = simulate_placement(state, card.card_id, cell,
                            score_config=ScoreConfig(1, 1, ((1, 6),)), allow_inert_score_unlocks=True,
                            recheck_exposed_donors=recheck_exposed_donors)
                    except UnsupportedSimulationError as error:
                        errors[str(error)] = errors.get(str(error), 0) + 1
                        continue
                    burns = [step for step in result.steps if isinstance(step, BurnStep)]
                    move = {'action': [card.card_id, cell],
                            'steps': [{'type': type(s).__name__, **asdict(s)} for s in result.steps]}
                    if len(burns) >= 3 and state.score <= prepare_ceiling:
                        probe = {'preparations': path, 'probe': move, 'burn_count': len(burns),
                                 'base_score': sum(s.count for s in burns), 'score_before': state.score,
                                 'score_after_unknown': True,
                                 'clamped_score_is_not_a_prediction': result.snapshot.score}
                        stop = 'unknown_combo_probe'
                        break
                    if len(burns) > known_burns:
                        rejected['burn_count'] += 1
                        continue
                    if result.snapshot.score > ceiling:
                        rejected['score_ceiling'] += 1
                        continue
                    move['predicted_score'] = result.snapshot.score
                    move['expected'] = result.snapshot.to_dict()
                    route = path + [move]
                    max_placed = max(max_placed, len(route))
                    exhausted_buffer = not result.snapshot.waits and not result.snapshot.refreshs
                    horizon |= exhausted_buffer
                    if (len(route), rank_state(result.snapshot)) > (len(progress[1]), rank_state(progress[0])):
                        progress = result.snapshot, route
                    if result.snapshot.score >= goal or (exhausted_buffer and valid_placements(result.snapshot)):
                        if selected is None or (result.snapshot.score >= goal, rank_state(result.snapshot)) > (selected[0].score >= goal, rank_state(selected[0])):
                            selected = result.snapshot, route
                    if (result.snapshot.score, -len(result.snapshot.cards)) > (best[0].score, -len(best[0].cards)):
                        best = result.snapshot, route
                    if result.snapshot not in seen:
                        seen.add(result.snapshot)
                        candidates.append((result.snapshot, route))
                if stop:
                    break
            if stop:
                break
        dead_ends += dead_this_level
        levels.append({'depth': depth, 'frontier': len(frontier), 'attempted': attempted,
                       'new_states': len(candidates), 'dead_end_states': dead_this_level})
        if stop:
            break
        if best[0].score >= goal:
            stop = 'goal_reached'
            break
        if full_buffer and selected is not None:
            stop = 'known_buffer_completed'
            break
        if not candidates:
            stop = 'frontier_exhausted'
            break
        candidates.sort(key=lambda item: rank_state(item[0]), reverse=True)
        pruned += max(0, len(candidates) - beam_width)
        frontier = candidates[:beam_width]
    if stop is None:
        stop = 'depth_limit'
    complete = (stop == 'frontier_exhausted' and not pruned and not errors
                and not any(rejected.values()))
    model_dead_end = complete and not horizon and best[0].score < goal
    return {'status': 'offline_candidate_only',
            'limits': {'depth': max_depth, 'beam': beam_width, 'nodes': max_nodes,
                       'seconds': time_limit_seconds, 'known_burns': known_burns,
                       'requested_depth': requested_depth},
            'full_buffer_requested': full_buffer,
            'known_buffer': {'current_cards': len(initial.waits),
                             'future_batches': [len(batch) for batch in initial.refreshs],
                             'total_cards': known_cards},
            'selected_plan': selected[1] if selected is not None else [],
            'selected_plan_available': selected is not None,
            'selected_plan_covers_full_buffer': (selected is not None and
                not selected[0].waits and not selected[0].refreshs),
            'selected_plan_reaches_goal': selected is not None and selected[0].score >= goal,
            'selected_plan_score': selected[0].score if selected is not None else None,
            'selected_plan_free_cells': len(valid_placements(selected[0])) if selected is not None else None,
            'selected_plan_origin': 'bounded_search' if selected is not None else None,
            'unknown_future_not_predicted': True,
            'longest_partial_plan': progress[1] if selected is None else [],
            'level_goal': goal, 'goal_reached_in_model': best[0].score >= goal,
            'rank': rank, 'recheck_exposed_donors': recheck_exposed_donors,
            'visited_nodes': nodes, 'unique_states': len(seen), 'depth': depth,
            'max_completed_placements': max_placed, 'elapsed_seconds': time.monotonic() - started,
            'stop_reason': stop, 'beam_pruned': pruned, 'rejected_transitions': rejected,
            'dead_end_states': dead_ends, 'queue_horizon_reached': horizon,
            'supported_graph_exhausted': complete, 'model_dead_end_proven': model_dead_end,
            'level_impossible_claim': False,
            'continuation_status': ('model_dead_end_proven' if model_dead_end else
                                    'goal_reached' if best[0].score >= goal else
                                    'known_queue_horizon' if horizon else 'inconclusive'),
            'probe': probe, 'best_supported_score': best[0].score,
            'best_supported_plan': best[1],
            'best_plan_is_score_prefix_only': True, 'depth_statistics': levels,
            'unsupported': errors, 'optimality_claim': False}


def replay_full_buffer_suffix(initial, previous, *, completed_action, known_burns,
                              ceiling, recheck_exposed_donors):
    """Retain a better old continuation only after replay against the actual DTO.

    A newly extended buffer requires a new whole-buffer search. Board/queue
    presentation order may change; known mechanics and every layer must match.
    """
    route = previous.get('selected_plan', [])
    if (previous.get('full_buffer_requested') is not True or not route
            or route[0].get('action') != list(completed_action)
            or previous.get('recheck_exposed_donors') is not recheck_exposed_donors):
        raise UnsupportedSimulationError('Previous full-buffer plan/action does not match')
    comparison = compare_checkpoint(normalize_snapshot(route[0]['expected']), initial)
    if not comparison.matches_known_state or comparison.new_preview_groups:
        raise UnsupportedSimulationError('Previous suffix does not cover the current exact buffer')
    state, replayed = initial, []
    for move in route[1:]:
        card, cell = move['action']
        result = simulate_placement(state, card, cell,
            score_config=ScoreConfig(1, 1, ((1, 6),)), allow_inert_score_unlocks=True,
            recheck_exposed_donors=recheck_exposed_donors)
        match = compare_checkpoint(normalize_snapshot(move['expected']), result.snapshot)
        if (sum(isinstance(step, BurnStep) for step in result.steps) > known_burns
                or result.snapshot.score > ceiling or not match.matches_known_state
                or match.new_preview_groups):
            raise UnsupportedSimulationError('Previous suffix failed exact model replay')
        state = result.snapshot
        replayed.append({'action': [card, cell], 'predicted_score': state.score,
            'steps': [{'type': type(s).__name__, **asdict(s)} for s in result.steps],
            'expected': state.to_dict()})
    if state.score < 600 and (state.waits or state.refreshs or not valid_placements(state)):
        raise UnsupportedSimulationError('Previous suffix is only a partial prefix')
    return replayed, state


def retain_better_suffix(output, initial, previous, *, completed_action, known_burns,
                         ceiling, recheck_exposed_donors):
    """Keep search diagnostics while choosing the stronger validated complete path."""
    try:
        route, terminal = replay_full_buffer_suffix(initial, previous,
            completed_action=completed_action, known_burns=known_burns, ceiling=ceiling,
            recheck_exposed_donors=recheck_exposed_donors)
    except UnsupportedSimulationError as error:
        output['previous_suffix_check'] = {'status': 'not_reused', 'reason': str(error)}
        return output
    output['previous_suffix_check'] = {'status': 'fully_replayed', 'placements': len(route),
                                       'terminal_score': terminal.score}
    selected = (normalize_snapshot(output['selected_plan'][-1]['expected'])
                if output['selected_plan'] else initial if output['selected_plan_available'] else None)
    goal, rank = output['level_goal'], output['rank']
    if selected is None or (terminal.score >= goal, state_rank(terminal, rank)) > (selected.score >= goal, state_rank(selected, rank)):
        output.update(selected_plan=route, selected_plan_available=True,
            selected_plan_covers_full_buffer=not terminal.waits and not terminal.refreshs,
            selected_plan_reaches_goal=terminal.score >= goal,
            selected_plan_score=terminal.score,
            selected_plan_free_cells=len(valid_placements(terminal)),
            selected_plan_origin='replayed_previous_suffix', longest_partial_plan=[],
            queue_horizon_reached=not terminal.waits and not terminal.refreshs,
            goal_reached_in_model=terminal.score >= goal,
            continuation_status='goal_reached' if terminal.score >= goal else 'known_queue_horizon')
        if terminal.score > output['best_supported_score']:
            output['best_supported_score'] = terminal.score
            output['best_supported_plan'] = route
    return output


def validate_full_buffer_plan(initial, analysis, *, action, source_sha256,
                              known_burns, ceiling, recheck_exposed_donors):
    """Replay a complete plan before a single live input; never trust its label."""
    failure = 'A complete matching full-buffer plan is required; no input sent'
    route = analysis.get('selected_plan', [])
    if (analysis.get('source_sha256') != source_sha256
            or analysis.get('full_buffer_requested') is not True
            or analysis.get('recheck_exposed_donors') is not recheck_exposed_donors
            or not route or route[0].get('action') != list(action)):
        raise UnsupportedSimulationError(failure)
    state = initial
    for move in route:
        card, cell = move['action']
        result = simulate_placement(state, card, cell,
            score_config=ScoreConfig(1, 1, ((1, 6),)), allow_inert_score_unlocks=True,
            recheck_exposed_donors=recheck_exposed_donors)
        if (sum(isinstance(step, BurnStep) for step in result.steps) > known_burns
                or result.snapshot.score > ceiling
                or result.snapshot != normalize_snapshot(move['expected'])
                or move.get('predicted_score') != result.snapshot.score):
            raise UnsupportedSimulationError(failure)
        state = result.snapshot
    complete = not state.waits and not state.refreshs
    reached_goal = state.score >= 600
    if not reached_goal and (not complete or not valid_placements(state)):
        raise UnsupportedSimulationError(failure)
    return {'source_sha256': source_sha256, 'replayed_placements': len(route),
            'known_buffer_cards': len(initial.waits) + sum(map(len, initial.refreshs)),
            'full_buffer_consumed': complete, 'goal_reached': reached_goal,
            'terminal_score': state.score, 'terminal_free_cells': len(valid_placements(state)),
            'unknown_future_not_predicted': True}


def guard_move_continuation(snapshot, *, known_burns, ceiling, recheck_exposed_donors):
    """Reject proven model traps before input; bounded uncertainty is not proof.

    Check the simulated successor, not just the current position. This is an
    additional negative guard, not proof that an accepted move wins the level.
    """
    analysis = analyze_continuation(snapshot, known_burns=known_burns, ceiling=ceiling,
        recheck_exposed_donors=recheck_exposed_donors, max_depth=12,
        beam_width=256, max_nodes=5000, time_limit_seconds=1)
    if analysis['model_dead_end_proven']:
        raise UnsupportedSimulationError(
            'All known continuations exhaust the supported model before the goal; no input sent')
    return {key: analysis[key] for key in ('continuation_status', 'stop_reason', 'visited_nodes',
        'beam_pruned', 'rejected_transitions', 'unsupported', 'queue_horizon_reached', 'model_dead_end_proven')}


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--before', type=Path, required=True)
    p.add_argument('--output', type=Path, required=True)
    p.add_argument('--ceiling', type=int, default=449)
    p.add_argument('--prepare-ceiling', type=int, default=399)
    p.add_argument('--known-burns', type=int, choices=(1, 2), default=1)
    p.add_argument('--depth', type=int, choices=range(1, 37), default=12)
    p.add_argument('--beam', type=int, choices=range(1, 1025), default=160)
    p.add_argument('--max-nodes', type=int, choices=range(1000, 200001), default=45000)
    p.add_argument('--goal', type=int, default=600)
    p.add_argument('--rank', choices=('score', 'space'), default='score')
    p.add_argument('--recheck-exposed-donors', action='store_true')
    p.add_argument('--full-buffer', action='store_true',
                   help='Search all waits plus every supplied refresh batch; never select a partial prefix')
    p.add_argument('--previous-plan', type=Path,
                   help='Also replay the previously selected continuation instead of losing a better route')
    p.add_argument('--completed-action', type=int, nargs=2, metavar=('CARD', 'CELL'))
    a = p.parse_args()
    if bool(a.previous_plan) != bool(a.completed_action) or a.previous_plan and not a.full_buffer:
        p.error('Previous plan and completed action require each other and --full-buffer')
    if a.output.exists():
        raise ValueError('Preserve existing candidate')
    raw = a.before.read_bytes()
    initial = normalize_snapshot(json.loads(raw))
    output = analyze_continuation(initial, ceiling=a.ceiling,
        prepare_ceiling=a.prepare_ceiling, known_burns=a.known_burns, max_depth=a.depth,
        beam_width=a.beam, max_nodes=a.max_nodes, goal=a.goal, rank=a.rank,
        recheck_exposed_donors=a.recheck_exposed_donors, full_buffer=a.full_buffer)
    if a.previous_plan:
        previous_raw = a.previous_plan.read_bytes()
        output = retain_better_suffix(output, initial, json.loads(previous_raw),
            completed_action=a.completed_action, known_burns=a.known_burns,
            ceiling=a.ceiling, recheck_exposed_donors=a.recheck_exposed_donors)
        output['previous_plan_sha256'] = hashlib.sha256(previous_raw).hexdigest()
    output['source_sha256'] = hashlib.sha256(raw).hexdigest()
    a.output.write_text(json.dumps(output, indent=2) + '\n', encoding='utf-8')
    probe = output['probe']
    print(json.dumps({'nodes': output['visited_nodes'], 'depth': output['depth'],
        'stop_reason': output['stop_reason'], 'continuation_status': output['continuation_status'],
        'best_score': output['best_supported_score'],
        'full_buffer_cards': output['known_buffer']['total_cards'],
        'full_buffer_complete': output['selected_plan_covers_full_buffer'],
        'selected_score': output['selected_plan_score'],
        'actions': [m['action'] for m in (output['selected_plan'] if a.full_buffer else
            probe['preparations'] if probe else output['best_supported_plan'])],
        'probe_action': probe['probe']['action'] if probe else None}))


if __name__ == '__main__':
    main()
