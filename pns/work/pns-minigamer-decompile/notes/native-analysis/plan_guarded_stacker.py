"""Bounded offline planning; retain unknown combo probes separately from exact moves."""
import argparse
from dataclasses import asdict
import hashlib
import json
from pathlib import Path
import sys
import time

ROOT = Path(__file__).resolve().parents[4] / 'reconstructed'
sys.path.insert(0, str(ROOT))
from pns_minigamer.core.block_stacker import normalize_snapshot, valid_placements
from pns_minigamer.core.block_stacker_score import ScoreConfig
from pns_minigamer.core.block_stacker_solver import BurnStep, UnsupportedSimulationError, simulate_placement

p = argparse.ArgumentParser()
p.add_argument('--before', type=Path, required=True)
p.add_argument('--output', type=Path, required=True)
p.add_argument('--ceiling', type=int, default=449)
p.add_argument('--prepare-ceiling', type=int, default=399)
p.add_argument('--known-burns', type=int, choices=(1, 2), default=1)
p.add_argument('--depth', type=int, choices=range(1, 37), default=12)
p.add_argument('--beam', type=int, choices=range(1, 1025), default=160)
p.add_argument('--max-nodes', type=int, choices=range(1000, 200001), default=45000)
p.add_argument('--goal', type=int, default=600)
p.add_argument('--rank', choices=('score', 'space'), default='score')
a = p.parse_args()
if a.output.exists():
    raise ValueError('Preserve existing candidate')
initial = normalize_snapshot(json.loads(a.before.read_bytes()))
frontier = [(initial, [])]
best = initial, []
seen = {initial}
nodes = 0
errors = {}
probe = None
started = time.monotonic()
def rank(state):
    if a.rank == 'space':
        return (state.score - len(state.cards) * 18 - sum(len(c.layers) for c in state.cards) * 3,
                state.score, sum(c.layers[-1].count ** 2 for c in state.cards))
    return state.score, -len(state.cards), sum(c.layers[-1].count ** 2 for c in state.cards)

for depth in range(1, a.depth + 1):
    candidates = []
    for state, path in frontier:
        for card in state.waits:
            for cell in valid_placements(state):
                if nodes >= a.max_nodes or time.monotonic() - started >= 35:
                    break
                nodes += 1
                try:
                    result = simulate_placement(state, card.card_id, cell,
                        score_config=ScoreConfig(1, 1, ((1, 6),)), allow_inert_score_unlocks=True)
                except UnsupportedSimulationError as error:
                    errors[str(error)] = errors.get(str(error), 0) + 1
                    continue
                burns = [step for step in result.steps if isinstance(step, BurnStep)]
                move = {'action': [card.card_id, cell],
                        'steps': [{'type': type(s).__name__, **asdict(s)} for s in result.steps]}
                if len(burns) >= 3 and state.score <= a.prepare_ceiling:
                    probe = {'preparations': path, 'probe': move, 'burn_count': len(burns),
                             'base_score': sum(s.count for s in burns), 'score_before': state.score,
                             'score_after_unknown': True, 'clamped_score_is_not_a_prediction': result.snapshot.score}
                    break
                if len(burns) > a.known_burns or result.snapshot.score > a.ceiling:
                    continue
                move['predicted_score'] = result.snapshot.score
                move['expected'] = result.snapshot.to_dict()
                route = path + [move]
                if (result.snapshot.score, -len(result.snapshot.cards)) > (best[0].score, -len(best[0].cards)):
                    best = result.snapshot, route
                if result.snapshot not in seen:
                    seen.add(result.snapshot)
                    candidates.append((result.snapshot, route))
            if probe or nodes >= a.max_nodes or time.monotonic() - started >= 35:
                break
        if probe or nodes >= a.max_nodes or time.monotonic() - started >= 35:
            break
    if probe or nodes >= a.max_nodes or time.monotonic() - started >= 35 or not candidates or best[0].score >= a.goal:
        break
    candidates.sort(key=lambda item: rank(item[0]), reverse=True)
    frontier = candidates[:a.beam]

output = {'status': 'offline_candidate_only', 'source_sha256': hashlib.sha256(a.before.read_bytes()).hexdigest(),
          'limits': {'depth': a.depth, 'beam': a.beam, 'nodes': a.max_nodes, 'seconds': 35, 'known_burns': a.known_burns},
          'level_goal': a.goal, 'goal_reached_in_model': best[0].score >= a.goal,
          'rank': a.rank,
          'visited_nodes': nodes, 'depth': depth, 'elapsed_seconds': time.monotonic() - started,
          'probe': probe, 'best_supported_score': best[0].score, 'best_supported_plan': best[1],
          'unsupported': errors, 'optimality_claim': False}
a.output.write_text(json.dumps(output, indent=2) + '\n', encoding='utf-8')
print(json.dumps({'nodes': nodes, 'depth': depth, 'probe': probe and {k: probe[k] for k in ('burn_count', 'base_score', 'score_before')},
                  'best_score': best[0].score, 'actions': [m['action'] for m in (probe['preparations'] if probe else best[1])],
                  'probe_action': probe['probe']['action'] if probe else None}))
