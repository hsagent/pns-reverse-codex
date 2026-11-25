"""Replay each action from its independent observed predecessor; no ADB input."""
from dataclasses import asdict
import hashlib
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3] / 'reconstructed'
sys.path.insert(0, str(ROOT))
from pns_minigamer.core.block_stacker import normalize_snapshot
from pns_minigamer.core.block_stacker_checkpoint import compare_checkpoint
from pns_minigamer.core.block_stacker_score import ScoreConfig
from pns_minigamer.core.block_stacker_solver import BurnStep, simulate_placement

notes = HERE.parent
start = notes / 'block-stacker-confirmed243-adb-server.json'
prefixes = ['adb72-to26', 'adb74-to32', 'adb76-to25', 'adb77-to26',
            'adb75-to33', 'adb78-to26', 'adb80-to19', 'adb79-to26',
            'adb83-to33', 'adb81-to30', 'adb82-to10', 'adb84-to26']
out = notes / 'block-stacker-adb243-to299-verified.json'
if out.exists():
    raise ValueError('Preserve existing verification')
state = normalize_snapshot(json.loads(start.read_text()))
rows = []
for prefix in prefixes:
    audit = json.loads((HERE / (prefix + '-audit.json')).read_text())
    if audit['status'] != 'full_server_endpoint_confirmed':
        raise ValueError('Unconfirmed action')
    result = simulate_placement(state, *audit['action'], score_config=ScoreConfig(1, 1, ((1, 6),)))
    endpoint = HERE / (prefix + '-server.json')
    data = endpoint.read_bytes()
    observed = normalize_snapshot(json.loads(data))
    comparison = compare_checkpoint(result.snapshot, observed)
    assert comparison.matches_known_state
    assert sum(isinstance(step, BurnStep) for step in result.steps) <= 1
    assert observed.score < 300
    assert hashlib.sha256(data).hexdigest() == audit['server_sha256']
    rows.append({'action': audit['action'], 'score': observed.score,
                 'file': str(endpoint.relative_to(notes)),
                 'sha256': hashlib.sha256(data).hexdigest(),
                 'comparison': asdict(comparison)})
    state = observed
out.write_text(json.dumps({'status': 'all12_adb_placements_independently_confirmed',
                          'start_sha256': hashlib.sha256(start.read_bytes()).hexdigest(),
                          'checkpoints': rows}, indent=2) + '\n', encoding='utf-8')
final = notes / 'block-stacker-confirmed299-adb-server.json'
if final.exists():
    raise ValueError('Preserve existing endpoint')
final.write_bytes(data)
fixture = ROOT / 'tests/fixtures/block_stacker_confirmed299_adb_sequence.json'
if fixture.exists():
    raise ValueError('Preserve existing fixture')
fixture.write_text(json.dumps({
    'evidence': 'E-101; independent full server DTOs, not predicted endpoints',
    'before_sha256': hashlib.sha256(start.read_bytes()).hexdigest(),
    'after_sha256': hashlib.sha256(data).hexdigest(),
    'before': json.loads(start.read_bytes()), 'after': json.loads(data),
    'performed_actions': [row['action'] for row in rows],
    'observed_scores': [row['score'] for row in rows],
}, indent=2) + '\n', encoding='utf-8')
print(json.dumps({'score': state.score, 'verified': len(rows),
                  'cards': len(state.cards), 'waits': [card.card_id for card in state.waits]}))
