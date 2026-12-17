"""At most one visually reviewed queue, with full verification after each card.

Uses the existing guarded APK-profile step tool, never direct game input.
Stops before any unseen refill, ambiguous top colours or incomplete route.
There is no retry after a child error and no automatic restart or booster.
"""
import argparse
from dataclasses import asdict
import hashlib
import json
from pathlib import Path
import subprocess
import sys

HERE=Path(__file__).resolve().parent
NOTES=HERE.parent
sys.path.insert(0,str(HERE.parents[3]/'reconstructed'))
from pns_minigamer.core.block_stacker import normalize_snapshot
from pns_minigamer.core.block_stacker_plan_guard import validate_apk_plan
from pns_minigamer.plan_block_stacker import plan_file


def digest(path):return hashlib.sha256(path.read_bytes()).hexdigest()
def load(path):return json.loads(path.read_bytes())


def reviewed_source(current,reviewed,card_id):
    ids=[c.card_id for c in current.waits]
    if (not 1<=len(ids)<=3 or len(set(ids))!=len(ids)
            or not set(ids)<=set(reviewed) or card_id not in ids):
        raise ValueError('Current queue is outside the explicitly reviewed cards')
    for card in current.waits:
        if card.layers!=reviewed[card.card_id].layers:
            raise ValueError('Reviewed card layers changed')
    if len({c.layers[-1].colour for c in current.waits})!=len(ids):
        raise ValueError('Duplicate top colours require individual visual review')
    return (108,200,291)[ids.index(card_id)],542


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--before',type=Path,required=True)
    parser.add_argument('--plan',type=Path,required=True)
    parser.add_argument('--reviewed-ids',nargs='+',type=int,required=True)
    parser.add_argument('--reviewed-screen',type=Path,required=True)
    parser.add_argument('--tag',required=True)
    args=parser.parse_args()
    import re
    if re.fullmatch(r'[a-z0-9-]{1,48}',args.tag) is None:
        raise ValueError('Invalid bounded evidence tag')
    before=args.before.resolve();plan=args.plan.resolve()
    state=normalize_snapshot(load(before))
    if args.reviewed_ids!=[c.card_id for c in state.waits] or not 1<=len(state.waits)<=3:
        raise ValueError('Review must name this exact visible queue in order')
    reviewed={c.card_id:c for c in state.waits}
    reviewed_source(state,reviewed,args.reviewed_ids[0])
    report=NOTES/f'{args.tag}-reviewed-queue.json'
    stop_file=NOTES/f'{args.tag}-stop-requested'
    if report.exists():raise ValueError('Preserve the earlier queue execution; no implicit retry')
    log={'status':'prepared','reviewed_ids':args.reviewed_ids,'stop_file':str(stop_file),
         'reviewed_screen':args.reviewed_screen.name,'reviewed_screen_sha256':digest(args.reviewed_screen),
         'initial_source_sha256':digest(before),'completed':[]}
    def save():report.write_text(json.dumps(log,indent=2)+'\n',encoding='utf-8')
    save()
    for number in range(len(reviewed)):
        if stop_file.exists():
            log.update(status='paused_by_explicit_stop');save();return
        state=normalize_snapshot(load(before));candidate=load(plan)
        action=tuple(candidate['selected_plan'][0]['action'])
        check=validate_apk_plan(state,candidate,source_sha256=digest(before),action=action)
        source=reviewed_source(state,reviewed,action[0])
        prefix=HERE/f'apk-live-{args.tag}-c{action[0]}-to{action[1]}'
        print(json.dumps({'status':'starting_one_guarded_card','action':action,
                          'expected_score':check.first_result.snapshot.score,
                          'full_buffer_cards':check.known_buffer_cards}),flush=True)
        log.update(status='running',next_action=list(action));save()
        child=subprocess.run([sys.executable,'-B',str(HERE/'adb_stacker_step.py'),
            '--rules-profile','huawei-apk','--before',str(before),
            '--card',str(action[0]),'--cell',str(action[1]),'--source',*map(str,source),
            '--prefix',str(prefix),'--full-buffer-plan',str(plan),'--stop-file',str(stop_file)],cwd=HERE,
            stdout=subprocess.DEVNULL,stderr=subprocess.PIPE,timeout=180)
        audit_path=prefix.with_name(prefix.name+'-audit.json')
        if child.returncode:
            last_line=child.stderr.decode(errors='replace').strip().splitlines()
            error_type=last_line[-1].split(':',1)[0] if last_line else 'unavailable'
            if re.fullmatch(r'[A-Za-z_.]{1,96}',error_type) is None:error_type='unclassified'
            log.update(status='stopped_child_error',child_exit=child.returncode,
                       child_error_type=error_type,
                       audit=audit_path.name if audit_path.exists() else None);save()
            raise ValueError('Guarded child stopped; inspect its evidence before any more input')
        audit=load(audit_path);actual=prefix.with_name(prefix.name+'-server.json')
        if audit['status']!='full_server_endpoint_confirmed' or digest(actual)!=audit['server_sha256']:
            log.update(status='stopped_unverified_endpoint');save()
            raise ValueError('Independent result is not confirmed; no more input')
        log['completed'].append({'action':action,'score':load(actual)['score'],
            'server_sha256':digest(actual),'audit':audit_path.name});save()
        print(json.dumps({'status':'one_card_independently_confirmed',**log['completed'][-1]}),flush=True)
        if number+1<len(reviewed):
            next_plan=NOTES/f'{args.tag}-plan-{number+2:02d}.json'
            if next_plan.exists():raise ValueError('Preserve the prior continuation evidence')
            result=plan_file(actual,previous_plan=plan,previous_state=before,completed_action=action)
            if not result['selected_plan_available']:
                log.update(status='stopped_no_full_buffer_plan');save();return
            next_plan.write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
            before,plan=actual,next_plan
    log.update(status='reviewed_queue_finished',next_action=None);save()
    print(json.dumps({'status':log['status'],'placements':len(log['completed']),
                      'score':log['completed'][-1]['score']}),flush=True)


if __name__=='__main__':main()
