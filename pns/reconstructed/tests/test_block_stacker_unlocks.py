"""Static-source contract; not evidence of live unlock/merge timing."""
from dataclasses import replace
import unittest

from pns_minigamer.core.block_stacker import BlockStackerSnapshot, StackCard, StackLayer
from pns_minigamer.core.block_stacker_unlocks import apply_score_unlocks


class BlockStackerUnlockTests(unittest.TestCase):
    def setUp(self):
        self.before = BlockStackerSnapshot(
            cards=(StackCard(900, 11, (StackLayer(8, 3),)),
                   StackCard(901, 24, (StackLayer(7, 3),))),
            cells=(11, 24), score=300, waits=(), refreshs=(),
            lock_score_cells=((8, 300), (9, 301)),
            lock_score_cards=((901, 450), (900, 300)),
        )

    def test_inclusive_threshold_and_card_id_distinct_from_cell_id(self):
        result = apply_score_unlocks(self.before)
        self.assertEqual(result.unlocked_cells, (8,))
        self.assertEqual(result.unlocked_cards, (900,))
        self.assertEqual(result.card_recheck_cells, (11,))
        self.assertEqual(result.snapshot.lock_score_cells, ((9, 301),))
        self.assertEqual(result.snapshot.lock_score_cards, ((901, 450),))

    def test_future_thresholds_remain_locked(self):
        before = replace(self.before, score=299)
        result = apply_score_unlocks(before)
        self.assertEqual(result.snapshot, before)
        self.assertEqual(result.card_recheck_cells, ())

    def test_lock_order_drives_rechecks_not_card_or_cell_sort_order(self):
        result = apply_score_unlocks(replace(self.before, score=450))
        self.assertEqual(result.unlocked_cards, (901, 900))
        self.assertEqual(result.card_recheck_cells, (24, 11))

    def test_absent_card_lock_is_removed_without_inventing_a_card(self):
        result = apply_score_unlocks(replace(self.before, lock_score_cards=((999, 100),)))
        self.assertEqual(result.unlocked_cards, (999,))
        self.assertEqual(result.card_recheck_cells, ())
        self.assertEqual(result.snapshot.cards, self.before.cards)

    def test_preserves_material_active_cells_and_input_and_is_idempotent(self):
        before = self.before.to_dict()
        result = apply_score_unlocks(self.before)
        self.assertEqual(self.before.to_dict(), before)
        self.assertEqual(result.snapshot.cards, self.before.cards)
        self.assertEqual(result.snapshot.cells, self.before.cells)
        self.assertEqual(result.snapshot.waits, self.before.waits)
        self.assertEqual(result.snapshot.refreshs, self.before.refreshs)
        self.assertEqual(result.snapshot.score, 300)
        self.assertEqual(apply_score_unlocks(result.snapshot).unlocked_cards, ())

    def test_unknown_score_is_rejected_even_if_no_locks_exist(self):
        with self.assertRaisesRegex(ValueError, "exact"):
            apply_score_unlocks(replace(self.before, score_exact=False,
                                       lock_score_cells=(), lock_score_cards=()))
