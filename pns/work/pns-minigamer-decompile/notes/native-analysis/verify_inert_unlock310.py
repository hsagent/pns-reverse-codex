"""Verify three observed endpoints and preserve the first inert unlock fixture."""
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
from pns_minigamer.core.block_stacker_solver import simulate_placement

start = HERE / 'adb84-to26-server.json'
state = normalize_snapshot(json.loads(start.read_bytes()))
rows = []
for prefix, action in [('adb86-to19', (86, 19)), ('adb85-to15', (85, 15)), ('adb89-to26', (89, 26))]:
    audit = json.loads((HERE / (prefix + '-audit.json')).read_bytes())
    assert audit['status'] == 'full_server_endpoint_confirmed'
    result = simulate_placement(state, *action, score_config=ScoreConfig(1, 1, ((1, 6),)),
                                allow_inert_score_unlocks=True)
    endpoint = HERE / (prefix + '-server.json')
    data = endpoint.read_bytes()
    state = normalize_snapshot(json.loads(data))
    comparison = compare_checkpoint(result.snapshot, state)
    assert comparison.matches_known_state
    assert audit['server_sha256'] == hashlib.sha256(data).hexdigest()
    rows.append({'action': action, 'score': state.score, 'file': endpoint.name,
                 'sha256': hashlib.sha256(data).hexdigest(), 'comparison': asdict(comparison)})
targets = {
    HERE.parent / 'block-stacker-confirmed310-adb-server.json': data,
    HERE.parent / 'block-stacker-adb299-to310-verified.json': (json.dumps({'status': 'all3_endpoints_confirmed',
         'source_sha256': hashlib.sha256(start.read_bytes()).hexdigest(), 'checkpoints': rows}, indent=2) + '\n').encode(),
    ROOT / 'tests/fixtures/block_stacker_confirmed310_inert_unlock.json': (json.dumps({
        'evidence': 'E-102; actual full server endpoints; first inert card unlock',
        'before_sha256': hashlib.sha256(start.read_bytes()).hexdigest(),
        'after_sha256': hashlib.sha256(data).hexdigest(),
        'before': json.loads(start.read_bytes()), 'after': json.loads(data),
        'performed_actions': [row['action'] for row in rows], 'observed_scores': [row['score'] for row in rows],
    }, indent=2) + '\n').encode(),
}
if any(path.exists() for path in targets):
    raise ValueError('Preserve existing verification evidence')
for path, content in targets.items():
    path.write_bytes(content)
print(json.dumps({'score': state.score, 'cards': len(state.cards),
                  'locks': state.lock_score_cards, 'future_groups': len(state.refreshs),
                  'waits': [card.card_id for card in state.waits]}))
