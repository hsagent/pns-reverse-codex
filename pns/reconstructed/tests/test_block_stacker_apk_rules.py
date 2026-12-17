"""APK source profile: synthetic branches and independent recorded endpoints."""
from dataclasses import replace
import json
from pathlib import Path
import unittest

from pns_minigamer.core.block_stacker import BlockStackerSnapshot, StackCard, StackLayer, normalize_snapshot
from pns_minigamer.core.block_stacker_apk_rules import (
    APK_PASS_SCORES,
    APK_SCORE_CONFIG,
    apk_level_goal,
    calculate_apk_burn_batch,
    simulate_apk_merge_waves,
    simulate_apk_placement,
)
from pns_minigamer.core.block_stacker_checkpoint import compare_checkpoint
from pns_minigamer.core.block_stacker_score import ScoreState, calculate_burn_batch
from pns_minigamer.core.block_stacker_solver import InvalidPlacementError, UnsupportedSimulationError


def card(identity, pos, *layers):
    return StackCard(identity, pos, tuple(StackLayer(*layer) for layer in layers))


class ApkScoreTests(unittest.TestCase):
    def test_recovered_table_and_first_double_burn(self):
        self.assertEqual(APK_SCORE_CONFIG.combo_scores, ((1,6),(2,12),(3,18),(4,24),(5,30),(6,36)))
        self.assertEqual(calculate_apk_burn_batch((12,11),ScoreState()).total_score,29)
        self.assertEqual(calculate_apk_burn_batch((10,11,12),ScoreState()).total_score,51)

    def test_separate_waves_pay_only_new_bonus_up_to_the_cap(self):
        state=ScoreState()
        for expected in (0,6,12,18,24,30,36):
            result=calculate_apk_burn_batch((10,),state)
            self.assertEqual(result.combo_score,expected)
            state=result.state
        self.assertEqual(state,ScoreState(7,6))

    def test_apk_overflow_is_not_the_native_saturation_policy(self):
        state=ScoreState(7,6)
        self.assertEqual(calculate_apk_burn_batch((10,),state).combo_score,126)
        self.assertEqual(calculate_burn_batch((10,),APK_SCORE_CONFIG,state).combo_score,0)
        self.assertEqual(calculate_apk_burn_batch((10,)*8,ScoreState()).total_score,206)

    def test_empty_wave_and_invalid_inputs(self):
        state=ScoreState(2,1)
        self.assertIs(calculate_apk_burn_batch((),state).state,state)
        for counts in ([10],(True,),(-1,),(1.5,)):
            with self.subTest(counts=counts),self.assertRaises(ValueError):
                calculate_apk_burn_batch(counts,ScoreState())
        with self.assertRaises(ValueError):
            calculate_apk_burn_batch((10,),ScoreState(1,6))


class ApkPlacementTests(unittest.TestCase):
    def setUp(self):
        self.before=BlockStackerSnapshot(
            cards=(card(1,11,(8,3)),card(8,18,(8,7))),
            cells=tuple(range(1,36)),score=449,
            waits=(card(100,0,(5,10)),),refreshs=(),
            lock_score_cells=(),lock_score_cards=((1,450),))

    def test_active_unlock_continues_same_turn_combo(self):
        saved=self.before.to_dict()
        result=simulate_apk_placement(self.before,100,33)
        self.assertEqual(result.snapshot.score,475)
        self.assertEqual(result.combo_state,ScoreState(2,1))
        self.assertEqual(result.source_steps,('#33','u11','18_11','#11'))
        self.assertFalse(result.snapshot.cards)
        self.assertEqual(result.unlock_events[0].cells,(11,))
        self.assertEqual(self.before.to_dict(),saved)
        self.assertFalse(result.snapshot.solver_ready)

    def test_two_unlocks_and_simultaneous_second_wave(self):
        before=replace(self.before,cards=self.before.cards+(card(2,24,(7,3)),card(9,17,(7,7))),
                       lock_score_cards=((1,450),(2,450)))
        result=simulate_apk_placement(before,100,33)
        self.assertEqual(result.snapshot.score,497)
        self.assertEqual(result.combo_state,ScoreState(3,2))
        self.assertEqual(result.unlock_events[0].cells,(11,24))
        self.assertFalse(result.snapshot.lock_score_cards)
        self.assertFalse(result.snapshot.cards)

    def test_cell_unlock_clears_both_cell_and_card_locks(self):
        before=replace(self.before,lock_score_cells=((11,450),),lock_score_cards=((1,500),))
        result=simulate_apk_placement(before,100,33)
        self.assertEqual(result.snapshot.score,475)
        self.assertFalse(result.snapshot.lock_score_cells)
        self.assertFalse(result.snapshot.lock_score_cards)

    def test_empty_cell_unlock_and_real_preview_refill(self):
        future=(card(200,0,(1,2)),card(201,0,(2,3)),card(202,0,(3,4)))
        before=replace(self.before,cards=(),lock_score_cells=((19,450),),lock_score_cards=(),
                       refreshs=(future,))
        result=simulate_apk_placement(before,100,33)
        self.assertEqual(result.snapshot.score,459)
        self.assertEqual(result.unlock_events[0].cells,(19,))
        self.assertEqual(result.snapshot.waits,future)
        self.assertEqual(result.snapshot.refreshs,())

    def test_overflow_planning_unlock_score_is_separate_from_display_score(self):
        before=replace(self.before,score=0,
            cards=(card(1,1,(4,1),(1,10)),card(2,2,(4,1)),card(99,35,(2,1)))+
                  tuple(card(10+i,pos,(1,10)) for i,pos in enumerate((4,10,17,24,30,31,32))),
            waits=(card(100,0,(7,1)),),lock_score_cards=((99,300),))
        result=simulate_apk_placement(before,100,7)
        self.assertEqual(result.snapshot.score,206)
        self.assertEqual(result.unlock_events[0].score,206)
        self.assertEqual(result.unlock_events[0].planning_score,332)
        self.assertFalse(result.snapshot.lock_score_cards)

    def test_overdue_unknown_score_illegal_moves_and_bounds_fail_closed(self):
        for before in (replace(self.before,score=450),replace(self.before,score_exact=False),
                       replace(self.before,waits=(card(100,0,(0,10)),))):
            with self.assertRaises(UnsupportedSimulationError):
                simulate_apk_placement(before,100,33)
        for args in ((100,11),(101,33),(True,33),(100,True)):
            with self.subTest(args=args),self.assertRaises(InvalidPlacementError):
                simulate_apk_placement(self.before,*args)
        with self.assertRaises(ValueError):
            simulate_apk_placement(self.before,100,33,max_iterations=0)
        with self.assertRaises(UnsupportedSimulationError):
            simulate_apk_placement(self.before,100,33,max_iterations=1)

    def test_four_mixed_neighbours_do_not_invent_a_missing_source_branch(self):
        before=replace(self.before,score=0,lock_score_cards=(),
                       cards=tuple(card(i+1,pos,(2,1),(1,1)) for i,pos in enumerate((10,11,16,18))),
                       waits=(card(100,0,(1,1)),))
        with self.assertRaisesRegex(UnsupportedSimulationError,'>=4 mixed'):
            simulate_apk_placement(before,100,17)

    def test_first_eighteen_independent_new_round_endpoints(self):
        root=Path(__file__).parent/'fixtures'
        initial=json.loads((root/'block_stacker_new_round0_buffer18.json').read_text())
        trace=json.loads((root/'block_stacker_new_round18_confirmed.json').read_text())
        state=normalize_snapshot(initial['snapshot'])
        for row in trace['checkpoints']:
            result=simulate_apk_placement(state,*row['action'])
            observed=normalize_snapshot(row['after'])
            self.assertTrue(compare_checkpoint(result.snapshot,observed).matches_known_state,row['action'])
            state=observed

    def test_recorded_boards_scores_queues_and_lock_removal(self):
        checked=0
        for file in (Path(__file__).parent/'fixtures').glob('block_stacker*.json'):
            raw=json.loads(file.read_text(encoding='utf-8-sig'))
            if 'before' not in raw or 'after' not in raw:
                continue
            actions=raw.get('performed_actions',raw.get('actions'))
            if actions is None:
                actions=[raw.get('performed_action',raw.get('action'))]
            with self.subTest(fixture=file.name):
                state=normalize_snapshot(raw['before'])
                for index,action in enumerate(actions):
                    if isinstance(action,dict):
                        action=(action['card_id'],action['cell_id'])
                    state=simulate_apk_placement(state,*action).snapshot
                    scores=raw.get('observed_scores',raw.get('scores'))
                    if scores:
                        self.assertEqual(state.score,scores[index])
                result=compare_checkpoint(state,normalize_snapshot(raw['after']))
                self.assertTrue(result.matches_known_state,result.mismatched_fields)
                checked+=1
        self.assertEqual(checked,20)

    def test_live_300_unlock_starts_another_burn_in_the_same_placement(self):
        fixture=Path(__file__).parent/'fixtures'/'apk_profile_round2_live_phase4.json'
        raw=json.loads(fixture.read_text())
        row=next(r for r in raw['checkpoints'] if r['action']==[79,16])
        before=normalize_snapshot(row['before'])
        observed=normalize_snapshot(row['after'])
        self.assertEqual(before.score,289)
        self.assertIn((1,300),before.lock_score_cards)
        result=simulate_apk_placement(before,79,16)
        self.assertEqual(result.snapshot.score,319)
        self.assertTrue(compare_checkpoint(result.snapshot,observed).matches_known_state)
        self.assertEqual(result.source_steps,
                         ('16_9','#9','u11','4_11','11_18','11_4','#18'))
        self.assertEqual(len(result.unlock_events),1)
        unlocked=result.unlock_events[0]
        self.assertEqual((unlocked.after_step_index,unlocked.score,unlocked.planning_score),
                         (1,300,300))
        self.assertEqual((unlocked.cells,unlocked.card_ids),((11,),(1,)))
        self.assertEqual(result.snapshot.lock_score_cards,((2,450),))
        self.assertEqual(result.combo_state,ScoreState(2,1))
        self.assertFalse(result.snapshot.solver_ready)

    def test_live_450_unlock_rechecks_the_placed_card_and_exposes_cyan(self):
        fixture=Path(__file__).parent/'fixtures'/'apk_profile_round2_live_phase5.json'
        raw=json.loads(fixture.read_text())
        row=next(r for r in raw['checkpoints'] if r['action']==[110,16])
        before=normalize_snapshot(row['before'])
        observed=normalize_snapshot(row['after'])
        self.assertEqual(before.score,441)
        self.assertEqual(before.lock_score_cards,((2,450),))
        result=simulate_apk_placement(before,110,16)
        self.assertEqual(result.snapshot.score,452)
        self.assertTrue(compare_checkpoint(result.snapshot,observed).matches_known_state)
        self.assertEqual(result.source_steps,
                         ('16_15','#15','u24','16_24','24_30'))
        self.assertFalse(result.snapshot.lock_score_cards)
        self.assertEqual(len(result.unlock_events),1)
        unlocked=result.unlock_events[0]
        self.assertEqual((unlocked.after_step_index,unlocked.score,unlocked.planning_score),
                         (1,452,452))
        self.assertEqual((unlocked.cells,unlocked.card_ids),((24,),(2,)))
        exposed=next(c for c in result.snapshot.cards if c.card_id==2)
        self.assertEqual(exposed.layers[-1].colour,5)
        self.assertEqual(result.combo_state,ScoreState(1,0))
        self.assertFalse(result.snapshot.solver_ready)

    def test_actual_apk_profile_runtime_endpoints_include_extended_future_buffer(self):
        checked=0
        for file in (Path(__file__).parent/'fixtures').glob('apk_profile_round*_live_phase*.json'):
            raw=json.loads(file.read_text())
            for row in raw['checkpoints']:
                before=normalize_snapshot(row['before'])
                observed=normalize_snapshot(row['after'])
                result=simulate_apk_placement(before,*row['action'])
                comparison=compare_checkpoint(result.snapshot,observed)
                self.assertTrue(comparison.matches_known_state,(row['action'],comparison.mismatched_fields))
                self.assertEqual(list(result.source_steps),row['source_steps'])
                checked+=1
            if file.name=='apk_profile_round2_live_phase1.json':
                self.assertEqual(len(raw['checkpoints']),9)
                self.assertEqual(raw['checkpoints'][-1]['after']['score'],87)
        self.assertGreaterEqual(checked,24)

    def test_cardmaster_pass_level_goals_cover_all_204_rows_without_bool_coercion(self):
        self.assertEqual(len(APK_PASS_SCORES), 204)
        self.assertEqual(apk_level_goal(1), 80)
        self.assertEqual(apk_level_goal(10), 600)
        self.assertEqual(apk_level_goal(8601), 30)
        self.assertEqual(apk_level_goal(8612), 620)
        self.assertEqual(apk_level_goal(9630), 550)
        for invalid in (True, False, None, '1', 0, 999999):
            self.assertIsNone(apk_level_goal(invalid))

    def test_simulate_apk_merge_waves_replays_explicit_steps_and_saturation_modes(self):
        mixed = replace(
            self.before,
            score=0,
            lock_score_cards=(),
            cards=(
                card(1, 10, (2, 4), (1, 3)),
                card(2, 11, (2, 4), (1, 3)),
                card(3, 16, (2, 4), (1, 3)),
                card(4, 18, (2, 1), (1, 3)),
            ),
            waits=(card(100, 0, (1, 1)),),
        )
        replayed = simulate_apk_merge_waves(
            mixed,
            100,
            17,
            (((18, 17), (17, 10), (11, 10), (16, 10)), ((16, 10), (10, 11), (18, 11))),
        )
        self.assertEqual(replayed.snapshot.score, 32)
        self.assertEqual(
            [(c.card_id, c.cell_id) for c in replayed.snapshot.cards],
            [],
        )

        unlock_replay = simulate_apk_merge_waves(self.before, 100, 33, ((), ((18, 11),)))
        self.assertEqual(unlock_replay.snapshot, simulate_apk_placement(self.before, 100, 33).snapshot)

        overflow_board = replace(
            self.before,
            score=0,
            lock_score_cards=(),
            cards=tuple(card(10 + i, pos, (1, 10)) for i, pos in enumerate((1, 3, 5, 7, 15, 17, 19))),
            waits=(card(100, 0, (1, 10)),),
        )
        apk_overflow = simulate_apk_placement(overflow_board, 100, 21)
        saturated = simulate_apk_placement(overflow_board, 100, 21, saturate_combo=True)
        self.assertEqual(apk_overflow.snapshot.score, 206)
        self.assertEqual(saturated.snapshot.score, 206)

        two_wave_overflow = replace(
            self.before,
            score=0,
            lock_score_cards=(),
            cards=(card(1, 1, (2, 5), (1, 10)), card(2, 2, (2, 5))) + tuple(
                card(10 + i, pos, (1, 10)) for i, pos in enumerate((4, 10, 17, 24, 30, 31))
            ),
            waits=(card(100, 0, (7, 1)),),
        )
        self.assertEqual(simulate_apk_placement(two_wave_overflow, 100, 7).snapshot.score, 332)
        self.assertEqual(
            simulate_apk_placement(two_wave_overflow, 100, 7, saturate_combo=True).snapshot.score,
            206,
        )


if __name__=='__main__':
    unittest.main()
