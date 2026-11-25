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


def main():
    p = argparse.ArgumentParser()
    p.add_argument('--before', type=Path, required=True)
    p.add_argument('--card', type=int, required=True)
    p.add_argument('--cell', type=int, required=True)
    p.add_argument('--source', type=int, nargs=2, required=True)
    p.add_argument('--prefix', type=Path, required=True)
    p.add_argument('--allow-inert-score-unlocks', action='store_true')
    args = p.parse_args()
    if list(args.prefix.parent.glob(args.prefix.name + '-*')):
        raise ValueError('Evidence prefix already exists; never repeat input implicitly')
    before_data = args.before.read_bytes()
    before = normalize_snapshot(json.loads(before_data))
    result = simulate_placement(before, args.card, args.cell,
                                score_config=ScoreConfig(1, 1, ((1, 6),)),
                                allow_inert_score_unlocks=args.allow_inert_score_unlocks)
    ceiling = 450 if args.allow_inert_score_unlocks else 300
    if args.cell not in valid_placements(before) or result.snapshot.score >= ceiling:
        raise ValueError('Unsupported target/unlock')
    if sum(isinstance(step, BurnStep) for step in result.steps) > 1:
        raise ValueError('This runner only permits zero/single-burn steps')
    card = next(card for card in before.waits if card.card_id == args.card)
    q, row = divmod(args.cell - 1, 7)
    target = (73 + 60 * q, 156 + 60 * row - 30 * (q % 2))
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
    if min(pixel) < 150 or max(pixel) - min(pixel) > 14:
        raise ValueError('Target is not a reviewed empty neutral hex')
    command = ['shell', 'input', 'swipe', *map(str, args.source), *map(str, target), '600']
    audit = {'status': 'prepared', 'action': [args.card, args.cell],
             'before_sha256': hashlib.sha256(before_data).hexdigest(),
             'source_layers_bottom_to_top': [asdict(layer) for layer in card.layers],
             'serial': SERIAL, 'size': [400, 650], 'command': command,
             'expected_score': result.snapshot.score,
             'allow_inert_score_unlocks': args.allow_inert_score_unlocks,
             'steps': [{'type': type(step).__name__, **asdict(step)} for step in result.steps]}
    def save():
        output('audit.json').write_text(json.dumps(audit, indent=2) + '\n', encoding='utf-8')
    save()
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


if __name__ == '__main__':
    main()
