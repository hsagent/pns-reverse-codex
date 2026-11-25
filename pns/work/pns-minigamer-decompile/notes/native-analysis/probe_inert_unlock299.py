"""Bounded offline search for the next source-supported inert unlock."""
from dataclasses import asdict
import hashlib
import json
from pathlib import Path
import sys
import time

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3] / 'reconstructed'
sys.path.insert(0, str(ROOT))
from pns_minigamer.core.block_stacker import normalize_snapshot, valid_placements
from pns_minigamer.core.block_stacker_score import ScoreConfig
from pns_minigamer.core.block_stacker_solver import BurnStep, UnsupportedSimulationError, simulate_placement

start = HERE / 'adb84-to26-server.json'
output = HERE.parent / 'block-stacker299-inert-unlock-candidate.json'
if output.exists():
    raise ValueError('Preserve existing search')
initial = normalize_snapshot(json.loads(start.read_text()))
beam = [(initial, [])]
started = time.monotonic()
nodes = rejected = 0
found = None
for depth in range(1, 9):
    candidates = []
    seen = set()
    for state, path in beam:
        for card in state.waits:
            for cell in valid_placements(state):
                nodes += 1
                try:
                    result = simulate_placement(state, card.card_id, cell,
                        score_config=ScoreConfig(1, 1, ((1, 6),)), allow_inert_score_unlocks=True)
                except UnsupportedSimulationError:
                    rejected += 1
                    continue
                if sum(isinstance(step, BurnStep) for step in result.steps) > 1:
                    continue
                move = {'action': [card.card_id, cell], 'predicted_score': result.snapshot.score,
                        'steps': [{'type': type(step).__name__, **asdict(step)} for step in result.steps],
                        'expected': result.snapshot.to_dict()}
                route = path + [move]
                if result.snapshot.score >= 300 and (1, 300) not in result.snapshot.lock_score_cards:
                    found = route
                    break
                key = tuple(sorted((c.cell_id, c.card_id, c.layers) for c in result.snapshot.cards)), tuple(sorted(c.card_id for c in result.snapshot.waits))
                if key in seen:
                    continue
                seen.add(key)
                # Prefer free space and exposed tall layers; this is only a
                # bounded candidate search, never an optimality claim.
                rank = -len(result.snapshot.cards) * 20 + sum(c.layers[-1].count ** 2 for c in result.snapshot.cards)
                candidates.append((rank, result.snapshot, route))
            if found:
                break
        if found or time.monotonic() - started > 25:
            break
    if found or time.monotonic() - started > 25:
        break
    candidates.sort(key=lambda row: row[0], reverse=True)
    beam = [(s, p) for _, s, p in candidates[:160]]
output.write_text(json.dumps({'status': 'offline_candidate' if found else 'bounded_search_no_candidate',
    'source_sha256': hashlib.sha256(start.read_bytes()).hexdigest(), 'depth': depth,
    'nodes': nodes, 'rejected_unsupported': rejected, 'elapsed_seconds': time.monotonic() - started,
    'moves': found}, indent=2) + '\n', encoding='utf-8')
print(json.dumps({'found': bool(found), 'nodes': nodes, 'depth': depth,
                  'actions': [m['action'] for m in found] if found else None,
                  'scores': [m['predicted_score'] for m in found] if found else None}))
