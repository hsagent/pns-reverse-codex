import unittest

from pns_minigamer.core.matching_master import (
    MatchingTile,
    clear_triples,
    describe_matching_path,
    parse_matching_progress_payload,
    plan_matching_progress,
    parse_matching_master_payload,
    solve_matching_master,
)


class MatchingMasterTests(unittest.TestCase):
    def test_clears_exact_triples_and_preserves_order(self) -> None:
        self.assertEqual(clear_triples(("A", "B", "A", "A", "B")), ("B", "B"))

    def test_solves_with_explicit_blockers(self) -> None:
        tiles = (
            MatchingTile(1, "A"),
            MatchingTile(2, "A"),
            MatchingTile(3, "A"),
            MatchingTile(4, "B", frozenset({1})),
            MatchingTile(5, "B", frozenset({2})),
            MatchingTile(6, "B", frozenset({3})),
        )
        result = solve_matching_master(tiles)
        self.assertTrue(result.solved)
        self.assertEqual(set(result.path), {1, 2, 3, 4, 5, 6})
        self.assertEqual(result.final_buffer, ())

    def test_rejects_color_imbalance(self) -> None:
        result = solve_matching_master((MatchingTile(1, "A"),))
        self.assertFalse(result.solved)
        self.assertEqual(result.termination, "color_imbalance")

    def test_rejects_unknown_blocker(self) -> None:
        with self.assertRaises(ValueError):
            solve_matching_master((MatchingTile(1, "A", frozenset({99})),) * 3)

    def test_payload_rejects_unknown_config_ids(self) -> None:
        with self.assertRaises(ValueError):
            parse_matching_master_payload({"tiles": [{"id": 1, "configId": 0}]})

    def test_payload_rejects_capture_fields(self) -> None:
        with self.assertRaises(ValueError):
            parse_matching_master_payload({"tiles": [], "interface": "npcap"})

    def test_progress_plan_stops_when_unknown_tile_is_revealed(self) -> None:
        tiles = (
            MatchingTile(1, "A"),
            MatchingTile(2, 0, frozenset({1})),
        )
        result = plan_matching_progress(tiles, ("A", "A"))
        self.assertEqual(result.path, (1,))
        self.assertEqual(result.final_buffer, ())
        self.assertEqual(result.revealed_unknown_ids, (2,))
        self.assertEqual(result.termination, "recapture")
        self.assertTrue(result.search_complete)
        self.assertIsNone(result.search_stop_reason)

    def test_progress_plan_reports_initial_unknown_frontier(self) -> None:
        result = plan_matching_progress(
            (
                MatchingTile(1, 0),
                MatchingTile(2, "B"),
                MatchingTile(3, "B"),
                MatchingTile(4, "B"),
            )
        )
        self.assertEqual(set(result.path), {2, 3, 4})
        self.assertEqual(result.revealed_unknown_ids, (1,))
        self.assertEqual(result.outcome, "recapture_required")

    def test_progress_plan_continues_other_known_moves_after_reveal(self) -> None:
        tiles = (
            MatchingTile(1, "A"),
            MatchingTile(2, 0, frozenset({1})),
            MatchingTile(3, "B"),
            MatchingTile(4, "B"),
            MatchingTile(5, "B"),
        )
        result = plan_matching_progress(tiles, ("A", "A"))
        self.assertEqual(set(result.path), {1, 3, 4, 5})
        self.assertEqual(len(result.path), 4)
        self.assertEqual(result.final_buffer, ())
        self.assertEqual(result.revealed_unknown_ids, (2,))
        self.assertEqual(result.termination, "recapture")

    def test_progress_reports_no_solution_for_unmatched_final_buffer(self) -> None:
        result = plan_matching_progress(
            (
                MatchingTile(1, "A"),
                MatchingTile(2, "B"),
            )
        )
        self.assertEqual(set(result.path), {1, 2})
        self.assertEqual(result.termination, "no_solution")
        self.assertEqual(result.outcome, "no_solution")
        self.assertIn("Решение не найдено", result.message)

    def test_numeric_progress_uses_accelerated_contract_and_preserves_rules(self) -> None:
        result = plan_matching_progress(
            (
                MatchingTile(1, 1),
                MatchingTile(2, 1),
                MatchingTile(3, 1),
                MatchingTile(4, 0, frozenset({3})),
            ),
            time_limit_seconds=1,
            node_limit=10000,
        )
        self.assertEqual(set(result.path), {1, 2, 3})
        self.assertEqual(result.final_buffer, ())
        self.assertEqual(result.revealed_unknown_ids, (4,))

    def test_progress_payload_accepts_capture_summary_and_unknown_colors(self) -> None:
        puzzle = parse_matching_progress_payload(
            {
                "tiles": [{"id": 1, "configId": 0, "blockers": [], "x": 1, "y": 1, "pos": 1, "type": 1}],
                "buffer": [],
                "capture_summary": {"unknown_tiles": 1},
            }
        )
        self.assertEqual(puzzle.tiles[0].config_id, 0)

    def test_progress_description_contains_manual_coordinates(self) -> None:
        tiles = (MatchingTile(7, "A", x=11, y=12, pos=2, tile_type=1),)
        self.assertEqual(
            describe_matching_path(tiles, (7,)),
            [{"order": 1, "tile_id": 7, "config_id": "A", "x": 11, "y": 12, "pos": 2}],
        )


if __name__ == "__main__":
    unittest.main()
