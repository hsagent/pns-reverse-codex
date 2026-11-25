"""Reference scorer checks; configuration here is explicit, not a live claim."""
import unittest

from pns_minigamer.core.block_stacker_score import (
    ScoreConfig, ScoreState, calculate_burn_batch,
)


class BlockStackerScoreTests(unittest.TestCase):
    def setUp(self):
        self.config = ScoreConfig(1, 1, ((1, 5), (2, 10), (3, 15)))

    def test_explicit_config_agrees_with_observed_single_eleven_burn(self):
        result = calculate_burn_batch((11,), self.config, ScoreState())
        self.assertEqual((result.base_score, result.combo_score, result.total_score), (11, 0, 11))
        self.assertEqual(result.state, ScoreState(1, 0))

    def test_three_simultaneous_burns_pay_cumulative_bonus(self):
        result = calculate_burn_batch((10, 11, 12), self.config, ScoreState())
        self.assertEqual((result.real_combo, result.combo_score, result.total_score), (2, 15, 48))

    def test_cascades_pay_only_new_bonus_and_saturate(self):
        state = ScoreState()
        totals = []
        for expected in (0, 5, 10, 15, 0):
            result = calculate_burn_batch((10,), self.config, state)
            self.assertEqual(result.combo_score, expected)
            state = result.state
            totals.append(result.total_score)
        self.assertEqual(sum(totals), 80)
        self.assertEqual(state, ScoreState(5, 3))

    def test_empty_wave_preserves_state_and_new_move_resets_explicitly(self):
        state = ScoreState(3, 2)
        empty = calculate_burn_batch((), self.config, state)
        self.assertEqual(empty.total_score, 0)
        self.assertIs(empty.state, state)
        self.assertEqual(calculate_burn_batch((10,), self.config, ScoreState()).combo_score, 0)

    def test_sparse_bonus_ids_and_nonunit_base_are_explicit(self):
        result = calculate_burn_batch((10, 12, 11), ScoreConfig(2, 0, ((3, 9), (1, 4))), ScoreState())
        self.assertEqual((result.base_score, result.combo_score), (66, 13))
        self.assertEqual(calculate_burn_batch((11,), ScoreConfig(1, 0, ()), ScoreState()).total_score, 11)

    def test_invalid_inputs_do_not_mutate_state(self):
        state = ScoreState()
        for counts in ((True,), (-1,), (1.5,), [10]):
            with self.subTest(counts=counts), self.assertRaises(ValueError):
                calculate_burn_batch(counts, self.config, state)
        self.assertEqual(state, ScoreState())
        for args in ((True, 1, ()), (1, -1, ()), (1, 1, ((1, 2), (1, 3))), (1, 1, ((0, 5),))):
            with self.subTest(args=args), self.assertRaises(ValueError):
                ScoreConfig(*args)
