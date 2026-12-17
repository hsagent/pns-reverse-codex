"""One disclosed, model-checked placement on the calibrated LDPlayer instance.

Case tool, not a general bot. Requires a visually reviewed source coordinate.
Stops on any UI guard or independent full server checkpoint mismatch.
"""
import argparse
import colorsys
from dataclasses import asdict
import hashlib
import io
import json
import os
from pathlib import Path
import subprocess
import sys
import time

from PIL import Image, ImageChops

ROOT = Path(__file__).resolve().parents[4] / 'reconstructed'
sys.path.insert(0, str(ROOT))
from pns_minigamer.core.block_stacker import normalize_snapshot, valid_placements
from pns_minigamer.core.block_stacker_checkpoint import compare_checkpoint
from pns_minigamer.core.block_stacker_score import ScoreConfig
from pns_minigamer.core.block_stacker_solver import BurnStep, simulate_placement
from pns_minigamer.core.block_stacker_input_geometry import hit_cells_for_release

from case_machine import device_serial, tool_path

SERIAL = device_serial()
HERE = Path(__file__).resolve().parent


def adb(*args):
    return subprocess.check_output([tool_path('adb'), '-s', SERIAL, *map(str, args)], timeout=15)


def focused():
    focus = adb('shell', 'dumpsys', 'window').decode(errors='replace')
    current = next(line for line in focus.splitlines() if 'mCurrentFocus=' in line)
    if 'com.global.ztmslg.huawei/' not in current:
        raise ValueError('Unexpected foreground package')
    if adb('shell', 'wm', 'size').decode().strip() != 'Physical size: 400x650':
        raise ValueError('Screen calibration changed')


def screen(path):
    data = adb('exec-out', 'screencap', '-p')
    path.write_bytes(data)
    return Image.open(io.BytesIO(data)).convert('RGB')


def tap(x, y):
    focused()
    adb('shell', 'input', 'tap', x, y)
    time.sleep(1.5)


def button_guard(current, template, box):
    reference = Image.open(HERE / template).convert('RGB').crop(box)
    diff = ImageChops.difference(current.crop(box), reference)
    pixels = list(diff.get_flattened_data())
    if sum(max(pixel) <= 25 for pixel in pixels) / len(pixels) < .94:
        raise ValueError('Expected UI button not visible: ' + template)


def cell_targets(cell_id, cells):
    """Separate the reviewed neutral hex centre from the drag-release point."""
    q,row=divmod(cell_id-1,7)
    calibration=HERE/'stacker-board.local.json'
    if not calibration.exists():
        point=(73+60*q,156+60*row-30*(q%2))
        return point,point,None
    raw=calibration.read_bytes();data=json.loads(raw)
    keys={'size','cells','origin','column_step','row_step','odd_column_offset','release_offset'}
    if (not isinstance(data,dict) or set(data)!=keys or data['size']!=[400,650]
            or data['cells']!=sorted(cells) or cell_id not in cells):
        raise ValueError('Board calibration does not match the actual field')
    for name,length in (('origin',2),('release_offset',2)):
        if (not isinstance(data[name],list) or len(data[name])!=length
                or any(type(n) is not int for n in data[name])):
            raise ValueError('Invalid board calibration coordinates')
    if (any(type(data[k]) is not int for k in ('column_step','row_step','odd_column_offset'))
            or not 40<=data['column_step']<=80 or not 40<=data['row_step']<=80
            or not -40<=data['odd_column_offset']<=0
            or any(abs(n)>40 for n in data['release_offset'])):
        raise ValueError('Invalid board calibration scale or release offset')
    centre=(data['origin'][0]+q*data['column_step'],
            data['origin'][1]+row*data['row_step']+(q%2)*data['odd_column_offset'])
    release=tuple(a+b for a,b in zip(centre,data['release_offset']))
    if any(not 10<=p[0]<390 or not 80<=p[1]<480 for p in (centre,release)):
        raise ValueError('Calibrated target is outside the reviewed board')
    return centre,release,hashlib.sha256(raw).hexdigest()


def main():
    p = argparse.ArgumentParser()
    p.add_argument('--before', type=Path, required=True)
    p.add_argument('--card', type=int, required=True)
    p.add_argument('--cell', type=int, required=True)
    p.add_argument('--source', type=int, nargs=2, required=True)
    p.add_argument('--prefix', type=Path, required=True)
    p.add_argument('--stop-file',type=Path,
                   help='Optional explicit pause marker; checked before input, never aborts verification')
    p.add_argument('--rules-profile',choices=('native','huawei-apk'),default='native',
                   help='APK profile requires a SHA-linked complete APK plan, not raised native limits')
    p.add_argument('--allow-inert-score-unlocks', action='store_true')
    p.add_argument('--known-burns', type=int, choices=(1, 2), default=1,
                   help='At most two burns: only the first combo bonus6 is verified')
    p.add_argument('--recheck-exposed-donors', action='store_true',
                   help='Explicit live107 recheck profile; native default is preserved')
    p.add_argument('--full-buffer-plan', type=Path,
                   help='Replay the matching whole-buffer plan before this one placement')
    p.add_argument('--release-point', type=int, nargs=2, metavar=('X', 'Y'),
                   help='Use a reviewed visible point that the source hit-test maps uniquely to the selected cell')
    args = p.parse_args()
    args.prefix = args.prefix.resolve()
    if args.stop_file is not None and args.stop_file.exists():
        raise ValueError('Explicit stop requested; no input sent')
    if list(args.prefix.parent.glob(args.prefix.name + '-*')):
        raise ValueError('Evidence prefix already exists; never repeat input implicitly')
    before_data = args.before.read_bytes()
    before = normalize_snapshot(json.loads(before_data))
    buffer_check = None
    buffer_plan_reference = buffer_plan_sha256 = None
    apk_check = None
    if args.rules_profile == 'huawei-apk':
        if (not args.full_buffer_plan or args.allow_inert_score_unlocks
                or args.recheck_exposed_donors or args.known_burns != 1):
            raise ValueError('APK profile needs a whole APK plan and no native-policy switches')
        from pns_minigamer.core.block_stacker_plan_guard import validate_apk_plan
        plan_data = args.full_buffer_plan.read_bytes()
        apk_check = validate_apk_plan(before,json.loads(plan_data),
            source_sha256=hashlib.sha256(before_data).hexdigest(),action=(args.card,args.cell))
        result = apk_check.first_result
        if result.snapshot.score >= 600:
            raise ValueError('Level-win UI needs a separate verified capture path; no input sent')
        buffer_check = apk_check.summary()
        continuation_check = {'status':'whole_known_buffer_replayed_under_apk_profile',**buffer_check}
    else:
        result = simulate_placement(before, args.card, args.cell,
                                score_config=ScoreConfig(1, 1, ((1, 6),)),
                                allow_inert_score_unlocks=args.allow_inert_score_unlocks,
                                recheck_exposed_donors=args.recheck_exposed_donors)
        ceiling = 450 if args.allow_inert_score_unlocks else 300
        if args.cell not in valid_placements(before) or result.snapshot.score >= ceiling:
            raise ValueError('Unsupported target/unlock')
        if sum(isinstance(step, BurnStep) for step in result.steps) > args.known_burns:
            raise ValueError('Burn count exceeds the explicitly selected verified score profile')
        from plan_guarded_stacker import guard_move_continuation
        continuation_check = guard_move_continuation(result.snapshot,
            known_burns=args.known_burns, ceiling=ceiling - 1,
            recheck_exposed_donors=args.recheck_exposed_donors)
    if args.full_buffer_plan:
        if args.rules_profile=='native':
            plan_data = args.full_buffer_plan.read_bytes()
        buffer_plan_sha256 = hashlib.sha256(plan_data).hexdigest()
        plan_path = args.full_buffer_plan.resolve()
        buffer_plan_reference = (plan_path.relative_to(HERE.parent).as_posix()
                                 if plan_path.is_relative_to(HERE.parent) else str(plan_path))
        if args.rules_profile == 'native':
            from plan_guarded_stacker import validate_full_buffer_plan
            buffer_check = validate_full_buffer_plan(before,
                json.loads(plan_data),
                action=(args.card, args.cell), source_sha256=hashlib.sha256(before_data).hexdigest(),
                known_burns=args.known_burns, ceiling=ceiling-1,
                recheck_exposed_donors=args.recheck_exposed_donors)
    card = next(card for card in before.waits if card.card_id == args.card)
    target,release,calibration_sha=cell_targets(args.cell,before.cells)
    hit_details = None
    if args.release_point is not None:
        release = tuple(args.release_point)
        eligible = valid_placements(before)
        centres = {cell_id: cell_targets(cell_id, before.cells)[0] for cell_id in eligible}
        screen_height = 650
        ratio = screen_height / 1136
        hits = hit_cells_for_release(release, centres, screen_height=screen_height,
                                     offset_y=45 * ratio, check_distance=50 * ratio)
        if hits != (args.cell,):
            raise ValueError('Release point does not hit only the reviewed target under source geometry')
        if any(not 10 <= value < limit for value, limit in zip(release, (400, 650))):
            raise ValueError('Reviewed release point is outside the calibrated screen')
        hit_details = {'eligible_hits': list(hits), 'eligible_cells': list(eligible),
                       'source_offset_y': 45 * ratio,
                       'source_check_distance': 50 * ratio}
    def output(suffix):
        return args.prefix.with_name(args.prefix.name + '-' + suffix)
    expected = output('expected.json')
    expected.write_text(json.dumps(result.snapshot.to_dict(), indent=2) + '\n', encoding='utf-8')
    focused()
    image = screen(output('before.png'))
    hues = {1: 0, 2: 25, 3: 55, 4: 115, 5: 180, 6: 225, 7: 270, 8: 300}
    sx, sy = args.source
    samples = image.crop((sx-20,sy-20,sx+20,sy+20)).get_flattened_data()
    matches = 0
    for red,green,blue in samples:
        hue,saturation,value = colorsys.rgb_to_hsv(red/255,green/255,blue/255)
        distance = abs(hue*360-hues[card.layers[-1].colour])
        if min(distance,360-distance) < 24 and saturation > .45 and value > .28:
            matches += 1
    if matches / 1600 < .35:
        raise ValueError('Reviewed source no longer contains the expected card colour')
    pixel = image.getpixel(target)
    neutral_target = min(pixel) >= 150 and max(pixel) - min(pixel) <= 14
    release_pixel = image.getpixel(release)
    neutral_release = min(release_pixel) >= 150 and max(release_pixel) - min(release_pixel) <= 14
    if not neutral_target and (hit_details is None or not neutral_release):
        raise ValueError('Target is covered and no source-validated neutral release point was supplied')
    if hit_details is not None and not neutral_release:
        raise ValueError('Source-validated release point is not on a visible neutral board patch')
    command = ['shell', 'input', 'swipe', *map(str, args.source), *map(str, release), '600']
    audit = {'status': 'prepared', 'action': [args.card, args.cell],
             'before_sha256': hashlib.sha256(before_data).hexdigest(),
             'source_layers_bottom_to_top': [asdict(layer) for layer in card.layers],
             'serial': SERIAL, 'size': [400, 650], 'command': command,
             'target_centre':target,'release_point':release,'board_calibration_sha256':calibration_sha,
             'target_pixel':pixel,'release_pixel':release_pixel,
             'release_hit_test':hit_details,
             'expected_score': result.snapshot.score,
             'rules_profile':args.rules_profile,
             'allow_inert_score_unlocks': args.allow_inert_score_unlocks,
             'known_burns': args.known_burns if args.rules_profile=='native' else None,
             'recheck_exposed_donors': args.recheck_exposed_donors,
             'continuation_check': continuation_check,
             'full_buffer_check': buffer_check,
             'full_buffer_plan': buffer_plan_reference,
             'full_buffer_plan_sha256': buffer_plan_sha256,
             'steps': [{'type': type(step).__name__, **asdict(step)} for step in result.steps]}
    if apk_check is not None:
        audit['apk_rules_id'] = result.rules_id
        audit['source_steps'] = result.source_steps
        audit['unlock_events'] = [asdict(event) for event in result.unlock_events]
    def save():
        output('audit.json').write_text(json.dumps(audit, indent=2) + '\n', encoding='utf-8')
    save()
    if args.stop_file is not None and args.stop_file.exists():
        audit['status']='cancelled_before_input';save()
        raise ValueError('Explicit stop requested; no input sent')
    audit['status']='input_may_have_been_sent';save()
    adb(*command)  # Exactly once; no retries after the input boundary.
    audit['status'] = 'input_sent'; save()
    time.sleep(4)
    screen(output('after.png'))
    try:
        from refresh_stacker import refresh
        observed, comparison = refresh(args.prefix, result.snapshot)
        observed_data = output('server.json').read_bytes()
        audit['comparison'] = asdict(comparison)
        audit['server_sha256'] = hashlib.sha256(observed_data).hexdigest()
        if not comparison.matches_known_state:
            audit['status'] = 'server_mismatch'; save()
            raise ValueError('Full endpoint differs from model; stop')
        audit['status'] = 'full_server_endpoint_confirmed'; save()
        print(json.dumps(audit), flush=True)
    except Exception as exc:
        audit['status'] = 'input_sent_verification_failed'
        audit['error_type'] = type(exc).__name__
        save()
        raise
    # A compact continuation pointer; immutable per-action evidence remains
    # authoritative. Write only after the independent comparison succeeded.
    latest = HERE.parent / 'block-stacker-live-checkpoint.json'
    def evidence_reference(path):
        path=path.resolve()
        return (path.relative_to(HERE.parent).as_posix()
                if path.is_relative_to(HERE.parent) else str(path))
    metadata = {'status': 'full_server_endpoint_confirmed',
                'action': audit['action'], 'score': observed.score,
                'cards': len(observed.cards),
                'wait_ids': [card.card_id for card in observed.waits],
                'server': evidence_reference(output('server.json')),
                'audit': evidence_reference(output('audit.json')),
                'server_sha256': audit['server_sha256'], 'goal': 600}
    metadata['recheck_exposed_donors'] = args.recheck_exposed_donors
    metadata['rules_profile'] = args.rules_profile
    if apk_check is not None:
        metadata['apk_rules_id'] = result.rules_id
        metadata['apk_rules_live_activated'] = True
    previous = json.loads(latest.read_text(encoding='utf-8')) if latest.exists() else {}
    if previous.get('round_id'):
        metadata['round_id'] = previous['round_id']
    if buffer_check:
        metadata['full_buffer_check'] = buffer_check
        metadata['full_buffer_plan'] = buffer_plan_reference
        metadata['full_buffer_plan_sha256'] = buffer_plan_sha256
    temporary = latest.with_suffix('.tmp')
    temporary.write_text(json.dumps(metadata, indent=2) + '\n', encoding='utf-8')
    temporary.replace(latest)


if __name__ == '__main__':
    main()
