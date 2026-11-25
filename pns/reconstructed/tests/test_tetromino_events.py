import json
import os
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

from PySide6.QtCore import QObject, Signal
from PySide6.QtWidgets import QApplication, QPushButton

from pns_minigamer.core.blockudoku import solve
from pns_minigamer.core.blockudoku_capture import normalize_blockudoku_state
from pns_minigamer.core.tetromino_adapters import CaptureAdapter
from pns_minigamer.core.tetromino_listener import GameConnection
from pns_minigamer.ui.blockudoku_window import BlockudokuWindow


def event(slots, pairs=None):
    value = {"blockBaseDtoMap": {str(slot): {"id": shape} for slot, shape in slots}}
    if pairs is not None:
        value["blockMap"] = {f"{first}_{second}": True for first, second in pairs}
    return normalize_blockudoku_state(value)


def packet(payload, sequence):
    return "\t".join([
        "1", "1.0", "203.0.113.10", "192.0.2.10", "8013", "50000",
        str(sequence), payload.hex(),
    ]).encode("ascii") + b"\n"


class FakeSearchWorker(QObject):
    result_ready = Signal(int, object)
    failed = Signal(int, str)
    finished = Signal()
    created = []

    def __init__(self, puzzle, revision, parent):
        super().__init__(parent)
        self.puzzle = puzzle
        self.revision = revision
        self.running = False
        self.interruptions = 0
        self.created.append(self)

    def start(self):
        self.running = True

    def isRunning(self):
        return self.running

    def requestInterruption(self):
        self.interruptions += 1

    def wait(self, timeout):
        self.running = False
        return True

    def complete(self):
        self.running = False
        self.result_ready.emit(self.revision, solve(self.puzzle.board, self.puzzle.pieces))
        self.finished.emit()


class TetrominoEventUiTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.app = QApplication.instance() or QApplication([])

    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory()
        self.addCleanup(self.temporary.cleanup)
        self.root = Path(self.temporary.name)
        for attribute, filename in (("_capture_path", "state.json"),
                                    ("_diagnostics_path", "diagnostics.json")):
            replacement = patch.object(BlockudokuWindow, attribute, return_value=self.root / filename)
            replacement.start()
            self.addCleanup(replacement.stop)
        replacement = patch("pns_minigamer.ui.blockudoku_window.BlockudokuSearchWorker", FakeSearchWorker)
        replacement.start()
        self.addCleanup(replacement.stop)
        self.adapter = CaptureAdapter(
            r"\Device\NPF_{93E554F8-F95D-4211-9DC1-5B29932C9629}",
            "Ethernet", "Synthetic adapter", ("192.0.2.10",),
        )
        replacement = patch("pns_minigamer.ui.blockudoku_window.list_capture_adapters", return_value=(self.adapter,))
        replacement.start()
        self.addCleanup(replacement.stop)
        FakeSearchWorker.created = []
        self.window = BlockudokuWindow()
        self.window.auto_solve.setChecked(False)
        self.addCleanup(self.window.close)

    def test_startup_is_empty_and_has_no_manual_or_screen_controls(self):
        self.assertIn("events-15", self.window.windowTitle())
        self.assertIsNone(self.window.state.board)
        self.assertEqual(self.window.puzzle.pieces, ())
        labels = [button.text() for button in self.window.findChildren(QPushButton)]
        self.assertNotIn("Шаг выполнен", labels)
        self.assertNotIn("Обновить поле вручную", labels)
        self.assertNotIn("Синхронизировать поле с экраном", labels)

    def test_pieces_only_updates_figures_but_not_geometry_or_solver(self):
        self.window._capture_state_ready(event(((2, 31),)))
        self.assertEqual(self.window.puzzle.slots, (2,))
        self.assertEqual(self.window.puzzle.shape_ids, (31,))
        self.assertIsNone(self.window.state.board)
        self.assertFalse(self.window.solve_button.isEnabled())

    def test_full_state_updates_board_figures_and_enables_solver(self):
        self.window._capture_state_ready(event(((1, 10), (2, 3), (3, 18)), pairs=[[2, 3]]))
        self.assertEqual(self.window.board_view.current_board.rows[2][3], 1)
        self.assertEqual(self.window.board_view._slots, (1, 2, 3))
        self.assertTrue(self.window.solve_button.isEnabled())

    def test_batched_wire_events_redraw_each_snapshot_in_order(self):
        observations = []
        self.window.capture_controller.state_ready.connect(
            lambda value: observations.append(self.window.puzzle.slots)
        )
        payload = json.dumps({"result": [
            {"blockMap": {}, "blockBaseDtoMap": {"1": {"id": 18}}},
            {"blockBaseDtoMap": {"2": {"id": 10}}},
            {"blockBaseDtoMap": {"3": {"id": 31}}},
        ]}).encode("ascii")
        self.window.capture_controller._feed_stdout(packet(payload, 100))
        self.assertEqual(observations, [(1,), (2,), (3,)])
        self.assertEqual(self.window.capture_controller.events_received, 3)

    def test_identical_fresh_wire_snapshot_is_not_suppressed(self):
        payload = b'{"blockMap":{},"blockBaseDtoMap":{"1":{"id":18}}}'
        self.window.capture_controller._feed_stdout(packet(payload, 100))
        self.window.capture_controller._feed_stdout(packet(payload, 100 + len(payload)))
        self.assertEqual(self.window.state.revision, 2)
        self.assertEqual(self.window.capture_controller.events_received, 2)
        self.window.capture_controller._feed_stdout(packet(payload, 100))
        self.assertEqual(self.window.state.revision, 2)

    def test_old_search_result_cannot_restore_old_figures_or_board(self):
        self.window._capture_state_ready(event(((1, 1),), pairs=[[1, 2]]))
        self.window.solve_puzzle()
        worker = self.window.search_worker
        self.window._capture_state_ready(event(((3, 1),), pairs=[[7, 8]]))
        worker.complete()
        self.assertIsNone(self.window.result)
        self.assertEqual(self.window.board_view.current_board.rows[7][8], 1)
        self.assertEqual(self.window.puzzle.slots, (3,))

    def test_autosolve_coalesces_to_latest_full_state(self):
        self.window.auto_solve.setChecked(True)
        self.window._capture_state_ready(event(((1, 1),), pairs=[]))
        self.app.processEvents()
        first = self.window.search_worker
        self.window._capture_state_ready(event(((2, 1),), pairs=[[2, 3]]))
        self.window._capture_state_ready(event(((3, 1),), pairs=[[7, 8]]))
        self.app.processEvents()
        self.assertEqual(len(FakeSearchWorker.created), 1)
        first.complete()
        self.app.processEvents()
        self.assertEqual(len(FakeSearchWorker.created), 2)
        last = self.window.search_worker
        self.assertEqual(last.puzzle.slots, (3,))
        last.complete()
        self.assertIsNotNone(self.window.result)

    def test_unchanged_snapshot_preserves_running_and_ready_solver(self):
        data = event(((1, 1),), pairs=[[2, 3]])
        self.window._capture_state_ready(data)
        self.window.solve_puzzle()
        worker = self.window.search_worker
        self.window._capture_state_ready(data)
        self.assertEqual(worker.interruptions, 0)
        worker.complete()
        before = self.window.result
        self.window._capture_state_ready(data)
        self.assertIs(self.window.result, before)

    def test_reset_clears_only_tetromino_runtime(self):
        self.window._capture_state_ready(event(((1, 1),), pairs=[[2, 3]]))
        other = self.root / "matching_master_latest.json"
        other.write_text("do not delete", encoding="utf-8")
        self.window.reset_state()
        self.assertIsNone(self.window.state.board)
        self.assertEqual(self.window.puzzle.pieces, ())
        self.assertFalse((self.root / "state.json").exists())
        self.assertEqual(other.read_text(encoding="utf-8"), "do not delete")

    def test_source_change_clears_runtime_but_not_matching_data(self):
        self.window._capture_state_ready(event(((1, 1),), pairs=[[2, 3]]))
        other = self.root / "matching_master_latest.json"
        other.write_text("do not delete", encoding="utf-8")
        self.window.source_combo.setCurrentIndex(self.window.source_combo.findData("ldplayer"))
        self.assertIsNone(self.window.state.board)
        self.assertEqual(self.window.puzzle.pieces, ())
        self.assertEqual(other.read_text(encoding="utf-8"), "do not delete")

    def test_reconnect_clears_runtime_state_and_cache(self):
        self.window._capture_state_ready(event(((1, 1),), pairs=[[2, 3]]))
        connection = GameConnection("192.0.2.11", 51000, "203.0.113.10", 8013, 99, "ldplayer")
        self.window._reset_for_new_connection(connection)
        self.assertIsNone(self.window.state.board)
        self.assertEqual(self.window.puzzle.pieces, ())
        self.assertFalse((self.root / "state.json").exists())

    def test_dynamic_interface_list_is_used(self):
        self.assertEqual(self.window.interface_combo.itemData(0), "auto")
        self.assertEqual(self.window._selected_adapter("192.0.2.10"), self.adapter)
        self.assertEqual(self.window.interface_combo.itemData(1), self.adapter.interface_id)

    def test_unrecognised_board_type_keeps_valid_figures_and_diagnostics(self):
        payload = b'{"token":"private-value","blockMap":{"0_0":17},"blockBaseDtoMap":{"1":{"id":18}}}'
        self.window.capture_controller._feed_stdout(packet(payload, 100))
        self.assertIsNone(self.window.state.board)
        self.assertEqual(self.window.puzzle.shape_ids, (18,))
        self.assertIn("blockMap", self.window.capture_diagnostics.toPlainText())
        self.assertNotIn("private-value", self.window.capture_diagnostics.toPlainText())

    def test_confirmed_outbound_placement_redraws_field_before_next_block_map(self):
        self.window._capture_state_ready(event(((1, 2), (2, 3)), pairs=[]))
        self.window._capture_state_ready({
            "kind": "placement_observed", "slot": 2, "first": 6, "second": 8,
            "coordinate_base": "zero_based_blockMap_axes",
        })
        self.assertEqual(self.window.board_view.current_board.rows[6][8], 1)
        self.assertEqual(self.window.board_view.current_board.rows[7][8], 1)
        self.assertEqual(self.window.puzzle.slots, (1,))
        self.assertTrue(self.window.solve_button.isEnabled())
        self.assertIn("traffic_placement", self.window.state.board_source)

    def test_actual_block_objects_render_field_and_three_pieces(self):
        payload = b'{"content":{"blockMap":{"0_0":{"id":1},"2_3":{"id":17},"8_8":{}},"blockBaseDtoMap":{"1":{"id":10},"2":{"id":3},"3":{"id":18}},"passScore":75}}'
        self.window.capture_controller._feed_stdout(packet(payload, 100))
        self.assertEqual(self.window.puzzle.shape_ids, (10, 3, 18))
        self.assertEqual(self.window.board_view.current_board.rows[0][0], 1)
        self.assertEqual(self.window.board_view.current_board.rows[2][3], 1)
        self.assertEqual(self.window.board_view.current_board.rows[8][8], 1)
        self.assertTrue(self.window.solve_button.isEnabled())


if __name__ == "__main__":
    unittest.main()
