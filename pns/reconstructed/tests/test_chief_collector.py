import json
from pathlib import Path
import unittest

from pns_minigamer.core.chief_collector import (
    CollectorElement, CollectorShape, CollectorState, _gravity, collector_matches,
    collector_moves, parse_collector_payload, simulate_collector_move, solve_collector,
)
from pns_minigamer.core.match3_capture import (
    CollectorServerEvent, Match3StateReducer, Match3TcpAssembler,
    extract_match3_client_actions, extract_match3_server_events, summarize_match3_json_shape,
)
from pns_minigamer.core.traffic_json import TcpFlow, TcpPayloadRecord


def board(count=0):
    return {"elems": [{"row": 0, "col": c, "colorId": color, "elemType": 0}
                      for c, color in enumerate((1, 2, 1))],
            "shapes": [], "count": count, "maxCount": 10}


def frame(root):
    body = json.dumps(root, ensure_ascii=False).encode("utf-8")
    header = bytearray(47)
    header[:2] = b"\xfe "
    header[4:8] = (len(body) + 39).to_bytes(4, "big")
    header[43:47] = len(body).to_bytes(4, "big")
    return bytes(header) + body


def native_client_frame(root=None, *, command=202, destination=1253):
    # Observed 29-byte native envelope; body and sequence are synthetic.
    body = b"" if root is None else json.dumps(root, ensure_ascii=False).encode("utf-8")
    header = bytearray(29)
    header[:2] = b"\x91 "
    header[4:8] = (21 + len(body)).to_bytes(4, "big")
    header[8:16] = b"[{]}{}[]"  # Opaque sequence must never enter JSON scanning.
    header[16:20] = destination.to_bytes(4, "big")
    header[20:24] = command.to_bytes(4, "big")
    header[25:29] = len(body).to_bytes(4, "big")
    return bytes(header) + body


SERVER = TcpFlow("203.0.113.10", "192.0.2.10", 8013, 50000)
CLIENT = TcpFlow("192.0.2.10", "203.0.113.10", 50000, 8013)


def record(seq, payload, flow=SERVER):
    return TcpPayloadRecord(1, 0.0, flow, seq, payload)


def delta(count=1, batches=None, **fields):
    return CollectorServerEvent("delta", {"count": count, "tripleBatchActions": [] if batches is None else batches,
                                          **fields})


class CollectorRulesTests(unittest.TestCase):
    def test_parser_sanitizes_sorts_and_roundtrips(self):
        raw = board()
        raw.update(holderId="SECRET", battleId="SECRET", onlyId="SECRET", bizResult="SECRET")
        raw["elems"].reverse()
        state = parse_collector_payload(raw)
        self.assertEqual([e.col for e in state.elements], [0, 1, 2])
        self.assertEqual(parse_collector_payload(state.to_dict()), state)
        self.assertNotIn("SECRET", repr(state))

    def test_parser_rejects_invalid_coordinates_and_duplicate_elements(self):
        for value in (-1, 6, True, "1", None):
            raw = board()
            raw["elems"][0]["row"] = value
            with self.subTest(value=value), self.assertRaises(ValueError):
                parse_collector_payload(raw)
        raw = board()
        raw["elems"].append(raw["elems"][0])
        with self.assertRaises(ValueError):
            parse_collector_payload(raw)

    def test_shapes_reject_overlap_and_duplicate_ids(self):
        shape = {"id": 1, "posList": [{"row": 1, "col": 1}], "state": 1}
        for other in (shape, {**shape, "id": 2}):
            with self.subTest(other=other), self.assertRaises(ValueError):
                parse_collector_payload({**board(), "shapes": [shape, other]})

    def test_unknown_counter_names_do_not_escape_errors(self):
        with self.assertRaises(ValueError) as caught:
            parse_collector_payload({**board(), "targets": {"SECRET": 1}})
        self.assertNotIn("SECRET", str(caught.exception))

    def test_square_matching_is_title_dependent(self):
        grid = {(r, c): CollectorElement(r, c, 1) for r in (0, 1) for c in (0, 1)}
        self.assertEqual(collector_matches(grid, squares=False)[0], set())
        self.assertEqual(collector_matches(grid, squares=True)[0], set(grid))

    def test_unrelated_existing_match_does_not_legalize_a_swap(self):
        state = CollectorState(tuple(CollectorElement(0, c, 1) for c in range(3)) + (
            CollectorElement(4, 4, 2), CollectorElement(4, 5, 3)))
        self.assertNotIn(((4, 4), (4, 5)), collector_moves(state))

    def test_known_swap_clears_without_inventing_refill(self):
        state = CollectorState((CollectorElement(0, 0, 1), CollectorElement(0, 1, 2),
                                CollectorElement(0, 2, 1), CollectorElement(1, 1, 1)))
        move = ((0, 1), (1, 1))
        self.assertIn(move, collector_moves(state, squares=False))
        result = simulate_collector_move(state, move, squares=False)
        self.assertEqual((result.cleared_cells, result.cascades), (3, 1))
        self.assertGreater(result.score, 0)
        self.assertEqual(state.elements[1].color, 2)

    def test_type30_tap_activates_and_is_removed(self):
        state = CollectorState((CollectorElement(0, 0, 0, 30), CollectorElement(0, 5, 2),
                                CollectorElement(4, 0, 3), CollectorElement(0, 1, 1)))
        tap = ((0, 0), (0, 0))
        self.assertIn(tap, collector_moves(state))
        self.assertEqual(simulate_collector_move(state, tap).cleared_cells, 2)

    def test_special_activation_chains(self):
        state = CollectorState((CollectorElement(0, 0, 1, 1), CollectorElement(1, 1, 2, 3),
                                CollectorElement(1, 2, 3), CollectorElement(1, 5, 4)))
        result = simulate_collector_move(state, ((0, 0), (0, 0)))
        self.assertEqual(result.cleared_cells, 3)
        self.assertIn(4, [item.color for item in result.final_elements])

    def test_defense_grenade_clears_only_four_neighbors(self):
        positions = {(2, 2): 3, (1, 2): 0, (3, 2): 0, (2, 1): 0, (2, 3): 0,
                     (1, 1): 0, (2, 6): 0, (5, 2): 0}
        state = CollectorState(tuple(CollectorElement(r, c, i + 1, kind)
                                     for i, ((r, c), kind) in enumerate(positions.items())))
        result = simulate_collector_move(state, ((2, 2), (2, 2)), squares=False)
        self.assertEqual(result.cleared_cells, 5)
        self.assertEqual({item.color for item in result.final_elements}, {6, 7, 8})

    def test_colored_chest_requires_matching_adjacent_color(self):
        for color, expected in ((1, 1), (2, 0)):
            with self.subTest(color=color):
                state = CollectorState((CollectorElement(4, 0, 1), CollectorElement(4, 1, 2),
                                        CollectorElement(4, 2, 1), CollectorElement(3, 1, 1)),
                                       (CollectorShape(1, ((5, 1),), state=3, color=color),))
                result = simulate_collector_move(state, ((3, 1), (4, 1)), squares=False)
                self.assertEqual(result.obstacle_hits, expected)
                chest = next(item for item in result.final_elements if item.kind == 20)
                self.assertEqual(chest.state, 3 - expected)

    def test_pipe_ignores_adjacent_matches_and_loses_one_segment_to_bomb(self):
        state = CollectorState((CollectorElement(4, 0, 1), CollectorElement(4, 1, 2),
                                CollectorElement(4, 2, 1), CollectorElement(3, 1, 1)),
                               (CollectorShape(1, ((5, 1),), kind=22, state=3),))
        ordinary = simulate_collector_move(state, ((3, 1), (4, 1)), squares=False)
        self.assertEqual(ordinary.obstacle_hits, 0)
        state = CollectorState((CollectorElement(4, 1, 1, 1),), state.shapes)
        bomb = simulate_collector_move(state, ((4, 1), (4, 1)), squares=False)
        self.assertEqual(bomb.obstacle_hits, 1)
        self.assertEqual(next(item.state for item in bomb.final_elements if item.kind == 22), 2)

    def test_guardrail_retains_eight_hit_durability_from_server(self):
        state = CollectorState((CollectorElement(4, 1, 1, 1),),
                               (CollectorShape(1, ((5, 1),), kind=21, state=8),))
        result = simulate_collector_move(state, ((4, 1), (4, 1)), squares=False)
        self.assertEqual(result.obstacles_destroyed, 0)
        self.assertEqual(next(item.state for item in result.final_elements if item.kind == 21), 7)

    def test_line_four_creates_blast_and_five_creates_color_grenade(self):
        for length, kind in ((4, 1), (5, 2)):
            with self.subTest(length=length):
                pieces = tuple(CollectorElement(5, c, 2 if c == 1 else 1) for c in range(length))
                state = CollectorState(pieces + (CollectorElement(4, 1, 1),))
                result = simulate_collector_move(state, ((4, 1), (5, 1)), squares=False)
                self.assertEqual([(item.kind, item.color) for item in result.created_specials], [(kind, 1)])
                special = next(item for item in result.final_elements if item.kind == kind)
                self.assertEqual(special.cell, (1, 1))
                self.assertEqual(result.cascades, 1)  # Creation does not immediately activate it.
                self.assertEqual(state.grid()[5, 1].color, 2)

    def test_square_creates_defense_grenade_only_in_supported_profile(self):
        state = CollectorState((CollectorElement(4, 0, 1), CollectorElement(5, 0, 1),
                                CollectorElement(5, 1, 1), CollectorElement(4, 1, 2),
                                CollectorElement(4, 2, 1)))
        move = ((4, 1), (4, 2))
        result = simulate_collector_move(state, move, squares=True)
        self.assertEqual([item.kind for item in result.created_specials], [3])
        self.assertEqual(simulate_collector_move(state, move, squares=False).created_specials, ())

    def test_intersecting_matches_create_one_color_grenade_not_several_blasts(self):
        cells = {(3, 1), (3, 2), (3, 3), (2, 2), (4, 2)}
        grid = {cell: CollectorElement(*cell, 1) for cell in cells}
        matched, bonus = collector_matches(grid, squares=False)
        self.assertEqual((matched, bonus), (cells, 10000))
        state = CollectorState(tuple(grid.values()) + (CollectorElement(5, 2, 1, 1),))
        result = simulate_collector_move(state, ((5, 2), (5, 2)), squares=False)
        self.assertEqual([item.kind for item in result.created_specials], [2])

    def test_unfinished_color_goal_bonus_is_capped_across_all_clears(self):
        pieces = (CollectorElement(0, 0, 1, 2), CollectorElement(4, 4, 1), CollectorElement(5, 5, 1))
        remaining = simulate_collector_move(CollectorState(pieces, targets=(("1", 1),)), ((0, 0), (0, 0)))
        complete = simulate_collector_move(CollectorState(pieces, targets=(("1", 1),), clears=(("1", 1),)),
                                           ((0, 0), (0, 0)))
        self.assertEqual(remaining.score - complete.score, 1000)

    def test_match_hits_grouped_crate_once_for_multiple_adjacent_cells(self):
        state = CollectorState((CollectorElement(4, 0, 1), CollectorElement(4, 1, 2),
                                CollectorElement(4, 2, 1), CollectorElement(3, 1, 1)),
            (CollectorShape(1, ((5, 0), (5, 1), (5, 2)), state=2),))
        move = ((3, 1), (4, 1))
        self.assertIn(move, collector_moves(state, squares=False))
        result = simulate_collector_move(state, move, squares=False)
        self.assertEqual((result.obstacle_hits, result.obstacles_destroyed), (1, 0))

    def test_bomb_burned_tiles_outside_blast_do_not_deal_secondary_box_hits(self):
        # Live server Move #7 Wave 1: a blue (2) 3x3 bomb at (2, 1) blew up a purple (5)
        # tile at (3, 2) beside purple Box (3, 3) outside the blast -> 0 hits on Box.
        for box_color, burned_color in ((0, 2), (1, 1), (2, 1), (5, 5)):
            with self.subTest(box_color=box_color, burned_color=burned_color):
                state = CollectorState((CollectorElement(2, 1, 2, 1),
                                        CollectorElement(3, 2, burned_color)),
                                       (CollectorShape(3, ((3, 3),), color=box_color, state=3),))
                result = simulate_collector_move(state, ((2, 1), (2, 1)), squares=False)
                self.assertEqual(result.obstacle_hits, 0)

    def test_direct_bomb_coverage_does_not_bypass_box_color_filter(self):
        for box_color, expected in ((0, 1), (1, 1), (2, 0)):
            with self.subTest(box_color=box_color):
                state = CollectorState((CollectorElement(2, 2, 1, 1),),
                                       (CollectorShape(1, ((3, 3),), color=box_color, state=3),))
                result = simulate_collector_move(state, ((2, 2), (2, 2)), squares=False)
                self.assertEqual(result.obstacle_hits, expected)

    def test_bomb_direct_damage_covers_box_and_pipe_only_inside_blast(self):
        for kind in (1, 10, 3, 30):
            with self.subTest(kind=kind):
                inside = CollectorState((CollectorElement(2, 2, 1, kind),),
                                        (CollectorShape(1, ((2, 3),)),))
                self.assertEqual(
                    (simulate_collector_move(inside, ((2, 2), (2, 2)), squares=False).obstacle_hits,
                     simulate_collector_move(inside, ((2, 2), (2, 2)), squares=False).obstacles_destroyed),
                    (1, 1),
                )
                outside = CollectorState((CollectorElement(2, 2, 1, kind), CollectorElement(2, 3, 2)),
                                         (CollectorShape(1, ((2, 4),)),))
                self.assertEqual(simulate_collector_move(outside, ((2, 2), (2, 2)), squares=False).obstacle_hits, 0)
        pipe = CollectorShape(1, ((3, 2),), kind=22)
        state = CollectorState((CollectorElement(2, 2, 1, 1),), (pipe,))
        result = simulate_collector_move(state, ((2, 2), (2, 2)), squares=False)
        self.assertEqual((result.obstacle_hits, result.obstacles_destroyed), (1, 1))

    def test_color_clear_hits_neighbors_but_does_not_directly_clear_colored_crates(self):
        state = CollectorState((CollectorElement(0, 0, 1, 2), CollectorElement(4, 4, 1)), (
            CollectorShape(1, ((4, 5),)),
            CollectorShape(2, ((2, 2),), color=1),
        ))
        result = simulate_collector_move(state, ((0, 0), (0, 0)), squares=False)
        self.assertEqual((result.cleared_cells, result.obstacle_hits, result.obstacles_destroyed), (2, 1, 1))

    def test_crates_in_elems_receive_damage_without_double_counting_shapes(self):
        for kind in (20, 21):
            for grouped in (False, True):
                with self.subTest(kind=kind, grouped=grouped):
                    state = CollectorState((CollectorElement(2, 2, 1, 1),
                                            CollectorElement(2, 3, 0, kind)),
                                           (CollectorShape(1, ((2, 3),), kind=kind),) if grouped else ())
                    result = simulate_collector_move(state, ((2, 2), (2, 2)), squares=False)
                    self.assertEqual((result.obstacle_hits, result.obstacles_destroyed), (1, 1))

    def test_mixed_bomb_color_chain_damages_grouped_crate_once(self):
        state = CollectorState((CollectorElement(2, 2, 1, 1), CollectorElement(2, 3, 2, 2),
                                CollectorElement(4, 4, 2)),
                               (CollectorShape(1, ((3, 3), (4, 5)), state=2),))
        result = simulate_collector_move(state, ((2, 2), (2, 2)), squares=False)
        self.assertEqual((result.obstacle_hits, result.obstacles_destroyed), (1, 0))

    def test_invalid_taps_nonadjacent_and_obstacle_swaps_fail(self):
        state = CollectorState((CollectorElement(0, 0, 1), CollectorElement(0, 1, 0, 20),
                                CollectorElement(5, 6, 2)))
        for move in ((((0, 0), (0, 0))), (((0, 0), (0, 1))), (((0, 0), (5, 6)))):
            with self.subTest(move=move), self.assertRaises(ValueError):
                simulate_collector_move(state, move)

    def test_gravity_rises_from_bottom_and_preserves_order_around_blockers(self):
        grid = {(1, 0): CollectorElement(1, 0, 1), (2, 0): CollectorElement(2, 0, 3),
                (3, 0): CollectorElement(3, 0, 0, 20), (5, 0): CollectorElement(5, 0, 2)}
        _gravity(grid)
        self.assertEqual(set(grid), {(0, 0), (1, 0), (2, 0), (3, 0)})
        self.assertEqual([grid[r, 0].color for r in (0, 1, 2)], [1, 3, 2])
        self.assertEqual(grid[2, 0].cell, (2, 0))
        self.assertEqual(grid[3, 0].kind, 20)
        # Level 12 col-4 pattern: a bottom tile rises past two fixed chests, and legacy kind=30 moves too.
        two_chests = {
            (3, 3): CollectorElement(3, 3, 3, 20, 3),
            (4, 3): CollectorElement(4, 3, 0, 20, 3),
            (5, 3): CollectorElement(5, 3, 2),
            (3, 4): CollectorElement(3, 4, 0, 21, 2),
            (5, 4): CollectorElement(5, 4, 1, 30),
        }
        _gravity(two_chests)
        self.assertEqual(two_chests[0, 3], CollectorElement(0, 3, 2))
        self.assertEqual((two_chests[3, 3].kind, two_chests[4, 3].kind), (20, 20))
        self.assertNotIn((5, 3), two_chests)
        self.assertEqual(two_chests[0, 4], CollectorElement(0, 4, 1, 30))
        self.assertEqual(two_chests[3, 4].kind, 21)

    def test_pass_through_gravity_triggers_cascade_across_crate_on_comparison_board(self):
        board_path = (
            Path(__file__).resolve().parents[2]
            / "work" / "pns-minigamer-decompile" / "notes" / "collector-comparison-board-20261207.json"
        )
        raw = json.loads(board_path.read_text(encoding="utf-8"))
        state = parse_collector_payload(raw)
        cascade_swap = simulate_collector_move(state, ((1, 2), (1, 3)))
        bomb_tap = simulate_collector_move(state, ((0, 6), (0, 6)))
        self.assertEqual((cascade_swap.cascades, cascade_swap.cleared_cells, cascade_swap.obstacle_hits), (2, 6, 5))
        self.assertGreater(cascade_swap.score, bomb_tap.score)

    def test_final_move_suppresses_unactivated_special_creation_in_favor_of_goal(self):
        # Gravity-settled rows 0..1: cols 0..3 form a 4-line of non-target color 1;
        # cols 4..6 form a 3-line of target color 2.
        pieces = (
            CollectorElement(0, 0, 1), CollectorElement(0, 1, 3), CollectorElement(0, 2, 1), CollectorElement(0, 3, 1),
            CollectorElement(1, 1, 1),
            CollectorElement(0, 4, 2), CollectorElement(0, 5, 4), CollectorElement(0, 6, 2),
            CollectorElement(1, 5, 2),
        )
        make_blast = ((0, 1), (1, 1))
        clear_goal = ((0, 5), (1, 5))
        early = CollectorState(pieces, count=0, max_count=10, targets=(("2", 3),))
        self.assertGreater(
            simulate_collector_move(early, make_blast, squares=False).score,
            simulate_collector_move(early, clear_goal, squares=False).score,
        )
        last_turn = CollectorState(pieces, count=9, max_count=10, targets=(("2", 3),))
        blast_last = simulate_collector_move(last_turn, make_blast, squares=False)
        goal_last = simulate_collector_move(last_turn, clear_goal, squares=False)
        self.assertLess(blast_last.score, 1000)
        self.assertGreater(goal_last.score, blast_last.score)
        self.assertEqual(solve_collector(last_turn, squares=False).swap, clear_goal)
        # If target_types explicitly requires kind=1, creation on the final move keeps its value.
        collect_special = CollectorState(pieces, count=9, max_count=10, target_types=(("1", 1),))
        self.assertGreater(simulate_collector_move(collect_special, make_blast, squares=False).score, 5000)

    def test_two_step_lookahead_prefers_setup_over_greedy_single_step(self):
        # Gravity-settled board: greedy_move in col 6 hits a crate (~1900), while setup_move in col 2
        # (~400) raises (5,2)=1 to (2,2) so step 2 swaps (1,2)<->(2,2) into a 5-in-a-row stun grenade!
        pieces = (
            CollectorElement(0, 0, 5), CollectorElement(1, 0, 1),
            CollectorElement(0, 1, 6), CollectorElement(1, 1, 1),
            CollectorElement(0, 2, 3), CollectorElement(1, 2, 3), CollectorElement(2, 2, 4),
            CollectorElement(3, 2, 3), CollectorElement(4, 2, 5), CollectorElement(5, 2, 1),
            CollectorElement(0, 3, 6), CollectorElement(1, 3, 1),
            CollectorElement(0, 4, 5), CollectorElement(1, 4, 1),
            CollectorElement(0, 6, 2), CollectorElement(1, 6, 2), CollectorElement(2, 6, 7), CollectorElement(3, 6, 2),
        )
        shapes = (CollectorShape(1, ((0, 5),), kind=20, state=3),)
        state = CollectorState(pieces, shapes, count=0, max_count=10)
        setup_move = ((2, 2), (3, 2))
        greedy_move = ((2, 6), (3, 6))
        self.assertEqual(solve_collector(state, squares=False, lookahead=1).swap, greedy_move)
        best = solve_collector(state, squares=False, lookahead=2)
        self.assertEqual(best.swap, setup_move)

    def test_endgame_urgency_prioritizes_bottleneck_target_obstacle(self):
        # 3 moves left and 1 crate of durability 3 needed: must hit the crate now rather than form a 4-match away.
        pieces = (
            CollectorElement(4, 0, 1), CollectorElement(4, 1, 3), CollectorElement(4, 2, 1), CollectorElement(3, 1, 1),
            CollectorElement(0, 3, 2), CollectorElement(0, 4, 4), CollectorElement(0, 5, 2), CollectorElement(0, 6, 2),
            CollectorElement(1, 4, 2),
        )
        shapes = (CollectorShape(1, ((5, 1),), kind=20, state=3),)
        state = CollectorState(pieces, shapes, count=7, max_count=10, target_types=(("20", 1),))
        hit_crate = ((3, 1), (4, 1))
        self.assertEqual(solve_collector(state, squares=False).swap, hit_crate)

    def test_fence_guardrail_takes_per_contact_match_hits_and_direct_blast_only(self):
        fence_tr = CollectorShape(2, ((0, 5), (0, 6), (1, 5), (1, 6)), kind=21, state=2)
        # Vertical 4-match in col 4 touches both (0, 5) and (1, 5): 2 hits -> destroyed in one wave.
        match_two = CollectorState(
            (
                CollectorElement(0, 4, 5), CollectorElement(1, 4, 5),
                CollectorElement(2, 4, 3), CollectorElement(3, 4, 5),
                CollectorElement(2, 3, 5),
            ),
            (fence_tr,),
        )
        res_two = simulate_collector_move(match_two, ((2, 3), (2, 4)), squares=False)
        self.assertEqual((res_two.obstacle_hits, res_two.obstacles_destroyed), (2, 1))
        # Defense grenade at (0, 3) blows up (0, 4) beside (0, 5), outside blast_cells -> 0 fence hits.
        adj_blast_only = CollectorState(
            (CollectorElement(0, 3, 3, 3), CollectorElement(0, 2, 1), CollectorElement(0, 4, 2), CollectorElement(1, 3, 4)),
            (CollectorShape(2, ((0, 5), (0, 6), (1, 5), (1, 6)), kind=21, state=4),),
        )
        res_zero = simulate_collector_move(adj_blast_only, ((0, 3), (0, 3)))
        self.assertEqual(res_zero.obstacle_hits, 0)
        # 3x3 bomb at (2, 4) covers (1, 5) directly and blows up (1, 4), (2, 5) -> 1 direct hit, not 3.
        direct_corner = CollectorState(
            (
                CollectorElement(2, 4, 5, 1),
                CollectorElement(1, 3, 4), CollectorElement(1, 4, 1),
                CollectorElement(2, 3, 3), CollectorElement(2, 5, 4),
                CollectorElement(3, 3, 5), CollectorElement(3, 4, 1), CollectorElement(3, 5, 2),
            ),
            (CollectorShape(2, ((0, 5), (0, 6), (1, 5), (1, 6)), kind=21, state=4),),
        )
        res_one = simulate_collector_move(direct_corner, ((2, 4), (2, 4)))
        self.assertEqual(res_one.obstacle_hits, 1)

    def test_solver_balances_scarce_color_deficit_and_target_obstacle_pace(self):
        # Live round reproduction (moves 11/14 and 12/14): need 9 blue ('2') and 2 fences ('21').
        rows_m13 = (
            (0, 0, 3, 5, 2, 0, 0),
            (0, 0, 2, 3, 4, 0, 0),
            (1, 4, 5, 2, 1, 4, 2),
            (2, 3, 2, 1, 4, 1, 2),
            (2, 1, 4, 3, 5, 5, 1),
            (5, 3, 3, 4, 5, 4, 3),
        )
        elems_m13 = tuple(
            CollectorElement(r, c, color, 3 if (r, c) == (2, 1) else 0)
            for r, row in enumerate(rows_m13)
            for c, color in enumerate(row)
            if color > 0
        )
        state_m13 = CollectorState(
            elems_m13,
            (
                CollectorShape(1, ((0, 0), (0, 1), (1, 0), (1, 1)), kind=21, state=2),
                CollectorShape(2, ((0, 5), (0, 6), (1, 5), (1, 6)), kind=21, state=3),
            ),
            count=10, max_count=14,
            targets=(("2", 15), ("3", 15)), clears=(("2", 6), ("3", 18)),
            target_types=(("21", 4),), collect_types=(("21", 2),),
        )
        # With 4 moves left, ((2, 2), (2, 3)) collects 3 scarce blues + hits fence 1 while keeping fence 2 on pace (3 <= 3).
        self.assertEqual(solve_collector(state_m13).swap, ((2, 2), (2, 3)))

        rows_m14 = (
            (0, 0, 3, 5, 2, 0, 0),
            (0, 0, 2, 3, 4, 0, 0),
            (2, 1, 2, 2, 1, 4, 2),
            (2, 3, 4, 1, 4, 1, 2),
            (5, 4, 3, 3, 5, 5, 1),
            (3, 3, 5, 4, 5, 4, 3),
        )
        elems_m14 = tuple(
            CollectorElement(r, c, color)
            for r, row in enumerate(rows_m14)
            for c, color in enumerate(row)
            if color > 0
        )
        state_m14 = CollectorState(
            elems_m14,
            (
                CollectorShape(1, ((0, 0), (0, 1), (1, 0), (1, 1)), kind=21, state=1),
                CollectorShape(2, ((0, 5), (0, 6), (1, 5), (1, 6)), kind=21, state=3),
            ),
            count=11, max_count=14,
            targets=(("2", 15), ("3", 15)), clears=(("2", 6), ("3", 19)),
            target_types=(("21", 4),), collect_types=(("21", 2),),
        )
        # With 3 moves left, fence 2 (state=3) must be hit now so it does not fall behind pace (3 > 2).
        self.assertEqual(solve_collector(state_m14).swap, ((2, 4), (2, 5)))

    def test_square_plus_three_line_creates_defense_grenade_while_l_shape_creates_stun(self):
        # Live server Move #14 Wave 2: 5-cell overlap of a 2x2 square + 3-line spawns kind=3, not kind=2.
        square_plus_three = {(2, 4), (2, 5), (2, 6), (3, 4), (3, 5)}
        grid_sq3 = {cell: CollectorElement(*cell, 3) for cell in square_plus_three}
        self.assertEqual(collector_matches(grid_sq3, squares=True), (square_plus_three, 5000))
        state_sq3 = CollectorState(tuple(grid_sq3.values()) + (CollectorElement(0, 0, 1, 1),))
        res_sq3 = simulate_collector_move(state_sq3, ((0, 0), (0, 0)), squares=True)
        self.assertEqual([(e.kind, e.color) for e in res_sq3.created_specials], [(3, 3)])

        # 6-cell overlap of a 2x2 square + 4-line spawns Blast Grenade (kind=1).
        square_plus_four = {(2, 3), (2, 4), (2, 5), (2, 6), (3, 4), (3, 5)}
        grid_sq4 = {cell: CollectorElement(*cell, 3) for cell in square_plus_four}
        self.assertEqual(collector_matches(grid_sq4, squares=True), (square_plus_four, 5000))
        state_sq4 = CollectorState(tuple(grid_sq4.values()) + (CollectorElement(0, 0, 1, 1),))
        res_sq4 = simulate_collector_move(state_sq4, ((0, 0), (0, 0)), squares=True)
        self.assertEqual([(e.kind, e.color) for e in res_sq4.created_specials], [(1, 3)])

        # 5-cell L-intersection (horizontal 3-line + vertical 3-line) still spawns Stun Grenade (kind=2).
        l_shape = {(2, 4), (2, 5), (2, 6), (3, 4), (4, 4)}
        grid_l = {cell: CollectorElement(*cell, 3) for cell in l_shape}
        self.assertEqual(collector_matches(grid_l, squares=True), (l_shape, 10000))

    def test_cascade_match_with_detonating_special_spawns_at_min_group(self):
        # Live server Move #10 Waves 1-2: tapping (0, 2) Defense Grenade raises (1, 1) Stun Grenade
        # into row-0 4-match (0, 1)..(0, 4); server spawns the new Blast Grenade at min(group) = (0, 1).
        state = CollectorState(
            (
                CollectorElement(0, 0, 3), CollectorElement(0, 1, 4), CollectorElement(0, 2, 2, 3),
                CollectorElement(0, 3, 1), CollectorElement(0, 4, 5, 1),
                CollectorElement(1, 0, 1), CollectorElement(1, 1, 5, 2), CollectorElement(1, 2, 3),
                CollectorElement(1, 3, 5), CollectorElement(1, 4, 4),
                CollectorElement(2, 0, 1), CollectorElement(2, 1, 3), CollectorElement(2, 2, 5),
                CollectorElement(2, 3, 1), CollectorElement(2, 4, 4),
                CollectorElement(3, 0, 3), CollectorElement(3, 1, 5), CollectorElement(3, 2, 1),
                CollectorElement(3, 4, 2), CollectorElement(3, 5, 1), CollectorElement(3, 6, 5),
                CollectorElement(4, 0, 4), CollectorElement(4, 1, 2), CollectorElement(4, 2, 2),
                CollectorElement(4, 3, 4), CollectorElement(4, 4, 4),
                CollectorElement(5, 0, 2), CollectorElement(5, 1, 4), CollectorElement(5, 2, 5),
                CollectorElement(5, 3, 3), CollectorElement(5, 4, 5),
            ),
            (
                CollectorShape(2, ((0, 5), (0, 6), (1, 5), (1, 6)), kind=21, state=5),
                CollectorShape(3, ((3, 3),), kind=20, state=2, color=5),
                CollectorShape(5, ((4, 5), (4, 6), (5, 5), (5, 6)), kind=21, state=4),
            ),
        )
        res = simulate_collector_move(state, ((0, 2), (0, 2)))
        self.assertEqual((res.cascades, res.cleared_cells, res.obstacle_hits), (2, 14, 6))
        self.assertEqual(res.created_specials, (CollectorElement(0, 1, 5, 1),))

    def test_non_goal_obstacle_does_not_override_needed_color_on_final_move(self):
        # Gravity-settled final turn: Box (kind=20, color=5, state=1) is NOT in target_types=(('21', 4),),
        # while targets still need Yellow ('4'). Solver must clear Yellow rather than break non-goal Box.
        state = CollectorState(
            (
                CollectorElement(0, 0, 5), CollectorElement(0, 1, 5), CollectorElement(0, 2, 2),
                CollectorElement(1, 2, 5),
                CollectorElement(0, 4, 4), CollectorElement(0, 5, 4), CollectorElement(0, 6, 2),
                CollectorElement(1, 6, 4),
            ),
            (CollectorShape(3, ((0, 3),), kind=20, state=1, color=5),),
            count=14, max_count=15,
            targets=(("4", 15),), clears=(("4", 12),),
            target_types=(("21", 4),), collect_types=(("21", 4),),
        )
        self.assertEqual(solve_collector(state, squares=False).swap, ((0, 6), (1, 6)))

    def test_obstacle_only_endgame_hits_remaining_target_over_collateral_bombs(self):
        # All color goals are already complete; only Fence #5 (state=2) at (4,5)..(5,6) remains.
        # Even when a 4-match + Blast Grenade chain exists at top-left (0 hits), solver must hit Fence #5.
        rows = (
            (4, 1, 3, 3, 2, 3, 2),
            (1, 1, 2, 4, 3, 1, 4),
            (4, 3, 1, 1, 5, 4, 3),
            (1, 4, 5, 5, 2, 1, 2),
            (5, 2, 4, 3, 5, 0, 0),
            (2, 2, 3, 5, 4, 0, 0),
        )
        elems = tuple(
            CollectorElement(r, c, color, 1 if (r, c) == (0, 3) else 3 if (r, c) == (1, 3) else 0)
            for r, row in enumerate(rows)
            for c, color in enumerate(row)
            if color > 0
        )
        state = CollectorState(
            elems,
            (CollectorShape(5, ((4, 5), (4, 6), (5, 5), (5, 6)), kind=21, state=2),),
            count=11, max_count=16,
            targets=(("1", 15), ("5", 15)), clears=(("1", 32), ("5", 22)),
            target_types=(("21", 4),), collect_types=(("21", 3),),
        )
        for depth in (1, 2):
            with self.subTest(lookahead=depth):
                best = solve_collector(state, lookahead=depth)
                self.assertEqual(best.swap, ((3, 3), (3, 4)))
                self.assertEqual(best.obstacle_hits, 1)

    def test_obstacle_only_endgame_refreshes_feeder_columns_when_no_hit_exists(self):
        # All color goals complete, Fence #5 at (4,5)..(5,6) has 0 immediate hits.
        # Clearing col 5 above Fence #5 (r <= 3) shifts/refills (3, 5) right above the fence,
        # whereas a symmetric match at col 0 cannot refresh any neighbor of Fence #5.
        state = CollectorState(
            (
                CollectorElement(0, 0, 2), CollectorElement(1, 0, 2), CollectorElement(2, 0, 4),
                CollectorElement(3, 0, 2), CollectorElement(2, 1, 2),
                CollectorElement(0, 5, 3), CollectorElement(1, 5, 3), CollectorElement(2, 5, 4),
                CollectorElement(3, 5, 3), CollectorElement(2, 6, 3),
            ),
            (CollectorShape(5, ((4, 5), (4, 6), (5, 5), (5, 6)), kind=21, state=2),),
            count=10, max_count=16,
            targets=(("1", 15),), clears=(("1", 20),),
            target_types=(("21", 4),), collect_types=(("21", 3),),
        )
        self.assertEqual(solve_collector(state, squares=False, lookahead=1).swap, ((2, 5), (2, 6)))

    def test_consumed_special_cost_preserves_grenade_and_avoids_step2_double_count(self):
        # Live Log #3 Move #6: ((2, 6), (3, 6)) deals 5 hits, clears 12 tiles, and spawns 3:2:1,
        # strictly dominating ((1, 4), (2, 4)) (3 hits, 8 clears, spawns 3:2:1) once step-2 detonation
        # deducts the consumed special asset value instead of double-counting it.
        rows_m6 = (
            (0, 0, 1, 1, 5, 0, 0),
            (0, 0, 5, 3, 3, 0, 0),
            (2, 1, 3, 3, 5, 5, 3),
            (1, 1, 5, 0, 3, 4, 5),
            (0, 0, 1, 5, 3, 0, 0),
            (0, 0, 4, 3, 1, 0, 0),
        )
        state_m6 = CollectorState(
            tuple(CollectorElement(r, c, color) for r, row in enumerate(rows_m6)
                  for c, color in enumerate(row) if color > 0),
            (
                CollectorShape(1, ((0, 0), (0, 1), (1, 0), (1, 1)), kind=21, state=4),
                CollectorShape(2, ((0, 5), (0, 6), (1, 5), (1, 6)), kind=21, state=6),
                CollectorShape(3, ((3, 3),), kind=20, state=3, color=5),
                CollectorShape(4, ((4, 0), (5, 0), (5, 1), (4, 1)), kind=21, state=4),
                CollectorShape(5, ((4, 5), (4, 6), (5, 5), (5, 6)), kind=21, state=7),
            ),
            count=5, max_count=16,
            targets=(("1", 15), ("5", 15)), clears=(("1", 6), ("5", 1)),
            target_types=(("21", 4),), collect_types=(("3", 1),),
        )
        self.assertEqual(solve_collector(state_m6).swap, ((2, 6), (3, 6)))

        # Live Log #3 Move #7 (lookahead=1): ((2, 4), (2, 5)) preserves existing 3:2:1 AND spawns 5:2:1,
        # beating ((2, 3), (2, 4)) which burns 3:2:1 immediately.
        rows_m7 = (
            (0, 0, 1, 1, 5, 0, 0),
            (0, 0, 5, 3, 5, 0, 0),
            (2, 1, 5, 5, 3, 5, 3),
            (5, 5, 4, 0, 1, 4, 5),
            (0, 0, 5, 3, 2, 0, 0),
            (0, 0, 2, 1, 5, 0, 0),
        )
        state_m7 = CollectorState(
            tuple(CollectorElement(r, c, color, 2 if (r, c) == (2, 4) else 0)
                  for r, row in enumerate(rows_m7) for c, color in enumerate(row) if color > 0),
            (
                CollectorShape(1, ((0, 0), (0, 1), (1, 0), (1, 1)), kind=21, state=4),
                CollectorShape(2, ((0, 5), (0, 6), (1, 5), (1, 6)), kind=21, state=6),
                CollectorShape(3, ((3, 3),), kind=20, state=3, color=5),
                CollectorShape(4, ((4, 0), (5, 0), (5, 1), (4, 1)), kind=21, state=1),
                CollectorShape(5, ((4, 5), (4, 6), (5, 5), (5, 6)), kind=21, state=5),
            ),
            count=6, max_count=16,
            targets=(("1", 15), ("5", 15)), clears=(("1", 9), ("5", 1)),
            target_types=(("21", 4),), collect_types=(("3", 1),),
        )
        self.assertEqual(solve_collector(state_m7, lookahead=1).swap, ((2, 4), (2, 5)))

    def test_upward_gravity_does_not_invent_a_cascade_from_tiles_above(self):
        rows = {(4, 0): 1, (4, 1): 1, (4, 2): 2, (4, 3): 1,
                (3, 0): 3, (3, 2): 3, (5, 0): 4, (5, 1): 2, (5, 2): 4}
        state = CollectorState(tuple(CollectorElement(r, c, color) for (r, c), color in rows.items()))
        result = simulate_collector_move(state, ((4, 2), (4, 3)), squares=False)
        self.assertEqual((result.cleared_cells, result.cascades), (3, 1))

    def test_upward_gravity_forms_cascade_from_tiles_below(self):
        rows = {(2, 0): 3, (3, 0): 3,
                (4, 0): 1, (4, 1): 1, (4, 2): 2, (4, 3): 1, (5, 0): 3}
        state = CollectorState(tuple(CollectorElement(r, c, color) for (r, c), color in rows.items()))
        result = simulate_collector_move(state, ((4, 2), (4, 3)), squares=False)
        self.assertEqual((result.cleared_cells, result.cascades), (6, 2))

    def test_search_honors_turn_limit_and_cancellation(self):
        state = CollectorState((CollectorElement(0, 0, 1, 1),), count=10, max_count=10)
        self.assertIsNone(solve_collector(state).swap)
        state = CollectorState(state.elements)
        self.assertIsNone(solve_collector(state, cancel_check=lambda: True).swap)
        self.assertEqual(solve_collector(state).swap, ((0, 0), (0, 0)))
        for bad_depth, bad_beam in ((0, 8), (2, 0), (-1, 4)):
            with self.subTest(depth=bad_depth, beam=bad_beam), self.assertRaises(ValueError):
                solve_collector(state, lookahead=bad_depth, beam_width=bad_beam)
        calls = 0

        def cancel_on_second_step() -> bool:
            nonlocal calls
            calls += 1
            return calls > 2

        two_specials = CollectorState((CollectorElement(0, 0, 1, 1), CollectorElement(5, 6, 2, 1)))
        self.assertIsNone(solve_collector(two_specials, cancel_check=cancel_on_second_step).swap)


class CollectorCaptureTests(unittest.TestCase):
    def test_destroyed_obstacle_does_not_reappear_from_duplicate_elems(self):
        for kind in (20, 21, 22):
            with self.subTest(kind=kind):
                raw = {**board(), "elems": [{"row": 0, "col": 0, "colorId": 1, "elemType": 1},
                                           {"row": 1, "col": 1, "elemType": kind, "state": 1}],
                       "shapes": [{"id": 1, "posList": [{"row": 1, "col": 1}], "elemType": kind, "state": 1}]}
                reducer = Match3StateReducer()
                event, = extract_match3_server_events(raw)
                self.assertTrue(reducer.apply(event).current)
                changed = delta(batches=[{"elemActions": [{"elems": [
                    {"type": 1, "content": {"id": 1, "state": 0}}]}]}], row=0, col=0, type=0)
                outcome = reducer.apply(changed)
                self.assertTrue(outcome.current)
                self.assertNotIn((1, 1), outcome.snapshot.grid())
                self.assertEqual(outcome.snapshot.shapes, ())

    def test_pipe_shortening_uses_server_cells_and_updates_duplicate_element_state(self):
        raw = {**board(), "elems": [{"row": 0, "col": 0, "colorId": 1, "elemType": 1},
                                   {"row": 4, "col": 1, "elemType": 22, "state": 2},
                                   {"row": 5, "col": 1, "elemType": 22, "state": 2}],
               "shapes": [{"id": 1, "elemType": 22, "state": 2,
                           "posList": [{"row": 4, "col": 1}, {"row": 5, "col": 1}]}]}
        reducer = Match3StateReducer()
        reducer.apply(extract_match3_server_events(raw)[0])
        outcome = reducer.apply(delta(batches=[{"elemActions": [{"elems": [
            {"type": 1, "content": {"id": 1, "state": 1, "posList": [{"row": 5, "col": 1}]}}]}]}],
            row=0, col=0, type=0))
        self.assertTrue(outcome.current)
        self.assertNotIn((4, 1), outcome.snapshot.grid())
        self.assertEqual(outcome.snapshot.grid()[5, 1].state, 1)
        self.assertEqual(next(item.state for item in outcome.snapshot.elements if item.cell == (5, 1)), 1)
        self.assertEqual(outcome.snapshot.shapes[0].cells, ((5, 1),))

    def test_goal_type_counters_roundtrip_and_partial_delta_keeps_other_categories(self):
        raw = {**board(), "targetTypes": {"20": 4, "21": 2}, "collectTypes": {"20": 1},
               "targets": {"1": 5, "2": 8}, "clears": {"1": 2, "2": 4}}
        event, = extract_match3_server_events(raw)
        reducer = Match3StateReducer()
        baseline = reducer.apply(event).snapshot
        self.assertEqual(dict(baseline.target_types), {"20": 4, "21": 2})
        changed, = extract_match3_server_events({"count": 1, "row": 0, "col": 0, "type": 0,
            "tripleBatchActions": [], "clears": {"1": 3}, "collectTypes": {"20": 2}})
        outcome = reducer.apply(changed)
        self.assertTrue(outcome.current)
        self.assertEqual(dict(outcome.snapshot.target_types), {"20": 4, "21": 2})
        self.assertEqual(dict(outcome.snapshot.collect_types), {"20": 2})
        self.assertEqual(dict(outcome.snapshot.clears), {"1": 3, "2": 4})
        self.assertEqual(parse_collector_payload(outcome.snapshot.to_dict()), outcome.snapshot)

    def test_observed_9120_server_header_at_every_cut(self):
        payload = b"\x91 " + frame({"serverData": {"content": board()}})[2:]
        for cut in range(1, len(payload)):
            with self.subTest(cut=cut):
                stream = Match3TcpAssembler()
                self.assertEqual(stream.feed_record(record(100, payload[:cut])), ())
                events = stream.feed_record(record(100 + cut, payload[cut:]))
                self.assertEqual(len(events), 1)
                self.assertEqual(events[0].kind, "snapshot")

    def test_client_short_headers_and_idle_heartbeats_before_action(self):
        header = b"\x91 " + bytes(14)
        heartbeat = header + b"1764950123456"
        action = header + json.dumps({"battleId": 1, "row": 0, "col": 0, "type": 1}).encode()
        stream = Match3TcpAssembler(server_transport=False)
        sequence = 100
        for _ in range(220):
            self.assertEqual(stream.feed_record(record(sequence, heartbeat, CLIENT)), ())
            sequence += len(heartbeat)
        self.assertEqual(stream._segments, {})
        self.assertEqual(stream.feed_record(record(sequence, action, CLIENT)), ((0, 0, 1),))
        for cut in range(1, len(action)):
            with self.subTest(cut=cut):
                stream = Match3TcpAssembler(server_transport=False)
                self.assertEqual(stream.feed_record(record(100, action[:cut], CLIENT)), ())
                self.assertEqual(stream.feed_record(record(100 + cut, action[cut:], CLIENT)), ((0, 0, 1),))

    def test_native_29byte_header_supplies_command_at_every_tcp_cut(self):
        body = {"battleId": "SECRET", "row": 2, "col": 4}
        for command, direction in ((202, 1), (203, 2), (204, 0)):
            payload = native_client_frame(body, command=command)
            for cut in range(1, len(payload)):
                with self.subTest(command=command, cut=cut):
                    stream = Match3TcpAssembler(server_transport=False)
                    self.assertEqual(stream.feed_record(record(100, payload[:cut], CLIENT)), ())
                    result = stream.feed_record(record(100 + cut, payload[cut:], CLIENT))
                    self.assertEqual(result, ((2, 4, direction),))
                    self.assertEqual(stream.feed_record(record(100, payload, CLIENT)), ())
                    self.assertNotIn("SECRET", repr(result))
                    self.assertEqual(stream._segments, {})

    def test_native_heartbeat_view_and_multiple_commands_keep_their_own_headers(self):
        heartbeat = native_client_frame(command=0, destination=0)
        view = native_client_frame({"battleId": "SECRET"}, command=201)
        right = native_client_frame({"battleId": "SECRET", "row": 0, "col": 1})
        tap = native_client_frame({"battleId": "SECRET", "row": 1, "col": 2}, command=204)
        stream = Match3TcpAssembler(server_transport=False)
        sequence = 100
        for _ in range(220):
            self.assertEqual(stream.feed_record(record(sequence, heartbeat, CLIENT)), ())
            sequence += len(heartbeat)
        self.assertEqual(stream._segments, {})
        self.assertEqual(stream.feed_record(record(sequence, view + right + heartbeat + tap, CLIENT)),
                         ((0, 1, 1), (1, 2, 0)))

    def test_native_foreign_header_cannot_borrow_a_collector_body(self):
        body = {"dest": 1253, "cmd": 202, "data": {
            "battleId": "SECRET", "row": 2, "col": 4, "type": 1}}
        stream = Match3TcpAssembler(server_transport=False)
        self.assertEqual(stream.feed_record(record(100, native_client_frame(body, destination=1258), CLIENT)), ())

    def test_native_unknown_or_conflicting_command_invalidates_without_guessing(self):
        body = {"battleId": "SECRET", "row": 2, "col": 4}
        cases = ((body, 210), ({**body, "type": 0}, 202),
                 ({"cmd": 203, "data": body}, 202),
                 ({"destination": 1258, "data": body}, 202))
        for root, command in cases:
            with self.subTest(root=root, command=command):
                stream = Match3TcpAssembler(server_transport=False)
                self.assertEqual(stream.feed_record(record(100, native_client_frame(root, command=command), CLIENT)), (None,))
                self.assertEqual(stream.last_decode_issue, "action_schema")

    def test_native_client_invalid_length_never_falls_back_to_embedded_json(self):
        body = {"battleId": "SECRET", "row": 0, "col": 1, "type": 1}
        for at, value in ((4, 0), (25, 65537), (25, 1)):
            with self.subTest(offset=at, value=value):
                payload = bytearray(native_client_frame(body))
                payload[at:at + 4] = value.to_bytes(4, "big")
                with self.assertRaises(ValueError) as caught:
                    Match3TcpAssembler(server_transport=False).feed_record(record(100, bytes(payload), CLIENT))
                self.assertNotIn("SECRET", str(caught.exception))

    def test_native_command_after_heartbeat_waits_for_out_of_order_gap(self):
        stream = Match3TcpAssembler(server_transport=False)
        heartbeat = native_client_frame(command=0, destination=0)
        self.assertEqual(stream.feed_record(record(100, heartbeat, CLIENT)), ())
        start = 100 + len(heartbeat)
        payload = native_client_frame({"battleId": "SECRET", "row": 2, "col": 4})
        for cut in (1, 8, 16, 24, 29, len(payload) - 1):
            with self.subTest(cut=cut):
                current = Match3TcpAssembler(server_transport=False)
                current.feed_record(record(100, heartbeat, CLIENT))
                self.assertEqual(current.feed_record(record(start + cut, payload[cut:], CLIENT)), ())
                self.assertTrue(current.waiting_gap)
                self.assertEqual(current.feed_record(record(start, payload[:cut], CLIENT)), ((2, 4, 1),))
                self.assertFalse(current.waiting_gap)

    def test_invalid_board_schema_does_not_stop_transport_and_next_snapshot_recovers(self):
        stream = Match3TcpAssembler()
        malformed = frame({**board(), "targets": [1, 2]})
        invalid, = stream.feed_record(record(100, malformed))
        self.assertEqual(invalid.kind, "invalid")
        self.assertEqual(stream.last_decode_issue, "board_schema")
        reducer = Match3StateReducer()
        self.assertFalse(reducer.apply(invalid).current)
        snapshot, = stream.feed_record(record(100 + len(malformed), frame(board())))
        self.assertTrue(reducer.apply(snapshot).current)
        self.assertEqual(stream.last_decode_issue, "")

    def test_coalesced_client_heartbeat_and_action(self):
        header = b"\x91 " + bytes(14)
        action = {"body": {"battleId": "SECRET", "row": 0, "col": 1, "type": 2}}
        payload = header + b"1764950123456" + header + json.dumps(action).encode()
        stream = Match3TcpAssembler(server_transport=False)
        self.assertEqual(stream.feed_record(record(100, payload, CLIENT)), ((0, 1, 2),))

    def test_nested_string_envelopes_and_privacy(self):
        raw = {"serverData": {"battleId": "SECRET", "holderId": "SECRET",
                              "bizResult": json.dumps({"content": board()})}}
        events = extract_match3_server_events(raw)
        self.assertEqual(len(events), 1)
        self.assertIsNotNone(events[0].round_key)
        self.assertNotIn("SECRET", repr(events))
        self.assertNotIn("SECRET", repr(summarize_match3_json_shape(raw)))
        self.assertNotIn("holderId", repr(summarize_match3_json_shape(raw)))

    def test_partial_boards_and_unrelated_messages_are_ignored(self):
        for key in ("count", "maxCount", "shapes", "elems"):
            raw = board()
            del raw[key]
            self.assertEqual(extract_match3_server_events(raw), ())
        self.assertEqual(extract_match3_server_events({"cards": []}), ())

    def test_failed_result_cannot_be_accepted_as_board(self):
        event, = extract_match3_server_events({"serverData": {"result": -20001, "content": board()}})
        self.assertEqual(event.kind, "rejected")

    def test_client_actions_are_sanitized(self):
        self.assertEqual(extract_match3_client_actions({"data": {"battleId": "SECRET", "row": 0,
                                                                 "col": 1, "type": 2}}), ((0, 1, 2),))

    def test_native_command_supplies_swap_or_tap_without_a_type_field(self):
        for command, direction in ((202, 1), (203, 2), (204, 0)):
            for container in ("data", "body", "params", "clientData"):
                with self.subTest(command=command, container=container):
                    action = {"dest": 1253, "cmd": command, container: {
                        "battleId": "SECRET", "row": 2, "col": 4}}
                    self.assertEqual(extract_match3_client_actions(action), ((2, 4, direction),))
                    self.assertNotIn("SECRET", repr(extract_match3_client_actions(action)))

    def test_nested_command_context_and_string_body_are_resolved_together(self):
        action = {"payload": {"destination": 1253, "command": 202,
                              "body": json.dumps({"battleId": "SECRET", "row": 2, "col": 4})}}
        self.assertEqual(extract_match3_client_actions(action), ((2, 4, 1),))
        sibling = {"body": {"dest": 1253, "cmd": 202},
                   "data": {"battleId": "SECRET", "row": 2, "col": 4}}
        with self.assertRaises(ValueError):
            extract_match3_client_actions(sibling)

    def test_missing_or_unsupported_direction_never_defaults_to_a_tap(self):
        body = {"battleId": "SECRET", "row": 2, "col": 4}
        invalid = (body, {"data": body}, {"cmd": 202, "data": body},
                   {"dest": 1253, "data": body},
                   {"dest": 1253, "cmd": "202", "data": body},
                   {"dest": 1253, "cmd": 210, "data": body},
                   {"dest": 1253, "cmd": 202, "data": {**body, "type": 0}})
        for action in invalid:
            with self.subTest(action=action):
                with self.assertRaises(ValueError):
                    extract_match3_client_actions(action)

    def test_foreign_destination_cannot_supply_a_collector_action(self):
        body = {"battleId": "SECRET", "row": 2, "col": 4, "type": 1}
        for foreign in (1, 1258):
            with self.subTest(destination=foreign):
                self.assertEqual(extract_match3_client_actions({
                    "dest": foreign, "cmd": 202, "body": body}), ())
                self.assertEqual(extract_match3_client_actions({"dest": foreign, "cmd": 202,
                    "body": {"dest": 1253, "cmd": 202, "data": body}}), ())

    def test_every_server_frame_cut_and_retransmission(self):
        payload = frame({"serverData": {"content": board()}})
        for cut in range(1, len(payload)):
            with self.subTest(cut=cut):
                stream = Match3TcpAssembler()
                self.assertEqual(stream.feed_record(record(100, payload[:cut])), ())
                events = stream.feed_record(record(100 + cut, payload[cut:]))
                self.assertEqual(len(events), 1)
                self.assertEqual(events[0].kind, "snapshot")
                self.assertEqual(stream.feed_record(record(100, payload)), ())

    def test_nested_suffix_before_prefix_is_never_a_snapshot(self):
        payload = frame({"serverData": {"content": board()}})
        cut = payload.index(b'{"elems"')
        stream = Match3TcpAssembler()
        self.assertEqual(stream.feed_record(record(100 + cut, payload[cut:])), ())
        self.assertEqual(len(stream.feed_record(record(100, payload[:cut]))), 1)

    def test_disconnected_frame_waits_for_gap_and_keeps_order(self):
        first, second = frame(board()), frame(board(1))
        stream = Match3TcpAssembler()
        self.assertEqual(stream.feed_record(record(100, first[:60])), ())
        self.assertEqual(stream.feed_record(record(100 + len(first), second)), ())
        self.assertTrue(stream.waiting_gap)
        events = stream.feed_record(record(160, first[60:]))
        self.assertEqual([e.data["count"] for e in events], [0, 1])
        self.assertFalse(stream.waiting_gap)

    def test_gap_after_consumed_frame_is_detected(self):
        payload = frame(board())
        stream = Match3TcpAssembler()
        stream.feed_record(record(100, payload))
        self.assertEqual(stream.feed_record(record(101 + len(payload), frame(board(1)))), ())
        self.assertTrue(stream.waiting_gap)

    def test_conflicting_overlap_has_sanitized_error(self):
        stream = Match3TcpAssembler()
        stream.feed_record(record(100, frame(board())[:60]))
        with self.assertRaises(ValueError) as caught:
            stream.feed_record(record(150, b"SECRET"))
        self.assertNotIn("SECRET", str(caught.exception))

    def test_plain_server_json_is_never_promoted_after_a_frame(self):
        payload = frame(board())
        stream = Match3TcpAssembler()
        stream.feed_record(record(100, payload))
        with self.assertRaises(ValueError):
            stream.feed_record(record(100 + len(payload), json.dumps(board(1)).encode()))

    def test_invalid_lengths_fail_closed(self):
        payload = bytearray(frame(board()))
        payload[4:8] = (1).to_bytes(4, "big")
        with self.assertRaises(ValueError):
            Match3TcpAssembler().feed_record(record(100, bytes(payload)))

    def test_client_json_fragmentation_and_nested_suffix(self):
        payload = json.dumps({"body": {"battleId": 1, "row": 0, "col": 1, "type": 2}}).encode()
        cut = payload.index(b'{"battleId"')
        stream = Match3TcpAssembler(server_transport=False)
        self.assertEqual(stream.feed_record(record(100 + cut, payload[cut:], CLIENT)), ())
        self.assertEqual(stream.feed_record(record(100, payload[:cut], CLIENT)), ((0, 1, 2),))
        for cut in range(1, len(payload)):
            stream = Match3TcpAssembler(server_transport=False)
            self.assertEqual(stream.feed_record(record(100, payload[:cut], CLIENT)), ())
            self.assertEqual(stream.feed_record(record(100 + cut, payload[cut:], CLIENT)), ((0, 1, 2),))

    def test_flow_change_and_buffer_overflow_fail(self):
        stream = Match3TcpAssembler()
        stream.feed_record(record(100, b"\xfe"))
        with self.assertRaises(ValueError):
            stream.feed_record(record(101, b" ", CLIENT))
        with self.assertRaises(ValueError):
            Match3TcpAssembler().feed_record(record(100, b"x" * (1024 * 1024 + 1)))


class CollectorReducerTests(unittest.TestCase):
    def setUp(self):
        self.reducer = Match3StateReducer()
        self.reducer.apply(CollectorServerEvent("snapshot", board()))

    def test_swap_is_applied_once_after_client_action(self):
        before = self.reducer.current
        waiting = self.reducer.note_client_action((0, 0, 1))
        self.assertFalse(waiting.current)
        self.assertEqual(waiting.snapshot, before)
        outcome = self.reducer.apply(delta())
        self.assertTrue(outcome.current)
        self.assertEqual([e.color for e in outcome.snapshot.elements], [2, 1, 1])
        self.assertEqual(self.reducer.apply(delta()).status, "duplicate")

    def test_server_echo_can_supply_action(self):
        self.assertTrue(self.reducer.apply(delta(row=0, col=0, type=1)).current)

    def test_native_right_swap_preserves_unmatched_endpoint_in_line_four_example(self):
        # Full baseline and post-move colors independently checked on screen.
        # The supplies below are a synthetic reproduction, not retained traffic.
        rows = ((5, 5, 1, 4, 1, 2, 4), (1, 3, 2, 3, 4, 2, 1),
                (4, 4, 1, 4, 2, 3, 3), (4, 5, 3, 1, 5, 2, 5),
                (2, 4, 5, 1, 2, 4, 2), (1, 1, 0, 5, 3, 4, 5))
        raw = {"elems": [{"row": r, "col": c, "colorId": color,
                          "elemType": 20 if (r, c) == (5, 2) else 0,
                          "state": 2 if (r, c) == (5, 2) else 1}
                         for r, row in enumerate(rows) for c, color in enumerate(row)],
               "shapes": [], "count": 5, "maxCount": 8}
        self.reducer.apply(CollectorServerEvent("snapshot", raw))
        action, = extract_match3_client_actions({"dest": 1253, "cmd": 202,
            "data": {"battleId": "SECRET", "row": 2, "col": 4}})
        self.reducer.note_client_action(action)
        replacements = {(0, 5): (2, 1), (1, 5): (4, 0), (2, 5): (4, 0), (5, 5): (5, 0)}
        supplies = [{"supplyType": 0, "content": {"row": r, "col": c, "colorId": color,
                                                  "elemType": kind}}
                    for (r, c), (color, kind) in replacements.items()]
        outcome = self.reducer.apply(delta(6, [{"elemSupplies": supplies}]))
        self.assertTrue(outcome.current)
        expected = parse_collector_payload(raw).grid()
        expected[2, 4] = CollectorElement(2, 4, 3)
        expected.update({cell: CollectorElement(*cell, color, kind)
                         for cell, (color, kind) in replacements.items()})
        self.assertEqual(outcome.snapshot.grid(), expected)
        self.assertEqual(outcome.snapshot.max_count - outcome.snapshot.count, 2)

    def test_missing_initial_swap_invalidates(self):
        self.assertFalse(self.reducer.apply(delta()).current)

    def test_failed_delta_is_atomic_and_requires_full_snapshot(self):
        before = self.reducer.current
        self.reducer.note_client_action((0, 0, 1))
        batches = [{"elemActions": [{"elems": [{"type": 0, "content": {"row": 0, "col": 0}},
                                                {"type": 999, "content": {}}]}]}]
        self.assertFalse(self.reducer.apply(delta(batches=batches)).current)
        self.assertEqual(self.reducer.current, before)
        self.assertFalse(self.reducer.apply(delta(row=0, col=0, type=1)).current)
        self.assertTrue(self.reducer.apply(CollectorServerEvent("snapshot", board())).current)

    def test_gap_and_multiple_pending_actions_require_snapshot(self):
        self.assertFalse(self.reducer.apply(delta(2, row=0, col=0, type=1)).current)
        self.assertFalse(self.reducer.apply(delta(1, row=0, col=0, type=1)).current)
        self.reducer.apply(CollectorServerEvent("snapshot", board()))
        self.reducer.note_client_action((0, 0, 1))
        self.reducer.note_client_action((0, 1, 1))
        self.assertFalse(self.reducer.apply(delta(row=0, col=0, type=1)).current)

    def test_missing_count_and_mismatched_echo_invalidate(self):
        self.reducer.note_client_action((0, 0, 1))
        self.assertFalse(self.reducer.apply(delta(row=0, col=1, type=1)).current)
        self.reducer.apply(CollectorServerEvent("snapshot", board()))
        self.reducer.note_client_action((0, 0, 1))
        self.assertFalse(self.reducer.apply(CollectorServerEvent("delta", {"tripleBatchActions": []})).current)

    def test_stale_snapshot_does_not_restore_pending_board(self):
        self.reducer.note_client_action((0, 0, 1))
        self.assertFalse(self.reducer.apply(CollectorServerEvent("snapshot", board())).current)
        self.assertTrue(self.reducer.apply(CollectorServerEvent("snapshot", board(1))).current)

    def test_new_round_resets_turn_count_and_requires_snapshot(self):
        self.reducer.apply(CollectorServerEvent("snapshot", board(5), b"round-a"))
        event = delta(1, row=0, col=0, type=1)
        outcome = self.reducer.apply(CollectorServerEvent(event.kind, event.data, b"round-b"))
        self.assertFalse(outcome.current)
        self.assertIsNone(outcome.snapshot)
        outcome = self.reducer.apply(CollectorServerEvent("snapshot", board(), b"round-b"))
        self.assertTrue(outcome.current)
        self.assertEqual(outcome.snapshot.count, 0)

    def test_remove_move_refill_shape_updates_and_sn_dedup(self):
        raw = board()
        raw["shapes"] = [{"id": 7, "posList": [{"row": 1, "col": 1}], "state": 2}]
        self.reducer.apply(CollectorServerEvent("snapshot", raw))
        supply = {"sn": 10, "supplyType": 0, "content": {"row": 0, "col": 2, "colorId": 4}}
        batches = [{"elemActions": [{"elems": [
            {"type": 0, "content": {"row": 0, "col": 2}},
            {"type": 1, "content": {"id": 7, "state": 0}},
        ]}], "elemSupplies": [
            {"sn": 9, "supplyType": 1, "content": {"from": {"row": 0, "col": 0}, "to": {"row": 0, "col": 2}}},
            {"sn": 10, "supplyType": 0, "content": {"row": 0, "col": 0, "colorId": 3}},
            supply,
        ]}]
        outcome = self.reducer.apply(delta(batches=batches, row=0, col=0, type=0))
        self.assertTrue(outcome.current)
        self.assertEqual(outcome.snapshot.shapes, ())
        self.assertEqual([e.color for e in outcome.snapshot.elements], [3, 2, 1])
        outcome = self.reducer.apply(delta(2, [{"elemSupplies": [supply]}], row=0, col=0, type=0))
        self.assertEqual([e.color for e in outcome.snapshot.elements], [3, 2, 1])

    def test_final_refresh_reconciles_four_colors_from_operator_screenshot(self):
        # Sanitized manual transcription of the operator's screenshot, not a
        # captured server response. Only four visible colors differ.
        rows = ((5, 5, 1, 4, 1, 5, 4),
                (1, 3, 2, 3, 4, 2, 1),
                (4, 4, 1, 3, 2, 3, 3),
                (2, 5, 3, 1, 5, 2, 5),
                (2, 4, 1, 1, 2, 4, 2),
                (1, 1, 0, 5, 3, 4, 5))
        raw = {"elems": [{"row": r, "col": c, "colorId": color,
                          "elemType": 20 if (r, c) == (5, 2) else 0,
                          "state": 2 if (r, c) == (5, 2) else 1}
                         for r, row in enumerate(rows) for c, color in enumerate(row)],
               "shapes": [], "count": 6, "maxCount": 10}
        self.reducer.apply(CollectorServerEvent("snapshot", raw))
        corrections = {(0, 5): 2, (2, 3): 4, (3, 0): 4, (4, 2): 5}
        refresh = [{"row": r, "col": c, "colorId": color, "elemType": 0}
                   for (r, c), color in corrections.items()]
        event, = extract_match3_server_events({"serverData": {
            "count": 7, "row": 0, "col": 0, "type": 0,
            "tripleBatchActions": [], "refreshElems": refresh}})
        outcome = self.reducer.apply(event)
        self.assertTrue(outcome.current)
        expected = parse_collector_payload(raw).grid()
        expected.update({cell: CollectorElement(*cell, color) for cell, color in corrections.items()})
        self.assertEqual(outcome.snapshot.grid(), expected)
        self.assertEqual(outcome.snapshot.max_count - outcome.snapshot.count, 3)

    def test_refresh_overrides_batches_after_swap_and_preserves_other_cells(self):
        event, = extract_match3_server_events({"count": 1, "row": 0, "col": 0, "type": 1,
            "tripleBatchActions": [{"elemSupplies": [
                {"supplyType": 0, "content": {"row": 0, "col": 2, "colorId": 3}}]}],
            "refreshElems": [{"row": 0, "col": 2, "colorId": 4, "elemType": 3}]})
        outcome = self.reducer.apply(event)
        self.assertTrue(outcome.current)
        self.assertEqual(outcome.snapshot.grid(), {
            (0, 0): CollectorElement(0, 0, 2),
            (0, 1): CollectorElement(0, 1, 1),
            (0, 2): CollectorElement(0, 2, 4, 3)})

    def test_full_refresh_is_sanitized_and_contains_no_private_fields(self):
        refresh = [{"row": r, "col": c, "colorId": (r + c) % 5 + 1, "elemType": 0,
                    "holderId": "SECRET", "onlyId": "SECRET", "bizResult": "SECRET"}
                   for r in range(6) for c in range(7)]
        event, = extract_match3_server_events({"count": 1, "row": 0, "col": 0, "type": 0,
            "tripleBatchActions": [], "refreshElems": refresh, "holderId": "SECRET"})
        self.assertNotIn("SECRET", repr(event))
        self.assertNotIn("holderId", repr(event))
        self.assertNotIn("onlyId", repr(event))
        outcome = self.reducer.apply(event)
        self.assertTrue(outcome.current)
        self.assertEqual(len(outcome.snapshot.elements), 42)
        self.assertEqual(outcome.snapshot.grid()[5, 6].color, 2)
        self.assertTrue(any("refreshElems" in path for path in summarize_match3_json_shape({
            "refreshElems": refresh})))

    def test_invalid_refresh_is_atomic_and_requires_a_new_snapshot(self):
        invalid = ([{}], [None], [1], ["invalid"], [{"row": 6, "col": 0}], [{"row": 0, "col": 0}] * 2,
                   [{"row": 0, "col": 0}] * 43, {}, "invalid")
        for refresh in invalid:
            with self.subTest(refresh=refresh):
                reducer = Match3StateReducer()
                reducer.apply(CollectorServerEvent("snapshot", board()))
                before = reducer.current
                outcome = reducer.apply(delta(row=0, col=0, type=1, refreshElems=refresh))
                self.assertFalse(outcome.current)
                self.assertEqual(reducer.current, before)
                self.assertFalse(reducer.apply(delta(row=0, col=0, type=1)).current)
                self.assertTrue(reducer.apply(CollectorServerEvent("snapshot", board())).current)
        for refresh in ({}, "invalid", [None], [1], ["invalid"], [{}] * 43):
            with self.subTest(extraction=refresh):
                with self.assertRaises(ValueError):
                    extract_match3_server_events({"count": 1, "tripleBatchActions": [],
                                                  "refreshElems": refresh})

    def test_absent_null_and_empty_refresh_preserve_existing_delta_behavior(self):
        for fields in ({}, {"refreshElems": None}, {"refreshElems": []}):
            with self.subTest(fields=fields):
                reducer = Match3StateReducer()
                reducer.apply(CollectorServerEvent("snapshot", board()))
                outcome = reducer.apply(delta(row=0, col=0, type=1, **fields))
                self.assertTrue(outcome.current)
                self.assertEqual([e.color for e in outcome.snapshot.elements], [2, 1, 1])

    def test_malformed_action_lists_fail_without_changing_board(self):
        before = self.reducer.current
        for batches in ([None], [{"elemActions": None}], [{"elemActions": [None]}],
                        [{"elemActions": [{"elems": [None]}]}], [{"elemSupplies": [None]}]):
            self.reducer.apply(CollectorServerEvent("snapshot", board()))
            outcome = self.reducer.apply(delta(batches=batches, row=0, col=0, type=1))
            self.assertFalse(outcome.current)
            self.assertEqual(outcome.snapshot, before)


if __name__ == "__main__":
    unittest.main()
