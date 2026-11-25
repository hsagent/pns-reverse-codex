import unittest

from pns_minigamer.core.blockudoku import (
    Board,
    Piece,
    SearchLimits,
    apply_move,
    replay_solution,
    solve,
)


class BlockudokuTests(unittest.TestCase):
    def test_rejects_invalid_board_shape(self) -> None:
        with self.assertRaises(ValueError):
            Board.from_rows([[0] * 9] * 8)

    def test_normalizes_piece_coordinates(self) -> None:
        piece = Piece.from_cells("line", [[4, 7], [4, 8]])
        self.assertEqual(piece.cells, ((0, 0), (0, 1)))

    def test_rejects_overlap(self) -> None:
        board = Board.from_rows([[1] + [0] * 8] + [[0] * 9 for _ in range(8)])
        with self.assertRaises(ValueError):
            apply_move(board, Piece.from_cells("dot", [[0, 0]]), 0, 0)

    def test_clears_row_column_and_block_simultaneously(self) -> None:
        rows = [[0] * 9 for _ in range(9)]
        for index in range(1, 9):
            rows[0][index] = 1
            rows[index][0] = 1
        for row in range(3):
            for column in range(3):
                if (row, column) != (0, 0):
                    rows[row][column] = 1
        result = apply_move(Board.from_rows(rows), Piece.from_cells("dot", [[0, 0]]), 0, 0)
        self.assertEqual(result.cleared_cells, 21)
        self.assertEqual(result.board, Board.empty())

    def test_solver_is_optimal_and_replayable(self) -> None:
        board = Board.empty()
        pieces = (Piece.from_cells("dot", [[0, 0]]),)
        result = solve(board, pieces)
        self.assertTrue(result.optimal)
        self.assertEqual(result.termination, "exhausted")
        self.assertEqual(len(result.moves), 1)
        self.assertEqual((result.moves[0].row, result.moves[0].column), (0, 0))
        self.assertEqual(replay_solution(board, pieces, result.moves), result.final_board)

    def test_node_limit_marks_result_non_optimal(self) -> None:
        result = solve(
            Board.empty(),
            (Piece.from_cells("dot", [[0, 0]]),),
            SearchLimits(node_limit=1),
        )
        self.assertFalse(result.optimal)
        self.assertEqual(result.termination, "node_limit")


if __name__ == "__main__":
    unittest.main()
