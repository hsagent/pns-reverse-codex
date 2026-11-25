from __future__ import annotations

import json
import tempfile
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from PySide6.QtCore import QTimer, Slot
from PySide6.QtGui import QCloseEvent
from PySide6.QtWidgets import (
    QCheckBox, QComboBox, QHBoxLayout, QLabel, QMainWindow, QMessageBox,
    QPlainTextEdit, QPushButton, QTabWidget, QVBoxLayout, QWidget,
)

from ..core.blockudoku import SolveResult
from ..core.blockudoku_adapter import BlockudokuPuzzle
from ..core.puzzle_io import result_to_dict
from ..core.tetromino_listener import GameConnection, find_game_connection
from ..core.tetromino_adapters import CaptureAdapter, list_capture_adapters, select_capture_adapter
from ..core.tetromino_state import TetrominoState
from .blockudoku_board import BlockudokuBoardView
from .blockudoku_capture_controller import BlockudokuCaptureController
from .blockudoku_search_worker import BlockudokuSearchWorker


TETROMINO_BUILD = "events-15"


class BlockudokuWindow(QMainWindow):
    """Визуальный помощник Tetromino: сетевые данные отдельно от результатов поиска."""

    def __init__(self, parent: QWidget | None = None) -> None:
        """Создаёт окно; вход: родитель, выход: GUI без запуска захвата и поиска."""
        super().__init__(parent)
        self.state = TetrominoState("rc")
        self.result: SolveResult | None = None
        self.search_worker: BlockudokuSearchWorker | None = None
        self.listen_requested = False
        self.pending_autosolve = False
        self._closing = False
        self._search_revision = 0
        self._active_connection_key: tuple[object, ...] | None = None
        self.setWindowTitle(f"Tetromino Master [{TETROMINO_BUILD}] — Owner / Offline")
        self.resize(980, 820)
        central = QWidget()
        root = QVBoxLayout(central)
        header = QLabel("ASSISTANT ONLY: пассивное прослушивание и подсказки; управление игрой отсутствует")
        header.setWordWrap(True)
        root.addWidget(header)
        self.tabs = QTabWidget()
        root.addWidget(self.tabs)
        self.board_tab = QWidget()
        board_layout = QVBoxLayout(self.board_tab)
        sources = QHBoxLayout()
        sources.addWidget(QLabel("Источник трафика:"))
        self.source_combo = QComboBox()
        self.source_combo.addItem("Auto — единственный активный поток", "auto")
        self.source_combo.addItem("PC — game.exe", "pc")
        self.source_combo.addItem("LDPlayer", "ldplayer")
        sources.addWidget(self.source_combo)
        sources.addWidget(QLabel("Npcap-интерфейс:"))
        self.interface_combo = QComboBox()
        self.interface_combo.addItem("Автоматически по IP игры", "auto")
        self.source_combo.currentIndexChanged.connect(self._source_changed)
        sources.addWidget(self.interface_combo)
        self.refresh_interfaces_button = QPushButton("Обновить интерфейсы")
        self.refresh_interfaces_button.clicked.connect(self.refresh_interfaces)
        sources.addWidget(self.refresh_interfaces_button)
        board_layout.addLayout(sources)
        actions = QHBoxLayout()
        self.sniff_button = QPushButton("Запустить постоянное прослушивание")
        self.sniff_button.clicked.connect(self.start_sniffer)
        self.stop_sniff_button = QPushButton("Остановить")
        self.stop_sniff_button.setEnabled(False)
        self.stop_sniff_button.clicked.connect(self.stop_sniffer)
        self.reset_button = QPushButton("Сбросить данные")
        self.reset_button.setToolTip("Удаляет старый снимок Tetromino и локальный кеш поля; игру не сбрасывает")
        self.reset_button.clicked.connect(self.reset_state)
        for button in (self.sniff_button, self.stop_sniff_button, self.reset_button):
            actions.addWidget(button)
        board_layout.addLayout(actions)
        self.capture_status = QLabel("Ожидание событий Tetromino Master")
        self.capture_status.setWordWrap(True)
        board_layout.addWidget(self.capture_status)
        self.listener_metrics = QLabel("Пакеты: 0; игровые события: 0")
        board_layout.addWidget(self.listener_metrics)
        self.listener_health = QLabel("Decoder: ожидание потока")
        self.listener_health.setWordWrap(True)
        board_layout.addWidget(self.listener_health)
        self.adapter_status = QLabel("Адаптер ещё не выбран")
        self.adapter_status.setWordWrap(True)
        board_layout.addWidget(self.adapter_status)
        axes = QHBoxLayout()
        axes.addWidget(QLabel("Оси blockMap:"))
        self.axis_combo = QComboBox()
        self.axis_combo.addItem("XY: первый компонент = X/column", "xy")
        self.axis_combo.addItem("RC: первый компонент = row", "rc")
        self.axis_combo.setCurrentIndex(1)
        self.axis_combo.currentIndexChanged.connect(self.apply_axis)
        axes.addWidget(self.axis_combo)
        axes.addStretch(1)
        board_layout.addLayout(axes)
        self.board_view = BlockudokuBoardView()
        board_layout.addWidget(self.board_view, stretch=1)
        self.solve_button = QPushButton("Рассчитать размещение текущих фигур")
        self.solve_button.clicked.connect(self.solve_puzzle)
        board_layout.addWidget(self.solve_button)
        self.auto_solve = QCheckBox("Авторасчёт при актуальном поле и новых событиях")
        self.auto_solve.setChecked(True)
        board_layout.addWidget(self.auto_solve)
        self.state.track_recommendations = False
        self.plan_status = QLabel("Решение ещё не рассчитано")
        self.plan_status.setWordWrap(True)
        board_layout.addWidget(self.plan_status)
        self.current_step = QLabel("Ожидание данных для подсказки")
        self.current_step.setWordWrap(True)
        self.current_step.setStyleSheet("font-size: 15px; font-weight: 700; color: #7ae0a8;")
        board_layout.addWidget(self.current_step)
        self.json_tab = QWidget()
        json_layout = QVBoxLayout(self.json_tab)
        json_layout.addWidget(QLabel("Текущее очищенное поле и снимок слотов"))
        self.board_input = QPlainTextEdit()
        self.board_input.setReadOnly(True)
        json_layout.addWidget(self.board_input)
        self.pieces_input = QPlainTextEdit()
        self.pieces_input.setReadOnly(True)
        self.pieces_input.setMaximumHeight(120)
        json_layout.addWidget(self.pieces_input)
        self.output = QPlainTextEdit()
        self.output.setReadOnly(True)
        json_layout.addWidget(self.output)
        json_layout.addWidget(QLabel("Очищенная диагностика сетевых карт (без payload и адресов)"))
        self.capture_diagnostics = QPlainTextEdit()
        self.capture_diagnostics.setReadOnly(True)
        json_layout.addWidget(self.capture_diagnostics)
        self.tabs.addTab(self.board_tab, "Доска")
        self.tabs.addTab(self.json_tab, "JSON / Диагностика")
        self.setCentralWidget(central)

        self.capture_controller = BlockudokuCaptureController(self)
        self.capture_controller.status_changed.connect(self.capture_status.setText)
        self.capture_controller.running_changed.connect(self._capture_running_changed)
        self.capture_controller.state_ready.connect(self._capture_state_ready)
        self.capture_controller.metrics_changed.connect(self._capture_metrics_changed)
        self.capture_controller.diagnostics_changed.connect(self._capture_diagnostics_changed)
        self.capture_controller.schema_changed.connect(self._capture_schema_changed)
        self.capture_controller.failed.connect(self._capture_failed)
        self.listener_timer = QTimer(self)
        self.listener_timer.setInterval(2000)
        self.listener_timer.timeout.connect(self._refresh_listener)
        self._autosolve_timer = QTimer(self)
        self._autosolve_timer.setSingleShot(True)
        self._autosolve_timer.timeout.connect(self._run_pending_autosolve)
        self._decoder_stats: dict[str, int] = {}
        self._field_schema: list[dict[str, Any]] = []
        self._event_trace: list[dict[str, Any]] = []
        self._diagnostics_timer = QTimer(self)
        self._diagnostics_timer.setSingleShot(True)
        self._diagnostics_timer.setInterval(500)
        self._diagnostics_timer.timeout.connect(self._save_diagnostics)
        self.refresh_interfaces()
        self._render_state()

    @property
    def puzzle(self) -> BlockudokuPuzzle:
        """Выход: текущий визуальный снимок, который solver не может перезаписать."""
        return self.state.puzzle

    @staticmethod
    def _capture_path() -> Path:
        """Выход: путь только к последнему очищенному состоянию Tetromino."""
        return Path(__file__).resolve().parents[2] / "captures" / "blockudoku_latest.json"

    @staticmethod
    def _diagnostics_path() -> Path:
        """Выход: путь только к обезличенной структуре карт и числовым счётчикам."""
        return Path(__file__).resolve().parents[2] / "captures" / "tetromino_capture_diagnostics.json"

    @staticmethod
    def _write_json(path: Path, payload: Any) -> None:
        """Вход: локальный путь/JSON; выход: атомарная запись с уборкой временного файла."""
        path.parent.mkdir(parents=True, exist_ok=True)
        temporary: Path | None = None
        try:
            with tempfile.NamedTemporaryFile("w", encoding="utf-8", dir=path.parent,
                                             suffix=".tmp", delete=False) as stream:
                temporary = Path(stream.name)
                json.dump(payload, stream, ensure_ascii=False, indent=2)
                stream.write("\n")
            temporary.replace(path)
        finally:
            if temporary is not None:
                temporary.unlink(missing_ok=True)

    def _source_changed(self, _index: int = 0) -> None:
        """Вход: выбор источника; выход: физический NAT-интерфейс по умолчанию."""
        self.interface_combo.setCurrentIndex(0)
        if hasattr(self, "capture_controller"):
            self.reset_state(clear_saved=False, restart=False)

    def refresh_interfaces(self, _checked: bool = False) -> None:
        """Обновляет локальные адаптеры Win32; TShark, capture и сетевые запросы не запускаются."""
        if self.listen_requested:
            return
        selected = self.interface_combo.currentData()
        try:
            adapters = list_capture_adapters()
        except (OSError, ValueError):
            self.adapter_status.setText("Не удалось прочитать локальные адаптеры Windows")
            return
        self.interface_combo.clear()
        self.interface_combo.addItem("Автоматически по IP игры", "auto")
        for adapter in adapters:
            self.interface_combo.addItem(f"{adapter.name} — {adapter.description}", adapter.interface_id)
        index = self.interface_combo.findData(selected)
        self.interface_combo.setCurrentIndex(max(0, index))
        self.adapter_status.setText(f"Найдены актуальные адаптеры: {len(adapters)}")

    def _selected_adapter(self, local_ip: str) -> CaptureAdapter:
        """Вход: локальный IP игрового процесса; выход: существующий соответствующий адаптер."""
        selected = self.interface_combo.currentData()
        return select_capture_adapter(
            list_capture_adapters(), local_ip,
            selected_interface=None if selected == "auto" else str(selected),
        )

    def reset_state(self, _checked: bool = False, *, clear_saved: bool = True, restart: bool = True) -> None:
        """Сбрасывает свои данные/поиск; при необходимости перечитывает уже разрешённый поток."""
        was_listening = self.listen_requested and restart
        self.stop_sniffer()
        self.state.reset()
        self._invalidate_search()
        self._render_state()
        self._diagnostics_timer.stop()
        self._decoder_stats = {}
        self._field_schema = []
        self._event_trace = []
        self.capture_diagnostics.clear()
        self.listener_health.setText("Decoder: данные сброшены")
        deletion_failed = False
        if clear_saved:
            for path in (self._capture_path(), self._diagnostics_path()):
                try:
                    path.unlink(missing_ok=True)
                except OSError:
                    deletion_failed = True
        self.capture_status.setText(
            "Данные сброшены; один из файлов кеша удалить не удалось."
            if deletion_failed else "Данные сброшены. Ожидание нового поля и фигур из трафика."
        )
        if was_listening:
            self.listen_requested = True
            self.source_combo.setEnabled(False)
            self.interface_combo.setEnabled(False)
            self.refresh_interfaces_button.setEnabled(False)
            self.listener_timer.start()
            self._capture_running_changed(False)

    def _capture_metrics_changed(self, packets: int, events: int) -> None:
        """Вход: счётчики; выход: диагностика без содержимого пакетов."""
        connection = self.capture_controller.current_connection
        owner = "нет потока" if connection is None else f"{connection.source}/{connection.process_name}"
        self.listener_metrics.setText(f"Источник: {owner}; пакеты: {packets}; игровые события: {events}")
        if packets >= 10 and events == 0:
            if self._decoder_stats.get("blocked_flows", 0) == 0:
                self.capture_status.setText("Трафик принимается; ожидание полного JSON-события Tetromino")

    def _capture_diagnostics_changed(self, stats: object) -> None:
        """Показывает причину ожидания decoder только числовыми счётчиками."""
        if not isinstance(stats, dict) or any(type(value) is not int for value in stats.values()):
            return
        self._decoder_stats = dict(stats)
        self.listener_health.setText(
            f"JSON: {stats.get('json_frames', 0)}; состояния: {stats.get('game_events', 0)}; "
            f"отклонено: {stats.get('rejected_states', 0)}; заблокировано: {stats.get('blocked_flows', 0)}; "
            f"TCP-пропуски: {stats.get('waiting_gap', 0)}; ожидание начала: {stats.get('waiting_prefix', 0)}; "
            f"буфер: {stats.get('buffered_bytes', 0)} байт"
        )
        if stats.get("resync_events", 0):
            self.listener_health.setText(
                self.listener_health.text()
                + f"; восстановлений JSON: {stats.get('resync_events', 0)}"
            )
        if stats.get("blocked_flows", 0):
            reason = "неверная граница JSON"
            if stats.get("block_prefix_limit", 0):
                reason = "превышен лимит бинарного префикса"
            elif stats.get("block_overlap_conflict", 0):
                reason = "конфликт повторных TCP-байтов"
            elif stats.get("block_stream_limit", 0):
                reason = "превышен лимит потока или есть большой TCP-пропуск"
            self.capture_status.setText(f"Поток decoder заблокирован: {reason}. Нажмите «Сбросить данные».")
        elif stats.get("rejected_board_values", 0):
            self.capture_status.setText("Сетевое поле отклонено: неизвестный формат значений blockMap. Типы сохранены в диагностике.")
        elif stats.get("rejected_board_coordinates", 0):
            self.capture_status.setText("Сетевое поле отклонено: неподдерживаемые координаты blockMap. Структура сохранена в диагностике.")
        self._update_diagnostic_view()

    def _capture_schema_changed(self, schema: object) -> None:
        """Вход: структура карт, подготовленная decoder; payload к этому слоту не передаётся."""
        if not isinstance(schema, list):
            return
        self._field_schema = list(schema)
        self._update_diagnostic_view()

    def _update_diagnostic_view(self) -> None:
        """Обновляет диагностический JSON в памяти и ограничивает частоту дисковых записей."""
        payload = {"build": TETROMINO_BUILD, "decoder": self._decoder_stats, "game_fields": self._field_schema}
        payload["event_trace"] = self._event_trace
        self.capture_diagnostics.setPlainText(json.dumps(payload, ensure_ascii=False, indent=2))
        if not self._diagnostics_timer.isActive():
            self._diagnostics_timer.start()

    def _save_diagnostics(self) -> None:
        """Сохраняет только очищенную структуру и счётчики, не более двух раз в секунду."""
        try:
            self._write_json(self._diagnostics_path(), {
                "build": TETROMINO_BUILD, "observed_at": datetime.now(timezone.utc).isoformat(),
                "decoder": self._decoder_stats, "game_fields": self._field_schema,
                "event_trace": self._event_trace,
            })
        except OSError:
            pass

    def start_sniffer(self) -> None:
        """После пользовательского согласия запускает поиск одного разрешённого TCP-потока."""
        try:
            connection = find_game_connection(str(self.source_combo.currentData()))
            adapter = self._selected_adapter(connection.local_ip)
        except (OSError, ValueError) as exc:
            self.capture_status.setText(str(exc))
            return
        answer = QMessageBox.question(
            self, "Постоянное пассивное прослушивание",
            f"Источник: {self.source_combo.currentText()}. Интерфейс: {adapter.name}.\n"
            f"{adapter.interface_id}\n\n"
            "Читается один exact TCP-поток на порт 8013. При reconnect заменяется только его tuple. "
            "В Auto адаптер повторно определяется по локальному IP игры. "
            "PCAP и полный payload не сохраняются. Программа не управляет игрой и не отправляет пакеты. "
            "Остановка — кнопкой или закрытием окна.",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No, QMessageBox.StandardButton.No,
        )
        if answer != QMessageBox.StandardButton.Yes:
            return
        self.listen_requested = True
        self.source_combo.setEnabled(False)
        self.interface_combo.setEnabled(False)
        self.refresh_interfaces_button.setEnabled(False)
        self.listener_timer.start()
        self._capture_running_changed(False)
        self._refresh_listener()

    def stop_sniffer(self) -> None:
        """Останавливает только управляемое дерево захвата и reconnect-таймер."""
        self.listen_requested = False
        self.listener_timer.stop()
        self.capture_controller.stop()
        self.source_combo.setEnabled(True)
        self.interface_combo.setEnabled(True)
        self.refresh_interfaces_button.setEnabled(True)
        self._capture_running_changed(False)

    def _refresh_listener(self) -> None:
        """Следит за одним allowlisted соединением; неоднозначность не расширяет BPF."""
        if not self.listen_requested or self._closing:
            return
        try:
            connection = find_game_connection(str(self.source_combo.currentData()))
            adapter = self._selected_adapter(connection.local_ip)
        except (OSError, ValueError) as exc:
            if self.capture_controller.running:
                self.capture_controller.stop()
            self.capture_status.setText(f"Ожидание потока: {exc}")
            return
        interface = adapter.interface_id
        key = (
            connection.source, connection.process_id, connection.local_ip,
            connection.local_port, connection.remote_ip, connection.remote_port, interface,
        )
        if self._active_connection_key is not None and self._active_connection_key != key:
            self._reset_for_new_connection(connection)
        self._active_connection_key = key
        self.adapter_status.setText(f"Используется: {adapter.name} — {adapter.description}")
        if self.capture_controller.running:
            if (self.capture_controller.current_connection != connection
                    or self.capture_controller.current_interface != interface):
                self.capture_controller.stop()
            return
        self.capture_controller.start(connection, interface)

    def _reset_for_new_connection(self, connection: GameConnection) -> None:
        """Не допускает смешивания поля/фигур двух TCP-сессий при reconnect."""
        self.state.reset()
        self._invalidate_search()
        self._render_state()
        for path in (self._capture_path(),):
            try:
                path.unlink(missing_ok=True)
            except OSError:
                pass
        self.capture_status.setText(
            f"Новое соединение {connection.source}/{connection.process_name}; ожидание нового поля и фигур."
        )

    def _capture_running_changed(self, running: bool) -> None:
        """Вход: состояние процесса; выход: кнопки и безопасный перезапуск при reconnect."""
        self.sniff_button.setEnabled(not self.listen_requested)
        self.stop_sniff_button.setEnabled(self.listen_requested)
        if self.listen_requested and not running and not self._closing:
            QTimer.singleShot(250, self._refresh_listener)

    def _capture_failed(self, message: str) -> None:
        """Вход: очищенная ошибка; выход: остановленный listener и уведомление пользователя."""
        self.stop_sniffer()
        self.capture_status.setText(f"Ошибка capture: {message}")
        QMessageBox.warning(self, "Tetromino Master capture", message)

    @Slot(object)
    def _capture_state_ready(self, event: object) -> None:
        """Применяет серверное событие немедленно; не ждёт хода, таймера или solver."""
        if self._closing:
            return
        previous_input = self.state.input_key
        try:
            if not isinstance(event, dict):
                raise ValueError("Некорректное событие Tetromino")
            if not self.state.apply_event(event):
                return
        except (ValueError, TypeError, KeyError) as exc:
            self.capture_status.setText(f"Событие отклонено: {exc}")
            return
        self._event_trace.append({
            "revision": self.state.revision,
            "kind": event.get("kind"),
            "board_current": bool(event.get("board_current")),
            "pieces_current": bool(event.get("pieces_current")),
            "slots": [piece.get("slot") for piece in event.get("pieces", []) if isinstance(piece, dict)],
            "shape_ids": [piece.get("shape_id") for piece in event.get("pieces", []) if isinstance(piece, dict)],
            "passScore": event.get("passScore"),
            "validation_issues": list(event.get("validation_issues", [])),
        })
        del self._event_trace[:-32]
        input_changed = self.state.input_key != previous_input
        if input_changed:
            self._invalidate_search()
        self._render_state(preserve_result=not input_changed)
        try:
            self._write_json(self._capture_path(), self.state.snapshot())
        except OSError:
            self.capture_status.setText("Событие показано, но его не удалось сохранить на диск")
        if input_changed or (self.search_worker is None and self.result is None):
            self._schedule_autosolve()

    def apply_axis(self, _index: int = 0) -> None:
        """Меняет интерпретацию сетевых осей и отменяет подсказку предыдущей версии."""
        self.state.set_axis(str(self.axis_combo.currentData()))
        self._invalidate_search()
        self._render_state()
        self._schedule_autosolve()

    def _render_state(self, *, preserve_result: bool = False) -> None:
        """Перерисовывает только актуальное сетевое поле и текущий снимок слотов."""
        puzzle = self.state.puzzle
        self.board_view.set_puzzle(puzzle.board, puzzle.pieces, slots=puzzle.slots)
        self.board_input.setPlainText("\n".join(" ".join(map(str, row)) for row in puzzle.board.rows))
        self.pieces_input.setPlainText(json.dumps(self.state.snapshot()["pieces"], ensure_ascii=False, indent=2))
        self.solve_button.setEnabled(self.state.can_solve and self.search_worker is None)
        if self.state.validation_issues:
            message = f"Неподдерживаемый компонент снимка: {', '.join(self.state.validation_issues)}. Корректные компоненты уже показаны."
        elif self.state.board is None:
            message = "Фигуры обновляются по событиям. Данные поля ещё не получены."
        elif not self.state.board_current:
            message = "Ожидание актуального server blockMap; фигуры показаны, расчёт заблокирован."
        elif not self.state.pieces_seen:
            message = "Поле обновлено; ожидается текущий снимок фигур. Сохранённые фигуры ещё не актуальны."
        elif self.state.unknown_shape_ids:
            message = f"Неизвестные фигуры: {list(self.state.unknown_shape_ids)}; расчёт недоступен."
        elif not puzzle.pieces:
            message = "Поле обновлено; текущие слоты пусты. Ожидание новой выдачи фигур."
        else:
            message = "Поле и фигуры актуальны; размещение можно рассчитывать."
        self.capture_status.setText(
            f"Версия #{self.state.revision}; слоты={list(puzzle.slots)}; "
            f"shape IDs={list(puzzle.shape_ids)}; {message}"
        )
        if preserve_result and self.result is not None:
            self._display_result(self.result)
        elif preserve_result and self.search_worker is not None:
            self.plan_status.setText("Расчёт продолжается: поле и фигуры не изменились.")
        else:
            self.plan_status.setText(message)
            self.current_step.setText("Подсказка обновится после расчёта текущей версии")

    def _invalidate_search(self) -> None:
        """Убирает старую подсказку и отменяет worker, не изменяя реальные фигуры/поле."""
        self.result = None
        self._search_revision += 1
        self.pending_autosolve = False
        self._autosolve_timer.stop()
        self.output.clear()
        self.board_view.set_plan(())
        if self.search_worker is not None:
            self.search_worker.requestInterruption()

    def _schedule_autosolve(self) -> None:
        """Планирует расчёт последней версии; новые события не ждут завершения worker."""
        if self._closing or not self.auto_solve.isChecked() or not self.state.can_solve:
            return
        self.pending_autosolve = True
        self._autosolve_timer.start(0)

    def _run_pending_autosolve(self) -> None:
        """Запускает один расчёт после завершения старого; выход: worker последней версии."""
        if self.pending_autosolve and self.search_worker is None:
            self.solve_puzzle()

    def solve_puzzle(self) -> None:
        """Запускает расчёт актуального снимка без ручной кнопки подтверждения хода."""
        if self._closing or not self.state.can_solve:
            return
        if self.search_worker is not None:
            self.pending_autosolve = True
            self.search_worker.requestInterruption()
            return
        self.pending_autosolve = False
        self.solve_button.setEnabled(False)
        self.plan_status.setText("Расчёт текущей версии; новые события продолжают отображаться.")
        worker = BlockudokuSearchWorker(self.state.puzzle, self._search_revision, self)
        self.search_worker = worker
        worker.result_ready.connect(self._search_result)
        worker.failed.connect(self._search_failed)
        worker.finished.connect(self._search_finished)
        worker.start()

    @Slot(int, object)
    def _search_result(self, revision: int, result: SolveResult) -> None:
        """Принимает подсказку только текущей версии; solver не восстанавливает старые слоты."""
        if self._closing or revision != self._search_revision or not self.state.can_solve:
            return
        self.state.set_recommendation(result, self.state.revision)
        self.result = result
        self._display_result(result)

    def _display_result(self, result: SolveResult) -> None:
        """Показывает готовый результат для неизменных входов, не меняя поле или слоты."""
        self.output.setPlainText(json.dumps(result_to_dict(result), ensure_ascii=False, indent=2))
        self.board_view.set_plan(result.moves)
        self.plan_status.setText(
            f"Состояние #{self.state.revision}; размещено: {len(result.moves)}/{len(self.puzzle.pieces)}; "
            f"очищено: {result.cleared_cells}; termination={result.termination}"
        )
        if not result.moves:
            self.current_step.setText("Допустимое размещение не найдено")
            return
        move = result.moves[0]
        slot = self.puzzle.slots[move.piece_index]
        shape = self.puzzle.shape_ids[move.piece_index]
        self.current_step.setText(
            f"Подсказка: shape={shape}, слот {slot}, row={move.row}, column={move.column}. "
            "Новые слоты принимаются по событиям; модель поля предполагает выполнение этой подсказки."
        )

    @Slot(int, str)
    def _search_failed(self, revision: int, message: str) -> None:
        """Показывает ошибку только актуального расчёта, без изменения состояния игры."""
        if revision == self._search_revision:
            self.plan_status.setText(message)

    @Slot()
    def _search_finished(self) -> None:
        """Освобождает именно завершившийся worker и запускает последнюю ожидающую версию."""
        worker = self.sender()
        if worker is not self.search_worker:
            return
        self.search_worker = None
        worker.deleteLater()
        self.solve_button.setEnabled(self.state.can_solve)
        if self.pending_autosolve and not self._closing:
            self._autosolve_timer.start(0)

    def closeEvent(self, event: QCloseEvent) -> None:
        """Останавливает свои timers, поиск и дерево capture перед закрытием окна."""
        self._closing = True
        self.listen_requested = False
        self.listener_timer.stop()
        if self._diagnostics_timer.isActive():
            self._diagnostics_timer.stop()
            self._save_diagnostics()
        self._invalidate_search()
        if not self.capture_controller.shutdown():
            self._closing = False
            event.ignore()
            self.capture_status.setText("Не удалось подтвердить остановку capture; повторите закрытие")
            return
        if self.search_worker is not None and not self.search_worker.wait(12000):
            self._closing = False
            event.ignore()
            self.plan_status.setText("Ожидание остановки worker; повторите закрытие")
            return
        super().closeEvent(event)
