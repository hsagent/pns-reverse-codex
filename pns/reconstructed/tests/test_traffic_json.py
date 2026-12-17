import json
import unittest

from pns_minigamer.capture_matching_master import find_cards
from pns_minigamer.core.traffic_json import (
    TcpJsonAssembler,
    diagnose_payload_lines,
    extract_cards_from_stream,
    extract_json_shape,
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


def server_frame(body: bytes) -> bytes:
    """Synthetic observed envelope; no captured network bytes."""
    header = bytearray(47)
    header[:2] = b"\xfe "
    header[4:8] = (len(body) + 39).to_bytes(4, "big")
    header[43:47] = len(body).to_bytes(4, "big")
    return bytes(header) + body


class TrafficJsonTests(unittest.TestCase):
    @staticmethod
    def _server_assembler() -> TcpJsonAssembler:
        return TcpJsonAssembler(
            integer_candidate_fields=("id", "configId", "targetCardId", "retractCardId"),
            integer_candidate_priority_roots=("selectResult",),
            server_transport=True,
        )

    def test_opt_in_server_transport_ignores_json_punctuation_in_header(self) -> None:
        body = b'{"selectResult":{"targetCardId":81,"retractCardId":81,"showCards":[]}}'
        body += b" " * (3163 - len(body))
        framed = bytearray(server_frame(body))
        framed[10:16] = b'[{"}]\x00'
        self.assertEqual(framed[46:48], b"[{")
        assembler = self._server_assembler()

        assembler.add_record(parse_tshark_payload_line(line(100, bytes(framed))))

        self.assertEqual(assembler.take_integer_candidates(), (
            ("selectResult.targetCardId", "targetCardId", 81),
            ("selectResult.retractCardId", "retractCardId", 81),
        ))
        self.assertIn("selectResult.targetCardId:number", assembler.take_new_json_shape())
        self.assertFalse(any(assembler._segments.values()))

    def test_opt_in_server_transport_waits_for_every_header_and_body_cut(self) -> None:
        body = b'{"selectResult":{"targetCardId":81,"showCards":[{"id":82,"configId":7}]}}'
        framed = server_frame(body)
        for cut in range(1, len(framed)):
            with self.subTest(cut=cut):
                assembler = self._server_assembler()
                assembler.add_record(parse_tshark_payload_line(line(100, framed[:cut])))
                self.assertEqual(assembler.take_integer_candidates(), ())
                self.assertEqual(assembler.take_new_json_shape(), ())
                assembler.add_record(parse_tshark_payload_line(line(100 + cut, framed[cut:])))
                self.assertEqual(assembler.take_integer_candidates()[0], (
                    "selectResult.targetCardId", "targetCardId", 81,
                ))
                self.assertFalse(any(assembler._segments.values()))

    def test_server_transport_coalesced_frames_preserve_ack_candidate_priority(self) -> None:
        cards = ",".join(f'{{"id":{i},"configId":1}}' for i in range(1, 48))
        snapshot = ('{"cards":[' + cards + ']}').encode("ascii")
        ack = b'{"selectResult":{"targetCardId":81,"retractCardId":81}}'
        payload = server_frame(snapshot) + server_frame(b"opaque heartbeat") + server_frame(ack)
        assembler = self._server_assembler()

        found = assembler.add_record(parse_tshark_payload_line(line(100, payload)))

        self.assertEqual(len(found), 47)
        self.assertEqual(assembler.take_integer_candidates()[:2], (
            ("selectResult.targetCardId", "targetCardId", 81),
            ("selectResult.retractCardId", "retractCardId", 81),
        ))
        self.assertIn("selectResult:object", assembler.take_new_json_shape())
        assembler.add_record(parse_tshark_payload_line(line(100, payload)))
        self.assertEqual(assembler.take_integer_candidates(), ())
        self.assertEqual(assembler.take_new_json_shape(), ())

    def test_server_transport_out_of_order_suffix_waits_for_prefix(self) -> None:
        body = b'{"content":null,"result":0,"selectResult":' \
            b'{"targetCardId":81,"retractCardId":81,"showCards":[]}}'
        framed = server_frame(body)
        for cut in range(1, len(framed)):
            with self.subTest(cut=cut):
                assembler = self._server_assembler()
                observed = []
                assembler.add_record(parse_tshark_payload_line(line(100 + cut, framed[cut:])))
                observed.extend(assembler.take_integer_candidates())
                assembler.add_record(parse_tshark_payload_line(line(100, framed[:cut])))
                observed.extend(assembler.take_integer_candidates())
                self.assertEqual(observed, [
                    ("selectResult.targetCardId", "targetCardId", 81),
                    ("selectResult.retractCardId", "retractCardId", 81),
                ])

    def test_server_transport_pretty_nested_suffix_waits_through_closer_whitespace(self) -> None:
        body = b'{"content": {"selectResult": {"targetCardId":81,"retractCardId":81}} }'
        framed = server_frame(body)
        # These suffixes begin at/before content's nested object, whose
        # closing brace is followed by whitespace and the outer root closer.
        for cut in (58, 59):
            with self.subTest(cut=cut):
                assembler = self._server_assembler()
                assembler.add_record(parse_tshark_payload_line(line(100 + cut, framed[cut:])))
                self.assertEqual(assembler.take_integer_candidates(), ())
                self.assertEqual(assembler.take_new_json_shape(), ())
                assembler.add_record(parse_tshark_payload_line(line(100, framed[:cut])))
                self.assertEqual(assembler.take_integer_candidates(), (
                    ("content.selectResult.targetCardId", "targetCardId", 81),
                    ("content.selectResult.retractCardId", "retractCardId", 81),
                ))

    def test_server_transport_plain_partial_root_never_promotes_nested_ack(self) -> None:
        first = b'{"content":{"selectResult":{"targetCardId":81}}'
        assembler = self._server_assembler()
        assembler.add_record(parse_tshark_payload_line(line(100, first)))
        self.assertEqual(assembler.take_integer_candidates(), ())
        self.assertEqual(assembler.take_new_json_shape(), ())

        assembler.add_record(parse_tshark_payload_line(line(100 + len(first), b'}')))

        self.assertEqual(assembler.take_integer_candidates(), (
            ("content.selectResult.targetCardId", "targetCardId", 81),
        ))
        self.assertIn("content.selectResult:object", assembler.take_new_json_shape())

    def test_server_transport_partial_declared_body_does_not_emit_cards_or_ack(self) -> None:
        body = b'{"cards":[],"selectResult":{"targetCardId":81},"content":{"result":0}}'
        framed = server_frame(body)
        cut = len(framed) - 2
        assembler = self._server_assembler()

        self.assertIsNone(assembler.add_record(parse_tshark_payload_line(line(100, framed[:cut]))))
        self.assertEqual(assembler.take_integer_candidates(), ())
        self.assertEqual(assembler.take_new_json_shape(), ())
        found = assembler.add_record(parse_tshark_payload_line(line(100 + cut, framed[cut:])))

        self.assertEqual(found, ())
        self.assertEqual(assembler.take_integer_candidates(), (
            ("selectResult.targetCardId", "targetCardId", 81),
        ))

    def test_server_transport_accepts_plain_roots_after_a_complete_envelope(self) -> None:
        first = b'{"content":{"result":0}}'
        second = b'{"selectResult":{"targetCardId":81}}'
        payload = server_frame(first) + b" \r\n" + second + b'{"content":{"result":1}}'
        assembler = self._server_assembler()

        assembler.add_record(parse_tshark_payload_line(line(100, payload)))

        self.assertEqual(assembler.take_integer_candidates(), (
            ("selectResult.targetCardId", "targetCardId", 81),
        ))
        self.assertFalse(any(assembler._segments.values()))

    def test_server_transport_declared_malformed_body_never_promotes_nested_ack(self) -> None:
        assembler = self._server_assembler()
        body = b'{"content":{"selectResult":{"targetCardId":81}}'
        with self.assertRaises(ValueError):
            assembler.add_record(parse_tshark_payload_line(line(100, server_frame(body))))
        self.assertEqual(assembler.take_integer_candidates(), ())
        self.assertEqual(assembler.take_new_json_shape(), ())

    def test_server_transport_skips_opaque_declared_body_without_nested_json(self) -> None:
        assembler = self._server_assembler()
        payload = server_frame(b'opaque {"selectResult":{"targetCardId":81}}')
        assembler.add_record(parse_tshark_payload_line(line(100, payload)))
        self.assertEqual(assembler.take_integer_candidates(), ())
        self.assertEqual(assembler.take_new_json_shape(), ())
        self.assertFalse(any(assembler._segments.values()))

    def test_server_transport_rejects_inconsistent_or_oversized_declared_bodies(self) -> None:
        frame = bytearray(server_frame(b'{}'))
        frame[4:8] = (900).to_bytes(4, "big")
        with self.assertRaises(ValueError):
            self._server_assembler().add_record(parse_tshark_payload_line(line(100, bytes(frame))))
        header = bytearray(server_frame(b''))
        header[4:8] = (65537 + 39).to_bytes(4, "big")
        header[43:47] = (65537).to_bytes(4, "big")
        with self.assertRaises(ValueError):
            self._server_assembler().add_record(parse_tshark_payload_line(line(100, bytes(header))))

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

    def test_json_shape_reports_array_element_types_without_values(self) -> None:
        shape = extract_json_shape(
            b'{"content":[17,"private-value",null,{"removedId":23}]}'
        )

        self.assertIn("content:array", shape)
        self.assertIn("content[]:number", shape)
        self.assertIn("content[]:string", shape)
        self.assertIn("content[]:null", shape)
        self.assertIn("content[]:object", shape)
        self.assertIn("content[].removedId:number", shape)
        self.assertNotIn("17", repr(shape))
        self.assertNotIn("private-value", repr(shape))
        self.assertNotIn("23", repr(shape))

    def test_integer_candidates_prioritize_selected_event_subtree(self) -> None:
        cards = ",".join(
            f'{{"id":{tile_id},"configId":1}}' for tile_id in range(1, 48)
        )
        payload = (
            f'{{"cards":[{cards}],"selectResult":{{"targetCardId":81,'
            '"retractCardId":82,"showCards":[{"id":83,"configId":9}]}}}'
        ).encode("ascii")
        assembler = TcpJsonAssembler(
            integer_candidate_fields=("id", "configId", "targetCardId", "retractCardId"),
            integer_candidate_priority_roots=("selectResult",),
        )

        assembler.add_record(parse_tshark_payload_line(line(100, payload)))
        candidates = assembler.take_integer_candidates()

        self.assertEqual(candidates[:4], (
            ("selectResult.targetCardId", "targetCardId", 81),
            ("selectResult.retractCardId", "retractCardId", 82),
            ("selectResult.showCards[0].id", "id", 83),
            ("selectResult.showCards[0].configId", "configId", 9),
        ))
        self.assertLessEqual(len(candidates), 32)

    def test_integer_candidates_accept_only_exact_safe_decimal_integers(self) -> None:
        assembler = TcpJsonAssembler(
            integer_candidate_fields=("targetCardId", "retractCardId"),
            integer_candidate_priority_roots=("selectResult",),
        )
        payload = b'{"content":{"selectResult":{"targetCardId":81.0,' \
            b'"retractCardId":81.25,"other":1e30}}}'

        assembler.add_record(parse_tshark_payload_line(line(100, payload)))

        self.assertEqual(
            assembler.take_integer_candidates(),
            (("content.selectResult.targetCardId", "targetCardId", 81),),
        )

    def test_new_json_shape_is_consumed_without_repeating_the_last_shape(self) -> None:
        assembler = TcpJsonAssembler()
        event = b'{"selectResult":{"targetCardId":81}}'
        assembler.add_record(parse_tshark_payload_line(line(100, event)))
        first_shape = assembler.take_new_json_shape()

        self.assertIn("selectResult:object", first_shape)
        self.assertEqual(assembler.take_new_json_shape(), ())
        self.assertEqual(assembler.latest_json_shape, first_shape)

        assembler.add_record(parse_tshark_payload_line(line(100 + len(event), b"heartbeat")))
        self.assertEqual(assembler.take_new_json_shape(), ())
        self.assertEqual(assembler.latest_json_shape, first_shape)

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
