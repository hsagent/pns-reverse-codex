import json
import unittest

from pns_minigamer.capture_matching_master import find_cards
from pns_minigamer.core.traffic_json import (
    TcpJsonAssembler,
    diagnose_payload_lines,
    extract_cards_from_stream,
    parse_tshark_payload_line,
)


def line(sequence: int, payload: bytes, frame: int = 1) -> str:
    return "\t".join(
        [
            str(frame),
            "1794522996.123",
            "203.0.113.42",
            "192.0.2.10",
            "8013",
            "53124",
            str(sequence),
            payload.hex(),
        ]
    )


class TrafficJsonTests(unittest.TestCase):
    def test_reassembles_split_cards_array_out_of_order(self) -> None:
        payload = b'prefix{"cards":[{"id":1,"configId":"A","x":2,"token":"secret"}]}suffix'
        split = 37
        first = parse_tshark_payload_line(line(1000, payload[:split], frame=1))
        second = parse_tshark_payload_line(line(1000 + split, payload[split:], frame=2))
        assembler = TcpJsonAssembler()
        self.assertIsNone(assembler.add_record(second))
        cards = assembler.add_record(first)
        self.assertEqual(cards, ({"id": 1, "configId": "A", "x": 2},))
        self.assertNotIn("token", json.dumps(cards))

    def test_stdin_adapter_returns_first_sanitized_cards_snapshot(self) -> None:
        payload = b'{"cards":[{"id":4,"configId":"B","type":1,"cookie":"no"}]}'
        cards = find_cards([line(400, payload)])
        self.assertEqual(cards, ({"id": 4, "configId": "B", "type": 1},))

    def test_stdin_adapter_prefers_latest_cards_snapshot(self) -> None:
        first = b'{"cards":[{"id":1,"configId":"A"}]}'
        second = b'{"cards":[{"id":2,"configId":"B"},{"id":3,"configId":"B"}]}'
        cards = find_cards([line(100, first, frame=1), line(100 + len(first), second, frame=2)])
        self.assertEqual(cards, ({"id": 2, "configId": "B"}, {"id": 3, "configId": "B"}))

    def test_diagnostics_report_markers_without_payload_content(self) -> None:
        records = [
            line(1, b'{"content":{"cards":[],"blockMap":{},"blockBaseDtoMap":{},"eventCode":1}}'),
            line(30, b"\x17\x03\x03ciphertext", frame=2),
        ]
        diagnostics = diagnose_payload_lines(records)
        self.assertEqual(diagnostics.records, 2)
        self.assertEqual(diagnostics.cards_markers, 1)
        self.assertEqual(diagnostics.content_markers, 1)
        self.assertEqual(diagnostics.block_map_markers, 1)
        self.assertEqual(diagnostics.piece_map_markers, 1)
        self.assertEqual(diagnostics.event_code_markers, 1)
        self.assertEqual(diagnostics.tls_records, 1)
        self.assertNotIn("ciphertext", json.dumps(diagnostics.to_dict()))

    def test_handles_overlapping_retransmission(self) -> None:
        payload = b'{"cards":[{"id":1,"configId":7}]}'
        assembler = TcpJsonAssembler()
        assembler.add_record(parse_tshark_payload_line(line(10, payload[:25])))
        cards = assembler.add_record(parse_tshark_payload_line(line(20, payload[10:])))
        self.assertEqual(cards, ({"id": 1, "configId": 7},))

    def test_scans_later_contiguous_chunk_after_capture_gap(self) -> None:
        assembler = TcpJsonAssembler()
        assembler.add_record(parse_tshark_payload_line(line(10, b"earlier-stream-data")))
        cards = assembler.add_record(
            parse_tshark_payload_line(
                line(1000, b'{"cards":[{"id":9,"configId":"C"}]}', frame=2)
            )
        )
        self.assertEqual(cards, ({"id": 9, "configId": "C"},))

    def test_ignores_stream_without_cards_marker(self) -> None:
        self.assertIsNone(extract_cards_from_stream(b'{"status":"ok"}'))

    def test_rejects_malformed_payload_hex(self) -> None:
        malformed = "\t".join(["1", "1.0", "1.1.1.1", "2.2.2.2", "8013", "1", "10", "xyz"])
        with self.assertRaises(ValueError):
            parse_tshark_payload_line(malformed)

    def test_rejects_extra_fields_and_missing_card_contract(self) -> None:
        with self.assertRaises(ValueError):
            parse_tshark_payload_line("\t".join(["1"] * 9))
        with self.assertRaises(ValueError):
            extract_cards_from_stream(b'{"cards":[{"id":1}]}')

    def test_rejects_unbounded_stream(self) -> None:
        assembler = TcpJsonAssembler(max_stream_bytes=8)
        with self.assertRaises(ValueError):
            assembler.add_record(parse_tshark_payload_line(line(1, b"123456789")))


if __name__ == "__main__":
    unittest.main()
