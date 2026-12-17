"""Synthetic redundant-length transport headers; no captured wire bytes."""
import json
from pathlib import Path
import unittest

from pns_minigamer.core.block_stacker_capture import BlockStackerJsonAssembler
from pns_minigamer.core.block_stacker import normalize_snapshot
from pns_minigamer.core.block_stacker_checkpoint import compare_checkpoint
from pns_minigamer.core.block_stacker_score import ScoreConfig
from pns_minigamer.core.block_stacker_solver import BurnStep, MergeStep, simulate_placement
from pns_minigamer.core.blockudoku_capture import BlockudokuJsonAssembler
from pns_minigamer.core.traffic_json import TcpFlow, TcpPayloadRecord


FLOW = TcpFlow('203.0.113.42', '192.0.2.10', 8013, 53124)
DTO = {'cards': [], 'cells': [1, 2], 'score': 310, 'waits': [],
       'refreshs': [], 'lockScoreCells': {}, 'lockScoreCards': {}}


def packet(body):
    header = bytearray(47)
    header[:2] = b'\xfe '
    header[4:8] = (len(body) + 39).to_bytes(4, 'big')
    header[43:47] = len(body).to_bytes(4, 'big')
    return bytes(header) + body


def record(sequence, data):
    return TcpPayloadRecord(1, 0., FLOW, sequence, data)


class BlockStackerTransportTests(unittest.TestCase):
    def setUp(self):
        self.body = json.dumps({'content': DTO}, separators=(',', ':')).encode()

    def test_length_byte_array_opener_is_transport_not_json(self):
        body = self.body + b' ' * (3163 - len(self.body))
        data = packet(body)
        self.assertEqual(data[46:48], b'[{')
        assembler = BlockStackerJsonAssembler()
        states = assembler.feed_record(record(100, data))
        self.assertEqual([state.score for state in states], [310])
        self.assertEqual(assembler.buffered_bytes, 0)
        self.assertEqual(assembler.statistics['resync_events'], 0)

    def test_every_single_cut_waits_for_header_and_full_body(self):
        data = packet(self.body)
        for cut in range(1, len(data)):
            with self.subTest(cut=cut):
                assembler = BlockStackerJsonAssembler()
                self.assertEqual(assembler.feed_record(record(100, data[:cut])), ())
                states = assembler.feed_record(record(100 + cut, data[cut:]))
                self.assertEqual([state.score for state in states], [310])

    def test_out_of_order_suffix_then_prefix(self):
        data = packet(self.body)
        for cut in (1, 2, 4, 7, 8, 30, 43, 46, 47, 48, 90):
            with self.subTest(cut=cut):
                assembler = BlockStackerJsonAssembler()
                states = assembler.feed_record(record(100 + cut, data[cut:]))
                states += assembler.feed_record(record(100, data[:cut]))
                self.assertEqual([state.score for state in states], [310])

    def test_binary_punctuation_in_header_does_not_become_a_root(self):
        data = bytearray(packet(self.body))
        data[10:16] = b'[{"}]\x00'
        assembler = BlockStackerJsonAssembler()
        self.assertEqual(len(assembler.feed_record(record(100, bytes(data)))), 1)

    def test_non_json_heartbeat_then_snapshot_then_duplicate_tcp(self):
        data = packet(b'1234567890123') + packet(self.body)
        assembler = BlockStackerJsonAssembler()
        self.assertEqual(len(assembler.feed_record(record(100, data))), 1)
        self.assertEqual(assembler.feed_record(record(100, data)), ())
        self.assertEqual(assembler.statistics['json_frames'], 1)

    def test_two_framed_snapshots_and_plain_json_array(self):
        data = packet(self.body) * 2 + json.dumps([DTO]).encode()
        assembler = BlockStackerJsonAssembler()
        self.assertEqual(len(assembler.feed_record(record(100, data))), 3)

    def test_inconsistent_lengths_never_expose_inner_snapshot(self):
        for anchored in (False, True):
            with self.subTest(anchored=anchored):
                data = bytearray(packet(self.body))
                data[7] ^= 1
                assembler = BlockStackerJsonAssembler()
                if anchored:
                    assembler.feed_record(record(98, b'{}'))
                self.assertEqual(assembler.feed_record(record(100, bytes(data))), ())
                self.assertEqual(assembler.statistics['block_frame_invalid'], 1)

    def test_framed_outer_body_must_finish_before_inner_snapshot_is_emitted(self):
        body = b'{"content":' + self.body + b',"tail":"synthetic-private-value"}'
        data = packet(body)
        cut = data.index(b',"tail"')
        assembler = BlockStackerJsonAssembler()
        self.assertEqual(assembler.feed_record(record(100, data[:cut])), ())
        states = assembler.feed_record(record(100 + cut, data[cut:]))
        self.assertEqual(len(states), 1)
        self.assertNotIn('synthetic-private-value', str(states))

    def test_malformed_framed_outer_does_not_resync_to_inner_dto(self):
        assembler = BlockStackerJsonAssembler()
        assembler.feed_record(record(98, b'{}'))
        data = packet(b'{"bad":[}' + self.body)
        self.assertEqual(assembler.feed_record(record(100, data)), ())
        self.assertEqual(assembler.statistics['stacker_snapshots'], 0)

    def test_length_must_cover_exactly_one_complete_json_root(self):
        for body in (self.body[:-1], self.body + b'{}', self.body + b'trailer'):
            with self.subTest(size=len(body)):
                assembler = BlockStackerJsonAssembler()
                self.assertEqual(assembler.feed_record(record(100, packet(body))), ())

    def test_opaque_binary_body_is_not_searched_for_inner_json(self):
        assembler = BlockStackerJsonAssembler()
        data = packet(b'opaque-prefix' + self.body)
        self.assertEqual(assembler.feed_record(record(100, data)), ())
        self.assertEqual(assembler.buffered_bytes, 0)

    def test_transport_cannot_disable_object_or_prefix_limits(self):
        for data, counter in ((packet(b' ' * 65537), 'block_frame_limit'),
                              (b'\0' * 4096 + packet(self.body), 'block_prefix_limit')):
            assembler = BlockStackerJsonAssembler()
            self.assertEqual(assembler.feed_record(record(100, data)), ())
            self.assertEqual(assembler.statistics[counter], 1)

    def test_parent_framer_keeps_its_existing_policy(self):
        assembler = BlockudokuJsonAssembler()
        assembler._feed_envelopes(record(100, packet(self.body)))
        self.assertEqual(assembler.statistics['json_frames'], 1)
        self.assertEqual(assembler._new_frame()._binary_span(b'\xfe ', 0), None)

    def test_real_pending88_matches_independent_recovered_full_checkpoint(self):
        raw = json.loads((Path(__file__).parent / 'fixtures/block_stacker_confirmed310_after88.json').read_text())
        before, observed = map(normalize_snapshot, (raw['before'], raw['after']))
        result = simulate_placement(before, *raw['performed_action'],
                                    score_config=ScoreConfig(1, 1, ((1, 6),)),
                                    allow_inert_score_unlocks=True)
        comparison = compare_checkpoint(result.snapshot, observed)
        self.assertTrue(comparison.matches_known_state, comparison)
        self.assertEqual(result.steps, (MergeStep(12, 18, 5, 3), MergeStep(26, 18, 5, 2)))
        self.assertEqual((observed.score, len(observed.cards)), (310, 15))
        self.assertEqual([card.card_id for card in observed.waits], [87])
        framed = packet(json.dumps({'content': raw['after']}).encode())
        states = BlockStackerJsonAssembler().feed_record(record(100, framed))
        self.assertEqual(states[0].to_dict(), raw['after'])

    def test_real_eleven_move_sequence_ends_in_confirmed_two_burn_bonus(self):
        raw = json.loads((Path(__file__).parent / 'fixtures/block_stacker_confirmed346_adb_sequence.json').read_text())
        state = normalize_snapshot(raw['before'])
        for action, score in zip(raw['actions'], raw['scores']):
            result = simulate_placement(state, *action, score_config=ScoreConfig(1, 1, ((1, 6),)),
                                        allow_inert_score_unlocks=True)
            self.assertEqual(result.snapshot.score, score)
            state = result.snapshot
        comparison = compare_checkpoint(state, normalize_snapshot(raw['after']))
        self.assertTrue(comparison.matches_known_state, comparison)
        self.assertEqual(result.steps[-2:], (BurnStep(26, 8, 10, 1), BurnStep(32, 6, 10, 1)))
        self.assertEqual(state.score - raw['scores'][-2], 26)


if __name__ == '__main__':
    unittest.main()
