"""Offscreen интеграция Block Stacker: только fake host, синтетические DTO и временные файлы."""

from __future__ import annotations

import json
import os
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

from PySide6.QtCore import QProcess
from PySide6.QtGui import QCloseEvent
from PySide6.QtWidgets import (
    QApplication,
    QGraphicsPolygonItem,
    QGraphicsSimpleTextItem,
    QMessageBox,
    QPushButton,
)

from pns_minigamer.core.block_stacker import normalize_snapshot
from pns_minigamer.core.tetromino_adapters import CaptureAdapter
from pns_minigamer.core.tetromino_listener import GameConnection
from pns_minigamer.ui.block_stacker_card_art import StackCardGraphicsItem
from pns_minigamer.ui.block_stacker_capture_controller import BlockStackerCaptureController
from pns_minigamer.ui.block_stacker_window import BlockStackerWindow
try:
    from tests.test_block_stacker_capture import payload, state
    from tests.test_matching_capture_controller import FakeProcess, packet
except ModuleNotFoundError:
    from test_block_stacker_capture import payload, state
    from test_matching_capture_controller import FakeProcess, packet


INTERFACE = r"\Device\NPF_{11111111-2222-3333-4444-555555555555}"
CONNECTION = GameConnection("192.0.2.10", 50000, "203.0.113.10", 8013, 123, "ldplayer", "Ld9BoxHeadless.exe")
ADAPTER = CaptureAdapter(INTERFACE, "Synthetic", "No real enumeration", (CONNECTION.local_ip,))


class DelayedFinishProcess(FakeProcess):
    """Моделирует асинхронный QProcess.kill без реального процесса или ожидания времени."""

    def kill(self) -> None:
        """Запоминает kill, но оставляет host активным до отдельного finish."""
        self.kills += 1

    def finish(self) -> None:
        """Подтверждает выход явно; повторная очистка не генерирует лишний terminal signal."""
        if self.current_state != QProcess.ProcessState.NotRunning:
            self.current_state = QProcess.ProcessState.NotRunning
            self.finished.emit(0, QProcess.ExitStatus.NormalExit)


class DelayedStartProcess(DelayedFinishProcess):
    """Моделирует Starting, который может завершиться FailedToStart без finished."""

    def start(self) -> None:
        """Запоминает запуск, оставляя процесс Starting без started signal."""
        self.starts += 1
        self.current_state = QProcess.ProcessState.Starting

    def fail_start(self) -> None:
        """Переходит в NotRunning и выдаёт только стандартную ошибку запуска."""
        self.current_state = QProcess.ProcessState.NotRunning
        self.errorOccurred.emit(QProcess.ProcessError.FailedToStart)


class BlockStackerUiTests(unittest.TestCase):
    """Проверяет границы source-only монитора, не запуская Python host или TShark."""

    @classmethod
    def setUpClass(cls) -> None:
        """Создаёт единственный offscreen Qt application без внешних процессов."""
        cls.app = QApplication.instance() or QApplication([])

    def _controller(self, *, start: bool = True, process: FakeProcess | None = None
                    ) -> tuple[FakeProcess, BlockStackerCaptureController, Path]:
        """Подменяет процесс и путь инструмента; регистрирует очистку только своих ресурсов."""
        folder = tempfile.TemporaryDirectory(prefix="block-stacker-test-")
        self.addCleanup(folder.cleanup)
        root = Path(folder.name)
        executable = root / "tshark.exe"
        executable.touch()
        self.enterContext(patch("pns_minigamer.ui.block_stacker_capture_controller.TSHARK_PATH", executable))
        process = FakeProcess() if process is None else process
        controller = BlockStackerCaptureController(process=process)
        self.addCleanup(controller.shutdown)
        if start:
            controller.start(CONNECTION, INTERFACE)
        return process, controller, root

    def _window(self, *, process: FakeProcess | None = None) -> tuple[BlockStackerWindow, FakeProcess, Path]:
        """Подменяет адаптеры/host, а сохранение направляет в тестовый TemporaryDirectory."""
        process, controller, root = self._controller(start=False, process=process)
        self.enterContext(patch("pns_minigamer.ui.block_stacker_window.list_capture_adapters", return_value=(ADAPTER,)))
        self.enterContext(patch("pns_minigamer.ui.block_stacker_window.BlockStackerCaptureController", return_value=controller))
        path = root / "captures" / "state.json"
        self.enterContext(patch.object(BlockStackerWindow, "_snapshot_path", return_value=path))
        window = BlockStackerWindow(auto_plan=False)
        self.addCleanup(window.close)
        return window, process, path

    def test_idle_construction_and_exact_continuous_host_arguments(self) -> None:
        """Создание ничего не запускает; explicit start задаёт exact двусторонний flow без PCAP."""
        process, controller, _ = self._controller(start=False)
        self.assertEqual(process.starts, 0)
        with patch.dict(os.environ, {"SSLKEYLOGFILE": "synthetic-private", "PYTHONPATH": "untrusted"}):
            controller.start(CONNECTION, INTERFACE)
        self.assertTrue(controller.running)
        self.assertEqual(process.starts, 1)
        self.assertEqual(process.arguments[:4], ["-s", "-B", "-m", "pns_minigamer.tetromino_capture_host"])
        for name, value in (("--interface", INTERFACE), ("--local-ip", CONNECTION.local_ip),
                            ("--local-port", "50000"), ("--remote-ip", CONNECTION.remote_ip)):
            self.assertEqual(process.arguments[process.arguments.index(name) + 1], value)
        self.assertIn("--bidirectional", process.arguments)
        self.assertNotIn("--duration", process.arguments)
        self.assertNotIn("-w", process.arguments)
        self.assertFalse(process.environment.contains("SSLKEYLOGFILE"))
        self.assertEqual(process.environment.value("PYTHONPATH"), str(Path(__file__).resolve().parents[1]))
        controller.start(CONNECTION, INTERFACE)
        self.assertEqual(process.starts, 1)

    def test_split_stdout_tcp_and_batched_states_emit_immediately_in_order(self) -> None:
        """Не ждёт Stop; подавляет только TCP-повторы, не одинаковые DTO на новой sequence."""
        process, controller, _ = self._controller()
        snapshots, reports = [], []
        controller.snapshot_ready.connect(snapshots.append)
        controller.diagnostics_changed.connect(reports.append)
        data = payload({"result": [state(1), state(2)]})
        first = packet(data[:80], 100)
        controller._feed_stdout(first[:10])
        self.assertEqual(reports, [])
        controller._feed_stdout(first[10:])
        self.assertEqual(snapshots, [])
        controller._feed_stdout(packet(data[80:], 180))
        self.assertEqual([snapshot.score for snapshot in snapshots], [1, 2])
        self.assertTrue(controller.running)
        controller._feed_stdout(packet(data, 100))
        self.assertEqual(len(snapshots), 2)
        controller._feed_stdout(packet(data, 100 + len(data)))
        self.assertEqual([snapshot.score for snapshot in snapshots], [1, 2, 1, 2])
        self.assertEqual(reports[-1]["stacker_snapshots"], 4)
        self.assertTrue(all(type(value) is int for report in reports for value in report.values()))
        self.assertNotIn(CONNECTION.remote_ip, str(reports))
        self.assertEqual(process.kills, 0)

    def test_outbound_json_exposes_only_schema_and_does_not_replace_board(self) -> None:
        process, controller, _ = self._controller()
        snapshots, schemas, reports, events = [], [], [], []
        controller.snapshot_ready.connect(snapshots.append)
        controller.protocol_schemas_changed.connect(schemas.append)
        controller.diagnostics_changed.connect(reports.append)
        controller.protocol_event.connect(events.append)
        fields = packet(payload({
            "cardId": 18,
            "cellId": 25,
            "merges": "synthetic-merge-details",
            "sessionToken": "synthetic-secret",
        }), 100).decode("ascii").rstrip("\n").split("\t")
        fields[2], fields[3], fields[4], fields[5] = (
            CONNECTION.local_ip, CONNECTION.remote_ip, str(CONNECTION.local_port), str(CONNECTION.remote_port),
        )
        controller._feed_stdout(("\t".join(fields) + "\n").encode("ascii"))
        self.assertEqual(snapshots, [])
        self.assertEqual(len(schemas), 1)
        self.assertEqual(schemas[0]["direction"], "client_to_server")
        rendered = json.dumps(schemas, sort_keys=True)
        self.assertIn('"cardId"', rendered)
        self.assertIn('"cellId"', rendered)
        self.assertNotIn("synthetic-secret", rendered)
        self.assertNotIn("private-request-value", rendered)
        self.assertNotIn("sessionToken", rendered)
        self.assertEqual(reports[-1]["protocol_json_frames"], 1)
        self.assertEqual(reports[-1]["client_payload_packets"], 1)
        self.assertEqual(reports[-1]["client_payload_bytes"], len(payload({
            "cardId": 18, "cellId": 25, "merges": "synthetic-merge-details",
            "sessionToken": "synthetic-secret",
        })))
        self.assertEqual(events, [{"kind": "placement_request", "card_id": 18, "cell_id": 25}])
        self.assertNotIn("synthetic-merge-details", json.dumps(events))
        self.assertEqual(controller._assembler.statistics["stacker_snapshots"], 0)
        self.assertEqual(process.kills, 0)

    def test_ack_only_packets_do_not_claim_game_data_received(self) -> None:
        process, controller, _ = self._controller()
        reports, messages, snapshots = [], [], []
        controller.diagnostics_changed.connect(reports.append)
        controller.status_changed.connect(messages.append)
        controller.snapshot_ready.connect(snapshots.append)
        for _ in range(8):
            controller._feed_stdout(packet(b"", 100))
        self.assertEqual(reports[-1]["packets"], 8)
        self.assertEqual(reports[-1]["payload_packets"], 0)
        self.assertEqual(reports[-1]["payload_bytes"], 0)
        self.assertEqual(reports[-1]["buffered_bytes"], 0)
        self.assertIn("игровых данных ещё нет", messages[-1])
        self.assertEqual(snapshots, [])
        self.assertEqual(process.kills, 0)

    def test_payload_diagnostics_distinguish_partial_json_and_clear_on_restart(self) -> None:
        process, controller, _ = self._controller()
        reports, messages, snapshots = [], [], []
        controller.diagnostics_changed.connect(reports.append)
        controller.status_changed.connect(messages.append)
        controller.snapshot_ready.connect(snapshots.append)
        data = payload(state(140))
        controller._feed_stdout(packet(data[:80], 100))
        self.assertEqual(reports[-1]["payload_packets"], 1)
        self.assertEqual(reports[-1]["payload_bytes"], 80)
        self.assertEqual(reports[-1]["buffered_bytes"], 80)
        self.assertIn("полный JSON ещё не собран", messages[-1])
        self.assertEqual(snapshots, [])
        controller._feed_stdout(packet(data[80:], 180))
        self.assertEqual([snapshot.score for snapshot in snapshots], [140])
        self.assertEqual(reports[-1]["payload_bytes"], len(data))
        self.assertEqual(reports[-1]["payload_packets"], 2)
        self.assertEqual(reports[-1]["buffered_bytes"], 0)
        controller.stop()
        controller.start(CONNECTION, INTERFACE)
        self.assertEqual(controller.packets_seen, 0)
        self.assertEqual(controller.payload_packets_seen, 0)
        self.assertEqual(controller.payload_bytes_seen, 0)

    def test_missing_prefix_is_reported_without_emitting_nested_dto(self) -> None:
        _, controller, _ = self._controller()
        messages, snapshots = [], []
        controller.status_changed.connect(messages.append)
        controller.snapshot_ready.connect(snapshots.append)
        controller._feed_stdout(packet(b'{"noise":[}' + payload(state(140)), 100))
        self.assertIn("отсутствует начало TCP/JSON", messages[-1])
        self.assertEqual(controller._assembler.statistics["waiting_prefix"], 1)
        self.assertEqual(snapshots, [])

    def test_unrelated_large_envelope_is_not_reported_as_invalid_game_snapshot(self) -> None:
        _, controller, _ = self._controller()
        messages, snapshots = [], []
        controller.status_changed.connect(messages.append)
        controller.snapshot_ready.connect(snapshots.append)
        controller._feed_stdout(packet(payload({"content": [{}] * 33}), 100))
        self.assertEqual(controller._assembler.statistics["rejected_envelopes"], 1)
        self.assertEqual(controller._assembler.statistics["invalid_snapshots"], 0)
        self.assertIn("полного снимка Block Stacker ещё нет", messages[-1])
        self.assertEqual(snapshots, [])

    def test_stop_clears_partial_state_and_only_kills_the_owned_host(self) -> None:
        """Stop идемпотентен, не трогает другой fake process и не выдаёт поздние данные."""
        process, controller, _ = self._controller()
        unrelated = FakeProcess()
        unrelated.current_state = QProcess.ProcessState.Running
        config = Path(controller._config.name)
        snapshots = []
        controller.snapshot_ready.connect(snapshots.append)
        controller._feed_stdout(b"unfinished")
        controller.stop()
        controller._feed_stdout(packet(payload(state()), 100))
        self.assertEqual(process.kills, 1)
        self.assertEqual(unrelated.kills, 0)
        self.assertEqual(snapshots, [])
        self.assertEqual(controller._stdout, b"")
        self.assertIsNone(controller.current_connection)
        self.assertTrue(all(value == 0 for value in controller._assembler.statistics.values()))
        self.assertFalse(config.exists())
        self.assertTrue(controller.shutdown())
        self.assertEqual(process.kills, 1)

    def test_stop_from_snapshot_callback_drops_remaining_batch_and_lines(self) -> None:
        """Reentrant Stop после первого DTO не допускает выдачу оставшихся событий."""
        process, controller, _ = self._controller()
        snapshots = []
        controller.snapshot_ready.connect(snapshots.append)
        controller.snapshot_ready.connect(lambda _snapshot: controller.stop())
        first = payload({"result": [state(1), state(2)]})
        controller._feed_stdout(packet(first, 100) + packet(payload(state(3)), 100 + len(first)))
        self.assertEqual([snapshot.score for snapshot in snapshots], [1])
        self.assertEqual(process.kills, 1)
        self.assertEqual(controller._stdout, b"")

    def test_reentrant_restart_discards_old_batch_and_following_stdout_lines(self) -> None:
        """Даже новый capture того же tuple не принимает DTO старого запуска после callback."""
        process, controller, _ = self._controller()
        snapshots, stopped = [], []
        controller.snapshot_ready.connect(snapshots.append)

        def restart_after_first(_snapshot: object) -> None:
            """Имитирует отдельно разрешённый restart только после первого результата."""
            if len(snapshots) == 1:
                stopped.append(controller.shutdown())
                controller.start(CONNECTION, INTERFACE)

        controller.snapshot_ready.connect(restart_after_first)
        first = payload({"result": [state(1), state(2)]})
        controller._feed_stdout(packet(first, 100) + packet(payload(state(3)), 100 + len(first)))
        self.assertEqual(stopped, [True])
        self.assertEqual([snapshot.score for snapshot in snapshots], [1])
        self.assertEqual(process.starts, 2)
        self.assertTrue(controller.running)
        self.assertEqual(controller.packets_seen, 0)
        self.assertEqual(controller._assembler.statistics["stacker_snapshots"], 0)
        self.assertTrue(Path(controller._config.name).exists())
        controller._feed_stdout(packet(payload(state(4)), 1))
        self.assertEqual([snapshot.score for snapshot in snapshots], [1, 4])

    def test_terminal_signal_restart_keeps_the_new_configuration(self) -> None:
        """Old finished очищает old config до signal, а не удаляет config запущенного callback host."""
        process, controller, _ = self._controller()
        old_config = Path(controller._config.name)

        def restart_once(running: bool) -> None:
            """Имитирует явный restart после первого подтверждённого выхода."""
            if not running and process.starts == 1:
                controller.start(CONNECTION, INTERFACE)

        controller.running_changed.connect(restart_once)
        controller.stop()
        self.assertEqual(process.starts, 2)
        self.assertTrue(controller.running)
        self.assertFalse(old_config.exists())
        self.assertTrue(Path(controller._config.name).exists())
        self.assertEqual(controller.current_connection, CONNECTION)

    def test_error_callback_restart_cannot_be_stopped_by_the_old_failure_handler(self) -> None:
        """После failed callback старые _fail/stdout не убивают новый host и не публикуют old DTO."""
        process, controller, _ = self._controller()
        stopped, snapshots = [], []
        controller.snapshot_ready.connect(snapshots.append)

        def recover_once(_message: str) -> None:
            """Имитирует один отдельно разрешённый restart после ошибки старого flow."""
            if process.starts == 1:
                stopped.append(controller.shutdown())
                controller.start(CONNECTION, INTERFACE)

        controller.failed.connect(recover_once)
        fields = packet(payload(state(1)), 100).decode("ascii").rstrip("\n").split("\t")
        fields[5] = "50001"
        controller._feed_stdout(("\t".join(fields) + "\n").encode("ascii") + packet(payload(state(2)), 100))
        self.assertEqual(stopped, [True])
        self.assertEqual(process.starts, 2)
        self.assertEqual(process.kills, 1)
        self.assertTrue(controller.running)
        self.assertTrue(Path(controller._config.name).exists())
        self.assertEqual(snapshots, [])

    def test_failed_start_callback_restart_keeps_new_host_and_config(self) -> None:
        """Old errorOccurred не удаляет новый config после recovery из failed signal."""
        process, controller, _ = self._controller(start=False)
        original_start = process.start

        def fail_only_first_start() -> None:
            """Первый запуск ошибочный, второй использует обычный синхронный fake host."""
            if process.starts == 0:
                process.starts += 1
                process.errorOccurred.emit(QProcess.ProcessError.FailedToStart)
            else:
                original_start()

        def recover_once(_message: str) -> None:
            """Явно запускает новый host после очистки failed-start состояния."""
            if process.starts == 1:
                controller.shutdown()
                controller.start(CONNECTION, INTERFACE)

        controller.failed.connect(recover_once)
        with patch.object(process, "start", side_effect=fail_only_first_start):
            controller.start(CONNECTION, INTERFACE)
        self.assertEqual(process.starts, 2)
        self.assertTrue(controller.running)
        self.assertTrue(Path(controller._config.name).exists())
        self.assertEqual(controller.current_connection, CONNECTION)

    def test_stop_during_start_notification_cancels_pending_host_launch(self) -> None:
        """Synchronous stop в running_changed(True) не разрешает outer start запустить host позже."""
        process, controller, _ = self._controller(start=False)
        running = []
        controller.running_changed.connect(running.append)
        controller.running_changed.connect(lambda active: controller.stop() if active else None)
        controller.start(CONNECTION, INTERFACE)
        self.assertEqual(process.starts, 0)
        self.assertEqual(running, [True, False])
        self.assertIsNone(controller.current_connection)
        self.assertIsNone(controller._config)
        self.assertFalse(controller._startup_timer.isActive())

    def test_mismatched_flow_fails_closed_before_snapshot_or_counters(self) -> None:
        """Проверяет каждый компонент exact tuple, не доверяя одному серверному порту."""
        for index, replacement in ((2, "203.0.113.11"), (3, "192.0.2.11"), (4, "443"), (5, "50001")):
            with self.subTest(field=index):
                process, controller, _ = self._controller()
                snapshots, failures = [], []
                controller.snapshot_ready.connect(snapshots.append)
                controller.failed.connect(failures.append)
                fields = packet(payload(state()), 100).decode("ascii").rstrip("\n").split("\t")
                fields[index] = replacement
                controller._feed_stdout(("\t".join(fields) + "\n").encode("ascii"))
                self.assertEqual(snapshots, [])
                self.assertEqual(controller.packets_seen, 0)
                self.assertEqual(process.kills, 1)
                self.assertEqual(len(failures), 1)
                self.assertNotIn(replacement, failures[0])

    def test_oversized_output_and_quarantined_tcp_fail_without_raw_logs(self) -> None:
        """Отличает безопасную остановку от молчаливого сохранения заблокированного потока."""
        for oversized in (True, False):
            with self.subTest(oversized=oversized):
                process, controller, _ = self._controller()
                failures, snapshots = [], []
                controller.failed.connect(failures.append)
                controller.snapshot_ready.connect(snapshots.append)
                if oversized:
                    controller._feed_stdout(b"synthetic-private-" * 10000)
                else:
                    partial = payload(state())[:80]
                    controller._feed_stdout(packet(partial, 100))
                    conflicting = bytearray(partial)
                    conflicting[20] ^= 1
                    controller._feed_stdout(packet(bytes(conflicting), 100))
                self.assertEqual(len(failures), 1)
                self.assertNotIn("synthetic-private", failures[0])
                self.assertEqual(snapshots, [])
                self.assertEqual(process.kills, 1)
                self.assertEqual(controller._stdout, b"")
                self.assertFalse(controller.running)

    def test_any_unexpected_continuous_host_exit_is_not_reported_as_success(self) -> None:
        """Даже exit 0 означает остановленный listener, а не успешное завершение capture."""
        for code in (0, 7):
            with self.subTest(code=code):
                process, controller, _ = self._controller()
                failures, running = [], []
                controller.failed.connect(failures.append)
                controller.running_changed.connect(running.append)
                process.current_state = QProcess.ProcessState.NotRunning
                process.finished.emit(code, QProcess.ExitStatus.NormalExit)
                self.assertEqual(len(failures), 1)
                self.assertIn(f"кодом {code}", failures[0])
                self.assertEqual(running, [False])
                self.assertIsNone(controller.current_connection)

    def test_failed_start_cleans_config_and_releases_running_button(self) -> None:
        """Ошибка запуска не оставляет текущий flow или временную конфигурацию."""
        process, controller, _ = self._controller(start=False)
        failures, running = [], []
        controller.failed.connect(failures.append)
        controller.running_changed.connect(running.append)
        with patch.object(process, "start", side_effect=lambda: process.errorOccurred.emit(QProcess.ProcessError.FailedToStart)):
            controller.start(CONNECTION, INTERFACE)
        self.assertEqual(len(failures), 1)
        self.assertEqual(running, [True, False])
        self.assertIsNone(controller._config)
        self.assertIsNone(controller.current_connection)

    def test_temporary_configuration_creation_failure_never_launches_host(self) -> None:
        """OSError при создании own config не оставляет flow или неочищенное raw-исключение."""
        process, controller, _root = self._controller(start=False)
        failures = []
        controller.failed.connect(failures.append)
        with patch("pns_minigamer.ui.block_stacker_capture_controller.tempfile.TemporaryDirectory",
                   side_effect=OSError("synthetic-private")):
            controller.start(CONNECTION, INTERFACE)
        self.assertEqual(process.starts, 0)
        self.assertFalse(controller.running)
        self.assertIsNone(controller.current_connection)
        self.assertIsNone(controller._config)
        self.assertEqual(len(failures), 1)
        self.assertNotIn("synthetic-private", failures[0])

    def test_invalid_interface_or_missing_tool_never_launches_host(self) -> None:
        """Ошибки preflight безопасно возвращаются до QProcess.start."""
        process, controller, root = self._controller(start=False)
        failures = []
        controller.failed.connect(failures.append)
        controller.start(CONNECTION, "any")
        with patch("pns_minigamer.ui.block_stacker_capture_controller.TSHARK_PATH", root / "missing.exe"):
            controller.start(CONNECTION, INTERFACE)
        self.assertEqual(process.starts, 0)
        self.assertEqual(len(failures), 2)
        self.assertIsNone(controller.current_connection)

    def test_shutdown_requires_confirmed_owned_process_exit(self) -> None:
        """Не выдаёт гарантию остановки, если kill/wait fake host её не подтвердили."""
        process, controller, _ = self._controller()
        with patch.object(process, "kill"):
            self.assertFalse(controller.shutdown())
        self.assertTrue(controller.shutdown())

    def test_window_opens_without_capture_or_loading_a_saved_snapshot(self) -> None:
        """Создание монитора не маскирует отсутствие solver и не запускает сбор данных."""
        window, process, path = self._window()
        self.assertIn("Block Stacker", window.windowTitle())
        self.assertEqual((window.width(), window.height()), (820, 590))
        self.assertEqual((window.minimumWidth(), window.minimumHeight()), (680, 500))
        self.assertEqual(process.starts, 0)
        self.assertIsNone(window.snapshot)
        self.assertFalse(path.exists())
        self.assertTrue(window.start_button.isEnabled())
        self.assertFalse(window.stop_button.isEnabled())
        self.assertEqual(window.interface_combo.currentData(), "auto")
        self.assertGreaterEqual(window.source_combo.findData("ldplayer"), 0)
        self.assertIn("не активирован", window.solver_status.text())
        self.assertFalse(any("решить" in button.text().lower() for button in window.findChildren(QPushButton)))

    def test_snapshot_draws_board_and_atomically_saves_only_allowlisted_dto(self) -> None:
        """Поле, очереди и JSON используют DTO с подтверждённым последним верхним слоем."""
        window, _process, path = self._window()
        raw = state()
        raw["token"] = "synthetic-private"
        raw["cards"][0]["holderId"] = "synthetic-private"
        snapshot = normalize_snapshot(raw)
        window._snapshot_ready(snapshot)
        self.assertIs(window.snapshot, snapshot)
        self.assertIs(window.board_view.snapshot, snapshot)
        visible_cells = set(snapshot.cells) | {card.cell_id for card in snapshot.cards} | dict(snapshot.lock_score_cells).keys()
        self.assertEqual(
            sum(isinstance(item, QGraphicsPolygonItem) for item in window.board_view.scene().items()),
            len(visible_cells),
        )
        stack_items = [item for item in window.board_view.scene().items()
                       if isinstance(item, StackCardGraphicsItem)]
        self.assertEqual(len(stack_items), len(snapshot.cards))
        stack = next(item for item in stack_items if item.card.card_id == snapshot.cards[0].card_id)
        self.assertEqual(stack.card.layers[-1].colour, 5)
        self.assertEqual(stack.card.layers[-1].count, 0)
        self.assertIn("Сверху вниз", stack.toolTip())
        labels = [item.text() for item in window.board_view.scene().items()
                  if isinstance(item, QGraphicsSimpleTextItem)]
        self.assertIn("LOCK 12", labels)
        self.assertEqual(json.loads(path.read_text(encoding="utf-8")), snapshot.to_dict())
        self.assertEqual(json.loads(window.json_view.toPlainText()), snapshot.to_dict())
        self.assertIs(window.waits_view.snapshot, snapshot)
        self.assertIs(window.buffer_view.snapshot, snapshot)
        tray_card = next(view for view in window.waits_view._cards if view.card.card_id == snapshot.waits[0].card_id)
        self.assertIn("зелёный ×2", tray_card.toolTip())
        self.assertNotIn("synthetic-private", path.read_text(encoding="utf-8"))
        self.assertEqual(snapshot.layer_order, "bottom_to_top")
        self.assertEqual(json.loads(window.json_view.toPlainText())["layer_order"], "bottom_to_top")
        self.assertFalse(snapshot.solver_ready)
        self.assertEqual(list(path.parent.glob("*.tmp")), [])
        window.show()
        for width, height in ((1200, 900), (1000, 760)):
            window.resize(width, height)
            self.app.processEvents()
            visible = window.board_view.mapToScene(window.board_view.viewport().rect()).boundingRect()
            self.assertTrue(visible.contains(window.board_view.scene().sceneRect()),
                            f"viewport={visible}; scene={window.board_view.scene().sceneRect()}")

    def test_new_capture_clears_old_views_but_does_not_reuse_or_delete_saved_dto(self) -> None:
        """Старый файл остаётся последним архивным снимком, но новый session не загружает его."""
        window, _process, path = self._window()
        window._snapshot_ready(normalize_snapshot(state()))
        previous = path.read_bytes()
        window._running_changed(True)
        self.assertIsNone(window.snapshot)
        self.assertIsNone(window.board_view.snapshot)
        self.assertIsNone(window.waits_view.snapshot)
        self.assertIsNone(window.buffer_view.snapshot)
        self.assertEqual(window.json_view.toPlainText(), "")
        self.assertIn("Ожидание полного снимка сервера", window.snapshot_status.text())
        self.assertFalse(window.start_button.isEnabled())
        self.assertTrue(window.stop_button.isEnabled())
        self.assertFalse(window.interface_combo.isEnabled())
        self.assertEqual(path.read_bytes(), previous)

    def test_stop_and_errors_mark_the_retained_snapshot_as_not_current(self) -> None:
        """Последняя картинка сохраняется для диагностики, но больше не называется текущим полем."""
        window, process, _path = self._window()
        controller = window.capture_controller
        controller.start(CONNECTION, INTERFACE)
        controller._feed_stdout(packet(payload(state()), 100))
        snapshot = window.snapshot
        self.assertIsNotNone(snapshot)
        window.stop_capture()
        self.assertIs(window.snapshot, snapshot)
        self.assertIn("не текущее поле", window.snapshot_status.text())
        self.assertEqual(process.kills, 1)
        self.assertTrue(window.start_button.isEnabled())
        window._capture_failed("Безопасная ошибка")
        self.assertEqual(window.status.text(), "Безопасная ошибка")
        self.assertIn("не подтверждена", window.snapshot_status.text())

    def test_delayed_stop_demotes_snapshot_before_finished_and_blocks_restart(self) -> None:
        """Между kill и finished снимок уже не live, а Start остаётся недоступным."""
        process = DelayedFinishProcess()
        window, _, _path = self._window(process=process)
        self.addCleanup(process.finish)
        controller = window.capture_controller
        controller.start(CONNECTION, INTERFACE)
        controller._feed_stdout(packet(payload(state()), 100))
        snapshot = window.snapshot
        window.stop_capture()
        self.assertTrue(controller.running)
        self.assertIsNone(controller.current_connection)
        self.assertIs(window.snapshot, snapshot)
        self.assertIn("не является текущим полем", window.snapshot_status.text())
        self.assertFalse(window.start_button.isEnabled())
        controller.start(CONNECTION, INTERFACE)
        controller._feed_stdout(packet(payload(state(2)), 1000))
        self.assertEqual(process.starts, 1)
        self.assertIs(window.snapshot, snapshot)
        process.finish()
        self.assertTrue(window.start_button.isEnabled())
        self.assertFalse(controller.running)

    def test_failed_close_demotes_snapshot_without_unblocking_start(self) -> None:
        """Отказ закрытия после непроверенного shutdown не оставляет видимый снимок live."""
        process = DelayedFinishProcess()
        window, _, _path = self._window(process=process)
        self.addCleanup(process.finish)
        controller = window.capture_controller
        controller.start(CONNECTION, INTERFACE)
        controller._feed_stdout(packet(payload(state()), 100))
        snapshot = window.snapshot
        event = QCloseEvent()
        window.closeEvent(event)
        self.assertFalse(event.isAccepted())
        self.assertTrue(controller.running)
        self.assertIsNone(controller.current_connection)
        self.assertIs(window.snapshot, snapshot)
        self.assertIn("не является текущим полем", window.snapshot_status.text())
        self.assertFalse(window.start_button.isEnabled())
        self.assertIn("Не удалось подтвердить остановку", window.status.text())
        process.finish()
        self.assertTrue(window.start_button.isEnabled())

    def test_stop_during_starting_then_failed_to_start_releases_ui_without_finished(self) -> None:
        """Canceled FailedToStart завершает lifecycle, хотя QProcess не присылает finished."""
        process = DelayedStartProcess()
        window, _, _path = self._window(process=process)
        self.addCleanup(process.fail_start)
        controller = window.capture_controller
        running = []
        controller.running_changed.connect(running.append)
        controller.start(CONNECTION, INTERFACE)
        self.assertEqual(process.state(), QProcess.ProcessState.Starting)
        window.stop_capture()
        self.assertTrue(controller.running)
        self.assertFalse(window.start_button.isEnabled())
        process.fail_start()
        self.assertFalse(controller.running)
        self.assertEqual(running, [True, False])
        self.assertTrue(window.start_button.isEnabled())
        self.assertTrue(window.interface_combo.isEnabled())
        self.assertIsNone(controller._config)
        self.assertIsNone(controller.current_connection)

    def test_runtime_error_cannot_restart_before_the_old_finished_signal(self) -> None:
        """NotRunning в errorOccurred(Crashed) не означает, что старый finished уже доставлен."""
        process = DelayedFinishProcess()
        window, _, _path = self._window(process=process)
        self.addCleanup(process.finished.emit, 0, QProcess.ExitStatus.NormalExit)
        controller = window.capture_controller
        controller.start(CONNECTION, INTERFACE)
        controller._feed_stdout(packet(payload(state()), 100))
        process.current_state = QProcess.ProcessState.NotRunning
        process.errorOccurred.emit(QProcess.ProcessError.Crashed)
        self.assertTrue(controller.running)
        self.assertFalse(window.start_button.isEnabled())
        self.assertIn("не подтверждена", window.snapshot_status.text())
        controller.start(CONNECTION, INTERFACE)
        self.assertEqual(process.starts, 1)
        self.assertFalse(controller.shutdown())
        process.finished.emit(-1, QProcess.ExitStatus.CrashExit)
        self.assertFalse(controller.running)
        self.assertTrue(window.start_button.isEnabled())
        self.assertIsNone(controller._config)

    def test_configuration_cleanup_error_does_not_suppress_terminal_notifications(self) -> None:
        """Cleanup OSError сохраняет own directory для retry, но не оставляет UI или DTO live."""
        window, process, _path = self._window()
        controller = window.capture_controller
        controller.start(CONNECTION, INTERFACE)
        controller._feed_stdout(packet(payload(state()), 100))
        config = controller._config
        with patch.object(config, "cleanup", side_effect=OSError("synthetic-private")):
            process.current_state = QProcess.ProcessState.NotRunning
            process.finished.emit(0, QProcess.ExitStatus.NormalExit)
            self.assertFalse(controller.running)
            self.assertTrue(window.start_button.isEnabled())
            self.assertIn("не текущее поле", window.snapshot_status.text())
            self.assertIn("Очистка временной конфигурации не удалась", window.status.text())
            self.assertNotIn("synthetic-private", window.status.text())
            self.assertIs(controller._config, config)
            controller.start(CONNECTION, INTERFACE)
            self.assertEqual(process.starts, 1)
            self.assertFalse(controller.running)
        self.assertTrue(controller.shutdown())
        self.assertIsNone(controller._config)

    def test_declining_ui_confirmation_never_starts_host(self) -> None:
        """Отказ после выбора exact flow не считается разрешением на capture."""
        window, process, _path = self._window()
        with patch("pns_minigamer.ui.block_stacker_window.find_game_connection", return_value=CONNECTION) as find, \
                patch.object(QMessageBox, "question", return_value=QMessageBox.StandardButton.No):
            window.start_capture()
        self.assertEqual(find.call_count, 1)
        self.assertEqual(process.starts, 0)

    def test_confirmed_unchanged_flow_starts_only_the_selected_adapter(self) -> None:
        """Повторная проверка не расширяет согласованный flow или адаптер."""
        window, process, _path = self._window()
        window.source_combo.setCurrentIndex(window.source_combo.findData("ldplayer"))
        with patch("pns_minigamer.ui.block_stacker_window.find_game_connection", return_value=CONNECTION) as find, \
                patch.object(QMessageBox, "question", return_value=QMessageBox.StandardButton.Yes):
            window.start_capture()
        self.assertEqual(find.call_count, 2)
        self.assertEqual(find.call_args.args, ("ldplayer",))
        self.assertEqual(process.starts, 1)
        self.assertEqual(process.arguments[process.arguments.index("--interface") + 1], INTERFACE)

    def test_protocol_schema_file_contains_only_bounded_structural_metadata(self) -> None:
        window, _process, path = self._window()
        window._protocol_schemas_ready({
            "direction": "server_to_client",
            "shapes": [{"paths": [{
                "path": "root/content",
                "keys": ["waits", "refreshs"],
                "types": {"waits": "array", "refreshs": "array"},
            }]}],
        })
        saved_path = path.with_name("block_stacker_protocol_schemas.json")
        saved = json.loads(saved_path.read_text(encoding="utf-8"))
        self.assertEqual(saved[0]["direction"], "server_to_client")
        self.assertEqual(saved[0]["paths"][0]["keys"], ["waits", "refreshs"])
        self.assertNotIn("value", saved[0]["paths"][0])

    def test_flow_changed_during_confirmation_requires_new_consent(self) -> None:
        """Замена TCP-порта после modal question не запускается по старому согласию."""
        window, process, _path = self._window()
        changed = GameConnection("192.0.2.10", 50001, "203.0.113.10", 8013, 123, "ldplayer", "Ld9BoxHeadless.exe")
        with patch("pns_minigamer.ui.block_stacker_window.find_game_connection", side_effect=(CONNECTION, changed)), \
                patch.object(QMessageBox, "question", return_value=QMessageBox.StandardButton.Yes):
            window.start_capture()
        self.assertEqual(process.starts, 0)
        self.assertIn("изменился", window.status.text())

    def test_diagnostics_accept_only_known_integer_counters(self) -> None:
        """Не выводит неизвестные keys, bool, адреса или raw-текст даже из подменённого signal."""
        window, _process, path = self._window()
        window._diagnostics_ready({"packets": 2, "json_frames": 1,
                                   "client_payload_packets": 3, "client_payload_bytes": 42,
                                   "waiting_gap": True,
                                   "raw": "synthetic-private", "synthetic-private-key": 123})
        self.assertEqual(json.loads(window.metrics.text()), {
            "packets": 2, "json_frames": 1,
            "client_payload_packets": 3, "client_payload_bytes": 42,
        })
        saved = json.loads(path.with_name("block_stacker_diagnostics.json").read_text())
        self.assertEqual(saved, {
            "packets": 2, "json_frames": 1,
            "client_payload_packets": 3, "client_payload_bytes": 42,
        })

    def test_capture_health_distinguishes_idle_running_host_from_stopped(self) -> None:
        """Отсутствие новых payload не выдаётся за автоматическую остановку host."""
        window, _process, _path = self._window()
        with patch("pns_minigamer.ui.block_stacker_window.monotonic", return_value=100.0):
            window.capture_controller.start(CONNECTION, INTERFACE)
            window._update_capture_health()
        self.assertIn("Capture host активен", window.capture_health.text())
        self.assertIn("ещё не получены", window.capture_health.text())

        with patch("pns_minigamer.ui.block_stacker_window.monotonic", return_value=105.0):
            window._diagnostics_ready({"packets": 1})
        with patch("pns_minigamer.ui.block_stacker_window.monotonic", return_value=112.0):
            window._update_capture_health()
        self.assertIn("7 с назад", window.capture_health.text())
        self.assertIn("Пауза не означает остановку", window.capture_health.text())

        window.capture_controller.stop()
        self.assertEqual(window.capture_health.text(), "Capture host не активен.")

    def test_failed_atomic_replace_preserves_previous_file_and_cleans_temporary(self) -> None:
        """Ошибка сохранения не портит прежний DTO и не скрывается как успешная запись."""
        window, _process, path = self._window()
        window._snapshot_ready(normalize_snapshot(state(1)))
        previous = path.read_bytes()
        with patch("pns_minigamer.ui.block_stacker_window.Path.replace", side_effect=OSError("synthetic-private")):
            window._snapshot_ready(normalize_snapshot(state(2)))
        self.assertEqual(path.read_bytes(), previous)
        self.assertEqual(window.snapshot.score, 2)
        self.assertIn("Сохранение снимка не удалось", window.status.text())
        self.assertNotIn("synthetic-private", window.status.text())
        self.assertEqual(list(path.parent.glob("*.tmp")), [])

    def test_close_is_ignored_until_owned_host_shutdown_is_confirmed(self) -> None:
        """Окно не закрывается с непроверенной остановкой собственного дерева."""
        window, _process, _path = self._window()
        event = QCloseEvent()
        with patch.object(window.capture_controller, "shutdown", return_value=False):
            window.closeEvent(event)
        self.assertFalse(event.isAccepted())
        self.assertIn("Не удалось подтвердить остановку", window.status.text())

    def test_start_pass_dto_syncs_level_goal_before_snapshot_render_and_accepts_object_biz_result(self) -> None:
        """START=2 passDto обновляет цель из CardMasterPass до отрисовки снимка, а PLACE=102 принимает bizResult={}."""
        window, _process, _path = self._window()
        window.capture_controller.start(CONNECTION, INTERFACE)
        dto = state(0)
        dto["cards"][0]["layers"] = [{"colour": 2, "count": 3}]
        dto["passId"] = 1
        dto["onlyId"] = "private-only-id"
        raw_start = payload({"passDto": dto})
        window.capture_controller._feed_stdout(packet(raw_start, 100))
        self.assertIsNotNone(window.snapshot)
        self.assertEqual(window.goal_spin.value(), 80)
        self.assertIn("0/80", window.board_summary.text())
        self.assertNotIn("private-only-id", window.json_view.toPlainText())
        self.assertNotIn("private-only-id", window.protocol_view.toPlainText())

        fields = packet(payload({"cardId": 7310000000002, "cellId": 2}), 200).decode("ascii").rstrip("\n").split("\t")
        fields[2], fields[3], fields[4], fields[5] = (
            CONNECTION.local_ip, CONNECTION.remote_ip, str(CONNECTION.local_port), str(CONNECTION.remote_port),
        )
        window.capture_controller._feed_stdout(("\t".join(fields) + "\n").encode("ascii"))
        raw_ack = payload({
            "bizResult": {"reward": "private-reward"},
            "content": 1, "pass": True, "result": 0, "score": 0, "type": 4,
        })
        window.capture_controller._feed_stdout(packet(raw_ack, 100 + len(raw_start)))
        self.assertEqual(len(window.snapshot.cards), 2)
        self.assertNotIn("private-reward", window.protocol_view.toPlainText())


if __name__ == "__main__":
    unittest.main()
