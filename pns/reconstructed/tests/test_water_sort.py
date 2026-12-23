import unittest

from pns_minigamer.core.water_sort import (
    UNKNOWN_COLOR,
    WaterSortMove,
    apply_water_sort_move,
    apply_water_sort_pour,
    legal_water_sort_moves,
    legal_water_sort_pour,
    parse_water_sort_payload,
    plan_water_sort_progress,
    replay_water_sort_moves,
    solve_water_sort,
)


class WaterSortTests(unittest.TestCase):
    def test_impossible_color_volume_stops_at_root_even_with_one_node(self) -> None:
        result = solve_water_sort(((1, 2), (1, 1), ()), (2, 4, 4), node_limit=1)
        self.assertFalse(result.solved)
        self.assertEqual(result.termination, "exhausted")
        self.assertEqual(result.visited_nodes, 1)

    def test_equal_nonempty_bottles_can_pour_into_each_other(self) -> None:
        state = ((1,), (1,), (2, 2), (2,))
        capacities = (2, 2, 3, 3)
        result = solve_water_sort(state, capacities)
        self.assertTrue(result.solved)
        self.assertIn(WaterSortMove(0, 1, 1, 1), result.moves)
        self.assertEqual(replay_water_sort_moves(state, capacities, result.moves), result.final_state)

    def test_hidden_layer_inside_run_is_never_poured(self) -> None:
        for hidden in (None, "?", UNKNOWN_COLOR):
            state = ((1, hidden, 1, 1), (1, 1), ())
            result = plan_water_sort_progress(state, (4, 4, 4))
            self.assertEqual(result.moves[0], WaterSortMove(0, 1, 2, 1))
            self.assertEqual(result.final_state, ((1, hidden), (1, 1, 1, 1), ()))

    def test_mixed_capacities_allow_moving_pure_and_completed_bottles(self) -> None:
        for state, capacities, expected in (
            (((1, 1), ()), (4, 2), ((), (1, 1))),
            (((1, 1), (1,), ()), (2, 4, 3), ((), (), (1, 1, 1))),
        ):
            with self.subTest(capacities=capacities):
                result = solve_water_sort(state, capacities)
                self.assertTrue(result.solved)
                self.assertEqual(replay_water_sort_moves(state, capacities, result.moves), expected)

    def test_solves_simple_three_bottle_puzzle(self) -> None:
        result = solve_water_sort((("R", "B"), ("B", "R"), ()), (2, 2, 2))
        self.assertTrue(result.solved)
        self.assertEqual(result.termination, "solved")
        self.assertEqual(len(result.moves), 3)
        self.assertTrue(all(not bottle or len(set(bottle)) == 1 for bottle in result.final_state))

    def test_solution_replays(self) -> None:
        state = (("R", "B"), ("B", "R"), ())
        capacities = (2, 2, 2)
        result = solve_water_sort(state, capacities)
        for move in result.moves:
            state = apply_water_sort_move(state, capacities, move)
        self.assertEqual(state, result.final_state)

    def test_already_solved_state_needs_no_moves(self) -> None:
        result = solve_water_sort((("R", "R"), ("B", "B"), ()), (2, 2, 2))
        self.assertTrue(result.solved)
        self.assertEqual(result.moves, ())

    def test_rejects_capacity_mismatch(self) -> None:
        with self.assertRaises(ValueError):
            solve_water_sort((("R",), ()), (2,))

    def test_payload_rejects_network_fields(self) -> None:
        with self.assertRaises(ValueError):
            parse_water_sort_payload({"bottles": [], "server": "not-allowed"})

    def test_gameplay_legality_allows_pruned_user_pours(self) -> None:
        """User pours from completed or single-color bottles into empty tubes are legal in gameplay."""
        state = ((3, 3, 3, 3), (10, 10), ())
        capacities = (4, 4, 4)

        from_completed = legal_water_sort_pour(state, capacities, 0, 2)
        self.assertEqual(from_completed, WaterSortMove(source=0, destination=2, count=4, color=3))
        after_completed = apply_water_sort_move(state, capacities, from_completed)
        self.assertEqual(after_completed, ((), (10, 10), (3, 3, 3, 3)))

        from_pure = legal_water_sort_pour(state, capacities, 1, 2)
        self.assertEqual(from_pure, WaterSortMove(source=1, destination=2, count=2, color=10))
        after_pure, applied = apply_water_sort_pour(state, capacities, 1, 2)
        self.assertEqual(applied, from_pure)
        self.assertEqual(after_pure, ((3, 3, 3, 3), (), (10, 10)))

    def test_partial_pour_transfers_min_of_top_run_and_free_space(self) -> None:
        state = ((1, 5, 5, 5), (2, 2, 5))
        capacities = (4, 4)
        move = legal_water_sort_pour(state, capacities, 0, 1)
        self.assertEqual(move, WaterSortMove(source=0, destination=1, count=1, color=5))
        updated = apply_water_sort_move(state, capacities, move)
        self.assertEqual(updated, ((1, 5, 5), (2, 2, 5, 5)))

    def test_unknown_layers_never_treated_as_known_color(self) -> None:
        """0, '?' and None are unknown placeholders: never pourable, never matching, never solved."""
        all_unknown = ((0, 0, 0, 0), ())
        self.assertIsNone(legal_water_sort_pour(all_unknown, (4, 4), 0, 1))
        self.assertEqual(legal_water_sort_moves(all_unknown, (4, 4)), ())
        solved_attempt = solve_water_sort(all_unknown, (4, 4))
        self.assertFalse(solved_attempt.solved)

        # Exposed '?' cannot receive a pour or pour onto another '?'
        exposed_pair = ((0, 0), ("?",), (3,))
        self.assertIsNone(legal_water_sort_pour(exposed_pair, (4, 4, 4), 0, 1))
        self.assertIsNone(legal_water_sort_pour(exposed_pair, (4, 4, 4), 2, 1))

        # Known top layer above hidden '0' pours only the known run
        known_over_unknown = ((0, 0, 7, 7), ())
        move = legal_water_sort_pour(known_over_unknown, (4, 4), 0, 1)
        self.assertEqual(move, WaterSortMove(source=0, destination=1, count=2, color=7))
        after = apply_water_sort_move(known_over_unknown, (4, 4), move)
        self.assertEqual(after, ((0, 0), (7, 7)))

    def test_plan_progress_distinguishes_full_reveal_exhausted_and_limit(self) -> None:
        # 1. Full solution when all layers are known
        full = plan_water_sort_progress(((1, 2), (2, 1), ()), (2, 2, 2))
        self.assertEqual(full.outcome, "full_solution")
        self.assertTrue(full.solved)
        self.assertEqual(
            replay_water_sort_moves(((1, 2), (2, 1), ()), (2, 2, 2), full.moves),
            full.final_state,
        )

        # 2. Reveal-seeking progress when hidden layers exist underneath known tops
        hidden_state = ((0, 0, 3, 3), (1, 1, 3), ())
        reveal = plan_water_sort_progress(hidden_state, (4, 4, 4))
        self.assertEqual(reveal.outcome, "reveal_required")
        self.assertFalse(reveal.solved)
        self.assertGreaterEqual(reveal.newly_exposed_unknowns, 1)
        replayed = replay_water_sort_moves(hidden_state, (4, 4, 4), reveal.moves)
        self.assertEqual(replayed, reveal.final_state)
        self.assertEqual(replayed[0], (0, 0))

        # 3. Exhausted when all top layers are hidden or deadlocked
        deadlocked = plan_water_sort_progress(((0, 0), (0, 0)), (4, 4))
        self.assertEqual(deadlocked.outcome, "no_solution")
        self.assertEqual(deadlocked.termination, "exhausted")
        self.assertEqual(deadlocked.moves, ())

        # 4. Node limit reached on complex branching board
        branching = ((1, 2, 3, 4), (4, 3, 2, 1), (2, 4, 1, 3), (3, 1, 4, 2), (), ())
        limited = plan_water_sort_progress(branching, (4, 4, 4, 4, 4, 4), node_limit=2)
        self.assertEqual(limited.outcome, "limit_reached")
        self.assertEqual(limited.termination, "node_limit")

    def test_parse_payload_normalizes_unknowns_and_rejects_booleans(self) -> None:
        parsed = parse_water_sort_payload(
            {
                "bottles": [["?", 3], [None, 10], []],
                "capacities": [4, 4, 4],
                "bottle_ids": [10, 20, 30],
            }
        )
        self.assertEqual(parsed.bottles, ((UNKNOWN_COLOR, 3), (UNKNOWN_COLOR, 10), ()))
        self.assertEqual(parsed.bottle_ids, (10, 20, 30))

        with self.assertRaises(ValueError):
            parse_water_sort_payload({"bottles": [[True]], "capacities": [4]})
        with self.assertRaises(ValueError):
            parse_water_sort_payload({"bottles": [[1]], "capacities": [True]})


if __name__ == "__main__":
    unittest.main()
