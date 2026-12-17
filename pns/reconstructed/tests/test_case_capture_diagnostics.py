"""Case diagnostics inspect structure only and never unwrap an ambiguous root."""
import importlib.util
import json
from pathlib import Path
import unittest

from pns_minigamer.core.traffic_json import TcpFlow, TcpPayloadRecord

PATH = Path(__file__).resolve().parents[2] / 'work/pns-minigamer-decompile/notes/native-analysis/capture_stacker_once.py'
spec = importlib.util.spec_from_file_location('case_stacker_capture_diagnostics', PATH)
case_capture = importlib.util.module_from_spec(spec)
spec.loader.exec_module(case_capture)


class CaseCaptureDiagnosticsTests(unittest.TestCase):
    def setUp(self):
        dto = {'cards': [], 'cells': [1, 2], 'score': 310, 'waits': [],
               'refreshs': [], 'lockScoreCells': {}, 'lockScoreCards': {}}
        self.body = json.dumps({'content': dto, 'private': 'synthetic-private-value'},
                               separators=(',', ':')).encode()
        self.flow = TcpFlow('203.0.113.1', '192.0.2.1', 8013, 12345)

    def feed(self, data):
        assembler = case_capture.StructuralAssembler()
        snapshots = assembler.feed_record(TcpPayloadRecord(1, 0., self.flow, 100, data))
        return assembler, snapshots

    def test_complete_object_before_non_utf8_trailer_is_visible_only_as_metadata(self):
        data = b'\0' * 46 + b'[' + self.body + b'\xff\0'
        assembler, snapshots = self.feed(data)
        self.assertEqual(snapshots, ())
        baseline = assembler.statistics.copy()
        diagnostic = assembler.framing_diagnostics()
        self.assertIn({'offset': 47, 'consumed_bytes': len(self.body), 'game_shape': True},
                      diagnostic[0]['complete_candidates'])
        self.assertEqual(assembler.statistics, baseline)
        self.assertNotIn('synthetic-private-value', json.dumps(diagnostic))
        self.assertNotIn('310', json.dumps(diagnostic))

    def test_only_exact_length_relations_are_reported(self):
        prefix = len(self.body).to_bytes(4, 'big') + b'\0' * 42 + b'['
        assembler, snapshots = self.feed(prefix + self.body + b'\xff\0')
        self.assertEqual(snapshots, ())
        rows = assembler.framing_diagnostics()[0]['header_length_matches']
        self.assertIn({'offset': 0, 'width': 4, 'endian': 'big', 'equals': 'json_bytes'}, rows)
        self.assertTrue(all(set(row) == {'offset', 'width', 'endian', 'equals'} for row in rows))

    def test_malformed_outer_diagnostics_do_not_turn_inner_snapshot_into_evidence(self):
        assembler, snapshots = self.feed(b'{"noise":[}' + self.body)
        self.assertEqual(snapshots, ())
        self.assertEqual(assembler.statistics['waiting_prefix'], 1)
        assembler.framing_diagnostics()
        self.assertEqual(assembler.statistics['stacker_snapshots'], 0)
        self.assertEqual(assembler.statistics['waiting_prefix'], 1)

    def test_diagnostics_keep_prefix_and_candidate_bounds(self):
        assembler, snapshots = self.feed(b'\0' * 600 + b'[' + self.body)
        diagnostic = assembler.framing_diagnostics()[0]
        self.assertEqual(snapshots, ())
        self.assertEqual(len(diagnostic['prefix_classes']), 128)
        self.assertEqual(diagnostic['complete_candidates'], [])

    def test_resync_preserves_bounded_structure_before_discard(self):
        assembler, snapshots = self.feed(b'{}')
        self.assertEqual(snapshots, ())
        data = b'\0' * 46 + b'[' + self.body + b'\xff}'
        self.assertEqual(assembler.feed_record(
            TcpPayloadRecord(2, 1., self.flow, 102, data)), ())
        self.assertEqual(assembler.statistics['resync_events'], 1)
        diagnostic = assembler.resync_diagnostics[0][0]
        self.assertIn({'offset': 47, 'consumed_bytes': len(self.body), 'game_shape': True},
                      diagnostic['complete_candidates'])
        self.assertNotIn('synthetic-private-value', json.dumps(diagnostic))
        self.assertEqual(assembler.statistics['stacker_snapshots'], 0)


if __name__ == '__main__':
    unittest.main()
