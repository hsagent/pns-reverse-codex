"""One guarded goal-reaching swipe, then screenshots for independent review.

The ordinary step helper intentionally rejects a score>=600: its entry/exit
refresh assumes an unfinished level. This separate terminal path never taps
menus, rewards or another level, and never declares a win from a prediction.
"""
import argparse
import colorsys
from dataclasses import asdict
import hashlib
import json
from pathlib import Path
import time

from adb_stacker_step import HERE, SERIAL, adb, cell_targets, focused, screen
from pns_minigamer.core.block_stacker import normalize_snapshot
from pns_minigamer.core.block_stacker_plan_guard import validate_apk_plan


def digest(data):
    return hashlib.sha256(data).hexdigest()


def validate_finish(before, plan, source_sha256, action):
    check=validate_apk_plan(before,plan,source_sha256=source_sha256,action=action)
    result=check.first_result
    if (before.score>=600 or result.snapshot.score<600
            or not check.summary()['goal_reached'] or len(plan['selected_plan'])!=1):
        raise ValueError('Terminal path requires exactly the next goal-reaching placement')
    return check


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--before',type=Path,required=True)
    parser.add_argument('--plan',type=Path,required=True)
    parser.add_argument('--card',type=int,required=True)
    parser.add_argument('--cell',type=int,required=True)
    parser.add_argument('--reviewed-ids',type=int,nargs='+',required=True)
    parser.add_argument('--reviewed-screen',type=Path,required=True)
    parser.add_argument('--prefix',type=Path,required=True)
    parser.add_argument('--stop-file',type=Path)
    args=parser.parse_args()
    prefix=args.prefix.resolve()
    if list(prefix.parent.glob(prefix.name+'-*')):
        raise ValueError('Preserve terminal evidence; never retry input implicitly')
    if args.stop_file is not None and args.stop_file.exists():
        raise ValueError('Explicit stop requested; no input sent')
    raw=args.before.read_bytes();before=normalize_snapshot(json.loads(raw))
    plan_raw=args.plan.read_bytes();plan=json.loads(plan_raw)
    check=validate_finish(before,plan,digest(raw),(args.card,args.cell))
    result=check.first_result
    if args.reviewed_ids!=[c.card_id for c in before.waits] or not 1<=len(before.waits)<=3:
        raise ValueError('Review must name the exact visible queue in order')
    card=next(c for c in before.waits if c.card_id==args.card)
    if sum(c.layers[-1].colour==card.layers[-1].colour for c in before.waits)!=1:
        raise ValueError('Ambiguous terminal source requires individual review first')
    reviewed_sha=digest(args.reviewed_screen.read_bytes())
    source=((108,200,291)[args.reviewed_ids.index(args.card)],542)
    target,release,calibration_sha=cell_targets(args.cell,before.cells)
    def output(suffix):return prefix.with_name(prefix.name+'-'+suffix)
    focused()
    current=screen(output('before.png'))
    if current.size!=(400,650):raise ValueError('Screenshot calibration changed')
    hues={1:0,2:25,3:55,4:115,5:180,6:225,7:270,8:300}
    sx,sy=source;matched=0
    for red,green,blue in current.crop((sx-20,sy-20,sx+20,sy+20)).get_flattened_data():
        hue,saturation,value=colorsys.rgb_to_hsv(red/255,green/255,blue/255)
        distance=abs(hue*360-hues[card.layers[-1].colour])
        if min(distance,360-distance)<24 and saturation>.45 and value>.28:matched+=1
    if matched/1600<.35:raise ValueError('Reviewed terminal source colour changed')
    pixel=current.getpixel(target)
    if min(pixel)<150 or max(pixel)-min(pixel)>14:
        raise ValueError('Terminal target is not an empty neutral hex')
    output('expected-model.json').write_text(
        json.dumps(result.snapshot.to_dict(),indent=2)+'\n',encoding='utf-8')
    command=['shell','input','swipe',*map(str,source),*map(str,release),'600']
    audit={'status':'prepared_no_input','rules_profile':'huawei-apk',
           'apk_rules_id':result.rules_id,'action':[args.card,args.cell],
           'before':str(args.before.resolve()),'before_sha256':digest(raw),
           'plan':str(args.plan.resolve()),'plan_sha256':digest(plan_raw),
           'full_buffer_check':check.summary(),'reviewed_ids':args.reviewed_ids,
           'reviewed_screen':str(args.reviewed_screen.resolve()),
           'reviewed_screen_sha256':reviewed_sha,'serial':SERIAL,'size':[400,650],
           'target_centre':target,'release_point':release,'board_calibration_sha256':calibration_sha,
           'source_layers_bottom_to_top':[asdict(layer) for layer in card.layers],
           'command':command,'expected_score':result.snapshot.score,
           'source_steps':result.source_steps,'goal':600,'win_confirmed':False,
           'full_server_endpoint_confirmed':False,'screenshots':[]}
    def save():output('audit.json').write_text(json.dumps(audit,indent=2)+'\n',encoding='utf-8')
    save()
    focused()
    if args.stop_file is not None and args.stop_file.exists():
        audit['status']='cancelled_before_input';save()
        raise ValueError('Explicit stop requested; no input sent')
    # Persist uncertainty BEFORE crossing the native input boundary. A timeout
    # after Android accepted the swipe must never become permission to repeat it.
    audit['status']='input_may_have_been_sent';save()
    try:
        adb(*command)
        audit['status']='input_sent_visual_verification_pending';save()
        for number,delay in enumerate((4,6),1):
            time.sleep(delay)
            path=output(f'after-{number:02d}.png')
            screen(path)
            audit['screenshots'].append({'path':path.name,'sha256':digest(path.read_bytes())})
            save()
    except Exception as exc:
        audit['error_type']=type(exc).__name__;save()
        raise
    print(json.dumps({'status':audit['status'],'action':audit['action'],
                      'expected_score':audit['expected_score'],
                      'win_confirmed':False,'audit':str(output('audit.json'))}),flush=True)


if __name__=='__main__':main()
