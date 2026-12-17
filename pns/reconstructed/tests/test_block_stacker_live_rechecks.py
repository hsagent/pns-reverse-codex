"""Opt-in endpoint-derived policy, separate from the recovered native default."""
from dataclasses import replace
import json
from pathlib import Path
import unittest

from pns_minigamer.core.block_stacker import normalize_snapshot
from pns_minigamer.core.block_stacker_checkpoint import compare_checkpoint
from pns_minigamer.core.block_stacker_score import ScoreConfig
from pns_minigamer.core.block_stacker_solver import MergeStep, simulate_placement

FIXTURES = Path(__file__).parent / 'fixtures'
CONFIG = ScoreConfig(1, 1, ((1, 6),))


def cases(value, name):
    if not isinstance(value, dict):
        return
    if 'before' in value and 'after' in value:
        actions = value.get('actions', value.get('performed_actions'))
        if actions is None:
            action = value.get('action', value.get('performed_action'))
            actions = [action] if action else None
        if actions:
            yield name, value['before'], value['after'], actions
    for key, nested in value.items():
        if isinstance(nested, dict):
            yield from cases(nested, name + '/' + key)


class LiveRecheckTests(unittest.TestCase):
    def setUp(self):
        self.raw = json.loads((FIXTURES / 'block_stacker_confirmed356_exposed_donor.json').read_text())
        self.before = normalize_snapshot(self.raw['before'])
        self.observed = normalize_snapshot(self.raw['after'])

    def test_default_source_profile_preserves_the_observed_disagreement(self):
        result = simulate_placement(self.before, *self.raw['action'], score_config=CONFIG)
        self.assertEqual(compare_checkpoint(result.snapshot, self.observed).mismatched_fields, ('cards',))
        self.assertEqual(len(result.steps), 3)

    def test_live_profile_matches_all_hidden_fields_without_repeating_the_action(self):
        saved = self.before.to_dict()
        result = simulate_placement(self.before, *self.raw['action'], score_config=CONFIG,
                                    recheck_exposed_donors=True)
        self.assertTrue(compare_checkpoint(result.snapshot, self.observed).matches_known_state)
        self.assertEqual(result.steps[-2:], (MergeStep(11, 18, 6, 3), MergeStep(10, 11, 4, 3)))
        self.assertEqual(result.snapshot.score, 356)
        self.assertEqual(self.before.to_dict(), saved)
        selected = next(card for card in self.before.waits if card.card_id == 107)
        self.assertEqual(sum(layer.count for card in self.before.cards + (selected,) for layer in card.layers),
                         sum(layer.count for card in result.snapshot.cards for layer in card.layers))

    def test_live_profile_is_compatible_with_every_independent_playable_fixture(self):
        checked = 0
        for path in sorted(FIXTURES.glob('block_stacker*.json')):
            for label, before, after, actions in cases(json.loads(path.read_text()), path.name):
                with self.subTest(fixture=label):
                    state = normalize_snapshot(before)
                    for action in actions:
                        if isinstance(action, dict):
                            action = (action['card_id'], action['cell_id'])
                        state = simulate_placement(state, *action, score_config=CONFIG,
                            allow_inert_score_unlocks=True, recheck_exposed_donors=True).snapshot
                    comparison = compare_checkpoint(state, normalize_snapshot(after))
                    self.assertTrue(comparison.matches_known_state, comparison)
                    checked += 1
        self.assertGreaterEqual(checked, 21)

    def test_profile_rejects_non_boolean_values(self):
        for value in (None, 0, 1, 'yes'):
            with self.subTest(value=value), self.assertRaisesRegex(TypeError, 'recheck_exposed_donors'):
                simulate_placement(self.before, *self.raw['action'], recheck_exposed_donors=value)

    def test_live_profile_does_not_bypass_overdue_unlock_guard(self):
        with self.assertRaisesRegex(ValueError, 'overdue'):
            simulate_placement(replace(self.before, score=450), *self.raw['action'],
                score_config=CONFIG, allow_inert_score_unlocks=True, recheck_exposed_donors=True)


if __name__ == '__main__':
    unittest.main()
