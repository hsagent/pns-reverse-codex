import unittest

from pns_minigamer.core.gem_master import (
    GemBlock,
    GemMasterState,
    SlidrisSolver,
    apply_gravity,
    find_eliminated_blocks,
    parse_gem_master_payload,
    plan_gem_master_progress,
    solve_gem_master,
)
from pns_minigamer.core.gem_master_data import (
    GEM_MASTER_PASS_SCORES,
    GEM_MASTER_REFRESH,
    generate_gem_color_id,
    get_block_length,
    get_combo_score,
    get_pass_target_score,
    get_refresh_row_specs,
    is_special_config,
)


class GemMasterCoreTests(unittest.TestCase):
    def test_apk_tables_preserve_defaults_special_configs_and_filter_typo_rows(self) -> None:
        self.assertEqual(len(GEM_MASTER_REFRESH), 1611)
        self.assertEqual(len(GEM_MASTER_PASS_SCORES), 61)
        self.assertEqual(get_pass_target_score(9401), 100)
        self.assertEqual(get_pass_target_score(9409), 600)
        self.assertEqual(get_pass_target_score(116), 1000)

        # __default_values rows
        self.assertEqual(GEM_MASTER_REFRESH[1002], ((0, 2), (2, 1), (3, 3)))
        self.assertEqual(GEM_MASTER_REFRESH[2321], ((0, 2), (2, 1), (3, 3)))

        # Excel typo rows 92335 / 92336 (x=17) are preserved raw but safely filtered in-bounds
        self.assertEqual(GEM_MASTER_REFRESH[92335], ((1, 2), (3, 3), (17, 1)))
        self.assertEqual(get_refresh_row_specs(92335, filter_in_bounds=True), ((1, 2), (3, 3)))
        self.assertEqual(get_refresh_row_specs(92336, filter_in_bounds=True), ((1, 3), (4, 2)))

        # Special configs 11..14
        for cfg, expected_len in ((11, 1), (12, 2), (13, 3), (14, 4)):
            self.assertEqual(get_block_length(cfg), expected_len)
            self.assertTrue(is_special_config(cfg))
            self.assertEqual(generate_gem_color_id(10, 45, special=True), 7)

        self.assertEqual(generate_gem_color_id(1, 0, special=False), 2)
        self.assertEqual([get_combo_score(i) for i in range(7)], [0, 6, 18, 36, 54, 72, 90])

    def test_live_level_13_ground_truth_gem_colors_and_cut_inheritance(self) -> None:
        from pns_minigamer.core.gem_master_capture import GemMasterStateReducer, extract_gem_master_server_events
        from pns_minigamer.core.gem_master_data import GEM_MASTER_PALETTE

        # Ground-truth live Level 13 (passId=9413, randomSeed ≡ 1 mod 6, e.g. 13):
        # 1=Синий, 2=Зелёный, 3=Розовый, 4=Фиолетовый, 5=Красный, 6=Золотой
        expected_by_id = {
            35: "Синий",
            36: "Зелёный",
            37: "Розовый",
            45: "Красный",
            40: "Золотой",
            48: "Зелёный",
            49: "Розовый",
            47: "Синий",
            50: "Фиолетовый",
            51: "Красный",
            46: "Золотой",
            53: "Синий",
            54: "Зелёный",
            52: "Золотой",
            56: "Фиолетовый",
            57: "Красный",
            55: "Розовый",
            58: "Золотой",
            59: "Синий",
            60: "Зелёный",
        }
        for bid, expected_label in expected_by_id.items():
            cid = generate_gem_color_id(bid, 13, special=False)
            self.assertEqual(GEM_MASTER_PALETTE[cid][0], expected_label, f"Mismatch for block #{bid}")

        # Verify Cut booster color inheritance (CreateCutGems: newBlocks inherit parent block's color)
        reducer = GemMasterStateReducer()
        for ev in extract_gem_master_server_events(
            {
                "result": 0,
                "passDto": {
                    "passId": 9413,
                    "sn": 18,
                    "randomSeed": 13,
                    "increaseId": 60,
                    "passScore": 98,
                    "blocks": [{"id": 58, "x": 1, "floor": 0, "configId": 2}],
                    "refresh": [1002, 2321],
                },
            }
        ):
            reducer.apply_event(ev)
        self.assertEqual(reducer.current.blocks[0].color_id, 6)  # #58 = Золотой

        for ev in extract_gem_master_server_events(
            {
                "result": 0,
                "dtos": [{"id": 58, "newBlocks": [{"id": 61, "x": 1, "configId": 1}, {"id": 62, "x": 2, "configId": 1}]}],
                "passDto": {
                    "passId": 9413,
                    "sn": 18,
                    "randomSeed": 13,
                    "increaseId": 62,
                    "passScore": 98,
                    "blocks": [
                        {"id": 61, "x": 1, "floor": 0, "configId": 1},
                        {"id": 62, "x": 2, "floor": 0, "configId": 1},
                    ],
                    "refresh": [1002, 2321],
                },
            }
        ):
            reducer.apply_event(ev)
        self.assertEqual([b.color_id for b in reducer.current.blocks], [6, 6])

    def test_wire_floor_inversion_and_bottom_up_roundtrip(self) -> None:
        # Fixture 8 from slidris_game_data (sn=0, wire floor 0 is top row, wire floor 1 is bottom newest row)
        wire_payload = {
            "content": {
                "exist": 0,
                "refresh": [1439, 3507, 1416, 2344],
                "blocks": [
                    {"id": 2, "x": 4, "configId": 4, "floor": 0},
                    {"id": 1, "x": 2, "configId": 1, "floor": 0},
                    {"id": 5, "x": 7, "configId": 1, "floor": 1},
                    {"id": 3, "x": 1, "configId": 2, "floor": 1},
                    {"id": 4, "x": 3, "configId": 3, "floor": 1},
                ],
                "increaseId": 5,
                "randomSeed": 75,
                "sn": 0,
                "passScore": 0,
                "passId": 9409,
            }
        }
        parsed = parse_gem_master_payload(wire_payload)
        by_id = {b.block_id: b for b in parsed.state.blocks}
        # Newest spawned IDs 3, 4, 5 had wire_floor=1 -> internal_floor=0 (bottom)
        self.assertEqual(by_id[5].floor, 0)
        self.assertEqual(by_id[3].floor, 0)
        # Older risen IDs 1, 2 had wire_floor=0 -> internal_floor=1
        self.assertEqual(by_id[2].floor, 1)
        self.assertEqual(parsed.state.target_score, 600)

        # Round-trip through bottom_up mode preserves exact internal floors without re-inverting
        bottom_up_payload = {
            "floor_mode": "bottom_up",
            "blocks": [b.to_dict() for b in parsed.state.blocks],
            "refresh": list(parsed.state.refresh_list),
            "increaseId": parsed.state.increase_id,
            "randomSeed": parsed.state.random_seed,
        }
        reparsed = parse_gem_master_payload(bottom_up_payload)
        self.assertEqual(reparsed.state.blocks, parsed.state.blocks)

    def test_special_rainbow_bfs_chain_elimination_and_combo_scoring(self) -> None:
        # Row 0 will become full when block #2 slides from x=5 to x=4:
        # #1 (x=0, len=4), #10 (x=4, len=1, special=True), #2 (x=5, len=3) -> wait: 4+1+3 = 8!
        # Let's start #2 at x=5 on floor=1 above empty [5..7], or slide #3 on floor=0.
        # On floor 0: #1 [0..3] (len 4), #10 [4..4] (configId=11, special), #2 [5..6] (len 2)
        # On floor 1: #3 [0..0] (len 1) -> slide #3 to x=7, gravity drops #3 to floor 0 [7..7], completing floor 0!
        # Adjacent to special #10 (floor=0, x=4): #4 on floor=1 [3..5] (special configId=13),
        # and adjacent to #4 on floor=2 [5..6]: #5 (regular len 2)!
        blocks = (
            GemBlock(block_id=1, x=0, floor=0, length=4, config_id=4),
            GemBlock(block_id=10, x=4, floor=0, length=1, config_id=11, special=True, color_id=6),
            GemBlock(block_id=2, x=5, floor=0, length=2, config_id=2),
            GemBlock(block_id=3, x=0, floor=1, length=1, config_id=1),
            GemBlock(block_id=4, x=3, floor=1, length=3, config_id=13, special=True, color_id=6),
            GemBlock(block_id=5, x=5, floor=2, length=2, config_id=2),
            GemBlock(block_id=6, x=0, floor=2, length=1, config_id=1),  # Not adjacent to specials, survives
        )
        settled = apply_gravity(blocks)
        state = GemMasterState(blocks=settled, refresh_list=(), increase_id=10)
        # Blocked move through #4 (x=3..5 on floor=1) must raise ValueError!
        with self.assertRaises(ValueError):
            state.apply_move(3, 7)

        # Place #3 at x=6 on floor=1 so sliding #3 -> x=7 is unobstructed and drops into (floor=0, x=7)
        unblocked = tuple(
            GemBlock(block_id=3, x=6, floor=1, length=1, config_id=1) if b.block_id == 3 else b
            for b in blocks
        )
        state2 = GemMasterState(blocks=unblocked, refresh_list=(), increase_id=10)
        after = state2.apply_move(3, 7)

        # Row 0 (#1, #10, #2, #3 = 8 cells) + special #10 chains #4 (len 3, special) -> chains #5 (len 2)!
        # Only #6 (len 1, originally at x=0, floor=2) survives and falls to floor=0!
        self.assertEqual(len(after.blocks), 1)
        self.assertEqual(after.blocks[0].block_id, 6)
        self.assertEqual(after.blocks[0].floor, 0)
        # Total eliminated gem length = 8 (row 0) + 3 (#4) + 2 (#5) = 13; 1 full row => 0 combo bonus on first clear
        self.assertEqual(after.pass_score, 13)

    def test_board_wipe_triggers_second_refresh_rise(self) -> None:
        # Completing the sole row on the board wipes all blocks -> rises refresh[0], and if refresh[0]
        # doesn't wipe, stops with refresh[0] on floor 0.
        # What if the board wipes AFTER pre-rise, rises refresh[0], and refresh[0] is empty/filtered?
        # Even simpler: verify normal wipe rises 1 row, and if post-rise also wipes (e.g. custom 8-wide row),
        # EnterNextRound rises the next row so board is never left empty while queue remains.
        state = GemMasterState(
            blocks=(
                GemBlock(block_id=1, x=0, floor=0, length=4, config_id=4),
                GemBlock(block_id=2, x=4, floor=1, length=4, config_id=4),
            ),
            refresh_list=(99001, 1002),
            increase_id=2,
            extra_refresh={99001: ((0, 4), (4, 4))},  # Full 8-cell row that immediately auto-eliminates!
        )
        # Move #1 or #2? Slide #1 from x=0? Wait: #1 at x=0 (floor 0), #2 at x=3 (floor 1) -> slide #2 to x=4!
        state = GemMasterState(
            blocks=(
                GemBlock(block_id=1, x=0, floor=0, length=4, config_id=4),
                GemBlock(block_id=2, x=3, floor=1, length=4, config_id=4),
            ),
            refresh_list=(99001, 1002),
            increase_id=2,
            extra_refresh={99001: ((0, 4), (4, 4))},
        )
        after = state.apply_move(2, 4)
        # Pre-rise: #2 drops to floor 0 [4..7], clearing floor 0 (8 pts).
        # Rise 1 (99001): spawns full row (8 pts + combo 6 = 14 pts) -> board is empty again!
        # Rise 2 (1002 -> 0_2|2_1|3_3): spawns 3 playable blocks so board is non-empty!
        self.assertEqual(after.queue_index, 2)
        self.assertEqual(len(after.blocks), 3)
        self.assertEqual(after.pass_score, 8 + 8 + 6)

    def test_gray_refresh_horizon_stops_cleanly_like_fixture_0(self) -> None:
        # Fixture 0 from slidris_game_data: unknown refresh IDs 10001..10008
        fixture_0 = {
            "content": {
                "blocks": [{"id": 1, "x": 0, "configId": 1, "floor": 0}],
                "refresh": [10001, 10002, 10003],
                "exist": 0,
            },
            "result": 0,
        }
        result = solve_gem_master(fixture_0, time_limit_seconds=1.0, node_limit=500)
        self.assertEqual(result.available_queue_depth, 0)
        self.assertEqual(result.outcome, "gray_horizon")
        self.assertEqual(len(result.moves), 1)
        self.assertTrue(result.has_gray_ahead)

    def test_edge_hole_heuristic_does_not_shadow_depth_and_solves_real_fixtures(self) -> None:
        # Board with deep left/right edge holes at x=0 and x=7 plus multi-step known queue
        fixture_9 = {
            "content": {
                "exist": 0,
                "refresh": [1313, 1413, 2108, 1102],
                "blocks": [
                    {"id": 5, "x": 7, "configId": 1, "floor": 0},
                    {"id": 2, "x": 4, "configId": 1, "floor": 0},
                    {"id": 1, "x": 0, "configId": 3, "floor": 0},
                    {"id": 3, "x": 5, "configId": 1, "floor": 0},
                    {"id": 4, "x": 6, "configId": 1, "floor": 0},
                    {"id": 6, "x": 0, "configId": 1, "floor": 1},
                    {"id": 7, "x": 1, "configId": 1, "floor": 1},
                    {"id": 8, "x": 3, "configId": 2, "floor": 1},
                    {"id": 9, "x": 5, "configId": 3, "floor": 1},
                ],
                "increaseId": 9,
                "randomSeed": 6,
                "sn": 0,
                "passScore": 0,
                "passId": 9402,
            }
        }
        parsed = parse_gem_master_payload(fixture_9)
        solver = SlidrisSolver(parsed.state, time_limit=2.0, node_limit=5000, early_burn_bonus=True)
        moves = solver.solve()
        self.assertIsNotNone(moves)
        self.assertGreaterEqual(len(moves), 4)

        # Replay every planned move and confirm legal execution without game over
        sim = parsed.state
        for mv in moves:
            sim = sim.apply_move(mv.block_id, mv.new_x)
            self.assertFalse(sim.is_game_over())
        self.assertEqual(sim.queue_index, 4)

        # Because passId=9402 has target_score=150 and 4 refresh rows only yield <150 pts,
        # plan_gem_master_progress reports queue_horizon (not premature full_solution)
        plan = plan_gem_master_progress(parsed.state, time_limit_seconds=2.0, node_limit=5000)
        self.assertEqual(plan.outcome, "queue_horizon")
        self.assertEqual(plan.termination, "queue_completed")

    def test_plan_progress_hits_target_score_for_nearly_won_level(self) -> None:
        state = GemMasterState(
            blocks=(
                GemBlock(block_id=1, x=0, floor=0, length=4, config_id=4),
                GemBlock(block_id=2, x=3, floor=1, length=4, config_id=4),
            ),
            refresh_list=(1002, 2321, 1313),
            increase_id=2,
            pass_score=95,
            pass_id=9401,
            target_score=100,
        )
        plan = plan_gem_master_progress(state, time_limit_seconds=1.0, node_limit=500)
        self.assertEqual(plan.outcome, "full_solution")
        self.assertEqual(plan.termination, "target_score")
        self.assertEqual(len(plan.moves), 1)
        self.assertEqual(plan.moves[0].block_id, 2)
        self.assertEqual(plan.moves[0].new_x, 4)
        self.assertGreaterEqual(plan.final_pass_score, 100)


if __name__ == "__main__":
    unittest.main()
