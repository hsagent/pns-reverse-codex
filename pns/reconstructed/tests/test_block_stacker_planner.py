import json
from dataclasses import replace
from pathlib import Path
import unittest
from unittest.mock import patch

from pns_minigamer.core.block_stacker import normalize_snapshot
from pns_minigamer.core.block_stacker_planner import SearchLimits, search_supported_plan
from pns_minigamer.core.block_stacker_score import ScoreConfig
from pns_minigamer.core.block_stacker_solver import simulate_placement


class BlockStackerPlannerTests(unittest.TestCase):
    def setUp(self):
        data = json.loads((Path(__file__).parent / 'fixtures/block_stacker_green15_video.json').read_text())
        self.before = normalize_snapshot(data['before'])
        self.config = ScoreConfig(1, 1, ((1, 5), (2, 10)))

    def test_finds_recorded_fifteen_point_move_and_replays_each_step(self):
        saved = self.before.to_dict()
        result = search_supported_plan(self.before, score_config=self.config,
                                       limits=SearchLimits(max_depth=1))
        self.assertEqual(result.snapshot.score, 105)
        self.assertTrue(result.moves)
        state = self.before
        for move in result.moves:
            actual = simulate_placement(state, move.card_id, move.cell_id, score_config=self.config)
            self.assertEqual(actual.steps, move.steps)
            self.assertEqual(actual.snapshot.score, move.score_after)
            state = actual.snapshot
        self.assertEqual(state, result.snapshot)
        self.assertEqual(self.before.to_dict(), saved)
        self.assertIn('source_supported_subset', result.model_scope)

    def test_node_budget_counts_every_attempt_and_never_exceeds_limit(self):
        result = search_supported_plan(self.before, score_config=self.config,
                                       limits=SearchLimits(max_nodes=1))
        self.assertEqual(result.visited_nodes, 1)
        self.assertEqual(result.stop_reason, 'node_limit')

    def test_time_budget_is_deterministic_without_sleeping(self):
        with patch('pns_minigamer.core.block_stacker_planner.monotonic', side_effect=(0.0, 10.0)):
            result = search_supported_plan(self.before, score_config=self.config)
        self.assertEqual(result.stop_reason, 'time_limit')
        self.assertEqual(result.visited_nodes, 0)
        self.assertEqual(result.snapshot, self.before)

    def test_unsupported_branches_are_reported_with_reproducible_prefix(self):
        # Every immediate burn would reach a lock threshold: cannot claim it works.
        locked = replace(self.before, lock_score_cells=((35, 91),))
        result = search_supported_plan(locked, score_config=self.config,
                                       limits=SearchLimits(max_depth=1))
        self.assertTrue(result.unsupported)
        self.assertTrue(result.blocked_examples)
        self.assertLess(result.snapshot.score, 91)
        for example in result.blocked_examples:
            self.assertEqual(example.prefix, ())
            self.assertIn(example.reason, dict(result.unsupported))

    def test_empty_known_queue_is_horizon_not_level_completion(self):
        empty = replace(self.before, waits=(), refreshs=())
        result = search_supported_plan(empty, score_config=self.config)
        self.assertEqual(result.stop_reason, 'queue_horizon')
        self.assertTrue(result.queue_horizon_reached)
        self.assertEqual(result.moves, ())

    def test_validation_rejects_unbounded_or_unknown_inputs(self):
        for args in ({'max_depth': True}, {'max_nodes': 0}, {'beam_width': 257},
                     {'time_limit_seconds': float('nan')}, {'time_limit_seconds': 0}):
            with self.subTest(args=args), self.assertRaises(ValueError):
                SearchLimits(**args)
        with self.assertRaises(ValueError):
            search_supported_plan(replace(self.before, score_exact=False), score_config=self.config)
        with self.assertRaises(TypeError):
            search_supported_plan(self.before, score_config=None)
