import unittest

from pns_minigamer.core.matching_capture import prepare_matching_snapshot


class MatchingCaptureTests(unittest.TestCase):
    def test_derives_blockers_and_separates_buffer(self) -> None:
        snapshot = prepare_matching_snapshot(
            [
                {"id": 1, "configId": 1, "type": 1, "x": 4, "y": 4, "pos": 1},
                {"id": 2, "configId": 2, "type": 1, "x": 5, "y": 4, "pos": 2},
                {"id": 3, "configId": 3, "type": 1, "x": 9, "y": 9, "pos": 3},
                {"id": 4, "configId": 7, "type": 3, "x": 0, "y": 0, "pos": 0},
            ]
        )
        by_id = {tile["id"]: tile for tile in snapshot["tiles"]}
        self.assertEqual(by_id[1]["blockers"], [])
        self.assertEqual(by_id[2]["blockers"], [1])
        self.assertEqual(by_id[3]["blockers"], [])
        self.assertEqual(snapshot["buffer"], [7])

    def test_unknown_tiles_require_recapture(self) -> None:
        snapshot = prepare_matching_snapshot(
            [{"id": 1, "configId": 0, "type": 1, "x": 1, "y": 1, "pos": 1}]
        )
        self.assertFalse(snapshot["capture_summary"]["solver_ready"])
        self.assertTrue(snapshot["capture_summary"]["requires_recapture"])

    def test_rejects_duplicate_ids_and_unsupported_types(self) -> None:
        duplicate = {"id": 1, "configId": 1, "type": 1, "x": 1, "y": 1, "pos": 1}
        with self.assertRaises(ValueError):
            prepare_matching_snapshot([duplicate, duplicate])
        with self.assertRaises(ValueError):
            prepare_matching_snapshot(
                [{"id": 1, "configId": 1, "type": 9, "x": 1, "y": 1, "pos": 1}]
            )


if __name__ == "__main__":
    unittest.main()
