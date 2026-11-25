"""Narrow source-derived unlock cases; active rescheduling remains rejected."""
from dataclasses import replace
import json
from pathlib import Path
import unittest

from pns_minigamer.core.block_stacker import BlockStackerSnapshot, StackCard, StackLayer, normalize_snapshot
from pns_minigamer.core.block_stacker_checkpoint import compare_checkpoint
from pns_minigamer.core.block_stacker_score import ScoreConfig
from pns_minigamer.core.block_stacker_solver import (
    BurnStep, UnsupportedSimulationError, simulate_placement,
)


def card(card_id, cell, *layers):
    return StackCard(card_id, cell, tuple(StackLayer(*layer) for layer in layers))


class InertUnlockTests(unittest.TestCase):
    def setUp(self):
        self.before = BlockStackerSnapshot(
            cards=(card(1, 11, (2, 3), (8, 3)),),
            cells=(11, 18, 19, 25, 26), score=299,
            waits=(card(100, 0, (5, 10)),), refreshs=(),
            lock_score_cells=(), lock_score_cards=((1, 300), (2, 450)),
        )
        self.config = ScoreConfig(1, 1, ((1, 6),))

    def run_move(self, before=None):
        return simulate_placement(
            self.before if before is None else before, 100, 26,
            score_config=self.config, allow_inert_score_unlocks=True,
        )

    def test_terminal_burn_unlocks_inert_card_and_preserves_layers_and_input(self):
        saved = self.before.to_dict()
        result = self.run_move()
        self.assertEqual(result.steps, (BurnStep(26, 5, 10, 1),))
        self.assertEqual(result.snapshot.score, 309)
        self.assertEqual(result.snapshot.lock_score_cards, ((2, 450),))
        self.assertEqual(result.snapshot.cards, self.before.cards)
        self.assertEqual(result.freed_cards, (100,))
        self.assertEqual(self.before.to_dict(), saved)

    def test_default_still_rejects_threshold_crossing(self):
        with self.assertRaisesRegex(UnsupportedSimulationError, 'score-dependent unlock'):
            simulate_placement(self.before, 100, 26, score_config=self.config)

    def test_rejects_unlock_with_matching_neighbour(self):
        before = replace(self.before, cards=self.before.cards + (card(8, 18, (8, 2)),))
        with self.assertRaisesRegex(UnsupportedSimulationError, 'starts a new merge or burn'):
            self.run_move(before)

    def test_rejects_newly_unlocked_burnable_top(self):
        before = replace(self.before, cards=(card(1, 11, (8, 10)),))
        with self.assertRaisesRegex(UnsupportedSimulationError, 'starts a new merge or burn'):
            self.run_move(before)

    def test_rejects_any_cell_unlock(self):
        with self.assertRaisesRegex(UnsupportedSimulationError, 'no cell unlocks'):
            self.run_move(replace(self.before, lock_score_cells=((19, 300),)))

    def test_rejects_multiple_card_unlocks(self):
        with self.assertRaisesRegex(UnsupportedSimulationError, 'one card'):
            self.run_move(replace(self.before, lock_score_cards=((1, 300), (2, 305))))

    def test_rejects_overdue_lock_before_even_a_quiet_placement(self):
        with self.assertRaisesRegex(UnsupportedSimulationError, 'overdue'):
            self.run_move(replace(self.before, score=300))

    def test_exact_score_and_config_remain_required_with_locks(self):
        for before, config in ((replace(self.before, score_exact=False), self.config),
                               (self.before, None)):
            with self.subTest(config=config), self.assertRaisesRegex(
                UnsupportedSimulationError, 'score-dependent unlock',
            ):
                simulate_placement(before, 100, 26, score_config=config,
                                   allow_inert_score_unlocks=True)

    def test_rejects_steps_remaining_after_the_crossing_burn(self):
        # Burn exposes orange2 in26, then the source rechecks orange3 in25.
        before = replace(self.before, cards=self.before.cards + (card(9, 25, (2, 3)),),
                         waits=(card(100, 0, (2, 2), (5, 10)),))
        with self.assertRaisesRegex(UnsupportedSimulationError, 'terminal single burn'):
            self.run_move(before)

    def test_remaining_locked_neighbour_does_not_start_a_chain(self):
        before = replace(self.before,
                         cards=self.before.cards + (card(2, 18, (8, 2)),))
        self.assertEqual(self.run_move(before).snapshot.lock_score_cards, ((2, 450),))

    def test_two_burns_cannot_use_the_inert_unlock_exception(self):
        before = replace(self.before, cards=self.before.cards + (card(8, 25, (2, 10)),))
        with self.assertRaisesRegex(UnsupportedSimulationError, 'terminal single burn'):
            self.run_move(before)

    def test_real299_to310_inert_unlock_matches_independent_full_server(self):
        raw = json.loads((Path(__file__).parent / 'fixtures/block_stacker_confirmed310_inert_unlock.json').read_text())
        state = normalize_snapshot(raw['before'])
        locked = next(card for card in state.cards if card.card_id == 1)
        for action, score in zip(raw['performed_actions'], raw['observed_scores']):
            result = simulate_placement(state, *action, score_config=self.config,
                                        allow_inert_score_unlocks=True)
            self.assertEqual(result.snapshot.score, score)
            state = result.snapshot
        observed = normalize_snapshot(raw['after'])
        comparison = compare_checkpoint(state, observed)
        self.assertTrue(comparison.matches_known_state, comparison)
        self.assertEqual(comparison.new_preview_groups, 5)
        self.assertEqual(observed.lock_score_cards, ((2, 450),))
        self.assertEqual(next(card for card in observed.cards if card.card_id == 1), locked)
        self.assertEqual(result.steps[-1], BurnStep(27, 6, 11, 1))
        self.assertEqual((observed.score, len(observed.cards)), (310, 16))


if __name__ == '__main__':
    unittest.main()
