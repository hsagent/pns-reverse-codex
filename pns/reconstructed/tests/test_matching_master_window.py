"""Matching Master live refresh and event-driven route recalculation."""

from __future__ import annotations

import os
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

from PySide6.QtCore import QObject, Signal
from PySide6.QtWidgets import QApplication

from pns_minigamer.core.matching_capture import prepare_matching_snapshot
from pns_minigamer.core.matching_master import MatchingProgressResult, parse_matching_progress_payload
from pns_minigamer.core.tetromino_listener import GameConnection
from pns_minigamer.ui.matching_master_window import MatchingMasterWindow


class _RunningWorker:
    def isRunning(self) -> bool:
        return True

    def wait(self, _timeout: int) -> bool:
        return True

    def deleteLater(self) -> None:
        pass


class _ControlledSearchWorker(QObject):
    result_ready = Signal(object)
    failed = Signal(str)
    finished = Signal()
    instances: list["_ControlledSearchWorker"] = []

    def __init__(self, puzzle, parent=None) -> None:
        super().__init__(parent)
        self.puzzle = puzzle
        self.running = False
        self.instances.append(self)

    def start(self) -> None:
        self.running = True

    def isRunning(self) -> bool:
        return self.running

    def wait(self, _timeout: int) -> bool:
        self.running = False
        return True

    def finish(self) -> None:
        self.running = False
        self.finished.emit()


class MatchingMasterWindowTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.app = QApplication.instance() or QApplication([])

    def setUp(self) -> None:
        self.temp = TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.folder = Path(self.temp.name)
        self.adapters = patch(
            "pns_minigamer.ui.matching_master_window.list_capture_adapters",
            return_value=(),
        )
        self.adapters.start()
        self.addCleanup(self.adapters.stop)
        self.capture_root = patch.object(MatchingMasterWindow, "_capture_root", return_value=self.folder)
        self.capture_root.start()
        self.addCleanup(self.capture_root.stop)
        self.window = MatchingMasterWindow()
        self.addCleanup(self.window.close)

    @staticmethod
    def _cards(
        *,
        removed: bool,
        revealed: bool,
        buffer: tuple[int, ...] = (),
    ) -> list[dict[str, int]]:
        cards = []
        if not removed:
            cards.append({"id": 1, "configId": 1, "type": 1, "x": 1, "y": 1, "pos": 1})
        cards.extend((
            {"id": 2, "configId": 2, "type": 1, "x": 1, "y": 1, "pos": 2},
            {"id": 3, "configId": 7 if revealed else 0, "type": 1, "x": 5, "y": 5, "pos": 3},
        ))
        cards.extend(
            {"id": 100 + index, "configId": config_id, "type": 3, "x": 0, "y": 0, "pos": index}
            for index, config_id in enumerate(buffer)
        )
        return cards

    @classmethod
    def _snapshot(
        cls,
        *,
        removed: bool,
        revealed: bool,
        buffer: tuple[int, ...] = (),
    ) -> dict[str, object]:
        return prepare_matching_snapshot(cls._cards(removed=removed, revealed=revealed, buffer=buffer))

    @staticmethod
    def _route_result(
        path: tuple[int, ...] = (1, 2),
        final_buffer: tuple[int, ...] = (1, 2),
    ) -> MatchingProgressResult:
        return MatchingProgressResult(
            path=path,
            final_buffer=final_buffer,
            revealed_unknown_ids=(3,),
            termination="recapture",
            visited_nodes=1,
            search_complete=True,
            search_stop_reason=None,
            remaining_known_ids=(),
            remaining_unknown_ids=(3,),
        )

    def _install_route(
        self,
        path: tuple[int, ...] = (1, 2),
        final_buffer: tuple[int, ...] = (1, 2),
    ) -> None:
        puzzle = parse_matching_progress_payload(json.loads(self.window.input.toPlainText()))
        self.window._apply_progress_result(
            puzzle, self._route_result(path, final_buffer), self.window._snapshot_revision,
        )

    def test_removed_tile_and_revealed_hidden_tile_refresh_board_and_recalculate(self) -> None:
        before = self._snapshot(removed=False, revealed=False)
        after = self._snapshot(removed=True, revealed=True)

        with patch.object(self.window, "_request_progress_for_latest_snapshot") as recalculate:
            self.window._install_capture_snapshot(before)
            self.assertEqual(set(self.window.board_view._tiles), {1, 2, 3})
            self.assertEqual(self.window.board_view._tiles[3]["configId"], 0)
            recalculate.assert_called_once_with()

            recalculate.reset_mock()
            self.window._install_capture_snapshot(after)

        self.assertEqual(set(self.window.board_view._tiles), {2, 3})
        self.assertEqual(self.window.board_view._tiles[3]["configId"], 7)
        self.assertEqual(self.window.board_view._tiles[2]["blockers"], [])
        self.assertIn("с поля сняты карты id=1", self.window.capture_status.text())
        recalculate.assert_called_once_with()
        self.assertIn("раскрытая карта", self.window.solution_status.text())

    def test_live_cards_snapshot_updates_board_in_memory_without_persisting_it(self) -> None:
        cards = [
            {"id": 8, "configId": 3, "type": 1, "x": 1, "y": 1, "pos": 1},
            {"id": 9, "configId": 6, "type": 1, "x": 5, "y": 5, "pos": 2},
        ]
        with patch.object(self.window, "_request_progress_for_latest_snapshot") as recalculate:
            self.window._capture_cards_ready(cards)

        self.assertEqual(set(self.window.board_view._tiles), {8, 9})
        recalculate.assert_called_once_with()
        self.assertEqual(list(self.folder.iterdir()), [])

    def test_duplicate_snapshot_does_not_start_redundant_search(self) -> None:
        snapshot = self._snapshot(removed=False, revealed=False)
        with patch.object(self.window, "_request_progress_for_latest_snapshot") as recalculate:
            self.window._install_capture_snapshot(snapshot)
            recalculate.reset_mock()
            self.window._install_capture_snapshot(snapshot)

        recalculate.assert_not_called()

    def test_traffic_status_separates_server_and_client_shapes(self) -> None:
        self.window._traffic_changed({
            "server_payload_records": 12,
            "server_payload_bytes": 2048,
            "client_payload_records": 3,
            "client_payload_bytes": 192,
            "cards_snapshots": 1,
            "server_markers": ["cards"],
            "client_markers": ["cardId"],
            "server_json_shape": ["content.cards:array"],
            "client_json_shape": ["request.cardId:number"],
        })
        status = self.window.traffic_status.text()
        self.assertIn("сервер 12 payload / 2048 байт", status)
        self.assertIn("клиент: 3 payload / 192 байт", status)
        self.assertIn("request.cardId:number", status)

    def test_traffic_status_shows_multiple_sanitized_server_shapes(self) -> None:
        self.window._traffic_changed({
            "server_payload_records": 3,
            "cards_snapshots": 1,
            "server_json_shape": ["eventCode:number"],
            "server_json_shapes": [
                ["content:object", "content.cards:array"],
                ["eventCode:number", "content:object", "content.removed:array", "content.removed[].id:number"],
            ],
            "client_json_shape": [],
        })

        status = self.window.traffic_status.text()
        self.assertIn("content.cards:array", status)
        self.assertIn("content.removed[].id:number", status)
        self.assertNotIn("private-value", status)

    def test_client_id_match_is_shown_as_pending_without_changing_board_or_recalculating(self) -> None:
        snapshot = self._snapshot(removed=False, revealed=False)
        with patch.object(self.window, "_request_progress_for_latest_snapshot") as recalculate:
            self.window._install_capture_snapshot(snapshot)
            recalculate.reset_mock()
            before_text = self.window.input.toPlainText()
            before_tiles = dict(self.window.board_view._tiles)

            self.window._traffic_changed({
                "server_payload_records": 2,
                "client_payload_records": 1,
                "server_markers": ["cards"],
                "client_markers": ["id"],
                "server_json_shape": ["cards:array"],
                "client_json_shape": ["request.id:number"],
            })
            self.window._client_tile_id_candidate([{"path": "request.id", "tile_id": 2}])

        self.assertIn("request.id", self.window.traffic_status.text())
        self.assertIn("ожидается подтверждение сервера", self.window.traffic_status.text())
        self.assertEqual(self.window.input.toPlainText(), before_text)
        self.assertEqual(self.window.board_view._tiles, before_tiles)
        recalculate.assert_not_called()

    def test_select_result_ids_are_diagnostic_only_and_do_not_mutate_board(self) -> None:
        snapshot = self._snapshot(removed=False, revealed=False)
        with patch.object(self.window, "_request_progress_for_latest_snapshot") as recalculate:
            self.window._install_capture_snapshot(snapshot)
            before_text = self.window.input.toPlainText()
            before_tiles = dict(self.window.board_view._tiles)
            recalculate.reset_mock()

            self.window._traffic_changed({
                "direction": "server",
                "server_payload_records": 2,
                "client_payload_records": 1,
                "server_markers": ["selectResult"],
                "client_markers": ["id"],
                "server_json_shape": ["selectResult:object"],
                "client_json_shape": [],
            })
            self.window._server_select_result_candidate({
                "target_tile_id": 1,
                "retract_tile_id": 2,
                "shown_tiles": [{"tile_id": 3, "config_id": 7, "was_hidden": True}],
            })

        status = self.window.traffic_status.text()
        self.assertIn("targetCardId=#1 совпал с картой поля", status)
        self.assertIn("retractCardId=#2 совпал с картой поля", status)
        self.assertIn("showCards: ранее скрытая карта поля #3 (configId=7)", status)
        self.assertEqual(self.window.input.toPlainText(), before_text)
        self.assertEqual(self.window.board_view._tiles, before_tiles)
        recalculate.assert_not_called()

        self.window._traffic_changed({
            "direction": "server",
            "server_payload_records": 3,
            "server_markers": ["eventCode"],
            "server_json_shape": ["eventCode:number"],
            "client_json_shape": [],
        })
        self.assertIn("последний selectResult:", self.window.traffic_status.text())
        self.window._server_select_result_candidate({
            "event_seen": True,
            "board_available": True,
            "observed_fields": ["targetCardId"],
            "matched_fields": [],
            "target_tile_id": None,
            "retract_tile_id": None,
            "shown_tiles": [],
        })
        self.assertIn("последний selectResult получен, но ID не совпали", self.window.traffic_status.text())
        self.assertNotIn("targetCardId=#1", self.window.traffic_status.text())

    def test_select_result_delta_updates_board_and_buffer_then_recalculates(self) -> None:
        before = self._snapshot(removed=False, revealed=False)
        after_cards = [
            {"id": 2, "configId": 2, "type": 1, "x": 1, "y": 1, "pos": 2},
            {"id": 3, "configId": 7, "type": 1, "x": 5, "y": 5, "pos": 3},
            {"id": 1, "configId": 1, "type": 3, "x": 0, "y": 0, "pos": 1},
        ]
        with patch.object(self.window, "_request_progress_for_latest_snapshot") as recalculate:
            self.window._install_capture_snapshot(before)
            recalculate.reset_mock()
            self.window._traffic_changed({
                "direction": "server",
                "server_payload_records": 2,
                "server_markers": ["selectResult"],
                "server_json_shape": ["selectResult:object"],
                "client_json_shape": [],
            })
            self.window._server_select_result_candidate({
                "event_seen": True,
                "state_delta_applied": True,
                "board_available": True,
                "observed_fields": ["retractCardId", "showCards", "targetCardId"],
                "matched_fields": ["retractCardId", "showCards", "targetCardId"],
                "target_tile_id": 1,
                "retract_tile_id": 1,
                "shown_tiles": [{"tile_id": 3, "config_id": 7, "was_hidden": True}],
            })
            self.window._capture_select_result_state_delta({
                "source": "selectResult",
                "cards": after_cards,
            })

        self.assertEqual(set(self.window.board_view._tiles), {2, 3})
        self.assertEqual(self.window.board_view._tiles[3]["configId"], 7)
        self.assertEqual(json.loads(self.window.input.toPlainText())["buffer"], [1])
        self.assertIn("поле и буфер обновлены по selectResult", self.window.capture_status.text())
        self.assertIn("обновлены по подтверждённому ответу", self.window.traffic_status.text())
        recalculate.assert_called_once_with()

    def test_server_selection_with_independent_undo_id_refreshes_gui_and_replans(self) -> None:
        controller = self.window.capture_controller
        controller.current_connection = GameConnection(
            "192.0.2.10", 50000, "203.0.113.10", 8013, 123, "ldplayer"
        )

        def packet(body, sequence):
            header = bytearray(47)
            header[:2] = b"\xfe "
            header[4:8] = (len(body) + 39).to_bytes(4, "big")
            header[43:47] = len(body).to_bytes(4, "big")
            payload = bytes(header) + body
            line = "\t".join((
                "1", "1.0", "203.0.113.10", "192.0.2.10", "8013", "50000",
                str(sequence), payload.hex(),
            ))
            return (line + "\n").encode("ascii"), len(payload)

        cards = self._cards(removed=False, revealed=False, buffer=(1, 1, 4, 5, 6, 7))
        baseline, size = packet(json.dumps({"cards": cards}).encode("ascii"), 100)
        ack, _ = packet(
            b'{"selectResult":{"targetCardId":1,"retractCardId":0,'
            b'"showCards":[{"id":3,"configId":7}]}}', 100 + size,
        )
        with patch.object(self.window, "_request_progress_for_latest_snapshot") as recalculate:
            controller._feed_stdout(baseline)
            recalculate.reset_mock()
            # A manually chosen card need not be the current suggested tile.
            self.window._manual_steps = [{"tile_id": 2}]
            self.window._step_index = 0
            controller._feed_stdout(ack)

        self.assertEqual(set(self.window.board_view._tiles), {2, 3})
        self.assertEqual(self.window.board_view._tiles[3]["configId"], 7)
        self.assertEqual(json.loads(self.window.input.toPlainText())["buffer"], [4, 5, 6, 7])
        self.assertIn("поле/буфер обновлены по подтверждённому ответу", self.window.traffic_status.text())
        self.assertIn("изменился буфер: 6→4 плитки", self.window.capture_status.text())
        self.assertEqual(controller._cards_snapshots, 1)
        self.assertEqual(self.window._manual_steps, [])
        self.assertEqual(list(self.folder.iterdir()), [])
        recalculate.assert_called_once_with()

    def test_next_server_snapshot_correlates_removed_candidate_and_reveal(self) -> None:
        before = self._snapshot(removed=False, revealed=False)
        after_cards = self._cards(removed=True, revealed=True)
        with patch.object(self.window, "_request_progress_for_latest_snapshot") as recalculate:
            self.window._install_capture_snapshot(before)
            recalculate.reset_mock()
            self.window._client_tile_id_candidate([{"path": "request.id", "tile_id": 1}])
            self.window._capture_cards_ready(after_cards)

        self.assertIn("сервер подтвердил снятие карты из кандидата хода: #1 по request.id", self.window.capture_status.text())
        self.assertIn("открыты карты id=3", self.window.capture_status.text())
        self.assertNotIn("ожидается подтверждение сервера", self.window.traffic_status.text())
        self.assertEqual(set(self.window.board_view._tiles), {2, 3})
        self.assertEqual(self.window.board_view._tiles[3]["configId"], 7)
        self.assertEqual(self.window._client_tile_id_candidates, ())
        recalculate.assert_called_once_with()

    def test_buffer_only_server_change_is_reported_without_recalculation(self) -> None:
        before = self._snapshot(removed=False, revealed=False, buffer=(4,))
        after = self._snapshot(removed=False, revealed=False, buffer=(4, 5))
        with patch.object(self.window, "_request_progress_for_latest_snapshot") as recalculate:
            self.window._install_capture_snapshot(before)
            recalculate.reset_mock()
            self.window._install_capture_snapshot(after, server_confirmed=True)

        self.assertIn("изменился буфер: 1→2 плитки", self.window.capture_status.text())
        self.assertEqual(json.loads(self.window.input.toPlainText())["buffer"], [4, 5])
        recalculate.assert_not_called()

    def test_expected_selection_advances_route_without_new_search(self) -> None:
        before = self._snapshot(removed=False, revealed=False)
        after = self._snapshot(removed=True, revealed=False, buffer=(1,))
        with patch.object(self.window, "_request_progress_for_latest_snapshot") as recalculate:
            self.window._install_capture_snapshot(before)
            self._install_route()
            recalculate.reset_mock()
            self.window._install_capture_snapshot(after, server_confirmed=True)

        recalculate.assert_not_called()
        self.assertEqual(set(self.window.board_view._tiles), {2, 3})
        self.assertEqual([step["tile_id"] for step in self.window._manual_steps], [2])
        self.assertEqual(self.window.board_view.current_tile_id, 2)
        self.assertEqual(json.loads(self.window.output.toPlainText())["path"], [2])
        self.assertEqual(json.loads(self.window.input.toPlainText())["buffer"], [1])

    def test_expected_triple_advances_route_when_server_reorders_buffer(self) -> None:
        before = self._snapshot(removed=False, revealed=False, buffer=(1, 1, 4, 5, 6, 7))
        after = self._snapshot(removed=True, revealed=False, buffer=(7, 6, 5, 4))
        with patch.object(self.window, "_request_progress_for_latest_snapshot") as recalculate:
            self.window._install_capture_snapshot(before)
            self._install_route(final_buffer=(4, 5, 6, 7, 2))
            recalculate.reset_mock()
            self.window._install_capture_snapshot(after, server_confirmed=True)

        recalculate.assert_not_called()
        self.assertEqual([step["tile_id"] for step in self.window._manual_steps], [2])
        self.assertEqual(self.window.board_view.current_tile_id, 2)
        self.assertEqual(json.loads(self.window.input.toPlainText())["buffer"], [7, 6, 5, 4])

    def test_off_plan_selection_updates_field_and_requires_manual_recalculation(self) -> None:
        before = self._snapshot(removed=False, revealed=True)
        after_cards = [card for card in self._cards(removed=False, revealed=True) if card["id"] != 3]
        after_cards.append({"id": 3, "configId": 7, "type": 3, "x": 0, "y": 0, "pos": 1})
        with patch.object(self.window, "_request_progress_for_latest_snapshot") as recalculate:
            self.window._install_capture_snapshot(before)
            self._install_route(path=(1, 2, 3), final_buffer=(1, 2, 7))
            recalculate.reset_mock()
            self.window._install_capture_snapshot(prepare_matching_snapshot(after_cards), server_confirmed=True)

        recalculate.assert_not_called()
        self.assertEqual(set(self.window.board_view._tiles), {1, 2})
        self.assertEqual(json.loads(self.window.input.toPlainText())["buffer"], [7])
        self.assertEqual(self.window._manual_steps, [])
        self.assertIsNone(self.window.board_view.current_tile_id)
        self.assertIn("Пересчитать", self.window.play_hint.text())

    def test_hidden_reveal_without_selection_triggers_one_new_search(self) -> None:
        before = self._snapshot(removed=False, revealed=False)
        revealed = self._snapshot(removed=False, revealed=True)
        with patch.object(self.window, "_request_progress_for_latest_snapshot") as recalculate:
            self.window._install_capture_snapshot(before)
            recalculate.reset_mock()
            self.window._install_capture_snapshot(revealed, server_confirmed=True)
            self.window._install_capture_snapshot(revealed, server_confirmed=True)

        recalculate.assert_called_once_with()
        self.assertEqual(self.window.board_view._tiles[3]["configId"], 7)

    def test_same_snapshot_after_monitor_restart_triggers_initial_search(self) -> None:
        snapshot = self._snapshot(removed=False, revealed=False)
        with patch.object(self.window, "_request_progress_for_latest_snapshot") as recalculate:
            self.window._install_capture_snapshot(snapshot)
            recalculate.reset_mock()
            old_revision = self.window._snapshot_revision
            self.window._capture_running_changed(True)
            self.assertFalse(self.window.progress_button.isEnabled())
            self.window._install_capture_snapshot(snapshot)

        recalculate.assert_called_once_with()
        self.assertGreater(self.window._snapshot_revision, old_revision)
        self.assertTrue(self.window.board_view.isEnabled())

    def test_unrelated_removed_card_does_not_confirm_client_candidate(self) -> None:
        before = self._snapshot(removed=False, revealed=False)
        after_cards = self._cards(removed=True, revealed=False)
        with patch.object(self.window, "_request_progress_for_latest_snapshot"):
            self.window._install_capture_snapshot(before)
            self.window._client_tile_id_candidate([{"path": "request.id", "tile_id": 2}])
            self.window._capture_cards_ready(after_cards)

        self.assertIn("снимок сервера не подтвердил снятие кандидата хода #2", self.window.capture_status.text())
        self.assertNotIn("сервер подтвердил снятие карты из кандидата хода", self.window.capture_status.text())

    def test_first_live_snapshot_after_capture_start_establishes_removal_baseline(self) -> None:
        before = self._snapshot(removed=False, revealed=False)
        after = self._snapshot(removed=True, revealed=True)
        with patch.object(self.window, "_request_progress_for_latest_snapshot"):
            self.window._install_capture_snapshot(before)
            self.window._capture_running_changed(True)
            self.window._install_capture_snapshot(after)
        self.assertNotIn("с поля сняты карты", self.window.capture_status.text())

    def test_result_from_previous_snapshot_is_discarded(self) -> None:
        self.window._snapshot_revision = 2
        self.window.output.setPlainText("new snapshot state")
        self.window._apply_progress_result(None, object(), revision=1)
        self.assertEqual(self.window.output.toPlainText(), "new snapshot state")

    def test_finishing_old_worker_does_not_enable_search_while_new_one_runs(self) -> None:
        old_worker = _RunningWorker()
        current_worker = _RunningWorker()
        self.window.search_worker = current_worker
        self.window.progress_button.setEnabled(False)

        self.window._search_finished(old_worker, _revision=1)

        self.assertIs(self.window.search_worker, current_worker)
        self.assertFalse(self.window.progress_button.isEnabled())

    def test_snapshot_change_queues_search_for_latest_board_after_old_worker_finishes(self) -> None:
        _ControlledSearchWorker.instances.clear()
        before = self._snapshot(removed=False, revealed=False)
        after = self._snapshot(removed=True, revealed=True)
        with patch(
            "pns_minigamer.ui.matching_master_window.MatchingSearchWorker",
            _ControlledSearchWorker,
        ):
            self.window._install_capture_snapshot(before)
            first_worker = self.window.search_worker
            self.assertIsInstance(first_worker, _ControlledSearchWorker)

            self.window._install_capture_snapshot(after)
            self.assertEqual(self.window._pending_progress_revision, self.window._snapshot_revision)
            self.assertEqual(len(_ControlledSearchWorker.instances), 1)

            first_worker.finish()

        self.assertEqual(len(_ControlledSearchWorker.instances), 2)
        latest_worker = self.window.search_worker
        self.assertIsInstance(latest_worker, _ControlledSearchWorker)
        self.assertEqual({tile.tile_id for tile in latest_worker.puzzle.tiles}, {2, 3})
        self.assertEqual(next(tile for tile in latest_worker.puzzle.tiles if tile.tile_id == 3).config_id, 7)
        self.assertIsNone(self.window._pending_progress_revision)

    def test_queued_reveal_recalculation_follows_later_ordinary_selection(self) -> None:
        _ControlledSearchWorker.instances.clear()
        with patch(
            "pns_minigamer.ui.matching_master_window.MatchingSearchWorker",
            _ControlledSearchWorker,
        ):
            self.window._install_capture_snapshot(self._snapshot(removed=False, revealed=False))
            first_worker = self.window.search_worker
            self.window._install_capture_snapshot(self._snapshot(removed=False, revealed=True))
            reveal_revision = self.window._pending_progress_revision
            self.window._install_capture_snapshot(
                self._snapshot(removed=True, revealed=True, buffer=(1,)), server_confirmed=True,
            )
            self.assertGreater(self.window._snapshot_revision, reveal_revision)
            self.assertEqual(self.window._pending_progress_revision, self.window._snapshot_revision)
            self.assertEqual(len(_ControlledSearchWorker.instances), 1)
            # An obsolete pre-reveal result cannot replace the queued fresh search.
            first_worker.result_ready.emit(self._route_result())
            self.assertEqual(self.window._manual_steps, [])
            first_worker.finish()

        self.assertEqual(len(_ControlledSearchWorker.instances), 2)
        latest_worker = self.window.search_worker
        self.assertEqual({tile.tile_id for tile in latest_worker.puzzle.tiles}, {2, 3})
        self.assertEqual(latest_worker.puzzle.buffer, (1,))
        self.assertEqual(next(tile for tile in latest_worker.puzzle.tiles if tile.tile_id == 3).config_id, 7)
        self.assertIsNone(self.window._pending_progress_revision)

    def test_running_search_result_rebases_after_expected_prefix_was_played(self) -> None:
        _ControlledSearchWorker.instances.clear()
        with patch(
            "pns_minigamer.ui.matching_master_window.MatchingSearchWorker",
            _ControlledSearchWorker,
        ):
            self.window._install_capture_snapshot(self._snapshot(removed=False, revealed=False))
            first_worker = self.window.search_worker
            self.window._install_capture_snapshot(
                self._snapshot(removed=True, revealed=False, buffer=(1,)), server_confirmed=True,
            )
            self.assertIsNone(self.window._pending_progress_revision)
            first_worker.result_ready.emit(self._route_result())
            first_worker.finish()

        self.assertEqual(len(_ControlledSearchWorker.instances), 1)
        self.assertEqual([step["tile_id"] for step in self.window._manual_steps], [2])
        self.assertEqual(self.window.board_view.current_tile_id, 2)
        self.assertEqual(json.loads(self.window.output.toPlainText())["path"], [2])
        self.assertEqual(json.loads(self.window.input.toPlainText())["buffer"], [1])
        self.assertTrue(self.window.progress_button.isEnabled())

    def test_running_search_result_cannot_restore_route_after_off_plan_selection(self) -> None:
        _ControlledSearchWorker.instances.clear()
        after_cards = [card for card in self._cards(removed=False, revealed=True) if card["id"] != 3]
        after_cards.append({"id": 3, "configId": 7, "type": 3, "x": 0, "y": 0, "pos": 1})
        with patch(
            "pns_minigamer.ui.matching_master_window.MatchingSearchWorker",
            _ControlledSearchWorker,
        ):
            self.window._install_capture_snapshot(self._snapshot(removed=False, revealed=True))
            first_worker = self.window.search_worker
            self.window._install_capture_snapshot(prepare_matching_snapshot(after_cards), server_confirmed=True)
            first_worker.result_ready.emit(self._route_result(path=(1, 2, 3), final_buffer=(1, 2, 7)))
            first_worker.finish()

        self.assertEqual(len(_ControlledSearchWorker.instances), 1)
        self.assertEqual(self.window._manual_steps, [])
        self.assertIsNone(self.window.board_view.current_tile_id)
        self.assertIn("Пересчитать", self.window.play_hint.text())
        self.assertTrue(self.window.progress_button.isEnabled())

    def test_search_failure_after_ordinary_selection_leaves_manual_search_available(self) -> None:
        _ControlledSearchWorker.instances.clear()
        with patch(
            "pns_minigamer.ui.matching_master_window.MatchingSearchWorker",
            _ControlledSearchWorker,
        ):
            self.window._install_capture_snapshot(self._snapshot(removed=False, revealed=False))
            first_worker = self.window.search_worker
            self.window._install_capture_snapshot(
                self._snapshot(removed=True, revealed=False, buffer=(1,)), server_confirmed=True,
            )
            first_worker.failed.emit("controlled search failure")
            first_worker.finish()

        self.assertEqual(len(_ControlledSearchWorker.instances), 1)
        self.assertIsNone(self.window._pending_progress_revision)
        self.assertEqual(self.window._manual_steps, [])
        self.assertIn("Пересчитать", self.window.play_hint.text())
        self.assertIn("controlled search failure", self.window.solution_status.text())
        self.assertTrue(self.window.progress_button.isEnabled())

    def test_manual_recalculation_queues_latest_state_after_ordinary_selection(self) -> None:
        _ControlledSearchWorker.instances.clear()
        with patch(
            "pns_minigamer.ui.matching_master_window.MatchingSearchWorker",
            _ControlledSearchWorker,
        ):
            self.window._install_capture_snapshot(self._snapshot(removed=False, revealed=False))
            first_worker = self.window.search_worker
            self.window.plan_progress()
            self.assertEqual(self.window._pending_progress_revision, self.window._snapshot_revision)
            self.window._install_capture_snapshot(
                self._snapshot(removed=True, revealed=False, buffer=(1,)), server_confirmed=True,
            )
            self.assertEqual(self.window._pending_progress_revision, self.window._snapshot_revision)
            first_worker.finish()

        self.assertEqual(len(_ControlledSearchWorker.instances), 2)
        self.assertEqual({tile.tile_id for tile in self.window.search_worker.puzzle.tiles}, {2, 3})
        self.assertEqual(self.window.search_worker.puzzle.buffer, (1,))


if __name__ == "__main__":
    unittest.main()
