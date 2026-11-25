import unittest

from pns_minigamer.core.water_sort import (
    apply_water_sort_move,
    parse_water_sort_payload,
    solve_water_sort,
)


class WaterSortTests(unittest.TestCase):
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


if __name__ == "__main__":
    unittest.main()
