import unittest
from copy import deepcopy

from pns_minigamer.core.blockudoku_adapter import BlockudokuPuzzle, state_to_puzzle
from pns_minigamer.core.blockudoku_capture import normalize_blockudoku_state


STATE = {
    "kind": "full_state",
    "board": {"size": 9, "occupied_pairs": [[1, 2]], "axis_order": "unconfirmed"},
    "pieces": [
        {
            "slot": 1,
            "shape_id": 18,
            "cells_xy_unconfirmed": [[0, 0], [1, 0], [0, 1], [1, 1]],
        }
    ],
    "passScore": 7,
}


class BlockudokuAdapterTests(unittest.TestCase):
    def test_xy_axis_maps_first_component_to_column(self) -> None:
        puzzle = state_to_puzzle(STATE, "xy")
        self.assertEqual(puzzle.board.rows[2][1], 1)
        self.assertEqual(puzzle.board.rows[1][2], 0)
        self.assertEqual(puzzle.pieces[0].cells, ((0, 0), (0, 1), (1, 0), (1, 1)))

    def test_rc_axis_maps_first_component_to_row(self) -> None:
        puzzle = state_to_puzzle(STATE, "rc")
        self.assertEqual(puzzle.board.rows[1][2], 1)
        self.assertEqual(puzzle.pass_score, 7)

    def test_rejects_missing_board_unknown_axis_and_empty_pieces(self) -> None:
        with self.assertRaises(ValueError):
            state_to_puzzle({"board": None, "pieces": []}, "xy")
        with self.assertRaises(ValueError):
            state_to_puzzle(STATE, "unknown")
        with self.assertRaises(ValueError):
            state_to_puzzle({**STATE, "pieces": []}, "xy")

    def test_legacy_full_state_and_positional_puzzle_constructor_remain_valid(self) -> None:
        puzzle = state_to_puzzle(STATE, "xy")
        self.assertEqual(puzzle.slots, (1,))
        legacy = BlockudokuPuzzle(
            puzzle.board, puzzle.pieces, puzzle.shape_ids, puzzle.pass_score, puzzle.axis_order,
        )
        self.assertEqual(legacy.slots, ())

    def test_rejects_last_known_board_or_pieces_update_without_confirmation(self) -> None:
        for flags in (
            {"board_current": False},
            {"kind": "pieces_update"},
            {"kind": "pieces_update", "board_current": True},
            {"board_current": 1},
        ):
            with self.subTest(flags=flags), self.assertRaises(ValueError):
                state_to_puzzle({**STATE, **flags}, "xy")

    def test_explicit_confirmed_board_overrides_last_known_board(self) -> None:
        state = {**STATE, "kind": "pieces_update", "board_current": False, "pieces_current": True}
        confirmed = {"size": 9, "occupied_pairs": [[4, 5]]}
        puzzle = state_to_puzzle(state, "xy", confirmed_board=confirmed)
        self.assertEqual(puzzle.board.rows[5][4], 1)
        self.assertEqual(puzzle.board.rows[2][1], 0)
        self.assertEqual(puzzle.slots, (1,))

    def test_rejects_noncurrent_pieces_and_unknown_shapes(self) -> None:
        with self.assertRaises(ValueError):
            state_to_puzzle({**STATE, "pieces_current": False}, "xy")
        with self.assertRaises(ValueError):
            state_to_puzzle({**STATE, "unknown_shape_ids": [999]}, "xy")

    def test_rejects_duplicate_and_invalid_slots(self) -> None:
        state = deepcopy(STATE)
        state["pieces"].append(deepcopy(state["pieces"][0]))
        with self.assertRaises(ValueError):
            state_to_puzzle(state, "xy")
        for slot in (0, 4, -1, True, 1.5, None, "synthetic-private-value"):
            state = deepcopy(STATE)
            state["pieces"][0]["slot"] = slot
            with self.subTest(slot_type=type(slot).__name__), self.assertRaises(ValueError):
                state_to_puzzle(state, "xy")

    def test_preserves_nonconsecutive_slot_numbers_in_sorted_piece_order(self) -> None:
        state = normalize_blockudoku_state({
            "blockMap": {},
            "blockBaseDtoMap": {"3": {"id": 3}, "1": {"id": 1}},
        })
        state["pieces"].reverse()
        puzzle = state_to_puzzle(state, "xy")
        self.assertEqual(puzzle.slots, (1, 3))
        self.assertEqual(puzzle.shape_ids, (1, 3))
        self.assertEqual([piece.piece_id for piece in puzzle.pieces], ["slot-1-shape-1", "slot-3-shape-3"])

    def test_rejects_unknown_ids_mismatched_wire_ids_and_catalog_coordinates(self) -> None:
        invalid = (
            {"shape_id": 64},
            {"shape_id": 911},
            {"wire_shape_id": 911},
            {"cells_xy_unconfirmed": [[0, 0], [1, 0], [0, 1], [0, 1]]},
            {"cells_xy_unconfirmed": [[0, 0], [1, 0], [0, 1], [9, 1]]},
            {"cells_xy_unconfirmed": [[0, 0], [1, 0], [0, 1], [True, 1]]},
            {"cells_xy_unconfirmed": [[0, 0], [1, 0], [0, 1], [2, 1]]},
            {"cells_xy_unconfirmed": [[0, 0, 0]]},
        )
        for fields in invalid:
            state = deepcopy(STATE)
            state["pieces"][0].update(fields)
            with self.subTest(field=list(fields)), self.assertRaises(ValueError):
                state_to_puzzle(state, "xy")
        state = normalize_blockudoku_state({"blockMap": {}, "blockBaseDtoMap": {"2": {"id": 911}}})
        self.assertEqual(state_to_puzzle(state, "xy").shape_ids, (11,))

    def test_rejects_invalid_board_bounds_size_and_duplicate_coordinates(self) -> None:
        for occupied in (
            [[-1, 0]], [[9, 0]], [[0, True]], [[0, 0, 0]], [[0, 0], [0, 0]], [[0, 0]] * 82,
        ):
            state = {**STATE, "board": {"size": 9, "occupied_pairs": occupied}}
            with self.subTest(occupied_count=len(occupied)), self.assertRaises(ValueError):
                state_to_puzzle(state, "xy")
        with self.assertRaises(ValueError):
            state_to_puzzle({**STATE, "board": {"size": 8, "occupied_pairs": []}}, "xy")

    def test_validation_errors_do_not_echo_raw_values(self) -> None:
        secret = "synthetic-private-value"
        state = {**STATE, "board": {"occupied_pairs": [[secret, 0]]}}
        with self.assertRaises(ValueError) as raised:
            state_to_puzzle(state, "xy")
        self.assertNotIn(secret, str(raised.exception))


if __name__ == "__main__":
    unittest.main()
