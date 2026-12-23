"""Full known horizon, goal and resource boundaries for the APK planner."""
from dataclasses import replace
import unittest

from pns_minigamer.core.block_stacker import BlockStackerSnapshot, StackCard, StackLayer, valid_placements
from pns_minigamer.core.block_stacker_apk_rules import simulate_apk_placement
from pns_minigamer.core.block_stacker_full_buffer import FullBufferLimits, _route_rank, search_full_buffer


def card(identity,colour,count=1,pos=0):
    return StackCard(identity,pos,(StackLayer(colour,count),))


class FullBufferTests(unittest.TestCase):
    def test_width_one_keeps_the_first_equal_candidate_on_each_layer(self):
        result = search_full_buffer(self.state, limits=replace(self.limits, beam_width=1))
        self.assertEqual([(step.card_id, step.cell_id) for step in result.moves], [(1, 1), (2, 2), (3, 3)])
        self.assertEqual(result.beam_pruned, 5 + 9)
        self.assertEqual(result.visited_nodes, 6 + 10 + 4)

    def setUp(self):
        self.state=BlockStackerSnapshot((),(1,2,3,8,9,10),0,(card(1,1),),
                                       ((card(2,2),card(3,3)),),())
        self.limits=FullBufferLimits(beam_width=16,max_nodes=2000,time_limit_seconds=2)

    def test_every_known_future_card_is_consumed_and_route_replays(self):
        before=self.state.to_dict()
        result=search_full_buffer(self.state,limits=self.limits)
        self.assertEqual(result.known_buffer_cards,3)
        self.assertEqual(len(result.moves),3)
        self.assertEqual(result.moves[0].card_id,1)
        state=self.state
        for action in result.moves:
            state=simulate_apk_placement(state,action.card_id,action.cell_id).snapshot
            self.assertEqual(state.score,action.score_after)
        self.assertEqual(state,result.snapshot)
        self.assertTrue(result.full_buffer_consumed)
        self.assertFalse(result.goal_reached)
        self.assertFalse(result.unknown_future_predicted)
        self.assertTrue(valid_placements(state))
        self.assertEqual(self.state.to_dict(),before)

    def test_equal_ranks_keep_the_first_route_for_both_objectives(self):
        state = replace(self.state, waits=(card(7, 1), card(5, 2)), refreshs=())
        for objective in ("score", "space"):
            result = search_full_buffer(state, limits=self.limits, objective=objective,
                                        first_cells=frozenset({9, 10}))
            self.assertEqual([(move.card_id, move.cell_id) for move in result.moves], [(7, 9), (5, 1)])
            self.assertEqual(result.visited_nodes, 24)

    def test_space_objective_prefers_more_free_cells_over_score(self):
        score_rich=replace(self.state,cards=(card(90,1,pos=1),),score=50)
        space_rich=replace(self.state,score=40)
        self.assertGreater(_route_rank(score_rich,"score"),_route_rank(space_rich,"score"))
        self.assertGreater(_route_rank(space_rich,"space"),_route_rank(score_rich,"space"))

    def test_space_objective_still_consumes_and_replays_the_whole_known_buffer(self):
        result=search_full_buffer(self.state,limits=self.limits,objective="space")
        self.assertEqual(result.objective,"space")
        self.assertEqual(len(result.moves),3)
        self.assertTrue(result.full_buffer_consumed)
        state=self.state
        for action in result.moves:
            state=simulate_apk_placement(state,action.card_id,action.cell_id).snapshot
            self.assertEqual(state.score,action.score_after)
        self.assertEqual(state,result.snapshot)

    def test_resource_limited_prefix_is_not_selectable(self):
        result=search_full_buffer(self.state,limits=replace(self.limits,max_nodes=1))
        self.assertEqual(result.stop_reason,'node_limit')
        self.assertFalse(result.moves)
        self.assertEqual(result.snapshot,self.state)
        self.assertFalse(result.full_buffer_consumed)

    def test_first_cell_restriction_preserves_the_whole_future_horizon(self):
        result=search_full_buffer(self.state,limits=self.limits,first_cells=frozenset({9}))
        self.assertEqual(result.moves[0].cell_id,9)
        self.assertEqual(len(result.moves),3)
        # Later cards must be allowed elsewhere, after cell9 is occupied.
        self.assertTrue(any(move.cell_id!=9 for move in result.moves[1:]))
        state=self.state
        for move in result.moves:
            state=simulate_apk_placement(state,move.card_id,move.cell_id).snapshot
        self.assertEqual(state,result.snapshot)
        self.assertTrue(result.full_buffer_consumed)

    def test_empty_first_cell_restriction_returns_no_prefix_or_action(self):
        result=search_full_buffer(self.state,limits=self.limits,first_cells=frozenset())
        self.assertFalse(result.moves)
        self.assertFalse(result.best_prefix)
        self.assertEqual(result.visited_nodes,0)
        self.assertEqual(result.snapshot,self.state)

    def test_invalid_first_cells_are_rejected_before_search(self):
        state=replace(self.state,cards=(card(9,1,1,1),))
        for value in ({2},[2],frozenset({True}),frozenset({'2'})):
            with self.subTest(value=value),self.assertRaises(TypeError):
                search_full_buffer(state,first_cells=value)
        for value in (frozenset({1}),frozenset({35}),frozenset({0})):
            with self.subTest(value=value),self.assertRaises(ValueError):
                search_full_buffer(state,first_cells=value)

    def test_complete_known_buffer_that_fills_board_is_not_a_surviving_plan(self):
        state=replace(self.state,cells=(1,2),cards=(card(9,1,9,1),),
                      waits=(card(1,1),card(2,2),card(3,3)),refreshs=())
        result=search_full_buffer(state,limits=self.limits)
        self.assertFalse(result.moves)
        self.assertTrue(result.best_prefix)
        self.assertEqual(result.best_prefix[-1].score_after,10)
        self.assertEqual(result.snapshot,state)

    def test_active_unlock_and_goal_can_finish_before_unknown_future(self):
        state=replace(self.state,cells=tuple(range(1,36)),score=449,
                      cards=(card(1,8,3,11),card(8,8,7,18)),
                      waits=(card(100,5,10),),refreshs=(),lock_score_cards=((1,450),))
        result=search_full_buffer(state,goal=475,limits=self.limits)
        self.assertTrue(result.goal_reached)
        self.assertEqual(result.snapshot.score,475)
        self.assertEqual(len(result.moves),1)
        self.assertFalse(result.snapshot.lock_score_cards)

    def test_full_buffer_route_continues_after_reaching_goal_mid_queue(self):
        state=replace(self.state,cells=tuple(range(1,36)),score=449,
                      cards=(card(1,8,3,11),card(8,8,7,18)),
                      waits=(card(100,5,10),card(101,2,1)),refreshs=(),
                      lock_score_cards=((1,450),))
        result=search_full_buffer(state,goal=475,limits=self.limits)
        self.assertTrue(result.goal_reached)
        self.assertTrue(result.full_buffer_consumed)
        self.assertEqual(len(result.moves),2)
        self.assertEqual(result.moves[0].score_after,475)
        self.assertEqual(result.snapshot.score,475)

    def test_already_won_and_empty_horizon_are_distinct(self):
        won=search_full_buffer(replace(self.state,score=600),limits=self.limits)
        self.assertTrue(won.goal_reached)
        self.assertFalse(won.full_buffer_consumed)
        self.assertEqual(won.stop_reason,'goal_already_reached')
        empty=search_full_buffer(replace(self.state,waits=(),refreshs=()),limits=self.limits)
        self.assertFalse(empty.goal_reached)
        self.assertTrue(empty.full_buffer_consumed)
        self.assertFalse(empty.moves)

    def test_limits_never_shorten_the_requested_buffer(self):
        for state,limits in ((self.state,replace(self.limits,max_known_cards=2)),
                             (replace(self.state,refreshs=((),)),self.limits),
                             (replace(self.state,waits=()),self.limits)):
            with self.subTest(state=state),self.assertRaises(ValueError):
                search_full_buffer(state,limits=limits)
        for values in ({'beam_width':True},{'max_nodes':0},{'time_limit_seconds':float('nan')}):
            with self.assertRaises(ValueError):
                FullBufferLimits(**values)
        with self.assertRaises(ValueError):
            search_full_buffer(self.state,objective="points")

    def test_cancellation_does_not_return_a_partial_action(self):
        result=search_full_buffer(self.state,limits=self.limits,cancel_check=lambda:True)
        self.assertEqual(result.stop_reason,'cancelled')
        self.assertEqual(result.visited_nodes,0)
        self.assertFalse(result.moves)
        self.assertEqual(result.snapshot,self.state)
        with self.assertRaises(TypeError):
            search_full_buffer(self.state,cancel_check=True)

    def test_source_model_overflow_is_not_selected_as_an_executable_route(self):
        state=replace(self.state,cells=tuple(range(1,36)),
            cards=tuple(card(10+i,1,10,pos) for i,pos in enumerate((1,2,3,8,9,10,15,16))),
            waits=(card(100,7),),refreshs=())
        raw=simulate_apk_placement(state,100,35)
        self.assertEqual(raw.combo_state.combo_times,8)
        self.assertEqual(raw.snapshot.score,206)
        result=search_full_buffer(state,goal=200,limits=self.limits)
        self.assertFalse(result.moves)
        self.assertFalse(result.goal_reached)
        self.assertFalse(result.best_prefix)
        self.assertEqual(result.snapshot,state)
        self.assertTrue(any('overflow' in reason for reason,count in result.unsupported))

    def test_seventh_burn_at_the_combo_cap_remains_selectable(self):
        state=replace(self.state,cells=tuple(range(1,36)),
            cards=tuple(card(10+i,1,10,pos) for i,pos in enumerate((1,2,3,8,9,10,15))),
            waits=(card(100,7),),refreshs=())
        result=search_full_buffer(state,goal=190,limits=self.limits)
        self.assertTrue(result.moves)
        self.assertTrue(result.goal_reached)
        self.assertEqual(result.snapshot.score,196)
        self.assertFalse(result.unsupported)


if __name__=='__main__':
    unittest.main()
