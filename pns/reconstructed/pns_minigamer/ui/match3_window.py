from __future__ import annotations

import json

from PySide6.QtCore import QIODevice, QSaveFile
from PySide6.QtWidgets import (
    QCheckBox, QComboBox, QFileDialog, QHBoxLayout, QLabel, QMainWindow,
    QMessageBox, QPlainTextEdit, QPushButton, QTabWidget, QVBoxLayout, QWidget,
)

from ..core.match3 import parse_match3_payload, solve_match3
from ..core.chief_collector import CollectorState, parse_collector_payload
from ..core.match3_capture import CollectorReducerOutcome, extract_match3_server_events
from ..core.tetromino_adapters import list_capture_adapters
from ..core.tetromino_listener import find_game_connection
from .match3_capture_controller import Match3CaptureController
from .match3_search_worker import Match3SearchWorker
from .collector_board import CollectorBoard, CollectorHud


DEFAULT_INPUT = {
    "board": [
        [1, 2, 1, 4, 5],
        [3, 1, 4, 5, 2],
        [2, 3, 5, 1, 4],
        [4, 5, 2, 3, 1],
        [5, 4, 3, 2, 5],
    ]
}


class Match3Window(QMainWindow):
    def __init__(self, parent=None, *, title_id: str = "puzzles_survival") -> None:
        super().__init__(parent)
        if title_id not in ("puzzles_survival", "puzzles_conquest", "ant_legion"):
            raise ValueError("Неизвестный профиль игры")
        self.title_id = title_id
        self.remote_port = 8085 if title_id == "puzzles_conquest" else 8013
        self.squares = title_id != "puzzles_conquest"
        self.snapshot: CollectorState | None = None
        self.result = None
        self.search_worker: Match3SearchWorker | None = None
        self._revision = 0
        self._current = False
        self._search_pending = False
        self._closing = False
        self.setWindowTitle("Главный Коллекционер — помощник")
        self.resize(680, 850)
        self.setStyleSheet("""
            QWidget {background:#11231a;color:#e4eee7;font-family:'Segoe UI';font-size:13px}
            QTabWidget::pane {border:0}
            QTabBar::tab {background:#1c3227;padding:6px 16px;color:#9fb7a8}
            QTabBar::tab:selected {color:#87e6b5;background:#294333}
            QPushButton {background:#2d6f49;border:1px solid #40875a;border-radius:6px;padding:7px 12px}
            QPushButton:disabled {background:#26382d;color:#7e9385;border-color:#374d3d}
            QPushButton:hover {background:#368958}
            QComboBox,QPlainTextEdit {background:#1b3025;border:1px solid #3a5443;border-radius:5px;padding:5px}
        """)
        central = QWidget()
        layout = QVBoxLayout(central)
        tabs = QTabWidget()
        assistant = QWidget()
        live = QVBoxLayout(assistant)
        live.setContentsMargins(4, 0, 4, 4)
        live.setSpacing(6)
        self.hud = CollectorHud()
        live.addWidget(self.hud)
        self.header = QLabel()
        self.header.hide()
        self.board_view = CollectorBoard()
        live.addWidget(self.board_view, 1)
        self.current_step = QLabel("Ожидание полного поля…")
        self.current_step.setMinimumHeight(42)
        self.current_step.setWordWrap(True)
        self.current_step.setStyleSheet("color:#bce9ce;padding:6px;font-size:14px")
        live.addWidget(self.current_step)
        actions = QHBoxLayout()
        self.auto_solve = QCheckBox("Автоподсказка")
        self.auto_solve.setChecked(True)
        self.auto_solve.toggled.connect(self._auto_changed)
        actions.addWidget(self.auto_solve)
        self.solve_button = QPushButton("Рассчитать")
        self.solve_button.clicked.connect(self.solve_live)
        actions.addWidget(self.solve_button)
        self.capture_start = QPushButton("Слушать поток")
        self.capture_start.clicked.connect(self.start_capture)
        actions.addWidget(self.capture_start)
        self.capture_stop = QPushButton("Стоп")
        self.capture_stop.setEnabled(False)
        self.capture_stop.clicked.connect(self.stop_capture)
        actions.addWidget(self.capture_stop)
        self.settings_toggle = QCheckBox("Настройки")
        actions.addWidget(self.settings_toggle)
        live.addLayout(actions)
        self.capture_status = QLabel("Прослушивание не запущено")
        self.capture_status.setWordWrap(True)
        self.capture_status.setStyleSheet("color:#91ad9b;font-size:12px")
        live.addWidget(self.capture_status)
        self.settings_panel = QWidget()
        settings = QVBoxLayout(self.settings_panel)
        settings.setContentsMargins(0, 0, 0, 0)
        controls = QHBoxLayout()
        self.source_combo = QComboBox()
        for name, value in (("Auto", "auto"), ("PC — game.exe", "pc"), ("LDPlayer", "ldplayer")):
            self.source_combo.addItem(name, value)
        controls.addWidget(self.source_combo)
        self.interface_combo = QComboBox()
        self.interface_combo.addItem("Интерфейс: автоматически", "auto")
        try:
            for adapter in list_capture_adapters():
                self.interface_combo.addItem(f"{adapter.name} — {', '.join(adapter.ipv4_addresses)}",
                                             adapter.interface_id)
        except (ValueError, OSError):
            pass
        controls.addWidget(self.interface_combo, 1)
        settings.addLayout(controls)
        settings.addWidget(QLabel("Граната из квадрата 2×2: " + ("включена" if self.squares else "выключена")))
        note = QLabel("Выполните ход вручную. Оценка эвристическая; неизвестное пополнение может вызвать дополнительные каскады.")
        note.setWordWrap(True)
        settings.addWidget(note)
        self.traffic_status = QLabel("Сервер: 0 · Клиент: 0 · Полей: 0 · Обновлений: 0")
        settings.addWidget(self.traffic_status)
        self.trace_status = QLabel("Разбор ходов: 0 · Записывается после запуска этой версии, до 16 ходов.")
        self.trace_status.setWordWrap(True)
        settings.addWidget(self.trace_status)
        self.export_trace_button = QPushButton("Сохранить разбор ходов…")
        self.export_trace_button.clicked.connect(self.export_capture_report)
        settings.addWidget(self.export_trace_button)
        self.diagnostics = QPlainTextEdit()
        self.diagnostics.setReadOnly(True)
        self.diagnostics.setMaximumHeight(90)
        settings.addWidget(self.diagnostics)
        live.addWidget(self.settings_panel)
        self.settings_panel.hide()
        self.settings_toggle.toggled.connect(self.settings_panel.setVisible)
        tabs.addTab(assistant, "Помощник")
        offline = QWidget()
        offline_layout = QVBoxLayout(offline)
        offline_layout.addWidget(QLabel("JSON: игровое поле elems/shapes или классическое поле board"))
        self.input = QPlainTextEdit(json.dumps(DEFAULT_INPUT, ensure_ascii=False, indent=2))
        offline_layout.addWidget(self.input)
        button = QPushButton("Найти лучший ход")
        button.clicked.connect(self.solve_puzzle)
        offline_layout.addWidget(button)
        self.output = QPlainTextEdit()
        self.output.setReadOnly(True)
        offline_layout.addWidget(self.output)
        tabs.addTab(offline, "JSON")
        layout.addWidget(tabs)
        self.setCentralWidget(central)
        self.capture_controller = Match3CaptureController(self)
        self.capture_controller.status_changed.connect(self.capture_status.setText)
        self.capture_controller.failed.connect(self._capture_failed)
        self.capture_controller.running_changed.connect(self._running_changed)
        self.capture_controller.reducer_outcome_ready.connect(self._capture_outcome)
        self.capture_controller.traffic_changed.connect(self._traffic_changed)
        self.solve_button.setEnabled(False)

    def solve_puzzle(self) -> None:
        try:
            payload = json.loads(self.input.toPlainText())
            if self.capture_controller.running:
                raise ValueError("Остановите прослушивание перед загрузкой JSON")
            if isinstance(payload, dict) and "board" in payload:
                board = parse_match3_payload(payload)
                self.output.setPlainText(json.dumps(solve_match3(board).to_dict(), ensure_ascii=False, indent=2))
            else:
                events = extract_match3_server_events(payload)
                if len(events) != 1 or events[0].kind != "snapshot":
                    raise ValueError("JSON должен содержать полное поле elems/shapes")
                state = parse_collector_payload(events[0].data)
                self._set_snapshot(state)
                self.output.setPlainText(json.dumps(state.to_dict(), ensure_ascii=False, indent=2))
                self.solve_live()
        except (ValueError, TypeError, RecursionError, KeyError):
            QMessageBox.warning(self, "Некорректный ввод", "Не удалось прочитать полное игровое поле JSON")

    def _set_snapshot(self, state: CollectorState) -> None:
        self._revision += 1
        self.snapshot = state
        self._current = True
        self.result = None
        self.header.setText(f"Ходы: {state.count}/{state.max_count} · Осталось: {max(0, state.max_count - state.count)}")
        self.hud.set_board(state)
        self.board_view.set_board(state)
        self.solve_button.setEnabled(True)

    def _invalidate(self, message: str) -> None:
        self._revision += 1
        self._current = False
        self._search_pending = False
        self.result = None
        if self.search_worker is not None:
            self.search_worker.requestInterruption()
        self.board_view.set_board(self.snapshot)
        self.current_step.setText(message)
        self.solve_button.setEnabled(False)

    def _capture_outcome(self, outcome: CollectorReducerOutcome) -> None:
        if outcome.status in ("snapshot_applied", "move_applied") and outcome.snapshot is not None:
            self._set_snapshot(outcome.snapshot)
            if self.auto_solve.isChecked():
                self.solve_live()
            else:
                self.current_step.setText("Поле обновлено. Нажмите «Рассчитать ход».")
        elif not outcome.current:
            self._invalidate(outcome.message or "Ожидание полного поля…")

    def solve_live(self) -> None:
        if self.snapshot is None or not self._current or self._closing:
            return
        if self.search_worker is not None and self.search_worker.isRunning():
            self._search_pending = True
            self.search_worker.requestInterruption()
            return
        self._search_pending = False
        self.current_step.setText("Расчёт подсказки…")
        worker = Match3SearchWorker(self.snapshot, revision=self._revision, squares=self.squares, parent=self)
        if self.search_worker is not None:
            self.search_worker.deleteLater()
        self.search_worker = worker
        worker.result_ready.connect(self._search_result)
        worker.failed.connect(self._search_failed)
        worker.finished.connect(self._search_finished)
        worker.start()

    def _search_finished(self) -> None:
        if self._search_pending and not self._closing:
            self.solve_live()

    def _search_result(self, revision: int, result) -> None:
        if revision != self._revision or not self._current or self._closing:
            return
        self.result = result
        self.board_view.set_board(self.snapshot, result.swap)
        if result.swap is None:
            self.current_step.setText("Допустимых ходов не найдено или ходы закончились")
            return
        first, second = result.swap
        def cell(pos):
            return f"строка {pos[0] + 1} сверху, столбец {pos[1] + 1} слева"
        text = f"Нажмите: {cell(first)}" if first == second else f"Обмен: {cell(first)} ↔ {cell(second)}"
        extra = " Новая граната: клетка появления оценочная." if result.created_specials else ""
        self.current_step.setText(f"{text}. Оценка: {result.score}; убрано: {result.cleared_cells}.{extra}")

    def _search_failed(self, revision: int, message: str) -> None:
        if revision == self._revision and self._current and not self._closing:
            self.result = None
            self.board_view.set_board(self.snapshot)
            self.current_step.setText(message)

    def _auto_changed(self, checked: bool) -> None:
        if checked:
            self.solve_live()

    def start_capture(self) -> None:
        try:
            connection = find_game_connection(str(self.source_combo.currentData()), remote_port=self.remote_port)
            interface = str(self.interface_combo.currentData())
            self._invalidate("Ожидание полного поля…")
            self.capture_controller.start(connection, None if interface == "auto" else interface)
        except (OSError, ValueError) as exc:
            self._capture_failed(str(exc))

    def stop_capture(self) -> None:
        self.capture_controller.stop()
        self._invalidate("Прослушивание остановлено")

    def export_capture_report(self) -> None:
        report = self.capture_controller.capture_report()
        if report["snapshot"] is None:
            QMessageBox.information(self, "Разбор ходов", "Сначала получите полное игровое поле.")
            return
        path, _ = QFileDialog.getSaveFileName(self, "Сохранить разбор ходов",
                                             "chief-collector-moves.json", "JSON (*.json)")
        if not path:
            return
        data = json.dumps(report, ensure_ascii=False, indent=2).encode("utf-8")
        output = QSaveFile(path)
        if not output.open(QIODevice.OpenModeFlag.WriteOnly):
            QMessageBox.warning(self, "Разбор ходов", "Не удалось открыть файл для записи.")
            return
        if output.write(data) != len(data):
            output.cancelWriting()
            QMessageBox.warning(self, "Разбор ходов", "Не удалось сохранить разбор ходов.")
            return
        if not output.commit():
            QMessageBox.warning(self, "Разбор ходов", "Не удалось сохранить разбор ходов.")

    def _capture_failed(self, message: str) -> None:
        self.capture_status.setText(message)
        self._invalidate(message)

    def _running_changed(self, running: bool) -> None:
        self.capture_start.setEnabled(not running)
        self.capture_stop.setEnabled(running)
        self.source_combo.setEnabled(not running)
        self.interface_combo.setEnabled(not running)

    def _traffic_changed(self, data: dict) -> None:
        self.traffic_status.setText(f"Сервер: {data['server_records']} · Клиент: {data['client_records']} · "
                                    f"Полей: {data['full_snapshots']} · Обновлений: {data['move_confirmations']}")
        self.trace_status.setText(f"Разбор ходов: {data.get('recorded_moves', 0)} · "
                                 f"Не сохранено из-за лимита: {data.get('dropped_moves', 0)}. "
                                 "Журнал начинается после запуска этой версии.")
        lines = list(data.get("server_shape", ()))
        issue = data.get("stream_issue")
        if issue:
            lines.insert(0, "Диагностика: " + {
                "board_schema": "неизвестная структура поля",
                "action_schema": "неизвестная структура хода",
            }.get(issue, issue))
        self.diagnostics.setPlainText("\n".join(lines))

    def closeEvent(self, event) -> None:
        self._closing = True
        self._search_pending = False
        if self.search_worker is not None and self.search_worker.isRunning():
            self.search_worker.requestInterruption()
            if not self.search_worker.wait(3000):
                self._closing = False
                event.ignore()
                return
        if not self.capture_controller.shutdown():
            self._closing = False
            event.ignore()
            return
        super().closeEvent(event)
