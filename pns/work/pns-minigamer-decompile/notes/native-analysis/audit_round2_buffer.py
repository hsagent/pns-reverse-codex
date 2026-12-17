"""Offline-only audit of the first eighteen placements of the new round."""
import argparse
import hashlib
import json
from pathlib import Path

from adb_stacker_step import HERE
from plan_guarded_stacker import validate_full_buffer_plan
from pns_minigamer.core.block_stacker import normalize_snapshot
from pns_minigamer.core.block_stacker_checkpoint import compare_checkpoint
from pns_minigamer.core.block_stacker_score import ScoreConfig
from pns_minigamer.core.block_stacker_solver import simulate_placement

ACTIONS = [(5,1), (4,2), (3,3), (7,4), (6,3), (8,10), (9,3), (10,3),
           (11,8), (14,10), (12,9), (13,3), (16,12), (17,18), (15,27),
           (18,19), (19,23), (20,30)]


def read(path):
    raw = path.read_bytes()
    return json.loads(raw), hashlib.sha256(raw).hexdigest()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, required=True)
    parser.add_argument('--fixture', type=Path, required=True)
    args = parser.parse_args()
    if args.output.exists() or args.fixture.exists():
        raise ValueError('Preserve existing audit/fixture')
    before, before_sha = read(HERE / 'round2-20261126-baseline-server.json')
    baseline_sha = before_sha
    plans = [(path, *read(path)) for path in HERE.glob('round2-20261126-full-buffer-plan*.json')]
    records, checkpoints = [], []
    for card, cell in ACTIONS:
        prefix = HERE / f'round2-adb{card}-to{cell}-20261126'
        audit, audit_sha = read(prefix.with_name(prefix.name + '-audit.json'))
        observed, observed_sha = read(prefix.with_name(prefix.name + '-server.json'))
        if (audit['status'] != 'full_server_endpoint_confirmed'
                or audit['action'] != [card, cell] or audit['before_sha256'] != before_sha
                or audit['server_sha256'] != observed_sha):
            raise ValueError('Broken actual endpoint hash chain')
        state, after = normalize_snapshot(before), normalize_snapshot(observed)
        prediction = simulate_placement(state, card, cell,
            score_config=ScoreConfig(1,1,((1,6),)), recheck_exposed_donors=True)
        comparison = compare_checkpoint(prediction.snapshot, after)
        if not comparison.matches_known_state:
            raise ValueError('Actual action differs from supported live profile')
        candidates = [(path, plan, sha) for path, plan, sha in plans
            if plan['source_sha256'] == before_sha and plan['selected_plan']
            and plan['selected_plan'][0]['action'] == [card, cell]
            and plan['selected_plan_score'] == audit['full_buffer_check']['terminal_score']]
        if audit.get('full_buffer_plan'):
            candidates = [item for item in candidates
                if item[0] == HERE.parent / audit['full_buffer_plan']
                and item[2] == audit['full_buffer_plan_sha256']]
        if len(candidates) != 1:
            raise ValueError('Expected one matching retained complete plan')
        plan_path, plan, plan_sha = candidates[0]
        check = validate_full_buffer_plan(state, plan, action=(card,cell),
            source_sha256=before_sha, known_burns=2, ceiling=299,
            recheck_exposed_donors=True)
        if check != audit['full_buffer_check']:
            raise ValueError('Saved full-buffer validation differs from replay')
        records.append({'action':[card,cell], 'score':after.score,
            'before_sha256':before_sha, 'server_sha256':observed_sha,
            'audit_sha256':audit_sha, 'server':prefix.name+'-server.json',
            'full_buffer_plan':plan_path.name, 'plan_sha256':plan_sha,
            'plan_link': 'original_audit' if audit.get('full_buffer_plan') else 'unique_hash_action_score_recovery',
            'replayed_full_buffer_cards':check['replayed_placements'],
            'new_preview_groups':comparison.new_preview_groups})
        checkpoints.append({'action':[card,cell], 'after':after.to_dict(),
                            'server_sha256':observed_sha})
        before, before_sha = observed, observed_sha
    result = {'status':'all_eighteen_actual_endpoints_and_full_buffer_plans_replayed',
        'round_id':'local-round2-20261126-baseline', 'baseline_sha256':baseline_sha,
        'placements':len(records), 'score':after.score, 'goal':600,
        'known_buffer_cards':len(after.waits)+sum(map(len,after.refreshs)),
        'recheck_exposed_donors':True, 'records':records}
    args.output.write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
    args.fixture.write_text(json.dumps({'evidence':'E-108, independent new-round full endpoints',
        'baseline_sha256':baseline_sha,'checkpoints':checkpoints},indent=2)+'\n',encoding='utf-8')
    print(json.dumps({key:result[key] for key in ('status','placements','score','known_buffer_cards')}))


if __name__ == '__main__':
    main()
