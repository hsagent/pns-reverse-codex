"""Reconcile APK-profile inputs with retained independent server checkpoints.

Offline only. No ADB, capture, target execution or network. Output contains
sanitized game fields and hashes, never APK source, session or account data.
"""
from dataclasses import asdict
import argparse
import hashlib
import json
from pathlib import Path
import re
import sys

HERE=Path(__file__).resolve().parent
NOTES=HERE.parent
ROOT=HERE.parents[3]/'reconstructed'
sys.path.insert(0,str(ROOT))
from pns_minigamer.core.block_stacker import normalize_snapshot
from pns_minigamer.core.block_stacker_apk_rules import APK_RULES_ID
from pns_minigamer.core.block_stacker_checkpoint import compare_checkpoint
from pns_minigamer.core.block_stacker_plan_guard import validate_apk_plan


def digest(path):return hashlib.sha256(path.read_bytes()).hexdigest()
def load(path):return json.loads(path.read_bytes())


def audit(audit_prefix='apk-live-'):
    if re.fullmatch(r'apk-live-[a-z0-9-]*',audit_prefix) is None:
        raise ValueError('Use an explicit case-local APK audit prefix')
    sources={digest(path):path for path in HERE.glob('*-server.json')}
    paths=sorted(HERE.glob(audit_prefix+'*-audit.json'),key=lambda p:(p.stat().st_mtime_ns,p.name))
    if not paths:raise ValueError('No APK-profile runtime evidence')
    records=[];previous=None
    for path in paths:
        data=load(path)
        if data.get('status')!='full_server_endpoint_confirmed' or data.get('apk_rules_id')!=APK_RULES_ID:
            raise ValueError('An APK input remains unverified; stop before exporting a success chain')
        before_path=sources[data['before_sha256']]
        after_path=path.with_name(path.name.replace('-audit.json','-server.json'))
        if digest(after_path)!=data['server_sha256']:
            raise ValueError('Actual endpoint SHA mismatch')
        before=normalize_snapshot(load(before_path));after=normalize_snapshot(load(after_path))
        if previous is not None and not compare_checkpoint(previous,before).matches_known_state:
            raise ValueError('The next source is not the previous actual endpoint')
        plan_path=(NOTES/data['full_buffer_plan']).resolve()
        if not plan_path.is_relative_to(NOTES) or digest(plan_path)!=data['full_buffer_plan_sha256']:
            raise ValueError('Pre-input full-buffer plan identity mismatch')
        check=validate_apk_plan(before,load(plan_path),source_sha256=data['before_sha256'],action=tuple(data['action']))
        comparison=compare_checkpoint(check.first_result.snapshot,after)
        if (not comparison.matches_known_state or data['expected_score']!=after.score
                or data['source_steps']!=list(check.first_result.source_steps)):
            raise ValueError('Actual endpoint does not replay under the explicit APK profile')
        records.append({'action':data['action'],'score':after.score,
            'before_sha256':data['before_sha256'],'server_sha256':data['server_sha256'],
            'before':before.to_dict(),'after':after.to_dict(),
            'audit':path.relative_to(NOTES).as_posix(),'audit_sha256':digest(path),
            'full_buffer_plan':data['full_buffer_plan'],'plan_sha256':data['full_buffer_plan_sha256'],
            'replayed_full_buffer_cards':check.replayed_placements,
            'new_preview_groups':comparison.new_preview_groups,
            'source_steps':data['source_steps'],'unlock_events':data.get('unlock_events',[])})
        previous=after
    return {'status':'all_APK_profile_actual_endpoints_and_preinput_full_plans_replayed',
            'rules_id':APK_RULES_ID,'records':records,'placements':len(records),
            'score':previous.score,'goal':600,'real_goal_reached':previous.score>=600,
            'unknown_future_predicted':False}


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output',type=Path,required=True)
    parser.add_argument('--fixture',type=Path,required=True)
    parser.add_argument('--audit-prefix',default='apk-live-',
                        help='Select one round; cross-round chains are rejected, never joined')
    args=parser.parse_args()
    if args.output.exists() or args.fixture.exists():
        raise ValueError('Preserve the previous audit/fixture; choose fresh paths')
    result=audit(args.audit_prefix)
    args.output.write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
    fixture={'evidence':'E-109; independently retained APK-profile server checkpoints; ordinary game UI only',
             'rules_id':APK_RULES_ID,'checkpoints':[
                 {key:row[key] for key in ('action','before_sha256','server_sha256','before','after','source_steps')}
                 for row in result['records']]}
    args.fixture.write_text(json.dumps(fixture,indent=2)+'\n',encoding='utf-8')
    print(json.dumps({key:result[key] for key in ('status','placements','score','real_goal_reached')}))


if __name__=='__main__':main()
