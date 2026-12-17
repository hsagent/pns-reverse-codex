import os
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

from PySide6.QtCore import QObject, QProcess, Signal
from PySide6.QtWidgets import QApplication

from pns_minigamer.core.tetromino_listener import GameConnection
from pns_minigamer.ui.matching_capture_controller import MatchingCaptureController


INTERFACE = r"\Device\NPF_{93E554F8-F95D-4211-9DC1-5B29932C9629}"


def packet(payload: bytes, sequence: int) -> bytes:
    return ("\t".join([
        "1", "1.0", "203.0.113.10", "192.0.2.10", "8013", "50000",
        str(sequence), payload.hex(),
    ]) + "\n").encode("ascii")


def outbound_packet(payload: bytes, sequence: int) -> bytes:
    return ("\t".join([
        "2", "2.0", "192.0.2.10", "203.0.113.10", "50000", "8013",
        str(sequence), payload.hex(),
    ]) + "\n").encode("ascii")


class FakeProcess(QObject):
    readyReadStandardOutput = Signal()
    readyReadStandardError = Signal()
    started = Signal()
    finished = Signal(int, object)
    errorOccurred = Signal(object)

    def __init__(self) -> None:
        super().__init__()
        self.current_state = QProcess.ProcessState.NotRunning
        self.arguments = []
        self.starts = 0
        self.kills = 0

    def state(self):
        return self.current_state

    def setProcessChannelMode(self, mode):
        pass

    def setProcessEnvironment(self, environment):
        self.environment = environment

    def setWorkingDirectory(self, directory):
        self.directory = directory

    def setProgram(self, program):
        self.program = program

    def setArguments(self, arguments):
        self.arguments = arguments

    def start(self):
        self.starts += 1
        self.current_state = QProcess.ProcessState.Running
        self.started.emit()

    def kill(self):
        self.kills += 1
        self.current_state = QProcess.ProcessState.NotRunning
        self.finished.emit(1, QProcess.ExitStatus.CrashExit)

    def waitForFinished(self, timeout):
        return self.current_state == QProcess.ProcessState.NotRunning

    def setReadChannel(self, channel):
        pass

    def bytesAvailable(self):
        return 0

    def read(self, size):
        return b""

    def readAllStandardError(self):
        return b""


class MatchingCaptureControllerTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.app = QApplication.instance() or QApplication([])

    def start_controller(self):
        process = FakeProcess()
        controller = MatchingCaptureController(process=process)
        temporary = tempfile.TemporaryDirectory()
        executable = Path(temporary.name) / "tshark.exe"
        executable.touch()
        replacement = patch("pns_minigamer.ui.matching_capture_controller.DEFAULT_TSHARK", executable)
        replacement.start()
        self.addCleanup(replacement.stop)
        self.addCleanup(temporary.cleanup)
        connection = GameConnection("192.0.2.10", 50000, "203.0.113.10", 8013, 123, "ldplayer")
        controller.start(connection, INTERFACE)
        return process, controller

    def test_construction_does_not_start_and_exact_host_args_are_used(self):
        process = FakeProcess()
        controller = MatchingCaptureController(process=process)
        self.assertEqual(process.starts, 0)
        process, controller = self.start_controller()
        self.assertTrue(controller.running)
        self.assertEqual(process.starts, 1)
        self.assertIn("pns_minigamer.tetromino_capture_host", process.arguments)
        self.assertEqual(process.arguments[process.arguments.index("--interface") + 1], INTERFACE)
        self.assertNotIn("--duration", process.arguments)
        self.assertIn("--bidirectional", process.arguments)
        controller.shutdown()

    def test_nonzero_host_exit_reports_error_and_unpresses_button(self):
        process, controller = self.start_controller()
        failures = []
        states = []
        controller.failed.connect(failures.append)
        controller.running_changed.connect(states.append)
        process.current_state = QProcess.ProcessState.NotRunning
        process.finished.emit(1, QProcess.ExitStatus.NormalExit)
        self.assertEqual(failures, ["TShark завершился с кодом 1"])
        self.assertEqual(states[-1], False)

    def test_changed_complete_snapshots_emit_during_capture_and_finish_does_not_duplicate(self):
        process, controller = self.start_controller()
        cards = []
        traffic = []
        event_order = []
        controller.cards_ready.connect(cards.append)
        controller.traffic_changed.connect(traffic.append)
        controller.status_changed.connect(lambda _message: event_order.append("status"))
        controller.cards_ready.connect(lambda _cards: event_order.append("cards"))
        first = b'{"cards":[{"id":1,"configId":1,"type":1,"x":1,"y":1,"pos":1}]}'
        second = b'{"cards":[{"id":2,"configId":2,"type":1,"x":2,"y":2,"pos":1}]}'
        controller._feed_stdout(packet(first, 100))
        self.assertEqual(cards, [[{"id": 1, "configId": 1, "type": 1, "x": 1, "y": 1, "pos": 1}]])
        self.assertEqual(event_order, ["status", "cards"])
        self.assertEqual(traffic[-1]["server_payload_records"], 1)
        self.assertEqual(traffic[-1]["cards_snapshots"], 1)
        self.assertIn("cards", traffic[-1]["server_markers"])
        # Repeated identical server state does not retrigger a board redraw/search.
        controller._feed_stdout(packet(first, 100))
        self.assertEqual(len(cards), 1)
        controller._feed_stdout(packet(second, 100 + len(first)))
        self.assertEqual(cards[-1], [{"id": 2, "configId": 2, "type": 1, "x": 2, "y": 2, "pos": 1}])
        process.current_state = QProcess.ProcessState.NotRunning
        process.finished.emit(0, QProcess.ExitStatus.NormalExit)
        self.assertEqual(len(cards), 2)

    def test_long_running_complete_snapshots_do_not_accumulate_tcp_bytes(self):
        process, controller = self.start_controller()
        failures = []
        controller.failed.connect(failures.append)
        payload = ("{\"cards\":[" + ",".join(
            f"{{\"id\":{card_id},\"configId\":1}}" for card_id in range(1000)
        ) + "]}").encode("ascii")
        sequence = 100
        for _ in range(100):
            controller._feed_stdout(packet(payload, sequence))
            sequence += len(payload)
        self.assertEqual(failures, [])
        buffered_bytes = sum(
            len(segment)
            for flow_segments in controller._assembler._segments.values()
            for segment in flow_segments.values()
        )
        self.assertLess(buffered_bytes, len(payload))
        controller.stop()

    def test_non_cards_server_json_is_reported_without_retaining_payload_values(self):
        _process, controller = self.start_controller()
        traffic = []
        controller.traffic_changed.connect(traffic.append)
        payload = b'{"eventCode":9,"content":{"removed":[17],"token":"sensitive"}}'
        controller._feed_stdout(packet(payload, 100))
        self.assertEqual(traffic[-1]["server_payload_records"], 1)
        self.assertEqual(traffic[-1]["cards_snapshots"], 0)
        self.assertIn("eventCode", traffic[-1]["server_markers"])
        self.assertIn("removed", traffic[-1]["server_markers"])
        self.assertIn("eventCode:number", traffic[-1]["server_json_shape"])
        self.assertIn("content:object", traffic[-1]["server_json_shape"])
        self.assertIn("content.removed:array", traffic[-1]["server_json_shape"])
        self.assertNotIn("sensitive", repr(traffic[-1]))
        self.assertNotIn("token", repr(traffic[-1]))
        controller.stop()

    def test_server_json_shape_history_is_bounded_unique_and_value_free(self):
        _process, controller = self.start_controller()
        traffic = []
        controller.traffic_changed.connect(traffic.append)
        sequence = 100
        for index in range(15):
            payload = (
                f'{{"eventCode":{index},"content":{{"removed{index}":[{{"id":{index + 1}}}],'
                '"token":"private-value"}}'
            ).encode("ascii")
            controller._feed_stdout(packet(payload, sequence))
            sequence += len(payload)

        shapes = traffic[-1]["server_json_shapes"]
        flattened = [path for shape in shapes for path in shape]
        self.assertEqual(len(shapes), controller.MAX_SERVER_JSON_SHAPES)
        self.assertEqual(len({tuple(shape) for shape in shapes}), len(shapes))
        self.assertIn("content.removed14:array", flattened)
        self.assertIn("content.removed14[].id:number", flattened)
        self.assertNotIn("private-value", repr(traffic[-1]))
        self.assertNotIn("token", repr(traffic[-1]))
        self.assertNotIn("eventCode:15", repr(traffic[-1]))
        self.assertEqual(traffic[-1]["cards_snapshots"], 0)
        controller.stop()

    def test_client_move_traffic_is_diagnosed_but_never_applied_as_server_snapshot(self):
        _process, controller = self.start_controller()
        traffic = []
        snapshots = []
        controller.traffic_changed.connect(traffic.append)
        controller.cards_ready.connect(snapshots.append)
        payload = b'{"action":"remove","cardId":71,"token":"sensitive"}'
        failures = []
        controller.failed.connect(failures.append)
        sequence = 800
        for _ in range(100):
            controller._feed_stdout(outbound_packet(payload, sequence))
            sequence += len(payload)
        self.assertEqual(failures, [])
        self.assertEqual(snapshots, [])
        self.assertEqual(traffic[-1]["client_payload_records"], 100)
        self.assertIn("cardId", traffic[-1]["client_markers"])
        self.assertIn("cardId:number", traffic[-1]["client_json_shape"])
        self.assertEqual(traffic[-1]["cards_snapshots"], 0)
        buffered_bytes = sum(
            len(segment)
            for flow_segments in controller._client_assembler._segments.values()
            for segment in flow_segments.values()
        )
        self.assertLess(buffered_bytes, len(payload))
        self.assertNotIn("sensitive", repr(traffic[-1]))
        controller.stop()

    def test_client_id_candidate_is_matched_in_memory_but_waits_for_server_confirmation(self):
        _process, controller = self.start_controller()
        snapshots = []
        candidates = []
        traffic = []
        controller.cards_ready.connect(snapshots.append)
        controller.client_tile_id_candidate.connect(candidates.append)
        controller.traffic_changed.connect(traffic.append)

        server_snapshot = b'{"cards":[{"id":71,"configId":1},{"id":72,"configId":2}]}'
        controller._feed_stdout(packet(server_snapshot, 100))
        self.assertEqual(len(snapshots), 1)

        request = b'{"request":{"id":71,"actId":72},"holderId":"private","user":{"id":71}}'
        controller._feed_stdout(outbound_packet(request, 800))

        self.assertEqual(candidates, [[{"path": "request.id", "tile_id": 71}]])
        self.assertEqual(len(snapshots), 1)
        self.assertNotIn("private", repr(traffic[-1]))
        self.assertNotIn("71", repr(traffic[-1]))
        controller.stop()

    def test_client_integer_candidates_handle_fragmentation_multiple_roots_and_retransmits(self):
        _process, controller = self.start_controller()
        candidates = []
        controller.client_tile_id_candidate.connect(candidates.append)
        server_snapshot = b'{"cards":[{"id":10,"configId":1},{"id":11,"configId":2}]}'
        controller._feed_stdout(packet(server_snapshot, 100))

        first = b'{"request":{"id":10,"actId":11}}'
        second = b'{"request":{"id":11}}'
        split = 9
        combined = first + second[:split]
        controller._feed_stdout(outbound_packet(combined, 900))
        self.assertEqual(candidates, [[{"path": "request.id", "tile_id": 10}]])

        controller._feed_stdout(outbound_packet(second[split:], 900 + len(combined)))
        self.assertEqual(candidates[-1], [{"path": "request.id", "tile_id": 11}])
        controller._feed_stdout(outbound_packet(first, 900))
        self.assertEqual(len(candidates), 2)
        controller.stop()

    def test_server_select_result_matches_only_current_field_ids_and_pairs_show_cards(self):
        _process, controller = self.start_controller()
        snapshots = []
        events = []
        deltas = []
        traffic = []
        controller.cards_ready.connect(snapshots.append)
        controller.server_card_event_candidate.connect(events.append)
        controller.server_state_delta.connect(deltas.append)
        controller.traffic_changed.connect(traffic.append)
        cards = b'{"cards":[' \
            b'{"id":71,"configId":1,"type":1},' \
            b'{"id":72,"configId":0,"type":1},' \
            b'{"id":73,"configId":2,"type":3}' \
            b']}'
        controller._feed_stdout(packet(cards, 100))
        self.assertEqual(len(snapshots), 1)

        event = (
            b'{"selectResult":{"targetCardId":71,'
            b'"showCards":[{"id":72,"configId":8},{"id":999,"configId":7}],'
            b'"noise":{"id":73}},"other":{"id":71},"token":"private"}'
        )
        controller._feed_stdout(packet(event, 100 + len(cards)))

        self.assertEqual(events, [{
            "event_seen": True,
            "state_delta_applied": True,
            "board_available": True,
            "observed_fields": ["showCards", "targetCardId"],
            "matched_fields": ["showCards", "targetCardId"],
            "target_tile_id": 71,
            "retract_tile_id": None,
            "shown_tiles": [{"tile_id": 72, "config_id": 8, "was_hidden": True}],
        }])
        self.assertEqual(deltas, [{
            "source": "selectResult",
            "cards": [
                {"id": 72, "configId": 8, "type": 1},
                {"id": 73, "configId": 2, "type": 3},
                {"id": 71, "configId": 1, "type": 3, "x": 0, "y": 0, "pos": 0},
            ],
        }])
        self.assertNotIn("private", repr(traffic[-1]))
        self.assertNotIn("71", repr(traffic[-1]))
        self.assertNotIn("999", repr(events))
        next_packet = b"heartbeat"
        controller._feed_stdout(packet(next_packet, 100 + len(cards) + len(event)))
        self.assertEqual(len(events), 1)
        controller.stop()

    def test_server_select_result_without_field_matches_is_still_reported(self):
        _process, controller = self.start_controller()
        events = []
        controller.server_card_event_candidate.connect(events.append)
        cards = b'{"cards":[{"id":71,"configId":1,"type":1}]}'
        controller._feed_stdout(packet(cards, 100))

        event = b'{"selectResult":{"targetCardId":999,"retractCardId":false}}'
        controller._feed_stdout(packet(event, 100 + len(cards)))

        self.assertEqual(events, [{
            "event_seen": True,
            "state_delta_applied": False,
            "board_available": True,
            "observed_fields": ["retractCardId", "targetCardId"],
            "matched_fields": [],
            "target_tile_id": None,
            "retract_tile_id": None,
            "shown_tiles": [],
        }])
        controller.stop()

    def test_select_result_with_unmatched_retract_id_still_applies_matched_target(self):
        _process, controller = self.start_controller()
        events = []
        deltas = []
        controller.server_card_event_candidate.connect(events.append)
        controller.server_state_delta.connect(deltas.append)
        cards = b'{"cards":[{"id":71,"configId":1,"type":1}]}'
        controller._feed_stdout(packet(cards, 100))
        event = b'{"selectResult":{"targetCardId":71,"retractCardId":999}}'
        controller._feed_stdout(packet(event, 100 + len(cards)))

        self.assertTrue(events[-1]["state_delta_applied"])
        self.assertIn("retractCardId", events[-1]["observed_fields"])
        self.assertIsNone(events[-1]["retract_tile_id"])
        self.assertNotIn("999", repr(events))
        self.assertEqual(deltas, [{
            "source": "selectResult",
            "cards": [{"id": 71, "configId": 1, "type": 3, "x": 0, "y": 0, "pos": 0}],
        }])
        controller.stop()

    def test_select_result_undo_metadata_does_not_determine_selected_card(self):
        retract_fields = (
            b"",
            b',"retractCardId":0',
            b',"retractCardId":72',
            b',"retractCardId":73',
            b',"retractCardId":false',
        )
        for retract_field in retract_fields:
            with self.subTest(retract_field=retract_field):
                _process, controller = self.start_controller()
                self.addCleanup(controller.stop)
                events = []
                deltas = []
                controller.server_card_event_candidate.connect(events.append)
                controller.server_state_delta.connect(deltas.append)
                cards = b'{"cards":[' \
                    b'{"id":71,"configId":1,"type":1},' \
                    b'{"id":72,"configId":2,"type":1},' \
                    b'{"id":73,"configId":3,"type":3}' \
                    b']}'
                controller._feed_stdout(packet(cards, 100))
                event = b'{"selectResult":{"targetCardId":71' + retract_field + b'}}'
                controller._feed_stdout(packet(event, 100 + len(cards)))

                self.assertTrue(events[-1]["state_delta_applied"])
                updated = {card["id"]: card for card in deltas[-1]["cards"]}
                self.assertEqual(updated[71]["type"], 3)
                self.assertEqual(updated[72]["type"], 1)
                self.assertEqual(updated[73]["type"], 3)
                controller.stop()

    def test_select_result_retract_match_never_substitutes_for_invalid_target(self):
        for target in (b"999", b"true", b"false"):
            with self.subTest(target=target):
                _process, controller = self.start_controller()
                self.addCleanup(controller.stop)
                events = []
                deltas = []
                controller.server_card_event_candidate.connect(events.append)
                controller.server_state_delta.connect(deltas.append)
                cards = b'{"cards":[{"id":1,"configId":1,"type":1}]}'
                controller._feed_stdout(packet(cards, 100))
                event = b'{"selectResult":{"targetCardId":' + target + b',"retractCardId":1}}'
                controller._feed_stdout(packet(event, 100 + len(cards)))

                self.assertFalse(events[-1]["state_delta_applied"])
                self.assertIsNone(events[-1]["target_tile_id"])
                self.assertEqual(events[-1]["retract_tile_id"], 1)
                self.assertEqual(deltas, [])
                self.assertEqual(controller._latest_cards, [{"id": 1, "configId": 1, "type": 1}])
                controller.stop()

    def test_select_result_triple_clears_six_card_buffer_and_applies_reveals_without_snapshot(self):
        _process, controller = self.start_controller()
        snapshots = []
        events = []
        deltas = []
        traffic = []
        controller.cards_ready.connect(snapshots.append)
        controller.server_card_event_candidate.connect(events.append)
        controller.server_state_delta.connect(deltas.append)
        controller.traffic_changed.connect(traffic.append)
        cards = b'{"cards":[' \
            b'{"id":131,"configId":11,"type":1,"x":11,"y":7,"pos":3},' \
            b'{"id":193,"configId":0,"type":1,"x":11,"y":7,"pos":6},' \
            b'{"id":166,"configId":0,"type":1,"x":11,"y":7,"pos":10},' \
            b'{"id":201,"configId":2,"type":3,"pos":0},' \
            b'{"id":202,"configId":3,"type":3,"pos":1},' \
            b'{"id":203,"configId":9,"type":3,"pos":2},' \
            b'{"id":204,"configId":11,"type":3,"pos":3},' \
            b'{"id":205,"configId":11,"type":3,"pos":4},' \
            b'{"id":206,"configId":15,"type":3,"pos":5}' \
            b']}'
        controller._feed_stdout(packet(cards, 100))
        event = b'{"selectResult":{"targetCardId":131,"retractCardId":0,' \
            b'"showCards":[{"id":193,"configId":16},{"id":166,"configId":14},' \
            b'{"id":99999,"configId":7}]},"token":"private-value"}'
        event_sequence = 100 + len(cards)
        controller._feed_stdout(packet(event, event_sequence))

        self.assertEqual(len(snapshots), 1)
        self.assertEqual(traffic[-1]["cards_snapshots"], 1)
        self.assertEqual(len(deltas), 1)
        self.assertTrue(events[-1]["state_delta_applied"])
        self.assertEqual(events[-1]["target_tile_id"], 131)
        updated = {card["id"]: card for card in deltas[-1]["cards"]}
        self.assertEqual(set(updated), {193, 166, 201, 202, 203, 206})
        self.assertEqual(updated[193]["configId"], 16)
        self.assertEqual(updated[166]["configId"], 14)
        self.assertEqual(
            [card["configId"] for card in deltas[-1]["cards"] if card["type"] == 3],
            [2, 3, 9, 15],
        )
        self.assertEqual(controller._latest_cards, deltas[-1]["cards"])
        self.assertNotIn("99999", repr(events))
        self.assertNotIn("private-value", repr(events) + repr(traffic))
        controller._feed_stdout(packet(event, event_sequence))
        self.assertEqual(len(deltas), 1)
        controller.stop()

    def test_select_result_with_matching_retract_id_updates_field_and_buffer(self):
        _process, controller = self.start_controller()
        events = []
        deltas = []
        controller.server_card_event_candidate.connect(events.append)
        controller.server_state_delta.connect(deltas.append)
        cards = b'{"cards":[' \
            b'{"id":71,"configId":1,"type":1,"x":1,"y":1,"pos":1},' \
            b'{"id":72,"configId":1,"type":3,"x":0,"y":0,"pos":0},' \
            b'{"id":73,"configId":0,"type":1,"x":2,"y":2,"pos":2}' \
            b']}'
        controller._feed_stdout(packet(cards, 100))
        event = (
            b'{"selectResult":{"targetCardId":71,"retractCardId":71,'
            b'"showCards":[{"id":73,"configId":8}]}}'
        )
        controller._feed_stdout(packet(event, 100 + len(cards)))

        self.assertTrue(events[-1]["state_delta_applied"])
        self.assertEqual(events[-1]["target_tile_id"], 71)
        self.assertEqual(events[-1]["retract_tile_id"], 71)
        self.assertEqual(deltas, [{
            "source": "selectResult",
            "cards": [
                {"id":73,"configId":8,"type":1,"x":2,"y":2,"pos":2},
                {"id":72,"configId":1,"type":3,"x":0,"y":0,"pos":0},
                {"id":71,"configId":1,"type":3,"x":0,"y":0,"pos":1},
            ],
        }])
        controller.stop()

    def test_nested_decimal_select_result_ids_match_and_update(self):
        _process, controller = self.start_controller()
        events = []
        deltas = []
        controller.server_card_event_candidate.connect(events.append)
        controller.server_state_delta.connect(deltas.append)
        cards = b'{"cards":[{"id":71,"configId":1,"type":1}]}'
        controller._feed_stdout(packet(cards, 100))
        event = b'{"content":{"selectResult":{"targetCardId":71.0,' \
            b'"retractCardId":71.0,"showCards":[]}}}'

        controller._feed_stdout(packet(event, 100 + len(cards)))

        self.assertTrue(events[-1]["state_delta_applied"])
        self.assertEqual(events[-1]["observed_fields"], ["retractCardId", "showCards", "targetCardId"])
        self.assertEqual(events[-1]["target_tile_id"], 71)
        self.assertEqual(events[-1]["retract_tile_id"], 71)
        self.assertEqual(deltas[0]["cards"][0]["id"], 71)
        self.assertEqual(deltas[0]["cards"][0]["type"], 3)
        controller.stop()

    def test_framed_snapshot_then_ack_in_one_feed_does_not_undo_delta(self):
        _process, controller = self.start_controller()
        event_order = []
        deltas = []
        controller.cards_ready.connect(lambda _cards: event_order.append("cards"))
        controller.server_state_delta.connect(lambda _delta: event_order.append("delta"))
        controller.server_state_delta.connect(deltas.append)

        def frame(body):
            header = bytearray(47)
            header[:2] = b'\xfe '
            header[4:8] = (len(body) + 39).to_bytes(4, "big")
            header[43:47] = len(body).to_bytes(4, "big")
            header[10:16] = b'[{"}]\x00'
            return bytes(header) + body

        cards = b'{"cards":[{"id":71,"configId":1,"type":1,"x":1,"y":1,"pos":1}]}'
        ack = b'{"selectResult":{"targetCardId":71,"retractCardId":71,"showCards":[]}}'
        ack += b' ' * (3163 - len(ack))
        controller._feed_stdout(packet(frame(cards) + frame(ack), 100))

        self.assertEqual(event_order, ["cards", "delta"])
        self.assertEqual(deltas[0]["cards"][0]["type"], 3)
        self.assertEqual(controller._latest_cards[0]["type"], 3)
        self.assertEqual(controller._last_emitted_cards[0]["type"], 3)
        controller.stop()

    def test_select_result_shape_reports_fields_without_integer_candidates(self):
        _process, controller = self.start_controller()
        events = []
        controller.server_card_event_candidate.connect(events.append)
        cards = b'{"cards":[{"id":71,"configId":1,"type":1}]}'
        controller._feed_stdout(packet(cards, 100))
        event = b'{"content":{"selectResult":{"targetCardId":"unknown",' \
            b'"retractCardId":"unknown"}}}'

        controller._feed_stdout(packet(event, 100 + len(cards)))

        self.assertFalse(events[-1]["state_delta_applied"])
        self.assertEqual(events[-1]["observed_fields"], ["retractCardId", "targetCardId"])
        self.assertIsNone(events[-1]["target_tile_id"])
        controller.stop()

    def test_select_result_delta_clears_matching_buffer_triple(self):
        _process, controller = self.start_controller()
        deltas = []
        controller.server_state_delta.connect(deltas.append)
        cards = b'{"cards":[' \
            b'{"id":71,"configId":1,"type":1},' \
            b'{"id":72,"configId":1,"type":3},' \
            b'{"id":73,"configId":1,"type":3}' \
            b']}'
        controller._feed_stdout(packet(cards, 100))
        event = b'{"selectResult":{"targetCardId":71}}'
        controller._feed_stdout(packet(event, 100 + len(cards)))

        self.assertEqual(deltas, [{"source": "selectResult", "cards": []}])
        controller.stop()

    def test_boolean_id_and_matching_act_id_are_not_treated_as_tile_ids(self):
        _process, controller = self.start_controller()
        candidates = []
        controller.client_tile_id_candidate.connect(candidates.append)
        server_snapshot = b'{"cards":[{"id":71,"configId":1}]}'
        controller._feed_stdout(packet(server_snapshot, 100))
        request = b'{"request":{"id":true,"actId":71}}'
        controller._feed_stdout(outbound_packet(request, 800))
        self.assertEqual(candidates, [])
        controller.stop()

    def test_snapshot_keeps_partial_following_json_for_next_tcp_segment(self):
        _process, controller = self.start_controller()
        cards = []
        controller.cards_ready.connect(cards.append)
        first = b'{"cards":[{"id":1,"configId":1}]}'
        second = b'{"cards":[{"id":2,"configId":2}]}'
        split = 12
        first_segment = first + second[:split]
        controller._feed_stdout(packet(first_segment, 100))
        self.assertEqual(cards, [[{"id": 1, "configId": 1}]])
        controller._feed_stdout(packet(second[split:], 100 + len(first_segment)))
        self.assertEqual(cards[-1], [{"id": 2, "configId": 2}])
        controller.stop()

    def test_stop_kills_only_owned_host_and_is_idempotent(self):
        process, controller = self.start_controller()
        controller.stop()
        self.assertEqual(process.kills, 1)
        self.assertTrue(controller.shutdown())
        self.assertEqual(process.kills, 1)


if __name__ == "__main__":
    unittest.main()
