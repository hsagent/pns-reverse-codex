import unittest

from pns_minigamer.core.blockudoku import (
    Board,
    Piece,
    SearchLimits,
    apply_move,
    replay_solution,
    solve,
    valid_placements,
)


class BlockudokuTests(unittest.TestCase):
    def test_mask_search_keeps_preexisting_lines_until_first_legal_move(self) -> None:
        rows = [[0] * 9 for _ in range(9)]
        rows[8] = [1] * 9
        board = Board.from_rows(rows)
        dot = Piece.from_cells("dot", [(0, 0)])
        cancelled = solve(board, (dot,), cancelled=lambda: True)
        self.assertEqual(cancelled.termination, "cancelled")
        self.assertEqual(cancelled.final_board, board)
        first = solve(board, (dot,), SearchLimits(node_limit=2))
        self.assertEqual(first.cleared_cells, 9)
        self.assertEqual(first.final_board, apply_move(board, dot, 0, 0).board)

    def test_mask_search_uses_highest_bit_and_clears_intersections_once(self) -> None:
        rows = [[int(y == 8 or x == 8 or (x >= 6 and y >= 6)) for x in range(9)] for y in range(9)]
        rows[8][8] = 0
        result = solve(Board.from_rows(rows), (Piece.from_cells("dot", [(0, 0)]),))
        self.assertEqual((result.moves[0].row, result.moves[0].column), (8, 8))
        self.assertEqual(result.cleared_cells, 21)
        self.assertEqual(result.final_board, Board.empty())

    def test_oversized_shape_has_no_placements(self) -> None:
        huge = Piece.from_cells("huge", [(0, 0), (0, 1000000)])
        result = solve(Board.empty(), (huge,))
        self.assertTrue(result.optimal)
        self.assertEqual(result.moves, ())

    def test_placements_match_full_simulation_at_edges_and_occupied_cells(self) -> None:
        board = Board.from_rows([[int(row == col) for col in range(9)] for row in range(9)])
        for cells in (((0, 1), (1, 0), (1, 1)), ((0, 0), (0, 8)), ((0, 0), (9, 0))):
            piece = Piece.from_cells("piece", cells)
            expected = []
            for row in range(9):
                for col in range(9):
                    try:
                        apply_move(board, piece, row, col)
                    except ValueError:
                        continue
                    expected.append((row, col))
            self.assertEqual(valid_placements(board, piece), tuple(expected))

    def test_limited_search_preserves_piece_indices_after_ordering(self) -> None:
        pieces = tuple(Piece.from_cells(name, [(0, 0)]) for name in ("z", "a", "m"))
        result = solve(Board.empty(), pieces, SearchLimits(node_limit=4))
        self.assertEqual([move.piece_index for move in result.moves], [1, 2, 0])
        self.assertEqual(replay_solution(Board.empty(), pieces, result.moves), result.final_board)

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
