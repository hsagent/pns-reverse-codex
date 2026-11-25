"""Bounded offline probe search; no ADB/capture or executable sample loading."""
from dataclasses import asdict
import hashlib
import json
from pathlib import Path
import sys
import time

ROOT = Path(__file__).resolve().parents[4] / 'reconstructed'
sys.path.insert(0,str(ROOT))
from pns_minigamer.core.block_stacker import normalize_snapshot,valid_placements
from pns_minigamer.core.block_stacker_solver import simulate_placement,BurnStep,UnsupportedSimulationError
from pns_minigamer.core.block_stacker_score import ScoreConfig

notes=Path(__file__).resolve().parents[1]
source=notes/'block-stacker-confirmed243-adb-server.json'
initial=normalize_snapshot(json.loads(source.read_text(encoding='utf-8')))
frontier=[(initial,[])]
best=(initial,[])
seen={initial}
nodes=0
found=None
errors={}
deadline=time.monotonic()+35
depth=0
for depth in range(1,13):
    candidates=[]
    for state,path in frontier:
        for card in state.waits:
            for cell in valid_placements(state):
                if nodes>=40000 or time.monotonic()>=deadline:
                    break
                nodes+=1
                try:
                    result=simulate_placement(state,card.card_id,cell,score_config=ScoreConfig(1,1,((1,6),)))
                except UnsupportedSimulationError as e:
                    errors[str(e)]=errors.get(str(e),0)+1
                    continue
                burns=[s for s in result.steps if isinstance(s,BurnStep)]
                move={'action':[card.card_id,cell],'score_with_incomplete_table':result.snapshot.score,
                      'steps':[{'type':type(s).__name__,**asdict(s)}for s in result.steps]}
                if len(burns)>=3:
                    found={'preparations':path,'probe':move,'burn_count':len(burns),
                           'base_score':sum(s.count for s in burns),
                           'score_after_is_unknown':True,
                           'warning':'Incomplete live bonus table;clamped config output is not an exact prediction. Score unlock could invalidate scheduling.'}
                    break
                if len(burns)>1:  # Only fully known single burns in preparations.
                    continue
                newpath=path+[move]
                if (result.snapshot.score,-len(result.snapshot.cards))>(best[0].score,-len(best[0].cards)):
                    best=result.snapshot,newpath
                if result.snapshot not in seen:
                    seen.add(result.snapshot)
                    candidates.append((result.snapshot,newpath))
            if found or nodes>=40000 or time.monotonic()>=deadline:
                break
        if found or nodes>=40000 or time.monotonic()>=deadline:
            break
    if found or nodes>=40000 or time.monotonic()>=deadline or not candidates:
        break
    candidates.sort(key=lambda item:(item[0].score,-len(item[0].cards)),reverse=True)
    frontier=candidates[:96]
output={'status':'offline_search_only_no_game_input','source_sha256':hashlib.sha256(source.read_bytes()).hexdigest(),
        'limits':{'depth':12,'beam':96,'nodes':40000,'seconds':35},'visited_nodes':nodes,'depth':depth,
        'probe':found,'best_supported_score':best[0].score,'best_supported_plan':best[1],
        'unsupported':errors,'optimality_claim':False}
target=notes/'block-stacker243-combo-probe-search.json'
if target.exists():
    raise ValueError('Preserve earlier search')
target.write_text(json.dumps(output,indent=2)+'\n',encoding='utf-8')
print(json.dumps({k:output[k]for k in ('status','visited_nodes','depth','probe','best_supported_score')}))
