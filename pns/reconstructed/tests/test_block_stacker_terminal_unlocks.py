"""Source-scheduler specifications; synthetic active cases are not live oracles."""
from dataclasses import replace
import json
from pathlib import Path
import unittest

from pns_minigamer.core.block_stacker import BlockStackerSnapshot, StackCard, StackLayer, normalize_snapshot
from pns_minigamer.core.block_stacker_checkpoint import compare_checkpoint
from pns_minigamer.core.block_stacker_score import ScoreConfig
from pns_minigamer.core.block_stacker_solver import BurnStep, MergeStep, UnsupportedSimulationError
from pns_minigamer.core.block_stacker_terminal_unlocks import simulate_terminal_unlock_placement


def card(identifier, cell, *layers):
    return StackCard(identifier, cell, tuple(StackLayer(*layer) for layer in layers))


class TerminalUnlockTests(unittest.TestCase):
    def setUp(self):
        self.config = ScoreConfig(1,1,((1,6),))
        self.before = BlockStackerSnapshot(
            cards=(card(1,11,(2,2),(8,3)), card(8,18,(8,7))),
            cells=(11,18,19,24,25,26), score=449,
            waits=(card(100,0,(5,10)),card(101,0,(6,2))),
            refreshs=((card(102,0,(1,1)),),),
            lock_score_cells=(), lock_score_cards=((1,450),))

    def run_move(self, before=None, limit=2):
        return simulate_terminal_unlock_placement(self.before if before is None else before,100,26,
            score_config=self.config,max_verified_burns=limit,recheck_exposed_donors=True)

    def test_active_terminal_unlock_keeps_combo_and_real_queues(self):
        saved = self.before.to_dict()
        result = self.run_move()
        self.assertEqual(result.snapshot.score,475)
        self.assertEqual(result.score_delta,26)
        self.assertEqual(result.combo_state.combo_times,2)
        self.assertEqual(result.combo_state.played_combo_times,1)
        self.assertEqual(result.steps,(BurnStep(26,5,10,1),MergeStep(11,18,8,3),BurnStep(18,8,10,2)))
        self.assertEqual(result.snapshot.lock_score_cards,())
        self.assertEqual(result.snapshot.cards,(card(1,11,(2,2)),))
        self.assertEqual(result.snapshot.waits,(self.before.waits[1],))
        self.assertEqual(result.snapshot.refreshs,self.before.refreshs)
        self.assertEqual(result.freed_cells,(26,18))
        self.assertEqual(result.freed_cards,(100,8))
        self.assertEqual(result.unlock_events[0].score,459)
        self.assertEqual(result.unlock_events[0].after_step_index,0)
        self.assertEqual(result.unlock_events[0].card_recheck_cells,(11,))
        self.assertEqual(result.mechanical_sequences,2)
        self.assertFalse(result.snapshot.solver_ready)
        self.assertEqual(self.before.to_dict(),saved)

    def test_solitary_burnable_unlocked_top_starts_second_sequence(self):
        before=replace(self.before,cards=(card(1,11,(8,10)),))
        result=self.run_move(before)
        self.assertEqual(result.snapshot.score,475)
        self.assertFalse(result.snapshot.cards)

    def test_sequential_unlocks_can_end_in_an_inert_second_card(self):
        before=replace(self.before,cards=self.before.cards+(card(2,24,(7,2)),),
                       lock_score_cards=((1,450),(2,470)))
        result=self.run_move(before)
        self.assertEqual(result.snapshot.score,475)
        self.assertEqual([event.unlocked_cards for event in result.unlock_events],[(1,),(2,)])
        self.assertEqual(result.snapshot.lock_score_cards,())
        self.assertEqual(result.mechanical_sequences,3)

    def test_burn_limit_is_for_the_entire_turn_not_each_restarted_sequence(self):
        saved=self.before.to_dict()
        with self.assertRaisesRegex(UnsupportedSimulationError,'verified burn score profile'):
            self.run_move(limit=1)
        self.assertEqual(self.before.to_dict(),saved)

    def test_nonterminal_crossing_does_not_silently_splice_old_suffix(self):
        before=replace(self.before,cards=self.before.cards+(card(9,25,(2,3)),),
                       waits=(card(100,0,(2,2),(5,10)),))
        with self.assertRaisesRegex(UnsupportedSimulationError,'final sole burn'):
            self.run_move(before)

    def test_simultaneous_burn_crossing_is_not_a_terminal_single_burn(self):
        before=replace(self.before,cards=self.before.cards+(card(9,25,(2,10)),))
        with self.assertRaisesRegex(UnsupportedSimulationError,'final sole burn'):
            self.run_move(before)

    def test_simultaneous_card_unlocks_and_cell_unlocks_still_reject(self):
        for before,reason in ((replace(self.before,lock_score_cards=((1,450),(2,450))),'Simultaneous'),
                              (replace(self.before,lock_score_cells=((19,450),)),'cell activation')):
            with self.subTest(reason=reason),self.assertRaisesRegex(UnsupportedSimulationError,reason):
                self.run_move(before)

    def test_overdue_unknown_score_and_unverified_third_burn_reject(self):
        with self.assertRaisesRegex(UnsupportedSimulationError,'overdue'):
            self.run_move(replace(self.before,score=450))
        with self.assertRaisesRegex(UnsupportedSimulationError,'exact starting score'):
            self.run_move(replace(self.before,score_exact=False))
        before=replace(self.before,cards=(card(1,11,(8,10)),card(2,24,(7,10))),
                       lock_score_cards=((1,450),(2,470)))
        with self.assertRaisesRegex(UnsupportedSimulationError,'verified burn score profile'):
            self.run_move(before)

    def test_absent_card_unlock_removes_lock_without_inventing_card(self):
        result=self.run_move(replace(self.before,cards=()))
        self.assertEqual(result.snapshot.score,459)
        self.assertFalse(result.snapshot.cards)
        self.assertFalse(result.snapshot.lock_score_cards)
        self.assertEqual(result.mechanical_sequences,1)

    def test_burn_then_merge_on_restart_does_not_guess_animation_interleaving(self):
        before=replace(self.before,cards=(card(1,11,(1,3),(8,10)),card(8,18,(1,7))))
        with self.assertRaisesRegex(UnsupportedSimulationError,'animation interleaving'):
            self.run_move(before,limit=3)

    def test_existing_live_inert_unlock_fixture_is_unchanged(self):
        raw=json.loads((Path(__file__).parent/'fixtures/block_stacker_confirmed310_inert_unlock.json').read_text())
        state=normalize_snapshot(raw['before'])
        for action,score in zip(raw['performed_actions'],raw['observed_scores']):
            result=simulate_terminal_unlock_placement(state,*action,score_config=self.config,max_verified_burns=2)
            self.assertEqual(result.snapshot.score,score)
            state=result.snapshot
        self.assertTrue(compare_checkpoint(state,normalize_snapshot(raw['after'])).matches_known_state)

    def test_first_eighteen_new_round_actual_endpoints_are_unchanged(self):
        root=Path(__file__).parent/'fixtures'
        baseline=json.loads((root/'block_stacker_new_round0_buffer18.json').read_text())
        trace=json.loads((root/'block_stacker_new_round18_confirmed.json').read_text())
        state=normalize_snapshot(baseline['snapshot'])
        for row in trace['checkpoints']:
            result=simulate_terminal_unlock_placement(state,*row['action'],score_config=self.config,
                max_verified_burns=2,recheck_exposed_donors=True)
            observed=normalize_snapshot(row['after'])
            self.assertTrue(compare_checkpoint(result.snapshot,observed).matches_known_state,row['action'])
            state=observed


if __name__=='__main__':
    unittest.main()
