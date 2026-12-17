"""Offline full-buffer Block Stacker planner; no capture or game controls.

Example: python -m pns_minigamer.plan_block_stacker snapshot.json --output plan.json
The installed-APK profile is explicit and does not change GUI/live readiness.
"""
from dataclasses import asdict
import argparse
import hashlib
import json
from pathlib import Path

from .core.block_stacker import normalize_snapshot, valid_placements
from .core.block_stacker_apk_rules import APK_RULES_ID, require_validated_apk_placement, simulate_apk_placement
from .core.block_stacker_checkpoint import compare_checkpoint
from .core.block_stacker_full_buffer import FullBufferLimits, search_full_buffer
from .core.block_stacker_planner import PlannedMove


def plan_file(path: Path, *, goal: int = 600, limits: FullBufferLimits = FullBufferLimits(),
              previous_plan: Path | None = None, previous_state: Path | None = None,
              completed_action: tuple[int,int] | None = None,
              first_cells: frozenset[int] | None = None):
    if path.stat().st_size > 1024**2:
        raise ValueError('Snapshot exceeds 1 MiB')
    raw=path.read_bytes()
    initial=normalize_snapshot(json.loads(raw))
    if (previous_state is not None or completed_action is not None) and previous_plan is None:
        raise ValueError('A prior state/action needs its previous plan')
    if completed_action is not None and previous_state is None:
        raise ValueError('A completed action needs its exact previous state')
    result=search_full_buffer(initial,goal=goal,limits=limits,first_cells=first_cells)
    selected=result.moves
    origin='new_bounded_search'
    if previous_plan is not None:
        if previous_plan.stat().st_size > 8*1024**2:
            raise ValueError('Previous plan exceeds 8 MiB')
        previous=json.loads(previous_plan.read_bytes())
        if previous_state is not None:
            from .core.block_stacker_plan_guard import rebase_apk_plan
            if previous_state.stat().st_size>1024**2:
                raise ValueError('Previous snapshot exceeds 1 MiB')
            old_raw=previous_state.read_bytes()
            previous=rebase_apk_plan(previous,
                previous_state=normalize_snapshot(json.loads(old_raw)),
                previous_sha256=hashlib.sha256(old_raw).hexdigest(),current_state=initial,
                current_sha256=hashlib.sha256(raw).hexdigest(),completed_action=completed_action)
    else:
        previous=None
    if previous is not None:
        if (previous.get('source_sha256')!=hashlib.sha256(raw).hexdigest()
                or previous.get('rules_id',APK_RULES_ID)!=APK_RULES_ID):
            raise ValueError('Previous plan has another source or rules profile')
        state=initial
        retained=[]
        for move in previous['selected_plan']:
            if state.score>=goal:
                raise ValueError('Previous plan continues past the level goal')
            if len(retained)>=result.known_buffer_cards:
                raise ValueError('Previous plan exceeds known buffer')
            outcome=simulate_apk_placement(state,*move['action'])
            require_validated_apk_placement(outcome)
            comparison=compare_checkpoint(outcome.snapshot,normalize_snapshot(move['expected']))
            if not comparison.matches_known_state or comparison.new_preview_groups:
                raise ValueError('Previous plan failed full endpoint replay')
            retained.append(PlannedMove(*move['action'],outcome.snapshot.score,outcome.steps))
            state=outcome.snapshot
        if (not retained or not (state.score>=goal or
                (not state.waits and not state.refreshs and valid_placements(state)))):
            raise ValueError('Previous plan is only a prefix or has no surviving space')
        def rank(snapshot):
            return (snapshot.score>=goal,
                    snapshot.score-18*len(snapshot.cards)-3*sum(len(c.layers) for c in snapshot.cards),
                    snapshot.score)
        eligible=first_cells is None or retained[0].cell_id in first_cells
        if eligible and (not selected or rank(state)>rank(result.snapshot)):
            selected=tuple(retained)
            origin='previous_complete_route_fully_replayed'
    state=initial
    route=[]
    for move in selected:
        if state.score>=goal:
            break
        outcome=simulate_apk_placement(state,move.card_id,move.cell_id)
        require_validated_apk_placement(outcome)
        if outcome.snapshot.score!=move.score_after or outcome.steps!=move.steps:
            raise ValueError('Selected route failed independent replay')
        route.append({'action':[move.card_id,move.cell_id],'score_after':move.score_after,
                      'source_steps':outcome.source_steps,
                      'unlock_events':[asdict(event) for event in outcome.unlock_events],
                      'expected':outcome.snapshot.to_dict()})
        state=outcome.snapshot
    if origin=='new_bounded_search' and len(route)==len(selected) and state!=result.snapshot:
        raise ValueError('Selected route endpoint failed replay')
    return {'status':'offline_candidate_only','rules_id':APK_RULES_ID,
            'source_sha256':hashlib.sha256(raw).hexdigest(),
            'first_cells':sorted(first_cells) if first_cells is not None else None,
            'known_buffer_cards':result.known_buffer_cards,'selected_plan':route,
            'selected_plan_available':bool(route),'selected_origin':origin,
            'full_buffer_consumed':not state.waits and not state.refreshs,
            'goal':goal,'goal_reached_in_model':state.score>=goal,
            'terminal_score':state.score,'terminal_free_cells':len(valid_placements(state)),
            'visited_nodes':result.visited_nodes,'stop_reason':result.stop_reason,
            'beam_pruned':result.beam_pruned,'unsupported':result.unsupported,
            'best_prefix_diagnostic_only':[asdict(move) for move in result.best_prefix],
            'unknown_future_predicted':False,'game_input_sent':False,
            'live_profile_activated':False}


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('snapshot',type=Path)
    parser.add_argument('--output',type=Path)
    parser.add_argument('--goal',type=int,default=600)
    parser.add_argument('--previous-plan',type=Path,
                        help='Retain a better complete route only after SHA and full APK replay')
    parser.add_argument('--previous-state',type=Path,
                        help='Exact old source for rebasing across an actual refresh/placement')
    parser.add_argument('--completed-action',type=int,nargs=2,metavar=('CARD','CELL'))
    parser.add_argument('--first-cells',type=int,nargs='+',metavar='CELL',
                        help='Allow only these initial empty targets for the first move')
    parser.add_argument('--beam',type=int,default=128)
    parser.add_argument('--max-nodes',type=int,default=100_000)
    parser.add_argument('--seconds',type=float,default=30)
    args=parser.parse_args()
    if args.output is not None and args.output.exists():
        raise ValueError('Output exists; choose a new evidence path')
    result=plan_file(args.snapshot,goal=args.goal,
        limits=FullBufferLimits(args.beam,args.max_nodes,args.seconds),previous_plan=args.previous_plan,
        previous_state=args.previous_state,
        completed_action=tuple(args.completed_action) if args.completed_action else None,
        first_cells=frozenset(args.first_cells) if args.first_cells is not None else None)
    payload=json.dumps(result,ensure_ascii=False,indent=2)+'\n'
    if args.output is None:
        print(payload,end='')
    else:
        with args.output.open('x',encoding='utf-8') as stream:
            stream.write(payload)
        print(json.dumps({key:result[key] for key in ('status','rules_id','known_buffer_cards',
            'selected_plan_available','terminal_score','goal_reached_in_model','stop_reason')}))


if __name__=='__main__':
    main()
