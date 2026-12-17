"""Case planning and pre-input guards, without a device or packet capture."""
from contextlib import chdir
from dataclasses import replace
import importlib.util
import io
import json
from pathlib import Path
import runpy
import sys
import tempfile
import types
import unittest
from unittest.mock import Mock, patch

from pns_minigamer.core.block_stacker import BlockStackerSnapshot, StackCard, StackLayer, normalize_snapshot
from pns_minigamer.core.block_stacker_checkpoint import compare_checkpoint
from pns_minigamer.core.block_stacker_solver import UnsupportedSimulationError

ROOT = Path(__file__).resolve().parents[1]
HERE = ROOT.parent / 'work/pns-minigamer-decompile/notes/native-analysis'
SPEC = importlib.util.spec_from_file_location('case_continuation_under_test', HERE / 'plan_guarded_stacker.py')
PLANNER = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(PLANNER)


class CaseContinuationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        raw = json.loads((ROOT / 'tests/fixtures/block_stacker_confirmed432_continuation.json').read_text())
        cls.actual432 = normalize_snapshot(raw['snapshot'])

    def analyze(self, **kwargs):
        options = dict(known_burns=2, max_depth=12, beam_width=256,
                       recheck_exposed_donors=True, time_limit_seconds=5)
        options.update(kwargs)
        return PLANNER.analyze_continuation(self.actual432, **options)

    def test_real432_profitable_prefix_still_exhausts_every_supported_continuation(self):
        saved = self.actual432.to_dict()
        result = self.analyze()
        self.assertTrue(result['model_dead_end_proven'])
        self.assertFalse(result['level_impossible_claim'])
        self.assertEqual(result['best_supported_score'], 442)
        self.assertEqual([m['action'] for m in result['best_supported_plan']],
                         [[117, 32], [119, 31], [120, 27], [121, 33]])
        self.assertEqual(result['visited_nodes'], 101)
        self.assertEqual(result['unique_states'], 100)
        self.assertEqual(result['max_completed_placements'], 7)
        self.assertEqual(result['stop_reason'], 'frontier_exhausted')
        self.assertEqual(result['beam_pruned'], 0)
        self.assertEqual(result['unsupported'], {})
        self.assertFalse(any(result['rejected_transitions'].values()))
        self.assertGreater(result['dead_end_states'], 0)
        self.assertFalse(result['queue_horizon_reached'])
        self.assertEqual(self.actual432.to_dict(), saved)

    def test_resource_and_score_filters_cannot_be_claimed_as_proof(self):
        for options, reason in (({'max_depth': 1}, 'depth_limit'),
                                ({'max_nodes': 1}, 'node_limit'),
                                ({'beam_width': 1}, 'frontier_exhausted'),
                                ({'ceiling': 432}, 'frontier_exhausted')):
            with self.subTest(options=options):
                result = self.analyze(**options)
                self.assertEqual(result['stop_reason'], reason)
                self.assertFalse(result['model_dead_end_proven'])
                self.assertFalse(result['supported_graph_exhausted'])

    def test_timeout_never_becomes_dead_end_proof(self):
        with patch.object(PLANNER.time, 'monotonic', side_effect=(0.0, 10.0, 10.0)):
            result = self.analyze(time_limit_seconds=1)
        self.assertEqual(result['stop_reason'], 'time_limit')
        self.assertEqual(result['visited_nodes'], 0)
        self.assertFalse(result['model_dead_end_proven'])

    def test_unsupported_model_branch_prevents_dead_end_proof(self):
        with patch.object(PLANNER, 'simulate_placement',
                          side_effect=UnsupportedSimulationError('unknown unlock branch')):
            result = self.analyze()
        self.assertEqual(result['unsupported'], {'unknown unlock branch': 6})
        self.assertFalse(result['supported_graph_exhausted'])
        self.assertFalse(result['model_dead_end_proven'])

    def test_unverified_combo_filter_prevents_dead_end_proof(self):
        two_burns = BlockStackerSnapshot(
            cards=(StackCard(1, 1, (StackLayer(1, 10),)), StackCard(2, 2, (StackLayer(6, 10),))),
            cells=(1, 2, 3), score=0,
            waits=(StackCard(3, 0, (StackLayer(4, 1),)),), refreshs=(), lock_score_cells=())
        result = PLANNER.analyze_continuation(two_burns, known_burns=1)
        self.assertEqual(result['rejected_transitions']['burn_count'], 1)
        self.assertFalse(result['supported_graph_exhausted'])
        self.assertFalse(result['model_dead_end_proven'])

    def test_unknown_future_is_a_horizon_even_when_the_last_cell_is_filled(self):
        one = BlockStackerSnapshot(cards=(), cells=(1,), score=0,
            waits=(StackCard(1, 0, (StackLayer(1, 1),)),), refreshs=(), lock_score_cells=())
        result = PLANNER.analyze_continuation(one)
        self.assertTrue(result['queue_horizon_reached'])
        self.assertFalse(result['model_dead_end_proven'])
        self.assertEqual(result['continuation_status'], 'known_queue_horizon')

    def test_already_reached_goal_is_not_a_dead_end(self):
        result = PLANNER.analyze_continuation(replace(self.actual432, score=600))
        self.assertEqual(result['stop_reason'], 'goal_reached')
        self.assertFalse(result['model_dead_end_proven'])
        self.assertEqual(result['visited_nodes'], 0)

    def test_successor_guard_rejects_trap_without_changing_state(self):
        with self.assertRaisesRegex(UnsupportedSimulationError, 'no input sent'):
            PLANNER.guard_move_continuation(self.actual432, known_burns=2,
                ceiling=449, recheck_exposed_donors=True)

    def test_full_buffer_does_not_select_the_profitable_but_doomed_prefix(self):
        result = self.analyze(full_buffer=True, max_depth=1)
        self.assertEqual(result['limits']['depth'], 23)
        self.assertTrue(result['model_dead_end_proven'])
        self.assertEqual(result['best_supported_score'], 442)
        self.assertFalse(result['selected_plan_available'])
        self.assertEqual(result['selected_plan'], [])

    def test_full_buffer_replays_all_eighteen_cards_and_refills_in_order(self):
        fixture = json.loads((ROOT / 'tests/fixtures/block_stacker_new_round0_buffer18.json').read_text())
        initial = normalize_snapshot(fixture['snapshot'])
        saved = initial.to_dict()
        result = PLANNER.analyze_continuation(initial, full_buffer=True, max_depth=1,
            known_burns=2, beam_width=32, rank='space', recheck_exposed_donors=True)
        self.assertEqual(result['known_buffer'],
                         {'current_cards': 3, 'future_batches': [3]*5, 'total_cards': 18})
        self.assertEqual(result['limits']['depth'], 18)
        self.assertTrue(result['selected_plan_covers_full_buffer'])
        self.assertEqual(len(result['selected_plan']), 18)
        available = {card.card_id for card in initial.waits}
        batches = list(initial.refreshs)
        for move in result['selected_plan']:
            card_id, _ = move['action']
            self.assertIn(card_id, available)
            available.remove(card_id)
            if not available and batches:
                available = {card.card_id for card in batches.pop(0)}
        self.assertFalse(available or batches)
        result['source_sha256'] = fixture['source_sha256']
        check = PLANNER.validate_full_buffer_plan(initial, result,
            action=result['selected_plan'][0]['action'], source_sha256=fixture['source_sha256'],
            known_burns=2, ceiling=299, recheck_exposed_donors=True)
        self.assertTrue(check['full_buffer_consumed'])
        self.assertEqual(check['replayed_placements'], 18)
        self.assertGreater(check['terminal_free_cells'], 0)
        self.assertEqual(initial.to_dict(), saved)
        for changed in ({'source_sha256': 'stale-round'},
                        {'action': [999, 1]}, {'recheck_exposed_donors': False}):
            args = dict(action=result['selected_plan'][0]['action'],
                source_sha256=fixture['source_sha256'], known_burns=2,
                ceiling=299, recheck_exposed_donors=True)
            args.update(changed)
            with self.subTest(changed=changed), self.assertRaisesRegex(UnsupportedSimulationError, 'no input sent'):
                PLANNER.validate_full_buffer_plan(initial, result, **args)
        # A truncated route cannot acquire approval by retaining the label.
        result['selected_plan'] = result['selected_plan'][:3]
        with self.assertRaisesRegex(UnsupportedSimulationError, 'no input sent'):
            PLANNER.validate_full_buffer_plan(initial, result,
                action=result['selected_plan'][0]['action'], source_sha256=fixture['source_sha256'],
                known_burns=2, ceiling=299, recheck_exposed_donors=True)

    def test_full_buffer_can_exceed_the_old_thirty_six_ply_limit(self):
        cards = [StackCard(i, 0, (StackLayer(1, 10),)) for i in range(1, 38)]
        initial = BlockStackerSnapshot(cards=(), cells=(1,), score=0,
            waits=(cards[0],), refreshs=tuple(tuple(cards[i:i+3]) for i in range(1,37,3)),
            lock_score_cells=())
        result = PLANNER.analyze_continuation(initial, full_buffer=True, ceiling=599)
        self.assertEqual(result['limits']['depth'], 37)
        self.assertEqual(len(result['selected_plan']), 37)
        self.assertTrue(result['selected_plan_covers_full_buffer'])

    def test_full_buffer_resource_limit_does_not_select_partial_progress(self):
        fixture = json.loads((ROOT / 'tests/fixtures/block_stacker_new_round0_buffer18.json').read_text())
        result = PLANNER.analyze_continuation(normalize_snapshot(fixture['snapshot']),
                                             full_buffer=True, max_nodes=1)
        self.assertEqual(result['stop_reason'], 'node_limit')
        self.assertFalse(result['selected_plan_available'])
        self.assertEqual(len(result['longest_partial_plan']), 1)
        self.assertFalse(result['model_dead_end_proven'])

    def test_full_buffer_requires_room_for_unknown_next_cards(self):
        one = BlockStackerSnapshot(cards=(), cells=(1,), score=0,
            waits=(StackCard(1, 0, (StackLayer(1, 1),)),), refreshs=(), lock_score_cells=())
        result = PLANNER.analyze_continuation(one, full_buffer=True)
        self.assertTrue(result['queue_horizon_reached'])
        self.assertFalse(result['selected_plan_available'])
        self.assertFalse(result['model_dead_end_proven'])

    def test_valid_old_suffix_survives_reordering_and_limited_new_search(self):
        fixture = json.loads((ROOT / 'tests/fixtures/block_stacker_new_round0_buffer18.json').read_text())
        initial = normalize_snapshot(fixture['snapshot'])
        previous = PLANNER.analyze_continuation(initial, full_buffer=True,
            known_burns=2, beam_width=32, rank='space', recheck_exposed_donors=True)
        first = previous['selected_plan'][0]
        actual = normalize_snapshot(first['expected'])
        actual = replace(actual, cards=tuple(reversed(actual.cards)), waits=tuple(reversed(actual.waits)))
        limited = PLANNER.analyze_continuation(actual, full_buffer=True, max_nodes=1,
            known_burns=2, rank='space', recheck_exposed_donors=True)
        self.assertFalse(limited['selected_plan_available'])
        retained = PLANNER.retain_better_suffix(limited, actual, previous,
            completed_action=first['action'], known_burns=2, ceiling=299,
            recheck_exposed_donors=True)
        self.assertEqual(retained['selected_plan_origin'], 'replayed_previous_suffix')
        self.assertEqual(retained['selected_plan_score'], previous['selected_plan_score'])
        self.assertEqual(len(retained['selected_plan']), 17)
        self.assertTrue(retained['selected_plan_covers_full_buffer'])
        # A newly supplied batch invalidates the old horizon, even when the
        # field itself matches; the unknown suffix must be searched anew.
        extended = replace(actual, refreshs=actual.refreshs +
                           ((StackCard(1000, 0, (StackLayer(1, 1),)),),))
        with self.assertRaisesRegex(UnsupportedSimulationError, 'current exact buffer'):
            PLANNER.replay_full_buffer_suffix(extended, previous,
                completed_action=first['action'], known_burns=2, ceiling=299,
                recheck_exposed_donors=True)

    def test_eighteen_actual_new_round_endpoints_include_live_buffer_extension(self):
        baseline = json.loads((ROOT / 'tests/fixtures/block_stacker_new_round0_buffer18.json').read_text())
        trace = json.loads((ROOT / 'tests/fixtures/block_stacker_new_round18_confirmed.json').read_text())
        self.assertEqual(trace['baseline_sha256'], baseline['source_sha256'])
        state = normalize_snapshot(baseline['snapshot'])
        initial_copy = state.to_dict()
        added_groups = 0
        for checkpoint in trace['checkpoints']:
            card, cell = checkpoint['action']
            result = PLANNER.simulate_placement(state, card, cell,
                score_config=PLANNER.ScoreConfig(1,1,((1,6),)), recheck_exposed_donors=True)
            observed = normalize_snapshot(checkpoint['after'])
            comparison = compare_checkpoint(result.snapshot, observed)
            self.assertTrue(comparison.matches_known_state, checkpoint['action'])
            added_groups += comparison.new_preview_groups
            # Only this independent endpoint supplies newly exposed future
            # groups; the simulator must not invent them from the initial18.
            state = observed
        self.assertEqual(len(trace['checkpoints']), 18)
        self.assertEqual(added_groups, 5)
        self.assertEqual(state.score, 31)
        self.assertEqual(len(state.waits)+sum(map(len,state.refreshs)), 15)
        self.assertEqual(normalize_snapshot(baseline['snapshot']).to_dict(), initial_copy)

    def test_adb_entrypoint_rejects_doomed_successor_before_ui_or_evidence_writes(self):
        fake_pil = types.ModuleType('PIL')
        fake_pil.Image, fake_pil.ImageChops = object(), object()
        machine = types.ModuleType('case_machine')
        machine.device_serial = lambda: 'emulator-5556'
        machine.tool_path = Mock(side_effect=AssertionError('No tool access allowed'))
        with patch.dict(sys.modules, {'PIL': fake_pil, 'case_machine': machine,
                                     'plan_guarded_stacker': PLANNER}):
            namespace = runpy.run_path(str(HERE / 'adb_stacker_step.py'))
        forbidden = Mock(side_effect=AssertionError('No device access allowed'))
        namespace['main'].__globals__.update(adb=forbidden, focused=forbidden, screen=forbidden)
        with tempfile.TemporaryDirectory() as tmp:
            before = Path(tmp) / 'before.json'
            before.write_text(json.dumps(self.actual432.to_dict()))
            prefix = Path(tmp) / 'not-sent'
            args = ['step', '--before', str(before), '--card', '117', '--cell', '32',
                    '--source', '108', '542', '--prefix', str(prefix),
                    '--allow-inert-score-unlocks', '--recheck-exposed-donors', '--known-burns', '2']
            with patch.dict(sys.modules, {'plan_guarded_stacker': PLANNER}), \
                 patch.object(sys, 'argv', args), \
                 self.assertRaisesRegex(UnsupportedSimulationError, 'no input sent'):
                namespace['main']()
            self.assertFalse(list(Path(tmp).glob('not-sent-*')))
        forbidden.assert_not_called()
        machine.tool_path.assert_not_called()

    def test_relative_refresh_prefix_has_one_absolute_destination_in_parent_and_child(self):
        step = types.ModuleType('adb_stacker_step')
        step.HERE, step.ROOT = HERE, ROOT
        step.button_guard, step.tap, step.screen = Mock(), Mock(), Mock()
        machine = types.ModuleType('case_machine')
        machine.tool_path = lambda name: 'unused-test-' + name
        with patch.dict(sys.modules, {'adb_stacker_step': step, 'case_machine': machine}):
            namespace = runpy.run_path(str(HERE / 'refresh_stacker.py'))
        child = Mock(stdout=io.BytesIO(b'interface_open\n'), returncode=0)
        child.poll.return_value = 0
        with tempfile.TemporaryDirectory() as tmp, chdir(tmp):
            def capture(args, **kwargs):
                destination = Path(args[args.index('--output') + 1])
                self.assertTrue(destination.is_absolute())
                self.assertEqual(destination, Path(tmp) / 'relative-server.json')
                destination.write_text(json.dumps(self.actual432.to_dict()))
                self.assertEqual(kwargs['cwd'], ROOT)
                return child
            with patch.object(namespace['subprocess'], 'Popen', side_effect=capture), \
                 patch.object(namespace['time'], 'sleep'):
                observed, comparison = namespace['refresh'](Path('relative'), self.actual432)
            self.assertEqual(observed, self.actual432)
            self.assertTrue(comparison.matches_known_state)
            self.assertTrue((Path(tmp) / 'relative-verification.json').exists())

    def test_new_round_capture_requires_explicit_mode_and_zero_score(self):
        step = types.ModuleType('adb_stacker_step')
        step.HERE, step.ROOT = HERE, ROOT
        step.button_guard, step.tap, step.screen = Mock(), Mock(), Mock()
        machine = types.ModuleType('case_machine')
        machine.tool_path = lambda name: 'unused-test-' + name
        with patch.dict(sys.modules, {'adb_stacker_step': step, 'case_machine': machine}):
            namespace = runpy.run_path(str(HERE / 'refresh_stacker.py'))
        with self.assertRaisesRegex(ValueError, 'explicit new-round baseline'):
            namespace['refresh'](Path('unused'), None)
        fixture = json.loads((ROOT / 'tests/fixtures/block_stacker_new_round0_buffer18.json').read_text())
        for state, accepted in ((normalize_snapshot(fixture['snapshot']), True), (self.actual432, False)):
            with self.subTest(score=state.score), tempfile.TemporaryDirectory() as tmp:
                child = Mock(stdout=io.BytesIO(b'interface_open\n'), returncode=0)
                child.poll.return_value = 0
                def capture(args, **kwargs):
                    Path(args[args.index('--output')+1]).write_text(json.dumps(state.to_dict()))
                    return child
                with patch.object(namespace['subprocess'], 'Popen', side_effect=capture), \
                     patch.object(namespace['time'], 'sleep'):
                    if accepted:
                        observed, comparison = namespace['refresh'](Path(tmp)/'new', None, new_round_baseline=True)
                        self.assertEqual(observed.score, 0)
                        self.assertIsNone(comparison)
                    else:
                        with self.assertRaisesRegex(ValueError, 'fresh zero-score round'):
                            namespace['refresh'](Path(tmp)/'old', None, new_round_baseline=True)


if __name__ == '__main__':
    unittest.main()
