"""Reproduce APK-derived config facts and full known-buffer plans, offline.

Inputs are sanitized snapshots and authorized, ignored TextAsset files.
No Lua execution, ADB, packet capture, package installation or network access.
"""
from dataclasses import asdict
import hashlib
import json
from pathlib import Path
import re
import sys

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parents[3]/'reconstructed'))
from pns_minigamer.core.block_stacker import normalize_snapshot, valid_placements
from pns_minigamer.core.block_stacker_apk_rules import APK_RULES_ID, APK_SCORE_CONFIG, simulate_apk_placement
from pns_minigamer.core.block_stacker_checkpoint import compare_checkpoint
from pns_minigamer.core.block_stacker_full_buffer import FullBufferLimits, search_full_buffer


def load(path):
    return json.loads(path.read_text(encoding='utf-8-sig'))


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def numeric_fields(text):
    matches=list(re.finditer(r'\["([A-Za-z][A-Za-z0-9_]*)"\]=(-?\d+)',text))
    if ','.join(m.group() for m in matches)!=text or len({m[1] for m in matches})!=len(matches):
        raise ValueError('Expected a flat numeric data table, not executable syntax')
    return {m[1]:int(m[2]) for m in matches}


def series_table(text):
    match=re.search(r'local CardMasterSeriesDispel\s*=\s*\{(.*?)\}\s*local __default_values\s*=\s*\{([^{}]*)\}',text,re.S)
    if match is None:
        raise ValueError('Expected series data and explicit defaults')
    entries=list(re.finditer(r'\["(\d+)"\]=\{([^{}]*)\}',match[1]))
    if ','.join(m.group() for m in entries)!=match[1]:
        raise ValueError('Unexpected series table syntax')
    defaults=numeric_fields(match[2])
    result={}
    for entry in entries:
        identity=int(entry[1]);row=defaults|numeric_fields(entry[2])
        if identity in result or row['id']!=identity or set(row)!={'id','minNum','maxNum','score'}:
            raise ValueError('Unexpected series row')
        result[identity]=row
    return tuple(result[k] for k in sorted(result))


def main():
    target=HERE.parent/'block-stacker-apk-recovery-20261126.json'
    if target.exists():
        raise ValueError('Preserve the earlier recovery audit')
    resources=HERE.parents[1]/'artifacts/android-static-20261126/cardmaster-text'
    manifest=load(resources/'manifest.json')
    assets={}
    for row in manifest['assets']:
        path=resources/row['file']
        if digest(path)!=row['decoded_sha256']:
            raise ValueError('Decoded source identity mismatch')
        assets[row['name']]=(path.read_text(encoding='utf-8'),row)
    table=series_table(assets['CardMasterSeriesDispel'][0])
    if tuple((row['id'],row['score']) for row in table)!=APK_SCORE_CONFIG.combo_scores:
        raise ValueError('APK profile differs from decoded numeric table')
    game=assets['CardMasterGame'][0]
    for field,expected in (('dispelScore',1),('startCombo',1)):
        if re.findall(r'\["'+field+r'"\]=(-?\d+)',game)!=[str(expected)]:
            raise ValueError('Game config has an unreviewed override')

    old=load(HERE.parent/'block-stacker-round2-20261126-first18-verified.json')
    baseline=HERE/'round2-20261126-baseline-server.json'
    if digest(baseline)!=old['baseline_sha256']:
        raise ValueError('Baseline identity mismatch')
    state=normalize_snapshot(load(baseline));before_sha=digest(baseline)
    records=[]
    rows=list(old['records'])
    for stem in ('solver-recovery-round2-adb22-to12-20261126',
                 'solver-recovery-round2-adb23-to16-20261126',
                 'solver-recovery-round2-adb21-to15-20261126'):
        audit=load(HERE/(stem+'-audit.json'))
        rows.append({'action':audit['action'],'server':stem+'-server.json',
                     'before_sha256':audit['before_sha256'],
                     'server_sha256':digest(HERE/(stem+'-server.json'))})
    for row in rows:
        path=HERE/row['server']
        if row['before_sha256']!=before_sha or digest(path)!=row['server_sha256']:
            raise ValueError('Actual endpoint chain identity mismatch')
        result=simulate_apk_placement(state,*row['action'])
        actual=normalize_snapshot(load(path))
        comparison=compare_checkpoint(result.snapshot,actual)
        if not comparison.matches_known_state:
            raise ValueError('APK rules disagree with actual endpoint')
        records.append({'action':row['action'],'score':actual.score,
                        'server_sha256':row['server_sha256'],
                        'source_steps':result.source_steps,
                        'new_preview_groups':comparison.new_preview_groups})
        state=actual;before_sha=row['server_sha256']

    result=search_full_buffer(state,limits=FullBufferLimits(128,200_000,45))
    selected=list(result.moves);terminal=result.snapshot;origin='new_bounded_search'
    previous=load(HERE/'solver-recovery-20261126-review-pair01-plan2.json')
    if previous['selected_plan'][0]['action']!=[21,15]:
        raise ValueError('Previous route is not linked to the last action')
    retained=[];replayed=state
    for move in previous['selected_plan'][1:]:
        replay=simulate_apk_placement(replayed,*move['action'])
        if not compare_checkpoint(replay.snapshot,normalize_snapshot(move['expected'])).matches_known_state:
            raise ValueError('Previous route disagrees with APK source profile')
        retained.append({'action':move['action'],'score':replay.snapshot.score,
                         'source_steps':replay.source_steps,'expected':replay.snapshot.to_dict()})
        replayed=replay.snapshot
    complete=not replayed.waits and not replayed.refreshs and valid_placements(replayed)
    def rank(snapshot):
        return (snapshot.score-18*len(snapshot.cards)-3*sum(len(c.layers) for c in snapshot.cards),snapshot.score)
    if complete and (not selected or rank(replayed)>rank(terminal)):
        selected=retained;terminal=replayed;origin='previous_suffix_fully_replayed_under_apk_rules'
    else:
        selected=[];replayed=state
        for move in result.moves:
            replay=simulate_apk_placement(replayed,move.card_id,move.cell_id)
            selected.append({'action':[move.card_id,move.cell_id],'score':replay.snapshot.score,
                             'source_steps':replay.source_steps,'expected':replay.snapshot.to_dict()})
            replayed=replay.snapshot
        if replayed!=terminal:
            raise ValueError('Selected APK plan did not replay')
    output={'status':'offline_apk_source_profile_replayed_not_live_activated',
        'rules_id':APK_RULES_ID,'series_table':table,'dispelScore':1,'startCombo':1,
        'source_identities':{name:row for name,(_,row) in assets.items()},
        'actual_endpoint_count':len(records),'records':records,'current_score':state.score,
        'current_source_sha256':before_sha,'known_buffer_cards':result.known_buffer_cards,
        'search':{'visited_nodes':result.visited_nodes,'stop_reason':result.stop_reason,
                  'beam_pruned':result.beam_pruned,'unsupported':result.unsupported},
        'selected_plan':selected,'selected_origin':origin,'terminal_score':terminal.score,
        'full_buffer_consumed':not terminal.waits and not terminal.refreshs,
        'terminal_free_cells':len(valid_placements(terminal)),
        'goal':600,'goal_reached_in_model':terminal.score>=600,
        'live_profile_activated':False,'new_profile_game_input_sent':False,
        'unknown_future_predicted':False}
    target.write_text(json.dumps(output,indent=2)+'\n',encoding='utf-8')
    print(json.dumps({key:output[key] for key in ('status','actual_endpoint_count','current_score',
        'known_buffer_cards','search','selected_origin','terminal_score','terminal_free_cells',
        'full_buffer_consumed','goal_reached_in_model')}))


if __name__=='__main__':
    main()
