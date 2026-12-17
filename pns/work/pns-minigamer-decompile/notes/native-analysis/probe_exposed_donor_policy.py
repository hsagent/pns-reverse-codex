"""Offline policy comparison on reconstructed source and sanitized fixtures only."""
from dataclasses import asdict
import json
from pathlib import Path
import sys
import types

ROOT = Path(__file__).resolve().parents[4] / 'reconstructed'
sys.path.insert(0, str(ROOT))
from pns_minigamer.core.block_stacker import normalize_snapshot
from pns_minigamer.core.block_stacker_checkpoint import compare_checkpoint
from pns_minigamer.core.block_stacker_score import ScoreConfig

source_path = ROOT / 'pns_minigamer/core/block_stacker_solver.py'
source = source_path.read_text(encoding='utf-8')
needle = '            focus = target_cell if matching(target_cell) else donor_cell\n'
assert source.count(needle) == 1
variants = {'source': source,
            'enqueue_exposed': source.replace(needle, needle +
                '            if donor_cell != focus and matching(donor_cell):\n'
                '                check_cells.append(donor_cell)\n')}
cases = []
def collect(value, name):
    if not isinstance(value, dict):
        return
    if 'before' in value and 'after' in value:
        actions = value.get('actions', value.get('performed_actions'))
        if actions is None:
            action = value.get('action', value.get('performed_action'))
            actions = [action] if action else None
        if actions:
            cases.append((name, value['before'], value['after'], actions))
    for key, nested in value.items():
        if isinstance(nested, dict):
            collect(nested, name + '/' + key)

for path in sorted((ROOT / 'tests/fixtures').glob('block_stacker*.json')):
    collect(json.loads(path.read_text()), path.name)
here = Path(__file__).resolve().parent
cases.append(('live107', json.loads((here/'adb103-to25-20261126-server.json').read_text()),
              json.loads((here/'adb107-to19-20261126-server.json').read_text()), [[107, 19]]))
results = {}
for name, code in variants.items():
    module = types.ModuleType('pns_minigamer.core._offline_' + name)
    module.__package__ = 'pns_minigamer.core'
    sys.modules[module.__name__] = module
    exec(compile(code, str(source_path) + '#' + name, 'exec'), module.__dict__)
    rows = []
    for label, before, after, actions in cases:
        state = normalize_snapshot(before)
        try:
            for action in actions:
                if isinstance(action, dict):
                    action = (action['card_id'], action['cell_id'])
                result = module.simulate_placement(state, *action,
                    score_config=ScoreConfig(1, 1, ((1, 6),)), allow_inert_score_unlocks=True)
                state = result.snapshot
            comparison = compare_checkpoint(state, normalize_snapshot(after))
            row = {'fixture': label, 'comparison': asdict(comparison)}
            if label == 'live107':
                row['steps'] = [{'type':type(step).__name__, **asdict(step)} for step in result.steps]
            rows.append(row)
        except Exception as exc:
            rows.append({'fixture':label, 'error_type':type(exc).__name__})
    results[name] = rows
out = here / 'exposed-donor-20261126-variants-v2.json'
if out.exists():
    raise ValueError('Preserve earlier analysis')
out.write_text(json.dumps(results, indent=2)+'\n', encoding='utf-8')
for name, rows in results.items():
    print(json.dumps({'variant':name, 'cases':len(rows),
        'matches':sum(not row.get('comparison', {}).get('mismatched_fields', ['error']) for row in rows),
        'failures':[row for row in rows if row.get('error_type') or row['comparison']['mismatched_fields']],
        'live107':rows[-1]}))
