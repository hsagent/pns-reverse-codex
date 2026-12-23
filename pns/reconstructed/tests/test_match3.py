import unittest
from unittest.mock import patch

from pns_minigamer.core.match3 import (
    Match3Board,
    find_all_matches,
    parse_match3_payload,
    simulate_swap,
    solve_match3,
    valid_moves,
)


class Match3Tests(unittest.TestCase):
    def test_solver_matches_exhaustive_simulation_and_never_repeats_a_swap(self) -> None:
        for rows in (
            [[0, 2, 1, 2], [1, 1, 0, 1], [1, 2, 1, 2]],
            [[1, 1, 1], [0, 0, 0], [3, 4, 5]],
            [[1, 2, 1], [2, 1, 2], [1, 2, 1], [2, 1, 2]],
        ):
            board = Match3Board.from_rows(rows)
            results = []
            for y in range(board.height):
                for x in range(board.width):
                    for ny, nx in ((y, x + 1), (y + 1, x)):
                        if ny < board.height and nx < board.width:
                            move = simulate_swap(board, ((y, x), (ny, nx)))
                            if move.cleared_cells:
                                results.append(move)
            self.assertEqual(valid_moves(board), tuple(move.swap for move in results))
            with patch("pns_minigamer.core.match3.simulate_swap", wraps=simulate_swap) as simulate:
                best = solve_match3(board)
            swaps = [call.args[1] for call in simulate.call_args_list]
            self.assertEqual(len(swaps), len(set(swaps)))
            self.assertEqual(best, min(results, key=lambda r: (-r.score, -r.cleared_cells, r.swap)))

    def test_finds_horizontal_and_vertical_matches(self) -> None:
        board = Match3Board.from_rows(
            [
                [1, 1, 1, 2],
                [3, 4, 5, 2],
                [3, 4, 5, 2],
                [6, 7, 8, 9],
            ]
        )
        match = find_all_matches(board)
        self.assertEqual(len(match.cells), 6)

    def test_four_match_receives_snowflake_bonus(self) -> None:
        match = find_all_matches(Match3Board.from_rows([[1, 1, 1, 1], [2, 3, 4, 5], [3, 4, 5, 2]]))
        self.assertEqual(match.bonus, 5_000)

    def test_valid_swap_creates_match_and_gravity(self) -> None:
        board = Match3Board.from_rows([[1, 2, 1], [3, 1, 4], [5, 6, 7]])
        swap = ((0, 1), (1, 1))
        result = simulate_swap(board, swap)
        self.assertEqual(result.cleared_cells, 3)
        self.assertEqual(result.score, 300)
        self.assertIn(swap, valid_moves(board))
        self.assertEqual(result.final_board.rows[0], (0, 0, 0))

    def test_solver_is_deterministic(self) -> None:
        board = Match3Board.from_rows([[1, 2, 1], [3, 1, 4], [5, 6, 7]])
        self.assertEqual(solve_match3(board), solve_match3(board))
        self.assertEqual(solve_match3(board).swap, ((0, 1), (1, 1)))

    def test_no_move_returns_unchanged_board(self) -> None:
        board = Match3Board.from_rows([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
        result = solve_match3(board)
        self.assertIsNone(result.swap)
        self.assertEqual(result.final_board, board)

    def test_payload_rejects_remote_fields(self) -> None:
        with self.assertRaises(ValueError):
            parse_match3_payload({"board": [[1] * 3 for _ in range(3)], "token": "no"})


if __name__ == "__main__":
    unittest.main()
