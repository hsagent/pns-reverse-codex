import json
import os
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

from PySide6.QtTest import QSignalSpy
from PySide6.QtWidgets import QApplication

from pns_minigamer.core.chief_collector import CollectorMoveResult, parse_collector_payload
from pns_minigamer.core.match3_capture import (
    CollectorReducerOutcome, Match3StateReducer, extract_match3_server_events,
)
from pns_minigamer.core.tetromino_adapters import CaptureAdapter
from pns_minigamer.core.tetromino_listener import GameConnection
from pns_minigamer.ui.match3_capture_controller import Match3CaptureController
from pns_minigamer.ui.match3_search_worker import Match3SearchWorker
from pns_minigamer.ui.match3_window import Match3Window
from test_chief_collector import board, frame, native_client_frame


INTERFACE = r"\Device\NPF_{93E554F8-F95D-4211-9DC1-5B29932C9629}"
SECOND = r"\Device\NPF_{93E554F8-F95D-4211-9DC1-5B29932C9630}"
ADAPTER = CaptureAdapter(INTERFACE, "Ethernet", "Test adapter", ("192.0.2.10",))
CONNECTION = GameConnection("192.0.2.10", 50000, "203.0.113.10", 8013, 99)


def line(sequence, payload, *, client=False):
    endpoints = ("192.0.2.10", "203.0.113.10", "50000", "8013") if client else (
        "203.0.113.10", "192.0.2.10", "8013", "50000")
    return "\t".join(("1", "1.0", *endpoints, str(sequence), payload.hex())).encode() + b"\n"


def wave_update(count=1):
    return {"battleId": "SECRET", "holderId": "SECRET", "count": count,
            "tripleBatchActions": [
                {"elemActions": [{"elems": [
                    {"type": 0, "content": {"row": 0, "col": c, "token": "SECRET"}}
                    for c in (1, 2)]}], "elemSupplies": [
                        {"supplyType": 0, "content": {"row": 0, "col": 1, "colorId": 2, "elemType": 2}},
                        {"supplyType": 0, "content": {"row": 0, "col": 2, "colorId": 4}}]},
                {"elemActions": [{"elems": [{"type": 0, "content": {"row": 0, "col": 2}}]}],
                 "elemSupplies": [{"supplyType": 0, "content": {
                     "row": 0, "col": 2, "colorId": 1, "elemType": 3}}]}],
            "refreshElems": [{"row": 0, "col": 0, "colorId": 4, "session": "SECRET"}]}


class Match3LiveGuiTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.app = QApplication.instance() or QApplication([])

    def window(self, **kwargs):
        with patch("pns_minigamer.ui.match3_window.list_capture_adapters", return_value=(ADAPTER,)):
            window = Match3Window(**kwargs)
        window.auto_solve.setChecked(False)
        self.addCleanup(window.close)
        return window

    def test_real_adapter_metadata_and_conquest_profile(self):
        window = self.window(title_id="puzzles_conquest")
        self.assertIn("Ethernet", window.interface_combo.itemText(1))
        self.assertEqual(window.interface_combo.itemData(1), INTERFACE)
        self.assertEqual(window.remote_port, 8085)
        self.assertFalse(window.squares)
        self.assertEqual(len(window.board_view._labels), 42)
        for title in ("ant_legion", "puzzles_survival"):
            other = self.window(title_id=title)
            self.assertEqual(other.remote_port, 8013)
            self.assertTrue(other.squares)

    def test_stale_result_and_failure_do_not_replace_new_revision(self):
        window = self.window()
        window._set_snapshot(parse_collector_payload(board()))
        revision = window._revision
        window._set_snapshot(parse_collector_payload(board(1)))
        text = window.current_step.text()
        result = CollectorMoveResult(((0, 0), (0, 1)), 100, 3, 1)
        window._search_result(revision, result)
        window._search_failed(revision, "stale")
        self.assertIsNone(window.result)
        self.assertEqual(window.current_step.text(), text)
        window._search_result(window._revision, result)
        self.assertEqual(window.result, result)
        window._invalidate("Ожидание сервера")
        window._search_result(window._revision, result)
        self.assertIsNone(window.result)
        self.assertFalse(window.solve_button.isEnabled())
        self.assertNotIn("#ffff70", window.board_view._labels[0, 0].styleSheet())

    def test_board_colors_orientation_crates_and_square_cells(self):
        window = self.window()
        raw = {"elems": [{"row": 0, "col": col, "colorId": col + 1} for col in range(5)],
               "shapes": [{"id": 1, "elemType": 20, "state": 2, "posList": [{"row": 5, "col": 0}]},
                          {"id": 2, "elemType": 21, "state": 3, "posList": [{"row": 5, "col": 6}]}]}
        window._set_snapshot(parse_collector_payload(raw))
        window.show()
        self.app.processEvents()
        labels = window.board_view._labels
        for col, (color, name) in enumerate((("#83bd88", "Зелёная"), ("#6aaae0", "Синяя"),
                                           ("#b494d6", "Фиолетовая"), ("#e3c76b", "Жёлтая"),
                                           ("#e77671", "Красная"))):
            self.assertEqual(color, labels[0, col].property("tileColor"))
            self.assertIn(name, labels[0, col].toolTip())
        self.assertLess(labels[0, 0].y(), labels[5, 0].y())
        self.assertIn("Строка 1 сверху", labels[0, 0].toolTip())
        self.assertLessEqual(abs(labels[0, 0].width() - labels[0, 0].height()), 1)
        self.assertIn("Ящик", labels[5, 0].toolTip())
        self.assertIn("прочность 2", labels[5, 0].toolTip())
        self.assertIn("Ограждение", labels[5, 6].toolTip())

    def test_goal_hud_remaining_completed_and_obstacle_targets(self):
        window = self.window()
        window._set_snapshot(parse_collector_payload({**board(6), "maxCount": 10,
            "targets": {"2": 8, "4": 8, "5": 10}, "clears": {"2": 8, "4": 11, "5": 6},
            "targetTypes": {"20": 4}, "collectTypes": {"20": 2}}))
        self.assertEqual(window.hud.remaining.text(), "4")
        self.assertEqual({key: label.text() for key, label in window.hud.goal_values.items()},
                         {("color", "2"): "OK", ("color", "4"): "OK", ("color", "5"): "4", ("type", "20"): "2"})
        self.assertFalse(window.settings_panel.isVisible())
        window._search_result(window._revision, CollectorMoveResult(((0, 0), (0, 0))))
        self.assertTrue(window.board_view._labels[0, 0].selected)
        self.assertEqual(window.board_view._labels[0, 0].item.kind, 0)
        window._invalidate("Ожидание сервера")
        self.assertFalse(any(tile.selected for tile in window.board_view._labels.values()))

    def test_vector_symbols_render_without_emoji_fonts_and_resize_as_squares(self):
        window = self.window()
        raw = {"elems": [{"row": 0, "col": c, "colorId": c + 1} for c in range(5)] +
                        [{"row": 1, "col": c, "colorId": 3, "elemType": c + 1} for c in range(3)],
               "shapes": [{"id": kind, "posList": [{"row": 2, "col": kind - 20}],
                           "elemType": kind, "state": 3 if kind != 21 else 8} for kind in (20, 21, 22)]}
        window._set_snapshot(parse_collector_payload(raw))
        window.show()
        for width, height in ((680, 850), (900, 700)):
            window.resize(width, height)
            self.app.processEvents()
            for tile in window.board_view._labels.values():
                self.assertLessEqual(abs(tile.width() - tile.height()), 1)
            for c in range(5):
                image = window.board_view._labels[0, c].grab().toImage()
                white = sum(image.pixelColor(x, y).red() > 235 and image.pixelColor(x, y).green() > 240
                            for y in range(image.height()) for x in range(image.width()))
                self.assertGreater(white, 30)  # Pictogram geometry survives missing symbol fonts.
        self.assertIn("Железная труба", window.board_view._labels[2, 2].toolTip())

    def test_9120_stream_and_short_client_frames_keep_capture_alive(self):
        controller = Match3CaptureController()
        self.addCleanup(controller.shutdown)
        controller.current_connection = CONNECTION
        failures, traffic = [], []
        controller.failed.connect(failures.append)
        controller.traffic_changed.connect(traffic.append)
        controller._feed_stdout(line(500, b"\x91 " + bytes(14) + b"1764950123456", client=True))
        controller._feed_stdout(line(100, b"\x91 " + frame(board())[2:]))
        self.assertEqual(failures, [])
        self.assertTrue(controller._reducer.board_current)
        self.assertEqual(traffic[-1]["full_snapshots"], 1)

    def test_transport_failure_keeps_diagnostic_stage_and_counters(self):
        controller = Match3CaptureController()
        self.addCleanup(controller.shutdown)
        controller.current_connection = CONNECTION
        failures, traffic, outcomes = [], [], []
        controller.failed.connect(failures.append)
        controller.traffic_changed.connect(traffic.append)
        controller.reducer_outcome_ready.connect(outcomes.append)
        payload = frame(board())
        controller._feed_stdout(line(100, payload))
        controller._feed_stdout(line(100 + len(payload), b"SECRET"))
        self.assertIn("серверный кадр", failures[-1])
        self.assertNotIn("SECRET", repr(traffic) + repr(failures))
        self.assertEqual(traffic[-1]["server_records"], 2)
        controller._finished(0, None)
        self.assertEqual(outcomes[-1].message, failures[-1])

    def test_server_outcome_updates_board_without_auto_search(self):
        window = self.window()
        state = parse_collector_payload(board(1))
        window._capture_outcome(CollectorReducerOutcome("move_applied", state, 10, True))
        self.assertEqual(window.snapshot, state)
        self.assertTrue(window.solve_button.isEnabled())
        window._capture_outcome(CollectorReducerOutcome("waiting", state, 11, False, "Потерян пакет"))
        self.assertFalse(window._current)
        self.assertEqual(window.current_step.text(), "Потерян пакет")

    def test_refresh_frame_updates_visible_tile_after_batches_and_clears_old_hint(self):
        window = self.window()
        controller = window.capture_controller
        controller.current_connection = CONNECTION
        failures, traffic = [], []
        controller.failed.connect(failures.append)
        controller.traffic_changed.connect(traffic.append)
        payload = frame(board())
        controller._feed_stdout(line(100, payload))
        window._search_result(window._revision, CollectorMoveResult(((0, 0), (0, 1))))
        self.assertTrue(window.board_view._labels[0, 0].selected)
        update = {"count": 1, "row": 0, "col": 0, "type": 0,
                  "tripleBatchActions": [{"elemSupplies": [
                      {"supplyType": 0, "content": {"row": 0, "col": 0, "colorId": 3}}]}],
                  "refreshElems": [{"row": 0, "col": 0, "colorId": 4, "elemType": 3}]}
        data = line(100 + len(payload), frame(update))
        controller._feed_stdout(data[:70])
        self.assertEqual(window.board_view._labels[0, 0].item.color, 1)
        controller._feed_stdout(data[70:])
        tile = window.board_view._labels[0, 0]
        self.assertEqual((tile.item.color, tile.item.kind), (4, 3))
        self.assertEqual(tile.property("tileColor"), "#e3c76b")
        self.assertIn("Защитная граната", tile.toolTip())
        self.assertFalse(any(tile.selected for tile in window.board_view._labels.values()))
        self.assertEqual(window.snapshot, controller.snapshot)
        self.assertEqual(window.hud.remaining.text(), "9")
        self.assertEqual(traffic[-1]["move_confirmations"], 1)
        self.assertTrue(window._current)
        self.assertEqual(failures, [])

    def test_malformed_refresh_hides_hint_without_stopping_listener_and_snapshot_recovers(self):
        window = self.window()
        controller = window.capture_controller
        controller.current_connection = CONNECTION
        failures = []
        controller.failed.connect(failures.append)
        payload = frame(board())
        controller._feed_stdout(line(100, payload))
        before = controller.snapshot
        invalid = frame({"count": 1, "tripleBatchActions": [], "refreshElems": [None]})
        controller._feed_stdout(line(100 + len(payload), invalid))
        self.assertFalse(window._current)
        self.assertFalse(window.solve_button.isEnabled())
        self.assertEqual(controller.snapshot, before)
        self.assertFalse(controller._failed)
        self.assertEqual(failures, [])
        controller._feed_stdout(line(100 + len(payload) + len(invalid), frame(board(1))))
        self.assertTrue(window._current)
        self.assertEqual(window.snapshot.count, 1)

    def test_worker_emits_revision_and_sanitizes_failures(self):
        state = parse_collector_payload(board())
        worker = Match3SearchWorker(state, revision=42, squares=False)
        results = QSignalSpy(worker.result_ready)
        worker.start()
        self.assertTrue(worker.wait(2000))
        self.app.processEvents()
        self.assertEqual(results.count(), 1)
        self.assertEqual(results.at(0)[0], 42)
        worker = Match3SearchWorker(state, revision=43, squares=True)
        failures = QSignalSpy(worker.failed)
        with patch("pns_minigamer.ui.match3_search_worker.solve_collector", side_effect=ValueError("SECRET")):
            worker.start()
            self.assertTrue(worker.wait(2000))
        self.app.processEvents()
        self.assertEqual(failures.count(), 1)
        self.assertNotIn("SECRET", failures.at(0)[1])

    def test_controller_handles_fragmented_lines_client_action_and_server_delta(self):
        controller = Match3CaptureController()
        self.addCleanup(controller.shutdown)
        controller.current_connection = CONNECTION
        outcomes = []
        controller.reducer_outcome_ready.connect(outcomes.append)
        payload = frame({"serverData": {"holderId": "SECRET", "content": board()}})
        data = line(100, payload)
        controller._feed_stdout(data[:35])
        self.assertEqual(outcomes, [])
        controller._feed_stdout(data[35:])
        self.assertEqual(outcomes[-1].status, "snapshot_applied")
        controller._feed_stdout(line(500, b'{"body":{"battleId":1,"row":0,"col":0,"type":1}}', client=True))
        self.assertFalse(outcomes[-1].current)
        update = {"count": 1, "tripleBatchActions": []}
        controller._feed_stdout(line(100 + len(payload), frame(update)))
        self.assertEqual(outcomes[-1].status, "move_applied")
        self.assertEqual([e.color for e in controller.snapshot.elements], [2, 1, 1])
        self.assertNotIn("SECRET", repr(outcomes))

    def test_native_command_swap_updates_the_surviving_tile_in_the_window(self):
        window = self.window()
        controller = window.capture_controller
        controller.current_connection = CONNECTION
        failures = []
        controller.failed.connect(failures.append)
        payload = frame(board())
        controller._feed_stdout(line(100, payload))
        action = b'{"dest":1253,"cmd":202,"data":{"battleId":1,"row":0,"col":0}}'
        controller._feed_stdout(line(500, b"\x91 " + bytes(14) + action, client=True))
        self.assertFalse(window._current)
        update = frame({"count": 1, "tripleBatchActions": [{"elemSupplies": [
            {"supplyType": 0, "content": {"row": 0, "col": 1, "colorId": 4}}]}]})
        controller._feed_stdout(line(100 + len(payload), update))
        self.assertTrue(window._current)
        self.assertEqual(window.board_view._labels[0, 0].item.color, 2)
        self.assertEqual(window.board_view._labels[0, 1].item.color, 4)
        self.assertEqual(failures, [])

    def test_move_report_replays_two_waves_and_final_overlay_without_secrets(self):
        controller = Match3CaptureController()
        self.addCleanup(controller.shutdown)
        controller.current_connection = CONNECTION
        baseline = frame({**board(), "battleId": "SECRET"})
        controller._feed_stdout(line(100, baseline))
        action = native_client_frame({"battleId": "SECRET", "row": 0, "col": 0})
        controller._feed_stdout(line(500, action, client=True))
        update = frame(wave_update())
        controller._feed_stdout(line(100 + len(baseline), update))
        report = controller.capture_report()
        self.assertEqual(len(report["moves"]), 1)
        self.assertNotIn("SECRET", json.dumps(report))
        self.assertNotIn("battleId", json.dumps(report))
        self.assertNotIn("round_key", json.dumps(report))
        entry = report["moves"][0]
        self.assertEqual(entry["action"], [0, 0, 1])
        self.assertEqual(len(entry["delta"]["tripleBatchActions"]), 2)
        replay = Match3StateReducer()
        replay.apply(extract_match3_server_events(entry["before"])[0])
        replay.note_client_action(tuple(entry["action"]))
        outcome = replay.apply(extract_match3_server_events(entry["delta"])[0])
        self.assertTrue(outcome.current)
        self.assertEqual(outcome.snapshot.to_dict(), entry["after"])
        self.assertEqual(report["snapshot"], entry["after"])
        self.assertEqual([(item.kind, item.color) for item in outcome.snapshot.elements],
                         [(0, 4), (2, 2), (3, 1)])
        # Exported objects cannot mutate the retained replay.
        entry["after"]["count"] = 999
        self.assertEqual(controller.capture_report()["moves"][0]["after"]["count"], 1)

    def test_move_report_keeps_rounds_independent_and_ignores_duplicate_deltas(self):
        controller = Match3CaptureController()
        self.addCleanup(controller.shutdown)
        controller.current_connection = CONNECTION
        server_seq = 100
        for round_number in (1, 2):
            baseline = frame({**board(), "battleId": round_number})
            controller._feed_stdout(line(server_seq, baseline))
            server_seq += len(baseline)
            update = frame({**wave_update(), "battleId": round_number, "row": 0, "col": 0, "type": 1})
            controller._feed_stdout(line(server_seq, update))
            server_seq += len(update)
            controller._feed_stdout(line(server_seq, update))
            server_seq += len(update)
        report = controller.capture_report()
        self.assertEqual(len(report["moves"]), 2)
        for entry in report["moves"]:
            self.assertEqual(entry["before"]["count"], 0)
            self.assertEqual(entry["after"]["count"], 1)
            self.assertEqual(entry["action"], [0, 0, 1])

    def test_move_report_limits_history_without_breaking_live_state(self):
        controller = Match3CaptureController()
        self.addCleanup(controller.shutdown)
        controller.current_connection = CONNECTION
        controller.MAX_TRACE_MOVES = 1
        baseline = frame({**board(), "battleId": "SECRET"})
        controller._feed_stdout(line(100, baseline))
        server_seq = 100 + len(baseline)
        for count in (1, 2, 3):
            if count == 3:
                controller.MAX_TRACE_BYTES = 1
            update = frame({**wave_update(count), "row": 0, "col": 0, "type": 1})
            controller._feed_stdout(line(server_seq, update))
            server_seq += len(update)
        report = controller.capture_report()
        self.assertTrue(report["current"])
        self.assertEqual(report["snapshot"]["count"], 3)
        self.assertEqual(report["dropped_moves"], 2)
        self.assertEqual(len(report["moves"]), 1)
        self.assertEqual(report["moves"][0]["after"]["count"], 2)
        self.assertFalse(controller._failed)

    def test_export_capture_report_writes_replay_and_survives_cancel(self):
        window = self.window()
        controller = window.capture_controller
        controller.current_connection = CONNECTION
        baseline = frame({**board(), "battleId": "SECRET"})
        controller._feed_stdout(line(100, baseline))
        update = frame({**wave_update(), "row": 0, "col": 0, "type": 1})
        controller._feed_stdout(line(100 + len(baseline), update))
        self.assertIn("1", window.trace_status.text())
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "moves.json"
            with patch("pns_minigamer.ui.match3_window.QFileDialog.getSaveFileName",
                       return_value=(str(path), "JSON (*.json)")):
                window.export_capture_report()
            saved = json.loads(path.read_text(encoding="utf-8"))
            self.assertEqual(saved, controller.capture_report())
            self.assertNotIn("SECRET", path.read_text(encoding="utf-8"))
            with patch("pns_minigamer.ui.match3_window.QFileDialog.getSaveFileName", return_value=("", "")):
                window.export_capture_report()
            self.assertEqual(saved, json.loads(path.read_text(encoding="utf-8")))

    def test_native_binary_header_command_reconciles_visible_field_after_fragmentation(self):
        for cut in (1, 8, 16, 20, 24, 28, 29, 40):
            with self.subTest(cut=cut):
                window = self.window()
                controller = window.capture_controller
                controller.current_connection = CONNECTION
                failures = []
                controller.failed.connect(failures.append)
                baseline = frame(board())
                controller._feed_stdout(line(100, baseline))
                action = native_client_frame({"battleId": "SECRET", "row": 0, "col": 0})
                controller._feed_stdout(line(500, action[:cut], client=True))
                self.assertTrue(window._current)
                controller._feed_stdout(line(500 + cut, action[cut:], client=True))
                self.assertFalse(window._current)
                update = frame({"count": 1, "tripleBatchActions": [{"elemSupplies": [
                    {"supplyType": 0, "content": {"row": 0, "col": 1, "colorId": 4}}]}]})
                controller._feed_stdout(line(100 + len(baseline), update))
                self.assertTrue(window._current)
                self.assertEqual(window.board_view._labels[0, 0].item.color, 2)
                self.assertEqual(window.board_view._labels[0, 1].item.color, 4)
                self.assertEqual(controller._updates, 1)
                self.assertEqual(failures, [])

    def test_unidentified_client_direction_hides_hint_and_waits_for_full_snapshot(self):
        window = self.window()
        controller = window.capture_controller
        controller.current_connection = CONNECTION
        failures = []
        controller.failed.connect(failures.append)
        payload = frame(board())
        controller._feed_stdout(line(100, payload))
        window._search_result(window._revision, CollectorMoveResult(((0, 0), (0, 1))))
        controller._feed_stdout(line(500, b'{"data":{"battleId":1,"row":0,"col":0}}', client=True))
        self.assertFalse(window._current)
        self.assertFalse(any(tile.selected for tile in window.board_view._labels.values()))
        self.assertFalse(controller._failed)
        update = frame({"count": 1, "tripleBatchActions": []})
        controller._feed_stdout(line(100 + len(payload), update))
        self.assertFalse(window._current)
        controller._feed_stdout(line(100 + len(payload) + len(update), frame(board(1))))
        self.assertTrue(window._current)
        self.assertEqual(failures, [])

    def test_controller_gap_immediately_hides_current_board(self):
        controller = Match3CaptureController()
        self.addCleanup(controller.shutdown)
        controller.current_connection = CONNECTION
        outcomes = []
        controller.reducer_outcome_ready.connect(outcomes.append)
        payload = frame(board())
        controller._feed_stdout(line(100, payload))
        controller._feed_stdout(line(102 + len(payload), frame(board(1))))
        self.assertFalse(outcomes[-1].current)
        self.assertIn("TCP", outcomes[-1].message)

    def test_controller_rejects_other_flow_and_clears_buffers(self):
        controller = Match3CaptureController()
        self.addCleanup(controller.shutdown)
        controller.current_connection = CONNECTION
        failures = []
        controller.failed.connect(failures.append)
        controller._feed_stdout(line(100, frame(board())).replace(b"203.0.113.10", b"203.0.113.11"))
        self.assertEqual(len(failures), 1)
        self.assertTrue(controller._failed)
        self.assertEqual(controller._stdout, b"")
        self.assertFalse(controller._reducer.board_current)

    def test_complete_snapshot_before_remaining_gap_does_not_restore_hints(self):
        controller = Match3CaptureController()
        self.addCleanup(controller.shutdown)
        controller.current_connection = CONNECTION
        outcomes = []
        controller.reducer_outcome_ready.connect(outcomes.append)
        payload = frame(board())
        controller._feed_stdout(line(100, payload[:60]))
        controller._feed_stdout(line(102 + len(payload), frame(board(1))))
        controller._feed_stdout(line(160, payload[60:]))
        self.assertFalse(outcomes[-1].current)
        self.assertFalse(controller._reducer.board_current)
        self.assertFalse(any(outcome.current for outcome in outcomes))

    def test_explicit_adapter_resolves_ambiguous_auto_without_starting_capture(self):
        controller = Match3CaptureController()
        self.addCleanup(controller.shutdown)
        other = CaptureAdapter(SECOND, "Other", "Test", ADAPTER.ipv4_addresses)
        with tempfile.TemporaryDirectory() as directory:
            executable = Path(directory) / "tshark.exe"
            executable.touch()
            with patch("pns_minigamer.ui.match3_capture_controller.list_capture_adapters", return_value=(ADAPTER, other)), \
                    patch("pns_minigamer.ui.match3_capture_controller.DEFAULT_TSHARK", executable), \
                    patch.object(controller._process, "start") as start:
                controller.start(CONNECTION, INTERFACE)
                start.assert_called_once()
                self.assertEqual(controller.current_interface, INTERFACE)
                self.assertIn("--bidirectional", controller._process.arguments())
                arguments = controller._process.arguments()
                self.assertEqual(arguments[arguments.index("--remote-port") + 1], "8013")
        controller._startup_timer.stop()

    def test_server_snapshot_cannot_bypass_unresolved_client_gap(self):
        controller = Match3CaptureController()
        self.addCleanup(controller.shutdown)
        controller.current_connection = CONNECTION
        outcomes = []
        controller.reducer_outcome_ready.connect(outcomes.append)
        controller._feed_stdout(line(500, b'{"ping":0}', client=True))
        controller._feed_stdout(line(550, b'{"battleId":1,"row":0,"col":0,"type":1}', client=True))
        controller._feed_stdout(line(100, frame(board())))
        self.assertTrue(controller._client_assembler.waiting_gap)
        self.assertFalse(controller._reducer.board_current)
        self.assertFalse(any(outcome.current for outcome in outcomes))

    def test_invalid_adapter_does_not_start_capture(self):
        controller = Match3CaptureController()
        self.addCleanup(controller.shutdown)
        with patch("pns_minigamer.ui.match3_capture_controller.list_capture_adapters", return_value=(ADAPTER,)), \
                patch.object(controller._process, "start") as start:
            controller.start(CONNECTION, SECOND)
            start.assert_not_called()


if __name__ == "__main__":
    unittest.main()
