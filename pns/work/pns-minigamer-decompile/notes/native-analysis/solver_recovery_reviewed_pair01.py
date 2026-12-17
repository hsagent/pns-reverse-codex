"""Two already visually reviewed cards from the same current queue; no retries.

The initial screenshot/DTO shows green23 left and mixed purple21 middle.
After23 the only remaining card21 compacts to the calibrated left slot.
Every action still has its own full-buffer replay, UI guards and independent
server verification. A changed selected action stops this fixed review batch.
"""
import hashlib
import json
from pathlib import Path
import subprocess
import sys

HERE=Path(__file__).resolve().parent


def run(args):
    return subprocess.check_output([sys.executable,'-B',*map(str,args)],cwd=HERE,
                                   timeout=95).decode('utf-8')


def main():
    before=HERE/'solver-recovery-round2-adb22-to12-20261126-server.json'
    previous=HERE/'round2-20261126-full-buffer-plan20.json'
    completed=(22,12)
    latest=json.loads((HERE.parent/'block-stacker-live-checkpoint.json').read_text())
    if latest['server_sha256']!=hashlib.sha256(before.read_bytes()).hexdigest():
        raise ValueError('Reviewed pair no longer starts at the current checkpoint')
    for card,cell,number in ((23,16,1),(21,15,2)):
        plan=HERE/f'solver-recovery-20261126-review-pair01-plan{number}.json'
        if plan.exists():
            raise ValueError('Preserve previous plan; never restart this batch')
        run(['plan_guarded_stacker.py','--before',before,'--output',plan,
             '--full-buffer','--known-burns',2,'--recheck-exposed-donors',
             '--prepare-ceiling',0,'--beam',128,'--max-nodes',200000,
             '--ceiling',299,'--rank','space','--previous-plan',previous,
             '--completed-action',*completed])
        candidate=json.loads(plan.read_text())
        if not candidate['selected_plan'] or candidate['selected_plan'][0]['action']!=[card,cell]:
            raise ValueError('New plan differs from the visually reviewed pair; no further input')
        prefix=HERE/f'solver-recovery-round2-adb{card}-to{cell}-20261126'
        run(['adb_stacker_step.py','--before',before,'--card',card,'--cell',cell,
             '--source',108,542,'--prefix',prefix,'--known-burns',2,
             '--recheck-exposed-donors','--full-buffer-plan',plan])
        audit=json.loads(prefix.with_name(prefix.name+'-audit.json').read_text())
        if audit['status']!='full_server_endpoint_confirmed':
            raise ValueError('Independent endpoint not confirmed; no further input')
        print(json.dumps({'action':[card,cell],'score':audit['expected_score'],
                          'status':audit['status']}),flush=True)
        before=prefix.with_name(prefix.name+'-server.json')
        previous,completed=plan,(card,cell)


if __name__=='__main__':
    main()
