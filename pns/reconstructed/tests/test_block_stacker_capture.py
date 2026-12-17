"""Синтетические TCP/JSON проверки без захвата, сети и импорта целевой программы."""

from __future__ import annotations

import json
from pathlib import Path
import unittest
from contextlib import redirect_stderr, redirect_stdout
from io import StringIO
from typing import Any

from pns_minigamer.core.block_stacker import BlockStackerSnapshot, StackLayer
from pns_minigamer.core.block_stacker_capture import BlockStackerJsonAssembler, BlockStackerProtocolInspector
from pns_minigamer.core.blockudoku_capture import BlockudokuJsonAssembler
from pns_minigamer.core.traffic_json import TcpFlow, TcpPayloadRecord


FLOW = TcpFlow("203.0.113.42", "192.0.2.10", 8013, 53124)
OTHER_FLOW = TcpFlow("203.0.113.43", "192.0.2.10", 8013, 53124)
OUTBOUND_FLOW = TcpFlow("192.0.2.10", "203.0.113.42", 53124, 8013)
UNRELATED_FLOW = TcpFlow("203.0.113.42", "192.0.2.10", 443, 53124)
OBSERVED_FORMAT = (
    b'{"cards":[{"id":7310000000001,"cellId":1,"layers":[{"colour":2,"count":3},{"colour":5,"count":0}]}],'
    b'"cells":[1,2,8,9],"score":25,'
    b'"waits":[{"id":7310000000002,"cellId":0,"layers":[{"colour":4,"count":2}]}],'
    b'"refreshs":[[{"id":7310000000003,"cellId":0,"layers":[{"colour":1,"count":1}]}]],'
    b'"lockScoreCells":{"8":100},"lockScoreCards":{"7310000000001":12}}'
)


def record(sequence: int, data: bytes, flow: TcpFlow = FLOW) -> TcpPayloadRecord:
    """Создаёт запись из вымышленных адресов и байтов, не обращаясь к системе или сети."""
    return TcpPayloadRecord(1, 0.0, flow, sequence, data)


def state(score: int = 25) -> dict[str, Any]:
    """Копирует синтетический пример точной DTO-структуры и задаёт проверяемый score."""
    result = json.loads(OBSERVED_FORMAT)
    result["score"] = score
    return result


def payload(value: Any) -> bytes:
    """Кодирует только синтетическое значение в компактный JSON для TCP-фреймера."""
    return json.dumps(value, separators=(",", ":"), ensure_ascii=True).encode("ascii")


def framed_payload(value: Any, *, server_lengths: bool = True) -> bytes:
    """Создаёт синтетический frame с общей границей тела и заданной длиной обёртки."""
    body = payload(value)
    header = bytearray(47)
    header[:2] = b"\xfe "
    header[4:8] = (len(body) + (39 if server_lengths else 40)).to_bytes(4, "big")
    header[43:47] = len(body).to_bytes(4, "big")
    header[10:16] = b'[{"}]\x00'
    return bytes(header) + body


def client_16b_frame(value: Any, *, cmd: int = 102, header_tail: bytes | None = None) -> bytes:
    """Создаёт синтетический 16-байтовый клиентский :8013 кадр перед JSON-объектом."""
    body = value if isinstance(value, bytes) else payload(value)
    header = bytearray(16)
    header[:2] = b"\xfe "
    header[4:8] = (len(body) + 8).to_bytes(4, "big")
    header[8:12] = cmd.to_bytes(4, "big")
    header[12:16] = len(body).to_bytes(4, "big")
    if header_tail is not None:
        header[16 - len(header_tail):16] = header_tail
    return bytes(header) + body


def client_29b_heartbeat(epoch_ms: bytes = b"1764950123456") -> bytes:
    """Создаёт синтетический 29-байтовый клиентский heartbeat (16b header + 13 цифр)."""
    assert len(epoch_ms) == 13 and epoch_ms.isdigit()
    return client_16b_frame(epoch_ms, cmd=0)


class BlockStackerCaptureTests(unittest.TestCase):
    """Проверяет переиспользование фреймера и атомарную выдачу полных снимков."""

    def test_exact_observed_card_layer_and_refresh_structure_is_decoded(self) -> None:
        """Принимает recovered DTO, а не предположенную generic hexa-матрицу."""
        assembler = BlockStackerJsonAssembler()
        self.assertIsInstance(assembler, BlockudokuJsonAssembler)
        snapshots = assembler.feed_record(record(100, OBSERVED_FORMAT))
        self.assertEqual(len(snapshots), 1)
        snapshot = snapshots[0]
        self.assertIsInstance(snapshot, BlockStackerSnapshot)
        self.assertEqual(snapshot.cards[0].card_id, 7_310_000_000_001)
        self.assertEqual(snapshot.cards[0].layers, (StackLayer(2, 3), StackLayer(5, 0)))
        self.assertEqual(snapshot.waits[0].cell_id, 0)
        self.assertEqual(snapshot.refreshs[0][0].card_id, 7_310_000_000_003)
        self.assertEqual(snapshot.lock_score_cells, ((8, 100),))
        self.assertEqual(assembler.statistics["json_frames"], 1)
        self.assertEqual(assembler.statistics["stacker_snapshots"], 1)
        self.assertEqual(assembler.buffered_bytes, 0)

    def test_only_source_port_8013_reaches_the_framer(self) -> None:
        """Игнорирует обратное и постороннее направления до буферизации и подсчёта кадров."""
        assembler = BlockStackerJsonAssembler()
        for flow in (OUTBOUND_FLOW, UNRELATED_FLOW):
            self.assertEqual(assembler.feed_record(record(100, OBSERVED_FORMAT, flow)), ())
            self.assertEqual(assembler.buffered_bytes, 0)
        self.assertEqual(assembler.statistics["json_frames"], 0)
        self.assertEqual(len(assembler.feed_record(record(100, OBSERVED_FORMAT))), 1)

    def test_protocol_inspector_keeps_only_field_names_and_types_for_both_directions(self) -> None:
        inspector = BlockStackerProtocolInspector()
        data = payload({
            "command": {"cardId": 18, "cellId": 25, "sessionToken": "synthetic-secret"},
            "requestId": "private-request-value",
        })
        shapes = inspector.inspect_record(record(100, data, OUTBOUND_FLOW))
        self.assertEqual(len(shapes), 1)
        rendered = json.dumps(shapes, sort_keys=True)
        self.assertIn('"cardId"', rendered)
        self.assertIn('"cellId"', rendered)
        self.assertIn('"integer"', rendered)
        self.assertNotIn("synthetic-secret", rendered)
        self.assertNotIn("private-request-value", rendered)
        self.assertNotIn("sessionToken", rendered)
        self.assertNotIn('"18"', rendered)
        self.assertNotIn('"25"', rendered)
        self.assertEqual(inspector.statistics["json_frames"], 1)
        self.assertEqual(inspector.inspect_record(record(100, data, OUTBOUND_FLOW)), ())
        server_shapes = inspector.inspect_record(record(500, data, FLOW))
        self.assertEqual(len(server_shapes), 1)
        self.assertEqual(inspector.statistics["server_json_frames"], 1)
        self.assertEqual(inspector.statistics["client_json_frames"], 1)

    def test_protocol_inspector_reports_only_counts_when_every_key_is_redacted(self) -> None:
        inspector = BlockStackerProtocolInspector()
        data = payload({"sessionToken": "synthetic-secret", "authValue": "synthetic-auth"})
        shapes = inspector.inspect_record(record(100, data, OUTBOUND_FLOW))
        rendered = json.dumps(shapes, sort_keys=True)
        self.assertIn('"field_count": 2', rendered)
        self.assertIn('"omitted_key_count": 2', rendered)
        self.assertNotIn("sessionToken", rendered)
        self.assertNotIn("authValue", rendered)
        self.assertNotIn("synthetic-secret", rendered)
        self.assertNotIn("synthetic-auth", rendered)

    def test_protocol_inspector_emits_only_typed_placement_request_and_ack(self) -> None:
        inspector = BlockStackerProtocolInspector()
        request = payload({
            "cardId": 7,
            "cellId": 2,
            "merges": "synthetic-merge-details",
            "sessionToken": "synthetic-secret",
        })
        inspector.inspect_record(record(100, request, OUTBOUND_FLOW))
        request_events = inspector.drain_events()
        self.assertEqual(request_events, ({"kind": "placement_request", "card_id": 7, "cell_id": 2},))
        self.assertNotIn("synthetic-merge-details", json.dumps(request_events))
        self.assertNotIn("synthetic-secret", json.dumps(request_events))

        reply = payload({
            "bizResult": None, "content": 1, "pass": False, "result": 0, "score": 37, "type": 4,
        })
        inspector.inspect_record(record(500, reply, FLOW))
        self.assertEqual(inspector.drain_events(), ({
            "kind": "placement_ack", "pass_state": False, "score": 37, "result": 0, "type": 4,
        },))

    def test_protocol_inspector_parses_framed_client_request_across_tcp_segments(self) -> None:
        inspector = BlockStackerProtocolInspector()
        data = framed_payload({"cardId": 18, "cellId": 25}, server_lengths=False)
        cut = 19

        self.assertEqual(inspector.inspect_record(record(100, data[:cut], OUTBOUND_FLOW)), ())
        shapes = inspector.inspect_record(record(100 + cut, data[cut:], OUTBOUND_FLOW))

        self.assertEqual(len(shapes), 1)
        self.assertEqual(inspector.statistics["client_json_frames"], 1)
        self.assertEqual(inspector.statistics["client_blocked_flows"], 0)
        self.assertEqual(inspector.drain_events(), ({
            "kind": "placement_request", "card_id": 18, "cell_id": 25,
        },))

    def test_protocol_inspector_does_not_block_on_non_json_client_payload(self) -> None:
        inspector = BlockStackerProtocolInspector()
        data = b"\xfe " + b"\x00" * 80
        inspector.inspect_record(record(100, data, OUTBOUND_FLOW))
        self.assertEqual(inspector.statistics["client_json_frames"], 0)
        self.assertEqual(inspector.statistics["client_blocked_flows"], 0)

    def test_protocol_inspector_parses_framed_ack_from_server_direction(self) -> None:
        inspector = BlockStackerProtocolInspector()
        data = framed_payload({
            "bizResult": None, "content": 1, "pass": False,
            "result": 0, "score": 37, "type": 4,
        })
        inspector.inspect_record(record(100, data, FLOW))
        self.assertEqual(inspector.statistics["server_json_frames"], 1)
        self.assertEqual(inspector.drain_events(), ({
            "kind": "placement_ack", "pass_state": False, "score": 37,
            "result": 0, "type": 4,
        },))

    def test_protocol_inspector_keeps_actual_cell_when_merges_metadata_is_large_or_structured(self) -> None:
        for merges in ("x" * 5000, [{"from": 1, "to": 2}]):
            with self.subTest(kind=type(merges).__name__):
                inspector = BlockStackerProtocolInspector()
                inspector.inspect_record(record(100, payload({
                    "cardId": 7, "cellId": 2, "merges": merges,
                }), OUTBOUND_FLOW))
                self.assertEqual(
                    inspector.drain_events(),
                    ({"kind": "placement_request", "card_id": 7, "cell_id": 2},),
                )

    def test_protocol_inspector_accepts_placement_without_optional_merges(self) -> None:
        """A valid move still correlates when the client omits its merge hint."""
        for request in ({"cardId": 7, "cellId": 3}, {"cardId": 7, "cellId": 4, "merges": None}):
            with self.subTest(request=request):
                inspector = BlockStackerProtocolInspector()
                inspector.inspect_record(record(100, payload(request), OUTBOUND_FLOW))
                self.assertEqual(
                    inspector.drain_events(),
                    ({"kind": "placement_request", "card_id": 7, "cell_id": request["cellId"]},),
                )

    def test_protocol_ack_exposes_only_validated_refresh_groups(self) -> None:
        inspector = BlockStackerProtocolInspector()
        inspector.inspect_record(record(100, payload({
            "cardId": 7, "cellId": 2, "merges": "synthetic-merge-details",
        }), OUTBOUND_FLOW))
        inspector.drain_events()
        inspector.inspect_record(record(500, payload({
            "bizResult": None, "content": 1, "pass": True, "result": 0,
            "score": 37, "type": 4,
            "refreshs": [[{"id": 99, "cellId": 0,
                            "layers": [{"colour": 4, "count": 2}]}]],
        }), FLOW))
        event = inspector.drain_events()[0]
        self.assertEqual(event["kind"], "placement_ack")
        self.assertEqual(event["refresh_groups"], (({
            "id": 99, "cellId": 0, "layers": [{"colour": 4, "count": 2}],
        },),))

    def test_protocol_ack_rejects_malformed_refresh_group(self) -> None:
        inspector = BlockStackerProtocolInspector()
        inspector.inspect_record(record(100, payload({
            "cardId": 7, "cellId": 2, "merges": "synthetic-merge-details",
        }), OUTBOUND_FLOW))
        inspector.drain_events()
        inspector.inspect_record(record(500, payload({
            "bizResult": None, "content": 1, "pass": True, "result": 0,
            "score": 37, "type": 4,
            "refreshs": [[{"id": 99, "cellId": 0, "token": "secret"}]],
        }), FLOW))
        event = inspector.drain_events()[0]
        self.assertNotIn("refresh_groups", event)

    def test_protocol_ack_accepts_object_biz_result_without_copying_contents_and_redacts_only_id(self) -> None:
        inspector = BlockStackerProtocolInspector()
        shapes = inspector.inspect_record(record(100, payload({
            "bizResult": {"reward": "synthetic-secret", "onlyId": "private-only-id"},
            "content": 1, "pass": True, "result": 0, "score": 80, "type": 4,
            "onlyId": "private-only-id",
        }), FLOW))
        events = inspector.drain_events()
        self.assertEqual(events, ({
            "kind": "placement_ack", "pass_state": True,
            "score": 80, "result": 0, "type": 4,
        },))
        serialized = json.dumps({"events": events, "shapes": shapes})
        self.assertNotIn("synthetic-secret", serialized)
        self.assertNotIn("private-only-id", serialized)
        self.assertNotIn("reward", serialized)

    def test_protocol_inspector_emits_level_goal_from_direct_pass_dto_and_view_content(self) -> None:
        for container, pass_id, expected_goal in (("passDto", 1, 80), ("content", 8601, 30), ("passDto", 10, 600)):
            with self.subTest(container=container, pass_id=pass_id):
                inspector = BlockStackerProtocolInspector()
                dto = state(0)
                dto["passId"] = pass_id
                dto["onlyId"] = "private-only-id"
                shapes = inspector.inspect_record(record(100, payload({container: dto}), FLOW))
                self.assertEqual(inspector.drain_events(), ({
                    "kind": "level_goal", "pass_id": pass_id, "goal": expected_goal,
                },))
                self.assertNotIn("private-only-id", json.dumps(shapes))

    def test_split_json_waits_for_all_outer_bytes(self) -> None:
        """Каждый раз выдаёт снимок только после завершения внешнего JSON-кадра."""
        for cut in (1, 20, 110, len(OBSERVED_FORMAT) - 1):
            assembler = BlockStackerJsonAssembler()
            with self.subTest(cut=cut):
                self.assertIsNone(assembler.add_record(record(100, OBSERVED_FORMAT[:cut])))
                snapshot = assembler.add_record(record(100 + cut, OBSERVED_FORMAT[cut:]))
                self.assertEqual(snapshot.score, 25)
                self.assertEqual(assembler.buffered_bytes, 0)

    def test_complete_inner_snapshot_never_escapes_incomplete_outer_frame(self) -> None:
        """Не выдаёт внутренний полный DTO раньше окончания содержащей его оболочки."""
        data = payload({"content": state(), "session": "synthetic-private-value"})
        cut = data.index(b',"session"')
        assembler = BlockStackerJsonAssembler()
        self.assertEqual(assembler.feed_record(record(100, data[:cut])), ())
        snapshots = assembler.feed_record(record(100 + cut, data[cut:]))
        self.assertEqual(len(snapshots), 1)
        self.assertNotIn("synthetic-private-value", str(snapshots))

    def test_initial_out_of_order_segments_reconstruct_one_snapshot(self) -> None:
        """Использует исходный TCP seq-сборщик для suffix/middle/prefix без внутреннего сканирования."""
        assembler = BlockStackerJsonAssembler()
        self.assertEqual(assembler.feed_record(record(210, OBSERVED_FORMAT[110:])), ())
        self.assertEqual(assembler.feed_record(record(130, OBSERVED_FORMAT[30:110])), ())
        snapshots = assembler.feed_record(record(100, OBSERVED_FORMAT[:30]))
        self.assertEqual([item.score for item in snapshots], [25])
        self.assertEqual(assembler.buffered_bytes, 0)

    def test_initial_and_anchored_gaps_wait_for_contiguous_bytes(self) -> None:
        """Не превращает байты после TCP-разрыва в новый кадр и сохраняет порядок последующих снимков."""
        assembler = BlockStackerJsonAssembler()
        self.assertEqual(assembler.feed_record(record(100, OBSERVED_FORMAT[:30])), ())
        self.assertEqual(assembler.feed_record(record(210, OBSERVED_FORMAT[110:])), ())
        self.assertEqual(len(assembler.feed_record(record(130, OBSERVED_FORMAT[30:110]))), 1)
        next_sequence = 100 + len(OBSERVED_FORMAT)
        second, third = payload(state(2)), payload(state(3))
        self.assertEqual(assembler.feed_record(record(next_sequence + len(second), third)), ())
        self.assertEqual(assembler.statistics["waiting_gap"], 1)
        snapshots = assembler.feed_record(record(next_sequence, second))
        self.assertEqual([item.score for item in snapshots], [2, 3])
        self.assertEqual(assembler.buffered_bytes, 0)

    def test_pending_retransmission_and_consistent_overlap_emit_once(self) -> None:
        """Подавляет повторы TCP-байтов, но не одинаковые снимки на новых sequence."""
        assembler = BlockStackerJsonAssembler()
        partial = record(100, OBSERVED_FORMAT[:80])
        self.assertEqual(assembler.feed_record(partial), ())
        self.assertEqual(assembler.feed_record(partial), ())
        self.assertEqual(assembler.buffered_bytes, 80)
        first = assembler.feed_record(record(175, OBSERVED_FORMAT[75:]))
        self.assertEqual(len(first), 1)
        self.assertEqual(assembler.feed_record(record(100, OBSERVED_FORMAT)), ())
        second = assembler.feed_record(record(100 + len(OBSERVED_FORMAT), OBSERVED_FORMAT))
        self.assertEqual(second, first)
        self.assertEqual(assembler.statistics["stacker_snapshots"], 2)

    def test_conflicting_overlap_blocks_only_that_flow_until_inherited_reset(self) -> None:
        """Сохраняет fail-closed поведение фреймера и сбрасывает счётчики через reset родителя."""
        assembler = BlockStackerJsonAssembler()
        assembler.feed_record(record(100, OBSERVED_FORMAT[:80]))
        conflicting = bytearray(OBSERVED_FORMAT[:80])
        conflicting[20] ^= 1
        self.assertEqual(assembler.feed_record(record(100, bytes(conflicting))), ())
        self.assertEqual(assembler.statistics["block_overlap_conflict"], 1)
        self.assertEqual(assembler.feed_record(record(500, OBSERVED_FORMAT)), ())
        self.assertEqual(len(assembler.feed_record(record(100, OBSERVED_FORMAT, OTHER_FLOW))), 1)
        assembler.reset()
        self.assertTrue(all(value == 0 for value in assembler.statistics.values()))
        self.assertEqual(len(assembler.feed_record(record(100, OBSERVED_FORMAT))), 1)

    def test_raw_sequence_wrap_works_in_both_delivery_orders(self) -> None:
        """Проверяет seq32 rollover без реализации второго TCP-стека."""
        start = (1 << 32) - 20
        for reverse in (False, True):
            assembler = BlockStackerJsonAssembler()
            parts = [record(start, OBSERVED_FORMAT[:80]),
                     record((start + 80) % (1 << 32), OBSERVED_FORMAT[80:])]
            if reverse:
                parts.reverse()
            with self.subTest(reverse=reverse):
                self.assertEqual(assembler.feed_record(parts[0]), ())
                self.assertEqual(len(assembler.feed_record(parts[1])), 1)
                self.assertEqual(assembler.feed_record(record(start, OBSERVED_FORMAT)), ())

    def test_concatenated_frames_and_add_record_return_all_or_last_new(self) -> None:
        """Выдаёт все новые снимки в wire order, а add_record возвращает только последний новый."""
        data = b"".join(payload(state(index)) for index in (1, 2, 3))
        assembler = BlockStackerJsonAssembler()
        snapshots = assembler.feed_record(record(100, data))
        self.assertIsInstance(snapshots, tuple)
        self.assertEqual([item.score for item in snapshots], [1, 2, 3])
        self.assertIsNone(assembler.add_record(record(100, data)))
        assembler.reset()
        self.assertEqual(assembler.add_record(record(100, data)).score, 3)
        self.assertIsNone(assembler.add_record(record(100, data)))

    def test_complete_plus_partial_frame_does_not_delay_the_complete_snapshot(self) -> None:
        """Сразу отдаёт законченный кадр и оставляет только незавершённый суффикс."""
        second = payload(state(2))
        assembler = BlockStackerJsonAssembler()
        first_record = record(100, OBSERVED_FORMAT + second[:80])
        self.assertEqual([item.score for item in assembler.feed_record(first_record)], [25])
        self.assertEqual(assembler.buffered_bytes, 80)
        self.assertEqual(assembler.feed_record(first_record), ())
        remaining = record(100 + len(OBSERVED_FORMAT) + 80, second[80:])
        self.assertEqual([item.score for item in assembler.feed_record(remaining)], [2])

    def test_root_content_result_batches_preserve_wire_order_and_maximum_size(self) -> None:
        """Обрабатывает все 32 прямых элемента разрешённых массивов, включая первые."""
        states = [state(index) for index in range(32)]
        for envelope in (states, {"content": states}, {"result": states}):
            assembler = BlockStackerJsonAssembler()
            snapshots = assembler.feed_record(record(100, payload(envelope)))
            self.assertEqual([item.score for item in snapshots], list(range(32)))
            self.assertEqual(assembler.statistics["stacker_snapshots"], 32)

    def test_mixed_depth_and_legacy_pass_dto_batches_do_not_duplicate_states(self) -> None:
        """Сохраняет порядок при разных глубинах и поддерживает точный legacy passDto путь."""
        envelope = {"content": [
            {"result": state(1)}, state(2), {"passDto": {"miniGameDto": json.dumps(state(3))}},
        ]}
        snapshots = BlockStackerJsonAssembler().feed_record(record(100, payload(envelope)))
        self.assertEqual([item.score for item in snapshots], [1, 2, 3])
        nested = state(4)
        nested["result"] = state(5)
        snapshots = BlockStackerJsonAssembler().feed_record(record(100, payload(nested)))
        self.assertEqual([item.score for item in snapshots], [4])

    def test_escaped_json_strings_keep_frames_and_layers_in_order(self) -> None:
        """Принимает escaped content/result строки с кавычками, скобками и backslash extras."""
        raw = state(1)
        secret = 'synthetic-private-value \\ " [ }'
        raw["session"] = secret
        envelope = {"result": [json.dumps(raw), {"content": json.dumps(state(2))}]}
        data = payload(envelope)
        cut = data.index(b"\\\"") + 1
        assembler = BlockStackerJsonAssembler()
        self.assertEqual(assembler.feed_record(record(100, data[:cut])), ())
        snapshots = assembler.feed_record(record(100 + cut, data[cut:]))
        self.assertEqual([item.score for item in snapshots], [1, 2])
        self.assertNotIn("synthetic-private-value", str(snapshots))
        self.assertEqual(snapshots[0].cards[0].layers, (StackLayer(2, 3), StackLayer(5, 0)))

    def test_identical_states_inside_a_batch_are_not_content_deduplicated(self) -> None:
        """Два одинаковых wire-состояния остаются двумя событиями, а TCP-повтор подавляется."""
        assembler = BlockStackerJsonAssembler()
        data = payload({"result": [state(1), state(1)]})
        self.assertEqual([item.score for item in assembler.feed_record(record(100, data))], [1, 1])
        self.assertEqual(assembler.feed_record(record(100, data)), ())
        self.assertEqual(assembler.statistics["stacker_snapshots"], 2)

    def test_malformed_snapshot_is_skipped_and_counted_between_valid_states(self) -> None:
        """Не создаёт частичное либо фиктивное состояние из ошибочного полного DTO."""
        malformed = state(2)
        malformed["score"] = True
        assembler = BlockStackerJsonAssembler()
        data = payload({"result": [state(1), malformed, state(3)]})
        snapshots = assembler.feed_record(record(100, data))
        self.assertEqual([item.score for item in snapshots], [1, 3])
        self.assertEqual(assembler.statistics["json_frames"], 1)
        self.assertEqual(assembler.statistics["stacker_snapshots"], 2)
        self.assertEqual(assembler.statistics["rejected_snapshots"], 1)
        self.assertEqual(assembler.statistics["rejected_states"], 1)

    def test_malformed_atomic_candidate_does_not_emit_a_valid_nested_snapshot(self) -> None:
        """Не ищет обходной полный снимок внутри уже распознанного, но неверного DTO."""
        malformed = state(1)
        malformed["score"] = False
        malformed["content"] = state(2)
        assembler = BlockStackerJsonAssembler()
        self.assertEqual(assembler.feed_record(record(100, payload(malformed))), ())
        self.assertEqual(assembler.statistics["rejected_snapshots"], 1)

    def test_missing_fields_are_ignored_and_empty_next_snapshot_is_not_merged(self) -> None:
        """Явно пустой следующий снимок не наследует cards/cells/очереди предыдущего."""
        assembler = BlockStackerJsonAssembler()
        assembler.feed_record(record(100, OBSERVED_FORMAT))
        next_sequence = 100 + len(OBSERVED_FORMAT)
        partial = payload({"cards": [], "score": 999})
        self.assertIsNone(assembler.add_record(record(next_sequence, partial)))
        empty = payload({"cards": [], "cells": [], "score": 0, "waits": [], "refreshs": [], "lockScoreCells": {}})
        snapshot = assembler.add_record(record(next_sequence + len(partial), empty))
        self.assertEqual(snapshot, BlockStackerSnapshot((), (), 0, (), (), ()))
        self.assertEqual(assembler.statistics["stacker_snapshots"], 2)
        self.assertEqual(assembler.statistics["rejected_snapshots"], 0)

    def test_resync_uses_only_six_key_hexa_targets_after_a_known_boundary(self) -> None:
        """После malformed prefix пропускает Tetromino и generic hexa, восстанавливая нужный DTO."""
        assembler = BlockStackerJsonAssembler()
        self.assertEqual(assembler.feed_record(record(100, b"{}")), ())
        malformed = b'{"noise":[}'
        unrelated = b'{"blockMap":{},"hexa_sort":{"board":[1,2]}}'
        target = payload({"content": state(12)})
        snapshots = assembler.feed_record(record(102, malformed + unrelated + target))
        self.assertEqual([item.score for item in snapshots], [12])
        self.assertEqual(assembler.statistics["resync_events"], 1)
        self.assertEqual(assembler.statistics["blocked_flows"], 0)
        self.assertGreaterEqual(assembler.statistics["resync_discarded_bytes"], len(malformed + unrelated))

    def test_resync_retains_a_split_next_target_for_completion(self) -> None:
        """Восстанавливает разделённый следующий root без обхода TCP-gap."""
        assembler = BlockStackerJsonAssembler()
        assembler.feed_record(record(100, b"{}"))
        malformed = b'{"noise":[}'
        cut = 110
        self.assertEqual(assembler.feed_record(record(102, malformed + OBSERVED_FORMAT[:cut])), ())
        snapshots = assembler.feed_record(record(102 + len(malformed) + cut, OBSERVED_FORMAT[cut:]))
        self.assertEqual([item.score for item in snapshots], [25])
        self.assertEqual(assembler.statistics["blocked_flows"], 0)

    def test_unanchored_malformed_prefix_keeps_parent_waiting_behavior(self) -> None:
        """Не расширяет разрешённый scope попыткой угадать начальную TCP/JSON-границу."""
        assembler = BlockStackerJsonAssembler()
        self.assertEqual(assembler.feed_record(record(100, b'{"noise":[}' + OBSERVED_FORMAT)), ())
        self.assertEqual(assembler.statistics["waiting_prefix"], 1)
        assembler.reset()
        self.assertEqual(len(assembler.feed_record(record(100, OBSERVED_FORMAT))), 1)

    def test_resync_predicate_whitelists_known_paths_not_generic_game_labels(self) -> None:
        """Распознаёт разрешённые шестипольные контейнеры, не используя произвольные game markers."""
        predicate = BlockStackerJsonAssembler._is_game_envelope
        self.assertTrue(predicate(state()))
        self.assertTrue(predicate([state()]))
        self.assertTrue(predicate({"passDto": {"miniGameDto": json.dumps(state())}}))
        self.assertFalse(predicate({"authorization": state()}))
        self.assertFalse(predicate({"blockMap": {}}))
        self.assertFalse(predicate({"hexa_sort": {"cards": []}}))
        self.assertFalse(predicate({"cards": []}))

    def test_rejection_diagnostics_identify_field_without_retaining_value(self) -> None:
        malformed = state(140)
        malformed["score"] = "synthetic-private-value"
        assembler = BlockStackerJsonAssembler()
        self.assertEqual(assembler.feed_record(record(100, payload(malformed))), ())
        self.assertEqual(assembler.statistics["invalid_snapshots"], 1)
        self.assertEqual(assembler.statistics["invalid_score"], 1)
        self.assertEqual(assembler.statistics["rejected_envelopes"], 0)
        self.assertNotIn("synthetic-private-value", str(assembler.statistics))
        assembler.reset()
        self.assertTrue(all(value == 0 for value in assembler.statistics.values()))

    def test_binary_header_array_byte_cannot_start_an_impossible_json_root(self) -> None:
        prefix = b"\0" * 30 + b"[\xff\x01"
        assembler = BlockStackerJsonAssembler()
        snapshots = assembler.feed_record(record(100, prefix + OBSERVED_FORMAT))
        self.assertEqual([snapshot.score for snapshot in snapshots], [25])
        self.assertEqual(assembler.statistics["waiting_prefix"], 0)
        self.assertEqual(assembler.buffered_bytes, 0)

    def test_binary_header_and_json_root_split_across_packets_preserve_tcp_order(self) -> None:
        data = b"\0" * 30 + b"[\xff{" + OBSERVED_FORMAT
        for cut in (30, 31, 32, 33, 34, 80, len(data) - 1):
            for reverse in (False, True):
                assembler = BlockStackerJsonAssembler()
                records = [record(100, data[:cut]), record(100 + cut, data[cut:])]
                if reverse:
                    records.reverse()
                with self.subTest(cut=cut, reverse=reverse):
                    snapshots = assembler.feed_record(records[0]) + assembler.feed_record(records[1])
                    self.assertEqual([snapshot.score for snapshot in snapshots], [25])
                    self.assertEqual(assembler.statistics["blocked_flows"], 0)

    def test_impossible_root_does_not_reset_the_binary_prefix_limit(self) -> None:
        assembler = BlockStackerJsonAssembler()
        data = b"[\xff" * 2049 + OBSERVED_FORMAT
        self.assertEqual(assembler.feed_record(record(100, data)), ())
        self.assertEqual(assembler.statistics["block_prefix_limit"], 1)
        self.assertEqual(assembler.buffered_bytes, 0)

    def test_confirmed_server24_dto_survives_binary_header_punctuation(self) -> None:
        raw = json.loads((Path(__file__).parent / "fixtures/block_stacker_confirmed24_server.json").read_text())
        assembler = BlockStackerJsonAssembler()
        snapshots = assembler.feed_record(record(100, b"\0" * 30 + b"[\xff" + payload(raw["snapshot"])))
        self.assertEqual(len(snapshots), 1)
        self.assertEqual(snapshots[0].to_dict(), raw["snapshot"])
        self.assertEqual(snapshots[0].score, 24)
        self.assertEqual(len(snapshots[0].cards), 5)
        self.assertEqual(assembler.statistics["invalid_snapshots"], 0)
        self.assertEqual(assembler.buffered_bytes, 0)

    def test_container_node_exhaustion_rejects_whole_batch_without_suffix_selection(self) -> None:
        """Превышение 64 узлов учитывается безопасно и не выдаёт обрезанный набор состояний."""
        assembler = BlockStackerJsonAssembler()
        data = payload({"result": [{"content": state(index)} for index in range(32)]})
        self.assertEqual(assembler.feed_record(record(100, data)), ())
        self.assertEqual(assembler.statistics["rejected_snapshots"], 1)
        self.assertEqual(assembler.statistics["stacker_snapshots"], 0)

    def test_existing_aggregate_and_per_flow_limits_cannot_be_disabled(self) -> None:
        """Оставляет жёсткий лимит 2 МиБ и ограничения потока в исходном фреймере."""
        for limit in (0, -1, True, 2 * 1024 * 1024 + 1):
            with self.subTest(limit=limit), self.assertRaises(ValueError):
                BlockStackerJsonAssembler(max_stream_bytes=limit)
        assembler = BlockStackerJsonAssembler(max_stream_bytes=128)
        incomplete = b'{"content":"' + b"x" * 60
        self.assertEqual(assembler.feed_record(record(100, incomplete)), ())
        self.assertEqual(assembler.buffered_bytes, len(incomplete))
        self.assertEqual(assembler.feed_record(record(100, incomplete, OTHER_FLOW)), ())
        self.assertEqual(assembler.buffered_bytes, len(incomplete))
        self.assertEqual(assembler.feed_record(record(100 + len(incomplete), b"x" * 80)), ())
        self.assertEqual(assembler.buffered_bytes, 0)
        self.assertEqual(assembler.statistics["blocked_flows"], 2)

    def test_existing_prefix_and_64_kib_frame_limits_fail_closed(self) -> None:
        """Проверяет bounded prefix/object framing без новых TCP-правил."""
        for data, counter in ((b"\0" * 4097 + OBSERVED_FORMAT, "block_prefix_limit"),
                              (b'{"content":"' + b"x" * (64 * 1024) + b'"}', "block_frame_limit")):
            assembler = BlockStackerJsonAssembler()
            self.assertEqual(assembler.feed_record(record(100, data)), ())
            self.assertEqual(assembler.statistics[counter], 1)
            self.assertEqual(assembler.buffered_bytes, 0)

    def test_statistics_are_numeric_copies_and_no_raw_metadata_or_errors_are_logged(self) -> None:
        """Не выводит секреты и хранит только счётчики, не schema/raw-log."""
        assembler = BlockStackerJsonAssembler()
        malformed = state()
        malformed["cards"][0]["id"] = "synthetic-private-value"
        output, errors = StringIO(), StringIO()
        with redirect_stdout(output), redirect_stderr(errors):
            self.assertEqual(assembler.feed_record(record(100, payload(malformed))), ())
        self.assertEqual(output.getvalue(), "")
        self.assertEqual(errors.getvalue(), "")
        self.assertEqual(assembler.observed_fields, [])
        stats = assembler.statistics
        self.assertTrue(all(type(value) is int for value in stats.values()))
        self.assertNotIn("synthetic-private-value", str(stats))
        stats["rejected_snapshots"] = 999
        self.assertEqual(assembler.statistics["rejected_snapshots"], 1)
        assembler.reset()
        self.assertEqual(assembler.statistics["json_frames"], 0)
        self.assertEqual(assembler.statistics["rejected_snapshots"], 0)

    def test_protocol_inspector_parses_typed_merge_waves_and_recovers_after_keepalive_or_gap(self) -> None:
        inspector = BlockStackerProtocolInspector()
        keepalive = b"\xfe \x00\x00\x00\x00\x00\x27" + b"\x00" * 35 + b"\x00\x00\x00\x00"
        req1 = framed_payload({"cardId": 115, "cellId": 12, "merges": ""}, server_lengths=False)
        req2 = framed_payload(
            {"cardId": 116, "cellId": 17, "merges": "10_17|11_17#16_17"},
            server_lengths=False,
        )
        req3 = framed_payload(
            {"cardId": 117, "cellId": 33, "merges": "#18_11"},
            server_lengths=False,
        )
        stream = keepalive + req1 + keepalive + req2
        inspector.inspect_record(record(100, stream, OUTBOUND_FLOW))
        # Simulate a dropped capture segment before req3 on the same outbound flow.
        inspector.inspect_record(record(100 + len(stream) + 64, req3, OUTBOUND_FLOW))
        self.assertEqual(
            inspector.drain_events(),
            (
                {"kind": "placement_request", "card_id": 115, "cell_id": 12, "merge_waves": ()},
                {
                    "kind": "placement_request",
                    "card_id": 116,
                    "cell_id": 17,
                    "merge_waves": (((10, 17), (11, 17)), ((16, 17),)),
                },
                {
                    "kind": "placement_request",
                    "card_id": 117,
                    "cell_id": 33,
                    "merge_waves": ((), ((18, 11),)),
                },
            ),
        )

        for malformed_merges in ("01_2", "1_36", "5_5", "1_2_3"):
            with self.subTest(malformed_merges=malformed_merges):
                sub_inspector = BlockStackerProtocolInspector()
                sub_inspector.inspect_record(
                    record(
                        100,
                        framed_payload(
                            {"cardId": 118, "cellId": 4, "merges": malformed_merges},
                            server_lengths=False,
                        ),
                        OUTBOUND_FLOW,
                    )
                )
                self.assertEqual(
                    sub_inspector.drain_events(),
                    ({"kind": "placement_request", "card_id": 118, "cell_id": 4},),
                )

    def test_protocol_inspector_retains_more_than_eight_events_per_coalesced_segment(self) -> None:
        inspector = BlockStackerProtocolInspector()
        coalesced = b"".join(
            framed_payload({"cardId": 100 + idx, "cellId": (idx % 35) + 1, "merges": ""}, server_lengths=False)
            for idx in range(12)
        )
        inspector.inspect_record(record(100, coalesced, OUTBOUND_FLOW))
        events = inspector.drain_events()
        self.assertEqual(len(events), 12)
        self.assertEqual([item["card_id"] for item in events], list(range(100, 112)))

    def test_live_29b_heartbeat_plus_16b_place_at_offset_45_is_extracted(self) -> None:
        """Проверяет реальный сбой: 29b heartbeat + 16b header ставит '{' на байт 45 (< 47)."""
        heartbeat = client_29b_heartbeat(b"1764950123456")
        place = client_16b_frame({
            "holderId": 999888777,
            "cardId": 7_310_000_000_002,
            "cellId": 15,
            "merges": "10_15|11_15#15_16",
        })
        self.assertEqual(len(heartbeat), 29)
        self.assertEqual((heartbeat + place).index(b"{"), 45)

        for coalesced in (True, False):
            with self.subTest(coalesced=coalesced):
                inspector = BlockStackerProtocolInspector()
                if coalesced:
                    inspector.inspect_record(record(100, heartbeat + place, OUTBOUND_FLOW))
                else:
                    inspector.inspect_record(record(100, heartbeat, OUTBOUND_FLOW))
                    inspector.inspect_record(record(129, place, OUTBOUND_FLOW))
                events = inspector.drain_events()
                self.assertEqual(
                    events,
                    ({
                        "kind": "placement_request",
                        "card_id": 7_310_000_000_002,
                        "cell_id": 15,
                        "merge_waves": (((10, 15), (11, 15)), ((15, 16),)),
                    },),
                )
                self.assertEqual(inspector.statistics["client_json_frames"], 1)
                self.assertEqual(inspector.statistics["client_blocked_flows"], 0)
                self.assertNotIn("999888777", json.dumps({"events": events, "shapes": inspector.protocol_shapes}))

    def test_over_200_idle_29b_heartbeats_exceeding_4096_bytes_do_not_block_client_flow(self) -> None:
        """Сотни 29b heartbeat (> 4096 байт) не копят буфер и не вызывают prefix_limit."""
        heartbeat_count = 220
        place = client_16b_frame({"holderId": 12345, "cardId": 501, "cellId": 22, "merges": ""})

        inspector_seq = BlockStackerProtocolInspector()
        seq = 1000
        for idx in range(heartbeat_count):
            hb = client_29b_heartbeat(f"{1764950000000 + idx:013d}".encode("ascii"))
            inspector_seq.inspect_record(record(seq, hb, OUTBOUND_FLOW))
            seq += len(hb)
            self.assertEqual(inspector_seq._client.buffered_bytes, 0)
        self.assertGreater(seq - 1000, 4096)
        inspector_seq.inspect_record(record(seq, place, OUTBOUND_FLOW))
        self.assertEqual(
            inspector_seq.drain_events(),
            ({"kind": "placement_request", "card_id": 501, "cell_id": 22, "merge_waves": ()},),
        )
        self.assertEqual(inspector_seq.statistics["client_json_frames"], 1)
        self.assertEqual(inspector_seq.statistics["client_blocked_flows"], 0)

        inspector_coalesced = BlockStackerProtocolInspector()
        burst = b"".join(
            client_29b_heartbeat(f"{1764950000000 + idx:013d}".encode("ascii"))
            for idx in range(heartbeat_count)
        ) + place
        self.assertGreater(len(burst), 6000)
        inspector_coalesced.inspect_record(record(1000, burst, OUTBOUND_FLOW))
        self.assertEqual(
            inspector_coalesced.drain_events(),
            ({"kind": "placement_request", "card_id": 501, "cell_id": 22, "merge_waves": ()},),
        )
        self.assertEqual(inspector_coalesced.statistics["client_blocked_flows"], 0)

    def test_16b_client_headers_ending_in_bracket_or_brace_and_punctuation_splits(self) -> None:
        """Длина 91 ('[') и 123 ('{') в 16-м байте заголовка и разрез '[{"}]\\x00' не ломают JSON."""
        # Pad to exact 91 (0x5b = '[') and 123 (0x7b = '{') byte bodies.
        body_91 = b'{"cardId":301,"cellId":9,"merges":"","pad":"' + b"a" * (91 - 46) + b'"}'
        body_123 = b'{"cardId":302,"cellId":8,"merges":"","pad":"' + b"b" * (123 - 46) + b'"}'
        self.assertEqual(len(body_91), 0x5B)
        self.assertEqual(len(body_123), 0x7B)

        frame_91 = client_16b_frame(body_91)
        frame_123 = client_16b_frame(body_123)
        self.assertEqual(frame_91[15:17], b"[{")
        self.assertEqual(frame_123[15:17], b"{{")

        for label, frame, expected_card, expected_cell in (
            ("len_91_bracket", frame_91, 301, 9),
            ("len_123_brace", frame_123, 302, 8),
            (
                "punct_16b",
                client_16b_frame({"cardId": 303, "cellId": 7, "merges": ""}, header_tail=b'[{"}]\x00'),
                303,
                7,
            ),
        ):
            for cut in (1, 11, 12, 13, 14, 15, 16, 17, 25):
                for reverse in (False, True):
                    with self.subTest(label=label, cut=cut, reverse=reverse):
                        inspector = BlockStackerProtocolInspector()
                        parts = [
                            record(100, frame[:cut], OUTBOUND_FLOW),
                            record(100 + cut, frame[cut:], OUTBOUND_FLOW),
                        ]
                        if reverse:
                            parts.reverse()
                        inspector.inspect_record(parts[0])
                        inspector.inspect_record(parts[1])
                        self.assertEqual(
                            inspector.drain_events(),
                            ({
                                "kind": "placement_request",
                                "card_id": expected_card,
                                "cell_id": expected_cell,
                                "merge_waves": (),
                            },),
                        )
                        self.assertEqual(inspector.statistics["client_blocked_flows"], 0)

    def test_view_101_heartbeats_multiple_place_102_and_16b_gap_recovery(self) -> None:
        """VIEW=101 + heartbeat + серия PLACE=102 и восстановление после потери TCP-пакета."""
        inspector = BlockStackerProtocolInspector()
        view_101 = client_16b_frame({"holderId": 777666555}, cmd=101)
        hb1 = client_29b_heartbeat(b"1764950200001")
        place_1 = client_16b_frame({"holderId": 777666555, "cardId": 401, "cellId": 3, "merges": ""})
        hb2 = client_29b_heartbeat(b"1764950205002")
        place_2 = client_16b_frame({"holderId": 777666555, "cardId": 402, "cellId": 14, "merges": "3_14"})
        place_3 = client_16b_frame({"holderId": 777666555, "cardId": 403, "cellId": 28, "merges": "14_28#28_29"})

        stream = view_101 + hb1 + place_1 + hb2 + place_2
        inspector.inspect_record(record(500, stream, OUTBOUND_FLOW))
        # Simulate dropped outbound heartbeat/segment before split 16-byte place_3.
        gap_seq = 500 + len(stream) + 58
        inspector.inspect_record(record(gap_seq, place_3[:22], OUTBOUND_FLOW))
        inspector.inspect_record(record(gap_seq + 22, place_3[22:], OUTBOUND_FLOW))

        events = inspector.drain_events()
        self.assertEqual(
            events,
            (
                {"kind": "placement_request", "card_id": 401, "cell_id": 3, "merge_waves": ()},
                {"kind": "placement_request", "card_id": 402, "cell_id": 14, "merge_waves": (((3, 14),),)},
                {
                    "kind": "placement_request",
                    "card_id": 403,
                    "cell_id": 28,
                    "merge_waves": (((14, 28),), ((28, 29),)),
                },
            ),
        )
        # VIEW=101 + 3x PLACE=102 == 4 client JSON frames.
        self.assertEqual(inspector.statistics["client_json_frames"], 4)
        self.assertEqual(inspector.statistics["client_blocked_flows"], 0)
        self.assertNotIn("777666555", json.dumps({"events": events, "shapes": inspector.protocol_shapes}))


if __name__ == "__main__":
    unittest.main()
