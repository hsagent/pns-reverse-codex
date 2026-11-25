import unittest

from pns_minigamer.core.blockudoku_capture import (
    BlockudokuJsonAssembler,
    SHAPE_CATALOG_XY,
    diagnose_blockudoku_lines,
    inspect_game_fields,
    find_latest_tetromino_move,
    normalize_tetromino_move,
    normalize_tetromino_placement,
    normalize_blockudoku_state,
    normalize_shape_id,
)
from pns_minigamer.core.traffic_json import parse_tshark_payload_line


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


class BlockudokuCaptureTests(unittest.TestCase):
    def test_catalog_contains_recovered_shapes_and_special_aliases(self) -> None:
        self.assertEqual(len(SHAPE_CATALOG_XY), 64)
        self.assertEqual(SHAPE_CATALOG_XY[18], ((0, 0), (1, 0), (0, 1), (1, 1)))
        self.assertEqual(normalize_shape_id(911), 11)
        self.assertEqual(normalize_shape_id(913), 13)
        self.assertEqual(normalize_shape_id(955), 55)

    def test_normalizes_full_state_without_guessing_axes(self) -> None:
        state = normalize_blockudoku_state(
            {
                "content": {
                    "blockMap": {"0_0": True, "1_2": 1, "8_8": False},
                    "blockBaseDtoMap": {"1": {"id": 18}, "2": {"id": 1}, "3": {"id": 911}},
                    "passScore": 42,
                }
            }
        )
        self.assertEqual(state["kind"], "full_state")
        self.assertTrue(state["board_current"])
        self.assertTrue(state["pieces_current"])
        self.assertEqual(state["board"]["occupied_pairs"], [[0, 0], [1, 2]])
        self.assertEqual(state["board"]["axis_order"], "unconfirmed")
        self.assertEqual([piece["shape_id"] for piece in state["pieces"]], [18, 1, 11])
        self.assertEqual(state["passScore"], 42)

    def test_pieces_update_keeps_last_known_board_without_confirming_it(self) -> None:
        assembler = BlockudokuJsonAssembler()
        first = b'{"blockMap":{"0_0":true},"blockBaseDtoMap":{"1":{"id":1}}}'
        second = b'{"blockBaseDtoMap":{"1":{"id":2},"2":{"id":3},"3":{"id":4}}}'
        state = assembler.add_record(parse_tshark_payload_line(line(100, first, frame=1)))
        self.assertEqual(state["kind"], "full_state")
        state = assembler.add_record(parse_tshark_payload_line(line(100 + len(first), second, frame=2)))
        self.assertEqual(state["kind"], "pieces_update")
        self.assertFalse(state["board_current"])
        self.assertTrue(state["pieces_current"])
        self.assertEqual(state["board"]["occupied_pairs"], [[0, 0]])
        self.assertEqual([piece["slot"] for piece in state["pieces"]], [1, 2, 3])

    def test_reassembles_split_json(self) -> None:
        payload = b'{"content":{"blockMap":{"2_3":true},"blockBaseDtoMap":{"1":{"id":111}}}}'
        split = 35
        assembler = BlockudokuJsonAssembler()
        self.assertIsNone(assembler.add_record(parse_tshark_payload_line(line(500, payload[:split]))))
        state = assembler.add_record(
            parse_tshark_payload_line(line(500 + split, payload[split:], frame=2))
        )
        self.assertEqual(state["pieces"][0]["shape_id"], 111)

    def test_decodes_json_string_content_envelope(self) -> None:
        nested = '{"blockMap":{"4_5":true},"blockBaseDtoMap":{"1":{"id":18}}}'
        state = normalize_blockudoku_state({"content": nested})
        self.assertEqual(state["board"]["occupied_pairs"], [[4, 5]])
        self.assertEqual(state["pieces"][0]["shape_id"], 18)

    def test_finds_state_nested_under_result_list(self) -> None:
        state = normalize_blockudoku_state(
            {
                "result": [
                    {
                        "content": {
                            "blockMap": {"7_8": True},
                            "blockBaseDtoMap": {"1": {"id": 3}},
                        }
                    }
                ]
            }
        )
        self.assertEqual(state["board"]["occupied_pairs"], [[7, 8]])
        self.assertEqual(state["pieces"][0]["shape_id"], 3)

    def test_schema_diagnostics_expose_types_not_sensitive_values(self) -> None:
        payload = b'{"eventCode":1,"token":"secret","content":"{\\"blockMap\\":{}}"}'
        diagnostics = diagnose_blockudoku_lines([line(100, payload)])
        schema = diagnostics["schemas"][0]
        self.assertEqual(schema["direction"], "server_to_client")
        self.assertIn("<sensitive_key>", schema["top_keys"])
        self.assertNotIn("token", schema["top_keys"])
        self.assertEqual(schema["content_type"], "str")
        self.assertTrue(schema["content_json_decoded"])
        self.assertEqual(schema["content_keys"], ["blockMap"])
        self.assertNotIn("secret", str(diagnostics))
        self.assertEqual(diagnostics["directions"]["server_to_client"]["json_objects"], 1)
        self.assertEqual(diagnostics["directions"]["client_to_server"]["records"], 0)

    def test_reports_unknown_shape_and_rejects_invalid_coordinate(self) -> None:
        state = normalize_blockudoku_state(
            {"blockMap": {}, "blockBaseDtoMap": {"1": {"id": 999}}}
        )
        self.assertEqual(state["unknown_shape_ids"], [999])
        with self.assertRaises(ValueError):
            normalize_blockudoku_state({"blockMap": {"9_0": True}})

    def test_normalizes_outbound_placement_without_battle_id(self) -> None:
        event = normalize_tetromino_move({"battleId": "private", "row": 3, "col": 4})
        self.assertEqual(
            event,
            {
                "kind": "placement_observed",
                "row": 3,
                "column": 4,
                "coordinate_base": "unconfirmed",
            },
        )
        self.assertNotIn("battleId", event)
        with self.assertRaises(ValueError):
            normalize_tetromino_move({"battleId": 1, "row": True, "col": 4})
        with self.assertRaises(ValueError):
            normalize_tetromino_move({"battleId": 1, "row": 10, "col": 4})

    def test_normalizes_confirmed_tetromino_block_map_placement(self) -> None:
        event = normalize_tetromino_placement(
            {"blockMapKey": 2, "coord": "6_8", "holderId": "private", "other": 9}
        )
        self.assertEqual(event, {
            "kind": "placement_observed", "slot": 2, "first": 6, "second": 8,
            "coordinate_base": "zero_based_blockMap_axes",
        })
        self.assertNotIn("holderId", event)
        with self.assertRaises(ValueError):
            normalize_tetromino_placement({"blockMapKey": 4, "coord": "6_8", "holderId": "x"})
        with self.assertRaises(ValueError):
            normalize_tetromino_placement({"blockMapKey": 1, "coord": "9_0", "holderId": "x"})

    def test_finds_only_client_to_server_placement(self) -> None:
        payload = b'{"battleId":"private","row":2,"col":7}'
        inbound = line(100, payload)
        fields = inbound.split("\t")
        fields[2], fields[3] = fields[3], fields[2]
        fields[4], fields[5] = "53124", "8013"
        outbound = "\t".join(fields)
        event = find_latest_tetromino_move([outbound])
        self.assertEqual((event["row"], event["column"]), (2, 7))
        self.assertIsNone(find_latest_tetromino_move([inbound]))

    def test_game_field_inspection_exposes_structure_not_values(self) -> None:
        fields = inspect_game_fields({"result": {"data": {
            "blockMap": {"0_0": 17, "1_2": 88},
            "blockBaseDtoMap": {"1": {"id": 911, "token": "private-value"}, "3": {"id": 18}},
        }}})
        by_name = {value["field"]: value for value in fields}
        self.assertEqual(by_name["blockMap"]["coordinate_keys"], 2)
        self.assertEqual(by_name["blockMap"]["value_types"], {"int": 2})
        self.assertEqual(by_name["blockMap"]["binary_occupancy_values"], 0)
        self.assertEqual(by_name["blockBaseDtoMap"]["known_shapes"],
                         [{"slot": 1, "shape_id": 11}, {"slot": 3, "shape_id": 18}])
        self.assertNotIn("private-value", str(fields))
        self.assertNotIn("token", str(fields))

    def test_game_field_inspection_skips_credentials(self) -> None:
        self.assertEqual(inspect_game_fields({"credentials": {"blockMap": {"0_0": True}}}), [])

    def test_rejected_state_keeps_safe_field_diagnostics_not_values(self) -> None:
        assembler = BlockudokuJsonAssembler()
        payload = b'{"token":"private-value","blockMap":{"0_0":17},"blockBaseDtoMap":{"1":{"id":18}}}'
        events = assembler.feed_record(parse_tshark_payload_line(line(100, payload)))
        self.assertEqual(len(events), 1)
        self.assertFalse(events[0]["board_current"])
        self.assertEqual(events[0]["pieces"][0]["shape_id"], 18)
        self.assertEqual(assembler.statistics["rejected_states"], 1)
        metadata = assembler.observed_fields
        self.assertEqual(len(metadata), 2)
        self.assertNotIn("private-value", str(metadata))
        metadata.clear()
        self.assertEqual(len(assembler.observed_fields), 2)
        assembler.reset()
        self.assertEqual(assembler.observed_fields, [])

    def test_piece_only_event_does_not_erase_diagnostics_of_rejected_board(self) -> None:
        assembler = BlockudokuJsonAssembler()
        bad = b'{"blockMap":{"0_0":17},"blockBaseDtoMap":{"1":{"id":18}}}'
        later = b'{"blockBaseDtoMap":{"3":{"id":10}}}'
        assembler.feed_record(parse_tshark_payload_line(line(100, bad)))
        assembler.feed_record(parse_tshark_payload_line(line(100 + len(bad), later)))
        metadata = {value["field"]: value for value in assembler.observed_fields}
        self.assertEqual(metadata["blockMap"]["binary_occupancy_values"], 0)
        self.assertEqual(metadata["blockBaseDtoMap"]["known_shapes"], [{"slot": 3, "shape_id": 10}])
        self.assertEqual(assembler.statistics["rejected_board_values"], 1)

    def test_diagnostic_reports_safe_rejection_code(self) -> None:
        payload = b'{"blockMap":{"0_0":17},"blockBaseDtoMap":{"1":{"id":18}}}'
        result = diagnose_blockudoku_lines([line(100, payload)])
        self.assertEqual(result["decoder"]["rejected_board_values"], 1)

    def test_partial_components_emit_all_valid_figures_from_first_message(self) -> None:
        payload = b'{"blockMap":{"0_0":17},"blockBaseDtoMap":{"1":{"id":10},"2":{"id":3},"3":{"id":18}}}'
        assembler = BlockudokuJsonAssembler()
        state = assembler.feed_record(parse_tshark_payload_line(line(100, payload)))[0]
        self.assertEqual([piece["shape_id"] for piece in state["pieces"]], [10, 3, 18])
        self.assertIsNone(state["board"])
        self.assertFalse(state["board_current"])
        self.assertEqual(state["validation_issues"], ["board_values"])
        self.assertEqual(assembler.statistics["full_states"], 0)

    def test_valid_board_is_not_hidden_by_invalid_piece_map(self) -> None:
        payload = b'{"blockMap":{"0_0":true},"blockBaseDtoMap":{"4":{"id":18}}}'
        state = BlockudokuJsonAssembler().feed_record(parse_tshark_payload_line(line(100, payload)))[0]
        self.assertEqual(state["board"]["occupied_pairs"], [[0, 0]])
        self.assertTrue(state["board_current"])
        self.assertFalse(state["pieces_current"])
        self.assertEqual(state["validation_issues"], ["piece_map"])

    def test_actual_wire_block_objects_normalize_board_and_three_pieces(self) -> None:
        state = normalize_blockudoku_state({"content": {
            "blockMap": {"0_0": {"id": 123, "token": "private-value"}, "2_3": {}, "8_8": {"color": 7}},
            "blockBaseDtoMap": {"1": {"id": 10}, "2": {"id": 3}, "3": {"id": 18}},
            "passScore": 75,
        }})
        self.assertTrue(state["board_current"])
        self.assertEqual(state["board"]["occupied_pairs"], [[0, 0], [2, 3], [8, 8]])
        self.assertEqual([value["shape_id"] for value in state["pieces"]], [10, 3, 18])
        self.assertNotIn("private-value", str(state))
        self.assertNotIn("color", str(state))
        self.assertNotIn("token", str(state))

    def test_block_object_first_packet_is_accepted_without_following_move(self) -> None:
        payload = b'{"content":{"blockMap":{"2_3":{"id":17}},"blockBaseDtoMap":{"1":{"id":18}}}}'
        assembler = BlockudokuJsonAssembler()
        events = assembler.feed_record(parse_tshark_payload_line(line(100, payload)))
        self.assertEqual(len(events), 1)
        self.assertEqual(events[0]["board"]["occupied_pairs"], [[2, 3]])
        self.assertEqual(assembler.statistics["rejected_board_values"], 0)
        self.assertEqual(assembler.statistics["full_states"], 1)

    def test_normalizer_allowlists_values_and_copies_only_safe_board_fields(self) -> None:
        secret = "synthetic-private-value"
        previous = {
            "size": 9,
            "occupied_pairs": [[1, 2]],
            "axis_order": "unconfirmed",
            "authorization": secret,
        }
        state = normalize_blockudoku_state(
            {
                "token": secret,
                "content": {
                    "blockBaseDtoMap": {"1": {"id": 1, "api_key": secret}},
                    "eventCode": secret,
                    "passScore": secret,
                    "authorization": secret,
                },
            },
            previous,
        )
        self.assertNotIn(secret, str(state))
        self.assertIsNone(state["event_code"])
        self.assertNotIn("passScore", state)
        self.assertEqual(set(state), {
            "kind", "board", "pieces", "unknown_shape_ids", "event_code",
            "board_current", "pieces_current",
        })
        state["board"]["occupied_pairs"][0][0] = 8
        self.assertEqual(previous["occupied_pairs"], [[1, 2]])
        self.assertIsNone(normalize_blockudoku_state({"authorization": {"blockMap": {}}}))

    def test_invalid_values_have_constant_safe_errors(self) -> None:
        secret = "synthetic-private-value"
        for envelope in (
            {"blockMap": {secret: True}},
            {"blockMap": {"0_0": secret}},
            {"blockBaseDtoMap": {"1": {"id": secret}}},
            {"blockBaseDtoMap": {"1": {"id": 1}, "01": {"id": 2}}},
        ):
            with self.subTest(envelope_type=list(envelope)):
                with self.assertRaises(ValueError) as raised:
                    normalize_blockudoku_state(envelope)
                self.assertNotIn(secret, str(raised.exception))

    def test_nested_content_must_be_complete_and_bounded(self) -> None:
        incomplete = '{"content":{"blockBaseDtoMap":{"1":{"id":1}}}'
        self.assertIsNone(normalize_blockudoku_state({"content": incomplete}))
        self.assertIsNone(normalize_blockudoku_state({"content": " " * (64 * 1024) + "{}"}))
        self.assertIsNone(normalize_blockudoku_state({"result": [{"blockMap": {}}] * 33}))
        nested = {"blockMap": {}}
        for _ in range(6):
            nested = {"content": nested}
        self.assertIsNone(normalize_blockudoku_state(nested))


if __name__ == "__main__":
    unittest.main()
