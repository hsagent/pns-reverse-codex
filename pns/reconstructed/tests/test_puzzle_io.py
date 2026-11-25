import unittest

from pns_minigamer.core.puzzle_io import parse_puzzle_payload, result_to_dict
from pns_minigamer.core.blockudoku import solve


class PuzzleIoTests(unittest.TestCase):
    def test_parses_and_serializes_puzzle(self) -> None:
        payload = {
            "board": [[0] * 9 for _ in range(9)],
            "pieces": [{"id": "dot", "cells": [[0, 0]]}],
        }
        puzzle = parse_puzzle_payload(payload)
        result = result_to_dict(solve(puzzle.board, puzzle.pieces))
        self.assertTrue(result["optimal"])
        self.assertEqual(result["moves"][0]["piece_id"], "dot")

    def test_rejects_unknown_fields(self) -> None:
        with self.assertRaises(ValueError):
            parse_puzzle_payload(
                {
                    "board": [[0] * 9 for _ in range(9)],
                    "pieces": [{"id": "dot", "cells": [[0, 0]]}],
                    "auth_token": "not-allowed",
                }
            )


if __name__ == "__main__":
    unittest.main()
