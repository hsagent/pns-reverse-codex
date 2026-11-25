import json
import unittest
from contextlib import redirect_stderr, redirect_stdout
from io import StringIO

from pns_minigamer.core.blockudoku_capture import (
    BlockudokuJsonAssembler,
    extract_json_objects,
    trace_blockudoku_events,
    trace_tetromino_interactions,
)
from pns_minigamer.core.traffic_json import TcpFlow, TcpPayloadRecord


FLOW = TcpFlow("203.0.113.42", "192.0.2.10", 8013, 53124)
OTHER_FLOW = TcpFlow("203.0.113.43", "192.0.2.10", 8013, 53124)
THIRD_FLOW = TcpFlow("203.0.113.44", "192.0.2.10", 8013, 53124)
OUTBOUND_FLOW = TcpFlow("192.0.2.10", "203.0.113.42", 53124, 8013)
FULL_A = b'{"blockMap":{"0_0":true},"blockBaseDtoMap":{"1":{"id":1}},"eventCode":1}'
PIECES = b'{"blockBaseDtoMap":{"2":{"id":2},"3":{"id":911}},"eventCode":2}'
FULL_B = b'{"blockMap":{"8_8":true},"blockBaseDtoMap":{"3":{"id":18}},"eventCode":3}'


def record(sequence: int, payload: bytes, flow: TcpFlow = FLOW) -> TcpPayloadRecord:
    return TcpPayloadRecord(1, 0.0, flow, sequence, payload)


class BlockudokuStreamTests(unittest.TestCase):
    def test_multiple_frames_emit_new_events_in_wire_order(self) -> None:
        assembler = BlockudokuJsonAssembler()
        events = assembler.feed_record(record(100, FULL_A + PIECES + FULL_B))
        self.assertIsInstance(events, tuple)
        self.assertEqual([event["event_code"] for event in events], [1, 2, 3])
        self.assertEqual([event["board_current"] for event in events], [True, False, True])
        self.assertEqual(events[1]["board"]["occupied_pairs"], [[0, 0]])
        self.assertEqual(events[2]["board"]["occupied_pairs"], [[8, 8]])
        self.assertEqual(assembler.buffered_bytes, 0)

    def test_add_record_returns_last_new_event_or_none(self) -> None:
        assembler = BlockudokuJsonAssembler()
        combined = FULL_A + FULL_B
        self.assertEqual(assembler.add_record(record(100, combined))["event_code"], 3)
        self.assertIsNone(assembler.add_record(record(100, combined)))
        update = assembler.add_record(record(100 + len(combined), PIECES))
        self.assertFalse(update["board_current"])
        self.assertEqual(update["board"]["occupied_pairs"], [[8, 8]])

    def test_unidentified_outbound_battle_request_does_not_change_tetromino(self) -> None:
        assembler = BlockudokuJsonAssembler()
        payload = b'{"battleId":"private","row":4,"col":6}'
        events = assembler.feed_record(record(100, payload, OUTBOUND_FLOW))
        self.assertEqual(events, ())

    def test_batched_result_states_emit_all_events_and_keep_board_history(self) -> None:
        assembler = BlockudokuJsonAssembler()
        payload = json.dumps({"result": [json.loads(FULL_A), json.loads(PIECES), json.loads(FULL_B)]}).encode()
        events = assembler.feed_record(record(100, payload))
        self.assertEqual([event["event_code"] for event in events], [1, 2, 3])
        self.assertEqual(events[1]["board"]["occupied_pairs"], [[0, 0]])
        self.assertEqual(assembler.buffered_bytes, 0)

    def test_nested_batch_keeps_order_when_events_have_different_depths(self) -> None:
        payload = json.dumps({"content": [{"result": json.loads(FULL_A)}, json.loads(PIECES)]}).encode()
        events = BlockudokuJsonAssembler().feed_record(record(100, payload))
        self.assertEqual([event["event_code"] for event in events], [1, 2])
        self.assertEqual(events[1]["board"]["occupied_pairs"], [[0, 0]])

    def test_event_trace_contains_only_sanitised_slot_sequence(self) -> None:
        payload = json.dumps({"result": [
            {"blockBaseDtoMap": {"1": {"id": 10}}, "passScore": 42},
            {"blockBaseDtoMap": {"2": {"id": 3}}, "passScore": 42},
            {"blockBaseDtoMap": {"3": {"id": 18}}, "passScore": 42},
        ]}).encode("ascii")
        line = "\t".join([
            "1", "1.0", "203.0.113.42", "192.0.2.10", "8013", "53124", "100", payload.hex(),
        ])
        trace = trace_blockudoku_events([line])
        self.assertEqual([item["slots"] for item in trace], [[1], [2], [3]])
        self.assertEqual([item["shape_ids"] for item in trace], [[10], [3], [18]])
        self.assertTrue(all(item["passScore"] == 42 for item in trace))
        self.assertNotIn("blockBaseDtoMap", str(trace))
        self.assertNotIn("content", str(trace))

    def test_interaction_trace_pairs_outbound_coordinates_and_next_slots(self) -> None:
        move = b'{"blockMapKey":2,"coord":"3_4","holderId":"private"}'
        pieces = b'{"blockBaseDtoMap":{"2":{"id":18},"3":{"id":31}},"passScore":99}'
        outbound = "\t".join([
            "1", "1.0", "192.0.2.10", "203.0.113.42", "53124", "8013", "100", move.hex(),
        ])
        inbound = "\t".join([
            "2", "1.1", "203.0.113.42", "192.0.2.10", "8013", "53124", "200", pieces.hex(),
        ])
        trace = trace_tetromino_interactions([outbound, inbound])
        self.assertEqual(trace[0], {
            "ordinal": 1, "kind": "placement_observed", "slot": 2,
            "first": 3, "second": 4, "coordinate_base": "zero_based_blockMap_axes",
        })
        self.assertEqual(trace[1]["slots"], [2, 3])
        self.assertEqual(trace[1]["shape_ids"], [18, 31])
        self.assertEqual(trace[1]["occupied_count"], 0)
        self.assertEqual(len(trace[1]["board_hash"]), 16)
        self.assertNotIn("battleId", str(trace))
        self.assertNotIn("private", str(trace))

    def test_confirmed_outbound_placement_is_emitted_but_generic_battle_is_not(self) -> None:
        assembler = BlockudokuJsonAssembler()
        confirmed = b'{"blockMapKey":1,"coord":"8_6","holderId":"private"}'
        event = assembler.feed_record(record(100, confirmed, OUTBOUND_FLOW))[0]
        self.assertEqual((event["slot"], event["first"], event["second"]), (1, 8, 6))
        generic = b'{"battleId":"private","row":8,"col":6}'
        self.assertEqual(
            assembler.feed_record(record(100 + len(confirmed), generic, OUTBOUND_FLOW)),
            (),
        )

    def test_maximum_supported_batch_does_not_drop_first_board(self) -> None:
        for count in (31, 32):
            with self.subTest(count=count):
                states = [{"blockMap": {}, "eventCode": 0}]
                states.extend({"blockBaseDtoMap": {"2": {"id": 1}}, "eventCode": index}
                              for index in range(1, count))
                payload = json.dumps({"result": states}).encode("ascii")
                events = BlockudokuJsonAssembler().feed_record(record(100, payload))
                self.assertEqual([item["event_code"] for item in events], list(range(count)))
                self.assertTrue(events[0]["board_current"])
                self.assertTrue(all(item["board"] is not None for item in events[1:]))

    def test_retransmissions_are_suppressed_but_identical_state_at_new_sequence_emits(self) -> None:
        assembler = BlockudokuJsonAssembler()
        first = assembler.feed_record(record(100, FULL_A))
        self.assertEqual(len(first), 1)
        self.assertEqual(assembler.feed_record(record(100, FULL_A)), ())
        self.assertEqual(assembler.feed_record(record(100, FULL_A[:20])), ())
        second = assembler.feed_record(record(100 + len(FULL_A), FULL_A))
        self.assertEqual(second, first)
        self.assertEqual(assembler.buffered_bytes, 0)

    def test_more_than_two_mib_of_complete_messages_does_not_accumulate(self) -> None:
        assembler = BlockudokuJsonAssembler()
        payload = FULL_A[:-1] + b',"unrelated":"' + b"x" * 1024 + b'"}'
        count = (2 * 1024 * 1024) // len(payload) + 1
        for index in range(count):
            events = assembler.feed_record(record(100 + index * len(payload), payload))
            self.assertEqual(len(events), 1)
            self.assertEqual(assembler.buffered_bytes, 0)
        self.assertGreater(count * len(payload), 2 * 1024 * 1024)
        self.assertEqual(assembler.feed_record(record(100, payload)), ())

    def test_split_outer_frame_never_emits_complete_inner_piece_map(self) -> None:
        payload = (
            b'\x00\xff\x01{"content":{"blockBaseDtoMap":{"1":{"id":18}},'
            b'"blockMap":{"4_5":true}}}'
        )
        cut = payload.index(b',"blockMap"')
        assembler = BlockudokuJsonAssembler()
        self.assertEqual(extract_json_objects(payload[:cut]), ())
        self.assertEqual(assembler.feed_record(record(100, payload[:cut])), ())
        self.assertEqual(assembler.buffered_bytes, cut)
        events = assembler.feed_record(record(100 + cut, payload[cut:]))
        self.assertEqual(len(events), 1)
        self.assertTrue(events[0]["board_current"])
        self.assertEqual(events[0]["board"]["occupied_pairs"], [[4, 5]])

    def test_bounded_binary_prefix_may_contain_json_punctuation(self) -> None:
        assembler = BlockudokuJsonAssembler()
        prefix = b'\x00:,"binary"}]\x01'
        events = assembler.feed_record(record(100, prefix + FULL_A))
        self.assertEqual(len(events), 1)
        self.assertTrue(events[0]["board_current"])
        self.assertEqual(events[0]["pieces"][0]["shape_id"], 1)
        self.assertEqual(assembler.buffered_bytes, 0)

    def test_complete_frame_followed_by_partial_frame_only_emits_completed_events(self) -> None:
        assembler = BlockudokuJsonAssembler()
        cut = 25
        first_record = record(100, FULL_A + FULL_B[:cut])
        self.assertEqual([event["event_code"] for event in assembler.feed_record(first_record)], [1])
        self.assertEqual(assembler.buffered_bytes, cut)
        self.assertEqual(assembler.feed_record(first_record), ())
        remaining = record(100 + len(FULL_A) + cut, FULL_B[cut:])
        self.assertEqual([event["event_code"] for event in assembler.feed_record(remaining)], [3])
        self.assertEqual(assembler.buffered_bytes, 0)

    def test_reconstructs_out_of_order_chunks_before_first_event(self) -> None:
        assembler = BlockudokuJsonAssembler()
        self.assertEqual(assembler.feed_record(record(150, FULL_A[50:])), ())
        self.assertEqual(assembler.feed_record(record(120, FULL_A[20:50])), ())
        self.assertEqual(assembler.buffered_bytes, len(FULL_A) - 20)
        events = assembler.feed_record(record(100, FULL_A[:20]))
        self.assertEqual([event["event_code"] for event in events], [1])
        self.assertEqual(assembler.buffered_bytes, 0)

    def test_initial_gap_waits_for_missing_bytes(self) -> None:
        assembler = BlockudokuJsonAssembler()
        self.assertEqual(assembler.feed_record(record(100, FULL_A[:20])), ())
        self.assertEqual(assembler.feed_record(record(150, FULL_A[50:])), ())
        events = assembler.feed_record(record(120, FULL_A[20:50]))
        self.assertEqual([event["event_code"] for event in events], [1])

    def test_later_chunks_after_gap_wait_and_emit_contiguous_events_in_order(self) -> None:
        assembler = BlockudokuJsonAssembler()
        assembler.feed_record(record(100, FULL_A))
        next_sequence = 100 + len(FULL_A)
        self.assertEqual(assembler.feed_record(record(next_sequence + len(PIECES), FULL_B)), ())
        self.assertEqual(assembler.feed_record(record(next_sequence, PIECES[:20])), ())
        events = assembler.feed_record(record(next_sequence + 20, PIECES[20:]))
        self.assertEqual([event["event_code"] for event in events], [2, 3])
        self.assertFalse(events[0]["board_current"])
        self.assertEqual(events[0]["board"]["occupied_pairs"], [[0, 0]])
        self.assertTrue(events[1]["board_current"])
        self.assertEqual(events[1]["board"]["occupied_pairs"], [[8, 8]])
        self.assertEqual(assembler.buffered_bytes, 0)

    def test_pending_duplicate_and_consistent_overlap_only_emit_once(self) -> None:
        assembler = BlockudokuJsonAssembler()
        self.assertEqual(assembler.feed_record(record(100, FULL_A[:30])), ())
        self.assertEqual(assembler.feed_record(record(100, FULL_A[:30])), ())
        self.assertEqual(assembler.buffered_bytes, 30)
        events = assembler.feed_record(record(125, FULL_A[25:]))
        self.assertEqual(len(events), 1)
        self.assertEqual(assembler.feed_record(record(100, FULL_A)), ())
        self.assertEqual(assembler.buffered_bytes, 0)

    def test_conflicting_overlap_fails_closed_until_reset(self) -> None:
        assembler = BlockudokuJsonAssembler()
        assembler.feed_record(record(100, FULL_A[:30]))
        conflicting = bytearray(FULL_A[:30])
        conflicting[15] = ord("x")
        self.assertEqual(assembler.feed_record(record(100, bytes(conflicting))), ())
        self.assertEqual(assembler.buffered_bytes, 0)
        self.assertEqual(assembler.feed_record(record(500, FULL_A)), ())
        assembler.reset()
        self.assertEqual(len(assembler.feed_record(record(100, FULL_A))), 1)

    def test_seq32_wrap_in_order_and_initial_out_of_order(self) -> None:
        start = (1 << 32) - 10
        for reverse in (False, True):
            assembler = BlockudokuJsonAssembler()
            parts = [record(start, FULL_A[:20]), record((start + 20) % (1 << 32), FULL_A[20:])]
            if reverse:
                parts.reverse()
            with self.subTest(reverse=reverse):
                self.assertEqual(assembler.feed_record(parts[0]), ())
                self.assertEqual(len(assembler.feed_record(parts[1])), 1)
                self.assertEqual(assembler.feed_record(record(start, FULL_A)), ())
                events = assembler.feed_record(record((start + len(FULL_A)) % (1 << 32), FULL_B))
                self.assertEqual([event["event_code"] for event in events], [3])

    def test_board_history_is_per_flow_and_returned_boards_are_independent_copies(self) -> None:
        assembler = BlockudokuJsonAssembler()
        first = assembler.feed_record(record(100, FULL_A))[0]
        assembler.feed_record(record(100, FULL_B, OTHER_FLOW))
        first["board"]["occupied_pairs"][0][0] = 7
        third = assembler.feed_record(record(100, PIECES, THIRD_FLOW))[0]
        self.assertIsNone(third["board"])
        self.assertFalse(third["board_current"])
        update_a = assembler.feed_record(record(100 + len(FULL_A), PIECES))[0]
        update_b = assembler.feed_record(record(100 + len(FULL_B), PIECES, OTHER_FLOW))[0]
        self.assertEqual(update_a["board"]["occupied_pairs"], [[0, 0]])
        self.assertEqual(update_b["board"]["occupied_pairs"], [[8, 8]])
        update_a["board"]["occupied_pairs"][0][0] = 6
        again = assembler.feed_record(record(100 + len(FULL_A) + len(PIECES), PIECES))[0]
        self.assertEqual(again["board"]["occupied_pairs"], [[0, 0]])

    def test_board_only_update_has_no_current_or_reused_pieces(self) -> None:
        assembler = BlockudokuJsonAssembler()
        assembler.feed_record(record(100, FULL_A))
        board_only = b'{"blockMap":{"2_3":true}}'
        state = assembler.feed_record(record(100 + len(FULL_A), board_only))[0]
        self.assertEqual(state["kind"], "full_state")
        self.assertTrue(state["board_current"])
        self.assertFalse(state["pieces_current"])
        self.assertEqual(state["pieces"], [])
        self.assertEqual(state["board"]["occupied_pairs"], [[2, 3]])

    def test_aggregate_and_per_flow_byte_limits_are_enforced_without_raising(self) -> None:
        assembler = BlockudokuJsonAssembler(max_stream_bytes=128)
        prefix = b'{"content":"'
        incomplete = prefix + b"x" * (80 - len(prefix))
        self.assertEqual(assembler.feed_record(record(100, incomplete)), ())
        self.assertEqual(assembler.buffered_bytes, 80)
        self.assertEqual(assembler.feed_record(record(100, incomplete, OTHER_FLOW)), ())
        self.assertEqual(assembler.buffered_bytes, 80)
        self.assertEqual(assembler.feed_record(record(180, b"x" * 60)), ())
        self.assertEqual(assembler.buffered_bytes, 0)
        self.assertEqual(assembler.feed_record(record(1000, FULL_A)), ())
        assembler.reset()
        self.assertEqual(assembler.buffered_bytes, 0)
        self.assertEqual(len(assembler.feed_record(record(100, FULL_A))), 1)

    def test_large_gap_fails_closed_without_joining_unrelated_frames(self) -> None:
        assembler = BlockudokuJsonAssembler(max_stream_bytes=256)
        assembler.feed_record(record(100, FULL_A))
        next_sequence = 100 + len(FULL_A)
        self.assertEqual(assembler.feed_record(record(next_sequence + 257, FULL_B)), ())
        self.assertEqual(assembler.buffered_bytes, 0)
        self.assertEqual(assembler.feed_record(record(next_sequence, PIECES)), ())

    def test_flow_count_and_segment_count_are_bounded(self) -> None:
        assembler = BlockudokuJsonAssembler(max_stream_bytes=4096)
        for index in range(17):
            flow = TcpFlow(FLOW.source_ip, FLOW.destination_ip, 8013 + index, FLOW.destination_port)
            self.assertEqual(assembler.feed_record(record(100, b"{", flow)), ())
        self.assertEqual(assembler.buffered_bytes, 16)
        assembler.reset()
        assembler.feed_record(record(100, b"{"))
        for index in range(1, 65):
            self.assertEqual(assembler.feed_record(record(100 + 2 * index, b"x")), ())
        self.assertEqual(assembler.buffered_bytes, 0)
        self.assertEqual(assembler.feed_record(record(500, FULL_A)), ())

    def test_framing_depth_object_and_prefix_limits_fail_closed(self) -> None:
        payloads = (
            b"\x00" * 4097 + FULL_A,
            b'{"content":"' + b"x" * (64 * 1024) + b'"}',
            b'{"content":' * 33 + b"{}" + b"}" * 33,
            json.dumps({str(index): index for index in range(129)}).encode("utf-8"),
            b"\x00" * (128 * 1024 + 1),
            b"{}" * 129 + FULL_A,
        )
        for payload in payloads:
            assembler = BlockudokuJsonAssembler()
            with self.subTest(payload_length=len(payload)):
                self.assertEqual(assembler.feed_record(record(100, payload)), ())
                self.assertEqual(assembler.buffered_bytes, 0)
                self.assertEqual(assembler.feed_record(record(100 + len(payload), FULL_A)), ())
                self.assertEqual(len(assembler.feed_record(record(100, FULL_B, OTHER_FLOW))), 1)
        assembler = BlockudokuJsonAssembler()
        self.assertEqual(len(assembler.feed_record(record(100, b"\x00" * 4096 + FULL_A))), 1)

    def test_unknown_framing_does_not_print_raw_payload_or_parser_errors(self) -> None:
        assembler = BlockudokuJsonAssembler()
        malformed = b'{"content":{"blockBaseDtoMap":{"1":{"id":1}}},"bad":synthetic-private-value}'
        output = StringIO()
        errors = StringIO()
        with redirect_stdout(output), redirect_stderr(errors):
            self.assertEqual(assembler.feed_record(record(100, malformed)), ())
        self.assertEqual(output.getvalue(), "")
        self.assertEqual(errors.getvalue(), "")
        self.assertLessEqual(assembler.buffered_bytes, 128 * 1024)

    def test_malformed_frame_resyncs_to_next_complete_game_state(self) -> None:
        assembler = BlockudokuJsonAssembler()
        self.assertEqual(len(assembler.feed_record(record(100, FULL_A))), 1)
        next_sequence = 100 + len(FULL_A)
        malformed = b'{"noise":[}'
        events = assembler.feed_record(record(next_sequence, malformed + FULL_B))
        self.assertEqual([event["event_code"] for event in events], [3])
        self.assertEqual(events[0]["board"]["occupied_pairs"], [[8, 8]])
        self.assertEqual(assembler.statistics["blocked_flows"], 0)
        self.assertEqual(assembler.statistics["resync_events"], 1)
        self.assertGreaterEqual(assembler.statistics["resync_discarded_bytes"], len(malformed))

    def test_malformed_frame_resyncs_on_next_packet_without_reconnect(self) -> None:
        assembler = BlockudokuJsonAssembler()
        assembler.feed_record(record(100, FULL_A))
        next_sequence = 100 + len(FULL_A)
        malformed = b'{"noise":[}'
        self.assertEqual(assembler.feed_record(record(next_sequence, malformed)), ())
        events = assembler.feed_record(record(next_sequence + len(malformed), FULL_B))
        self.assertEqual([event["event_code"] for event in events], [3])
        self.assertEqual(assembler.statistics["blocked_flows"], 0)
        self.assertEqual(assembler.statistics["resync_events"], 1)

    def test_malformed_frame_keeps_split_next_game_root_for_completion(self) -> None:
        assembler = BlockudokuJsonAssembler()
        assembler.feed_record(record(100, FULL_A))
        next_sequence = 100 + len(FULL_A)
        malformed = b'{"noise":[}'
        cut = len(FULL_B) // 2
        self.assertEqual(
            assembler.feed_record(record(next_sequence, malformed + FULL_B[:cut])),
            (),
        )
        events = assembler.feed_record(record(next_sequence + len(malformed) + cut, FULL_B[cut:]))
        self.assertEqual([event["event_code"] for event in events], [3])
        self.assertEqual(assembler.statistics["blocked_flows"], 0)

    def test_reset_drops_board_history_and_retransmission_watermarks(self) -> None:
        assembler = BlockudokuJsonAssembler()
        assembler.feed_record(record(100, FULL_A))
        assembler.reset()
        self.assertEqual(assembler.buffered_bytes, 0)
        update = assembler.feed_record(record(100, PIECES))[0]
        self.assertIsNone(update["board"])
        self.assertFalse(update["board_current"])
        assembler.reset()
        self.assertEqual(len(assembler.feed_record(record(100, FULL_A))), 1)

    def test_constructor_cannot_disable_the_hard_aggregate_limit(self) -> None:
        for limit in (0, -1, True, 2 * 1024 * 1024 + 1):
            with self.subTest(limit=limit), self.assertRaises(ValueError):
                BlockudokuJsonAssembler(max_stream_bytes=limit)

    def test_block_reason_is_a_safe_code_not_raw_payload(self) -> None:
        assembler = BlockudokuJsonAssembler()
        assembler.feed_record(record(100, b"\0" * 4097 + FULL_A))
        self.assertEqual(assembler.statistics["block_prefix_limit"], 1)
        self.assertEqual(assembler.statistics["blocked_flows"], 1)


if __name__ == "__main__":
    unittest.main()
