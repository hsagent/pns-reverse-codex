import unittest

from pns_minigamer.core.blockudoku import Board, Move, Piece, SolveResult, apply_move
from pns_minigamer.core.blockudoku_capture import SHAPE_CATALOG_XY, normalize_blockudoku_state, normalize_blockudoku_events
from pns_minigamer.core.tetromino_state import TetrominoState


def pieces_event(*slots):
    return {
        "kind": "pieces_update", "board": None, "board_current": False,
        "pieces_current": True,
        "pieces": [
            {"slot": slot, "shape_id": shape, "cells_xy_unconfirmed": [list(cell) for cell in SHAPE_CATALOG_XY[shape]]}
            for slot, shape in slots
        ],
        "unknown_shape_ids": [], "passScore": 0,
    }


def full_event(pairs, *slots):
    return {**pieces_event(*slots), "kind": "full_state", "board_current": True,
            "board": {"size": 9, "occupied_pairs": pairs}}


def recommend(state, placements):
    puzzle = state.puzzle
    board = puzzle.board
    moves = []
    for slot, row, column in placements:
        index = puzzle.slots.index(slot)
        piece = puzzle.pieces[index]
        placed = apply_move(board, piece, row, column)
        moves.append(Move(index, piece.piece_id, row, column, placed.cleared_cells))
        board = placed.board
    used = {move.piece_index for move in moves}
    result = SolveResult(tuple(moves), tuple(piece.piece_id for index, piece in enumerate(puzzle.pieces) if index not in used),
                         board, sum(move.cleared_cells for move in moves), "exhausted", True, 1)
    state.set_recommendation(result, state.revision)
    return board


class TetrominoStateTests(unittest.TestCase):
    def test_current_slot_snapshot_replaces_missing_slots_and_empty_map(self):
        state = TetrominoState()
        state.apply_event(full_event([[2, 3]], (1, 10), (2, 3), (3, 18)))
        board = state.board
        state.apply_event(pieces_event((2, 31)))
        self.assertEqual(state.puzzle.slots, (2,))
        self.assertEqual(state.puzzle.shape_ids, (31,))
        self.assertEqual(state.board, board)
        self.assertFalse(state.can_solve)
        state.apply_event(pieces_event())
        self.assertEqual(state.puzzle.pieces, ())
        self.assertEqual(state.board, board)

    def test_every_full_event_replaces_board_and_figures_without_solver(self):
        state = TetrominoState()
        state.apply_event(full_event([[1, 2]], (1, 18)))
        state.apply_event(full_event([[7, 8]], (3, 10)))
        self.assertEqual(state.board.rows[8][7], 1)
        self.assertEqual(state.board.rows[2][1], 0)
        self.assertEqual(state.puzzle.shape_ids, (10,))
        self.assertTrue(state.can_solve)

    def test_board_only_event_preserves_current_figures(self):
        state = TetrominoState()
        state.apply_event(full_event([], (2, 6), (3, 18)))
        state.apply_event({"kind": "full_state", "board_current": True,
                           "board": {"size": 9, "occupied_pairs": [[4, 5]]},
                           "pieces_current": False, "pieces": []})
        self.assertEqual(state.puzzle.slots, (2, 3))
        self.assertEqual(state.board.rows[5][4], 1)

    def test_identical_new_events_advance_revision(self):
        state = TetrominoState()
        event = full_event([], (1, 18))
        state.apply_event(event)
        revision = state.revision
        state.apply_event(event)
        self.assertEqual(state.revision, revision + 1)

    def test_initial_figures_are_visible_when_board_is_unknown(self):
        state = TetrominoState()
        state.apply_event(pieces_event((1, 17), (2, 55), (3, 31)))
        self.assertIsNone(state.board)
        self.assertEqual(state.puzzle.shape_ids, (17, 55, 31))
        self.assertFalse(state.can_solve)

    def test_unknown_shapes_do_not_revive_old_pieces(self):
        state = TetrominoState()
        state.apply_event(full_event([], (1, 18)))
        state.apply_event({**pieces_event(), "unknown_shape_ids": [777]})
        self.assertEqual(state.puzzle.pieces, ())
        self.assertFalse(state.can_solve)
        self.assertEqual(state.unknown_shape_ids, (777,))

    def test_malformed_snapshot_is_rejected_atomically(self):
        state = TetrominoState()
        state.apply_event(full_event([[1, 2]], (1, 18)))
        before = state.snapshot()
        revision = state.revision
        with self.assertRaises(ValueError):
            state.apply_event(full_event([[4, 5]], (1, 18), (1, 10)))
        self.assertEqual(state.snapshot(), before)
        self.assertEqual(state.revision, revision)

    def test_unverified_battle_placement_never_mutates_board(self):
        state = TetrominoState()
        state.apply_event(full_event([[1, 2]], (1, 18)))
        before = state.snapshot()
        self.assertFalse(state.apply_event({"kind": "placement_observed", "row": 0, "column": 0}))
        self.assertEqual(state.snapshot(), before)

    def test_confirmed_rc_placement_updates_board_and_removes_slot(self):
        state = TetrominoState("rc")
        state.apply_event(full_event([], (1, 2), (2, 3)))
        self.assertTrue(state.apply_event({
            "kind": "placement_observed", "slot": 2, "first": 6, "second": 8,
        }))
        self.assertEqual(state.board.rows[6][8], 1)
        self.assertEqual(state.board.rows[7][8], 1)
        self.assertEqual(state.puzzle.slots, (1,))
        self.assertEqual(state.board_source, "traffic_placement")
        self.assertTrue(state.board_current)
        state.apply_event(pieces_event((1, 2)))
        self.assertTrue(state.board_current)
        self.assertEqual(state.board.rows[6][8], 1)

    def test_confirmed_xy_placement_uses_block_map_axis_order(self):
        state = TetrominoState("xy")
        state.apply_event(full_event([], (1, 2)))
        state.apply_event({"kind": "placement_observed", "slot": 1, "first": 6, "second": 8})
        self.assertEqual(state.board.rows[8][6], 1)
        self.assertEqual(state.board.rows[8][7], 1)

    def test_invalid_confirmed_placement_is_atomic_and_server_field_corrects_local(self):
        state = TetrominoState("rc")
        state.apply_event(full_event([[6, 8]], (1, 1)))
        before = state.snapshot()
        self.assertFalse(state.apply_event({"kind": "placement_observed", "slot": 1, "first": 6, "second": 8}))
        self.assertEqual(state.snapshot(), before)
        state.apply_event(full_event([[2, 3]], (1, 1)))
        self.assertEqual(state.board.rows[2][3], 1)
        self.assertEqual(state.board.rows[6][8], 0)

    def test_axis_changes_only_interpret_network_field(self):
        state = TetrominoState()
        state.apply_event(full_event([[1, 2]], (1, 18)))
        state.set_axis("rc")
        self.assertEqual(state.board.rows[1][2], 1)
        manual = Board.from_rows([[1] + [0] * 8] + [[0] * 9 for _ in range(8)])
        state.confirm_board(manual)
        state.set_axis("xy")
        self.assertEqual(state.board, manual)

    def test_legacy_saved_board_remains_visible_not_network_current(self):
        state = TetrominoState()
        state.restore_board({"size": 9, "occupied_pairs": [[2, 3]], "axis_order": "manual_confirmed"})
        state.apply_event(pieces_event((2, 10)))
        self.assertEqual(state.board.rows[3][2], 1)
        self.assertEqual(state.puzzle.slots, (2,))
        self.assertFalse(state.board_current)

    def test_recommended_model_advances_with_each_server_slot_snapshot(self):
        state = TetrominoState()
        state.track_recommendations = True
        state.apply_event(full_event([], (1, 1), (2, 2), (3, 18)))
        expected = recommend(state, [(1, 0, 0), (2, 4, 0), (3, 6, 6)])
        state.apply_event(pieces_event((2, 2), (3, 18)))
        self.assertEqual(state.board.rows[0][0], 1)
        self.assertEqual(state.puzzle.slots, (2, 3))
        self.assertTrue(state.model_current)
        self.assertFalse(state.board_current)
        self.assertTrue(state.can_solve)
        state.apply_event(pieces_event((3, 18)))
        self.assertEqual(state.board.rows[4][:2], (1, 1))
        state.apply_event(pieces_event((1, 31), (2, 10), (3, 6)))
        self.assertEqual(state.board, expected)
        self.assertEqual(state.puzzle.shape_ids, (31, 10, 6))
        self.assertEqual(state.board_source, "prediction")
        self.assertTrue(state.snapshot()["board_model_current"])

    def test_model_preserves_clears_and_next_refill_after_empty_map(self):
        state = TetrominoState()
        state.track_recommendations = True
        state.apply_event(full_event([[column, row] for row in range(9) for column in range(9) if (row, column) != (8, 8)],
                                    (1, 1)))
        expected = recommend(state, [(1, 8, 8)])
        state.apply_event(pieces_event())
        self.assertEqual(state.board, expected)
        self.assertEqual(state.board, Board.empty())
        state.apply_event(pieces_event((1, 18), (2, 10), (3, 31)))
        self.assertEqual(state.board, Board.empty())
        self.assertTrue(state.can_solve)

    def test_different_removed_slot_does_not_invent_a_placement(self):
        state = TetrominoState()
        state.track_recommendations = True
        state.apply_event(full_event([], (1, 1), (2, 2)))
        recommend(state, [(1, 0, 0), (2, 4, 0)])
        state.apply_event(pieces_event((1, 1)))
        self.assertEqual(state.board, Board.empty())
        self.assertFalse(state.model_current)
        self.assertFalse(state.can_solve)

    def test_full_network_field_replaces_prediction(self):
        state = TetrominoState()
        state.track_recommendations = True
        state.apply_event(full_event([], (1, 1), (2, 2)))
        recommend(state, [(1, 0, 0), (2, 4, 0)])
        state.apply_event(pieces_event((2, 2)))
        state.apply_event(full_event([[7, 8]], (2, 2)))
        self.assertEqual(state.board.rows[8][7], 1)
        self.assertEqual(state.board.rows[0][0], 0)
        self.assertEqual(state.board_source, "network")
        self.assertFalse(state.model_current)

    def test_each_piece_map_replaces_current_slots_immediately(self):
        state = TetrominoState()
        state.confirm_board(Board.empty())
        state.apply_event({**pieces_event((1, 10)), "passScore": 599})
        self.assertEqual(state.puzzle.shape_ids, (10,))
        state.apply_event({**pieces_event((2, 3)), "passScore": 599})
        self.assertEqual(state.puzzle.slots, (2,))
        self.assertEqual(state.puzzle.shape_ids, (3,))
        state.apply_event({**pieces_event((3, 18)), "passScore": 599})
        self.assertEqual(state.puzzle.slots, (3,))
        self.assertEqual(state.puzzle.shape_ids, (18,))

    def test_observed_live_refill_sequence_replaces_snapshots(self):
        state = TetrominoState()
        state.apply_event({**full_event([[2, 3]], (1, 26), (3, 16)), "passScore": 418})
        self.assertEqual(state.puzzle.slots, (1, 3))
        state.apply_event({**pieces_event((3, 16)), "passScore": 422})
        self.assertEqual(state.puzzle.slots, (3,))
        state.apply_event({**full_event([[4, 5]], (3, 16)), "passScore": 422})
        self.assertTrue(state.board_current)
        self.assertEqual(state.board.rows[5][4], 1)
        state.apply_event({**pieces_event((1, 6), (2, 8), (3, 2)), "passScore": 426})
        self.assertEqual(state.puzzle.slots, (1, 2, 3))
        self.assertEqual(state.puzzle.shape_ids, (6, 8, 2))
        self.assertFalse(state.board_current)

    def test_score_change_without_reused_changed_slot_does_not_force_refill(self):
        state = TetrominoState()
        state.track_recommendations = True
        state.apply_event({**full_event([], (1, 1), (2, 2), (3, 3)), "passScore": 10})
        recommend(state, [(1, 0, 0), (2, 4, 0), (3, 7, 0)])
        state.apply_event({**pieces_event((2, 2), (3, 3)), "passScore": 11})
        expected = apply_move(Board.empty(), Piece.from_cells("dot", [(0, 0)]), 0, 0).board
        self.assertEqual(state.board, expected)
        self.assertEqual(state.puzzle.slots, (2, 3))
        self.assertTrue(state.model_current)

    def test_snapshot_without_score_replaces_slots_instead_of_merging(self):
        state = TetrominoState()
        state.confirm_board(Board.empty())
        state.apply_event({**pieces_event((1, 10)), "passScore": 599})
        state.apply_event(pieces_event((3, 18)))
        self.assertEqual(state.puzzle.slots, (3,))

    def test_absent_score_does_not_reset_current_board_or_recommendation(self):
        state = TetrominoState()
        state.track_recommendations = True
        state.apply_event({**full_event([], (1, 1), (2, 2)), "passScore": 42})
        recommend(state, [(1, 0, 0), (2, 4, 0)])
        repeat = normalize_blockudoku_state({"blockBaseDtoMap": {"1": {"id": 1}, "2": {"id": 2}}})
        state.apply_event(repeat)
        self.assertEqual(state.pass_score, 42)
        self.assertTrue(state.can_solve)
        state.apply_event(pieces_event((2, 2)))
        self.assertEqual(state.board.rows[0][0], 1)

    def test_absent_score_keeps_predicted_model_current(self):
        state = TetrominoState()
        state.track_recommendations = True
        state.apply_event({**full_event([], (1, 1), (2, 2)), "passScore": 42})
        recommend(state, [(1, 0, 0), (2, 4, 0)])
        state.apply_event({**pieces_event((2, 2)), "passScore": 43})
        repeat = normalize_blockudoku_state({"blockBaseDtoMap": {"2": {"id": 2}}})
        state.apply_event(repeat)
        self.assertEqual(state.pass_score, 43)
        self.assertTrue(state.model_current)
        self.assertTrue(state.can_solve)

    def test_score_only_change_keeps_solver_inputs_and_recommendation(self):
        state = TetrominoState()
        state.track_recommendations = True
        state.apply_event({**full_event([], (1, 1), (2, 2)), "passScore": 42})
        recommend(state, [(1, 0, 0), (2, 4, 0)])
        key = state.input_key
        state.apply_event({**pieces_event((1, 1), (2, 2)), "passScore": 43})
        self.assertEqual(state.input_key, key)
        self.assertTrue(state.can_solve)
        state.apply_event(pieces_event((2, 2)))
        self.assertEqual(state.board.rows[0][0], 1)

    def test_reset_discards_data_and_plan_without_declaring_empty_game_board(self):
        state = TetrominoState("rc")
        state.track_recommendations = True
        state.apply_event(full_event([[2, 3]], (1, 1)))
        recommend(state, [(1, 0, 0)])
        revision = state.revision
        state.reset()
        self.assertIsNone(state.board)
        self.assertFalse(state.board_current)
        self.assertFalse(state.pieces_seen)
        self.assertFalse(state.can_solve)
        self.assertEqual(state.puzzle.pieces, ())
        self.assertEqual(state._recommendation, ())
        self.assertEqual(state.axis_order, "rc")
        self.assertTrue(state.track_recommendations)
        self.assertGreater(state.revision, revision)

    def test_invalid_field_never_becomes_model_but_new_figures_are_visible(self):
        state = TetrominoState()
        state.track_recommendations = True
        state.apply_event(full_event([], (1, 1), (2, 2)))
        recommend(state, [(1, 0, 0), (2, 4, 0)])
        decoded = normalize_blockudoku_events({
            "blockMap": {"0_0": 17}, "blockBaseDtoMap": {"2": {"id": 2}},
        }, allow_partial=True)
        state.apply_event(decoded[0])
        self.assertEqual(state.board, Board.empty())
        self.assertEqual(state.puzzle.slots, (2,))
        self.assertFalse(state.model_current)
        self.assertFalse(state.can_solve)
        self.assertEqual(state.validation_issues, ("board_values",))

    def test_invalid_piece_map_updates_valid_board_but_does_not_use_old_figures(self):
        state = TetrominoState()
        state.apply_event(full_event([], (1, 18)))
        decoded = normalize_blockudoku_events({
            "blockMap": {"2_3": True}, "blockBaseDtoMap": {"4": {"id": 18}},
        }, allow_partial=True)
        state.apply_event(decoded[0])
        self.assertEqual(state.board.rows[3][2], 1)
        self.assertFalse(state.pieces_seen)
        self.assertFalse(state.can_solve)
        self.assertEqual(state.validation_issues, ("piece_map",))


if __name__ == "__main__":
    unittest.main()
