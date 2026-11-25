import json
from dataclasses import replace
from pathlib import Path
import unittest

from pns_minigamer.core.block_stacker import StackCard, StackLayer, normalize_snapshot
from pns_minigamer.core.block_stacker_checkpoint import compare_checkpoint
from pns_minigamer.core.block_stacker_score import ScoreConfig
from pns_minigamer.core.block_stacker_solver import BurnStep, MergeStep, simulate_placement


class BlockStackerCheckpointTests(unittest.TestCase):
    def setUp(self):
        self.raw = json.loads((Path(__file__).parent / 'fixtures/block_stacker_confirmed152_cyan_purple.json').read_text())
        self.before = normalize_snapshot(self.raw['before'])
        self.after = normalize_snapshot(self.raw['after'])
        self.config = ScoreConfig(1, 1, ((1, 6),))

    def test_last_kilo_transition_matches_full_server_despite_claimed_purple_remainder(self):
        saved = self.before.to_dict(), self.after.to_dict()
        result = simulate_placement(self.before, *self.raw['action'], score_config=self.config)
        self.assertEqual(result.steps, (MergeStep(27, 33, 5, 2), MergeStep(26, 27, 7, 5)))
        comparison = compare_checkpoint(result.snapshot, self.after)
        self.assertTrue(comparison.matches_known_state, comparison)
        self.assertEqual(comparison.new_preview_groups, 0)
        self.assertIn('cards', comparison.reordered_fields)
        self.assertEqual(result.freed_cells, (26,))
        self.assertFalse(any(card.card_id == 16 for card in self.after.cards))
        self.assertEqual((self.before.to_dict(), self.after.to_dict()), saved)

    def test_kilo_seven_move_candidate_replays_to208_without_unknown_combo_entries(self):
        current = self.after
        for action, score in zip(self.raw['unperformed_plan'], self.raw['unperformed_scores']):
            with self.subTest(action=action):
                result = simulate_placement(current, *action, score_config=self.config)
                self.assertEqual(result.snapshot.score, score)
                self.assertTrue(result.score_exact)
                # Candidate only uses single burns per move: later combo
                # table entries and unlocks cannot affect this prefix.
                self.assertLessEqual(sum(isinstance(step, BurnStep) for step in result.steps), 1)
                self.assertEqual(result.snapshot.lock_score_cards, self.after.lock_score_cards)
                current = result.snapshot
        self.assertEqual(current.score, 208)

    def test_resumed_preparations_and_green_burn_match_independent163_server(self):
        raw = json.loads((Path(__file__).parent / 'fixtures/block_stacker_confirmed163_green_burn.json').read_text())
        observed = normalize_snapshot(raw['after'])
        baseline = self.after.to_dict()
        state = self.after
        for action in raw['performed_actions']:
            result = simulate_placement(state, *action, score_config=self.config)
            self.assertTrue(result.score_exact)
            state = result.snapshot
        # This is a real independently captured endpoint, including hidden
        # layers and five additional future groups, rather than saved model output.
        comparison = compare_checkpoint(state, observed)
        self.assertTrue(comparison.matches_known_state, comparison)
        self.assertEqual(comparison.new_preview_groups, 5)
        self.assertEqual((observed.score, len(observed.cards)), (163, 16))
        self.assertEqual({card.card_id for card in observed.waits}, {57, 58})
        self.assertFalse(any(card.cell_id in (10, 15) for card in observed.cards))
        red = next(card for card in observed.cards if card.cell_id == 16)
        self.assertEqual(red.layers, (StackLayer(1, 6),))
        self.assertEqual(self.after.to_dict(), baseline)

    def test_permutations_are_reported_separately_from_material_changes(self):
        observed = replace(self.after, cards=self.after.cards[::-1], waits=self.after.waits[::-1],
                           cells=self.after.cells[::-1], lock_score_cards=self.after.lock_score_cards[::-1],
                           refreshs=tuple(group[::-1] for group in self.after.refreshs))
        comparison = compare_checkpoint(self.after, observed)
        self.assertTrue(comparison.matches_known_state)
        self.assertIn('waits', comparison.reordered_fields)
        self.assertIn('refreshs[0]', comparison.reordered_fields)

    def test_recorded_purple_probe_rechecks_yellow_before_burn_and_matches195_server(self):
        raw = json.loads((Path(__file__).parent / 'fixtures/block_stacker_confirmed195_purple_burn.json').read_text())
        before, observed = normalize_snapshot(raw['before']), normalize_snapshot(raw['after'])
        saved = before.to_dict(), observed.to_dict()
        result = simulate_placement(before, *raw['action'], score_config=self.config)
        # Ground truth: the operator video shows the exposed yellow moving
        # while the combined purple stack is still present, before its burn.
        self.assertEqual(result.steps, (MergeStep(19, 27, 7, 2),
                                        MergeStep(26, 19, 3, 2),
                                        BurnStep(27, 7, 11, 1)))
        comparison = compare_checkpoint(result.snapshot, observed)
        self.assertTrue(comparison.matches_known_state, comparison)
        self.assertEqual(comparison.new_preview_groups, 0)
        self.assertEqual((observed.score, len(observed.cards)), (195, 14))
        yellow = next(card for card in observed.cards if card.cell_id == 19)
        self.assertEqual(yellow.layers, (StackLayer(3, 4),))
        self.assertFalse(any(card.cell_id in (26, 27) for card in observed.cards))
        self.assertEqual((before.to_dict(), observed.to_dict()), saved)

    def test_new_preview_groups_do_not_hide_changed_known_groups(self):
        extra = (StackCard(999, 0, (StackLayer(1, 1),)),)
        extended = replace(self.after, refreshs=self.after.refreshs + (extra,))
        comparison = compare_checkpoint(self.after, extended)
        self.assertTrue(comparison.matches_known_state)
        self.assertEqual(comparison.new_preview_groups, 1)
        changed = replace(extended, refreshs=(extra,) + extended.refreshs[1:])
        self.assertEqual(compare_checkpoint(self.after, changed).mismatched_fields, ('refreshs[0]',))

    def test_first_adb_sequence_matches_independent220_endpoint_and_hidden_layers(self):
        raw = json.loads((Path(__file__).parent / 'fixtures/block_stacker_confirmed220_adb_yellow_burn.json').read_text())
        state = normalize_snapshot(raw['before'])
        for action, score in zip(raw['performed_actions'], raw['observed_scores']):
            result = simulate_placement(state, *action, score_config=self.config)
            self.assertEqual(result.snapshot.score, score)
            self.assertTrue(result.score_exact)
            state = result.snapshot
        self.assertEqual(result.steps, (MergeStep(12, 18, 3, 3),
                                        MergeStep(18, 26, 3, 5),
                                        BurnStep(26, 3, 12, 1)))
        observed = normalize_snapshot(raw['after'])
        comparison = compare_checkpoint(state, observed)
        self.assertTrue(comparison.matches_known_state, comparison)
        self.assertEqual(comparison.new_preview_groups, 0)
        self.assertFalse(any(card.cell_id == 26 for card in observed.cards))
        revealed = next(card for card in observed.cards if card.cell_id == 12)
        self.assertEqual(revealed.layers, (StackLayer(5, 2),))
        remainder = next(card for card in observed.cards if card.cell_id == 18)
        self.assertEqual(remainder.layers, (StackLayer(1, 3), StackLayer(7, 1)))

    def test_shorter_or_reordered_group_horizon_is_not_a_match(self):
        shorter = replace(self.after, refreshs=self.after.refreshs[:-1])
        self.assertIn('refreshs.length', compare_checkpoint(self.after, shorter).mismatched_fields)
        swapped = replace(self.after, refreshs=self.after.refreshs[::-1])
        self.assertFalse(compare_checkpoint(self.after, swapped).matches_known_state)

    def test_twelve_adb_moves_match_independent299_endpoint(self):
        raw = json.loads((Path(__file__).parent / 'fixtures/block_stacker_confirmed299_adb_sequence.json').read_text())
        state = normalize_snapshot(raw['before'])
        for action, score in zip(raw['performed_actions'], raw['observed_scores']):
            result = simulate_placement(state, *action, score_config=self.config)
            self.assertEqual(result.snapshot.score, score)
            self.assertLessEqual(sum(isinstance(step, BurnStep) for step in result.steps), 1)
            state = result.snapshot
        observed = normalize_snapshot(raw['after'])
        self.assertTrue(compare_checkpoint(state, observed).matches_known_state)
        self.assertEqual((observed.score, len(observed.cards)), (299, 14))
        self.assertEqual(result.steps, (MergeStep(26, 33, 7, 1),
                                        MergeStep(18, 26, 1, 8), BurnStep(26, 1, 10, 1)))
        self.assertFalse(any(card.cell_id in (18, 26) for card in observed.cards))
        self.assertEqual({card.card_id for card in observed.waits}, {85, 86})

    def test_layer_order_identity_count_and_multiplicity_are_not_discarded(self):
        card = next(c for c in self.after.cards if len(c.layers) > 1)
        changes = (replace(card, layers=card.layers[::-1]),
                   replace(card, card_id=999), replace(card, cell_id=8),
                   replace(card, layers=card.layers[:-1] + (replace(card.layers[-1], count=99),)))
        for changed in changes:
            with self.subTest(changed=changed):
                observed = replace(self.after, cards=tuple(changed if c == card else c for c in self.after.cards))
                self.assertEqual(compare_checkpoint(self.after, observed).mismatched_fields, ('cards',))
        duplicate = replace(self.after, waits=self.after.waits + (self.after.waits[0],))
        self.assertEqual(compare_checkpoint(self.after, duplicate).mismatched_fields, ('waits',))

    def test_score_uncertainty_and_changed_locks_or_active_cells_fail_comparison(self):
        for observed, field in ((replace(self.after, score=153), 'score'),
                                (replace(self.after, score_exact=False), 'score_exact'),
                                (replace(self.after, lock_score_cards=()), 'lockScoreCards'),
                                (replace(self.after, lock_score_cells=((8, 200),)), 'lockScoreCells'),
                                (replace(self.after, cells=self.after.cells[:-1]), 'cells')):
            with self.subTest(field=field):
                self.assertIn(field, compare_checkpoint(self.after, observed).mismatched_fields)
        self.assertFalse(compare_checkpoint(replace(self.after, score_exact=False), self.after).matches_known_state)
