"""Refresh the existing challenge through observed UI; never place a card."""
import argparse
from dataclasses import asdict
import json
import os
from pathlib import Path
import queue
import subprocess
import threading
import time

from adb_stacker_step import HERE, ROOT, button_guard, tap, screen
from case_machine import tool_path
from pns_minigamer.core.block_stacker import normalize_snapshot
from pns_minigamer.core.block_stacker_checkpoint import compare_checkpoint


def entry_template():
    # A locally reviewed menu image may differ across levels. The strict
    # pixel guard and resume coordinate remain in force; never weaken a
    # failed guard or overwrite the historical reference to get past it.
    local=HERE/'stacker-entry.local.png'
    return local.name if local.is_file() else 'adb-event-refreshed-entry.png'


def refresh(prefix, expected, start_levels=False, *, new_round_baseline=False):
    # Baseline capture is read-only with respect to cards. It must be explicit
    # and cannot substitute the old round's model for the newly started game.
    if (expected is None) != new_round_baseline:
        raise ValueError('Select an expected endpoint or an explicit new-round baseline')
    # The capture child runs from ROOT rather than the caller's directory.
    prefix = Path(prefix).resolve()
    def out(suffix):
        return prefix.with_name(prefix.name + '-' + suffix)
    if out('server.json').exists():
        raise ValueError('Preserve existing endpoint')
    env = os.environ.copy()
    env['PYTHONPATH'] = str(ROOT)
    env['PYTHONDONTWRITEBYTECODE'] = '1'
    child = subprocess.Popen([
        str(ROOT / '.venv/Scripts/python.exe'), '-B', str(HERE / 'capture_stacker_once.py'),
        '--output', str(out('server.json')), '--max-seconds', '60',
        '--tshark', tool_path('tshark')],
        cwd=ROOT, env=env, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL,
        creationflags=subprocess.CREATE_NO_WINDOW)
    lines, retained = queue.Queue(), []
    def read():
        for line in iter(child.stdout.readline, b''):
            lines.put(line)
        lines.put(None)
    threading.Thread(target=read, daemon=True).start()
    try:
        deadline = time.monotonic() + 30
        while time.monotonic() < deadline:
            line = lines.get(timeout=max(.1, deadline - time.monotonic()))
            if line is None:
                raise ValueError('Capture ended before adapter opened')
            retained.append(line)
            if b'interface_open' in line:
                break
        else:
            raise ValueError('No adapter-open confirmation')
        time.sleep(2)
        if not start_levels:
            tap(40, 18)
            button_guard(screen(out('exit.png')), 'adb-minigame-exit-menu.png', (225,348,334,374))
            tap(280,362)
            time.sleep(4)
        button_guard(screen(out('levels.png')), entry_template(), (291,260,366,278))
        tap(329,268)  # The full DTO arrives when the existing challenge resumes.
        time.sleep(3)
        screen(out('ready.png'))
        child.wait(timeout=60)
        while True:
            line = lines.get(timeout=2)
            if line is None:
                break
            retained.append(line)
        out('capture.jsonl').write_bytes(b''.join(retained))
        if child.returncode:
            raise ValueError('No full server endpoint; input remains paused')
        observed = normalize_snapshot(json.loads(out('server.json').read_text(encoding='utf-8')))
        if new_round_baseline:
            if observed.score != 0 or not observed.waits:
                raise ValueError('Expected a fresh zero-score round with a visible queue; no card input')
            out('verification.json').write_text(json.dumps({
                'status': 'new_round_baseline_captured', 'score': observed.score,
                'comparison_to_previous_round': False, 'no_card_input': True,
                'known_buffer_cards': len(observed.waits) + sum(map(len, observed.refreshs)),
            }, indent=2) + '\n', encoding='utf-8')
            return observed, None
        comparison = compare_checkpoint(expected, observed)
        out('verification.json').write_text(json.dumps(asdict(comparison),indent=2)+'\n',encoding='utf-8')
        if not comparison.matches_known_state:
            raise ValueError('Full server endpoint mismatch; no more input')
        return observed, comparison
    finally:
        if child.poll() is None:
            child.wait(timeout=65)
        # Preserve structural diagnostics even when no endpoint arrives or
        # a UI guard fails. Never repeat a card placement to refresh evidence.
        while True:
            try:
                line = lines.get_nowait()
            except queue.Empty:
                break
            if line is not None:
                retained.append(line)
        out('capture.jsonl').write_bytes(b''.join(retained))


if __name__ == '__main__':
    p=argparse.ArgumentParser()
    source=p.add_mutually_exclusive_group(required=True)
    source.add_argument('--expected',type=Path)
    source.add_argument('--new-round-baseline',action='store_true')
    p.add_argument('--prefix',type=Path,required=True)
    p.add_argument('--start-levels',action='store_true')
    a=p.parse_args()
    expected=normalize_snapshot(json.loads(a.expected.read_text(encoding='utf-8'))) if a.expected else None
    state,comparison=refresh(a.prefix,expected,a.start_levels,new_round_baseline=a.new_round_baseline)
    print(json.dumps({'score':state.score,'cards':len(state.cards),
                     'comparison':asdict(comparison) if comparison else None,
                     'known_buffer_cards':len(state.waits)+sum(map(len,state.refreshs))}))
