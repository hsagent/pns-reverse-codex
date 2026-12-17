from __future__ import annotations

from collections import deque
from dataclasses import dataclass, replace
import json
import tempfile
from time import monotonic
from pathlib import Path

from PySide6.QtCore import QSignalBlocker, Qt, QTimer
from PySide6.QtGui import QCloseEvent
from PySide6.QtWidgets import (
    QComboBox, QFileDialog, QHBoxLayout, QLabel, QMainWindow, QMessageBox,
    QPlainTextEdit, QProgressBar, QPushButton, QSpinBox, QTabWidget, QVBoxLayout, QWidget,
)

from ..core.block_stacker import BlockStackerSnapshot, normalize_snapshot, valid_placements
from ..core.block_stacker_apk_rules import (
    APK_SCORE_CONFIG,
    apk_level_goal,
    require_validated_apk_placement,
    simulate_apk_merge_waves,
    simulate_apk_placement,
)
from ..core.block_stacker_checkpoint import compare_checkpoint
from ..core.block_stacker_full_buffer import FullBufferLimits, FullBufferResult
from ..core.block_stacker_solver import (
    InvalidPlacementError,
    PlacementResult,
    UnsupportedSimulationError,
    simulate_placement,
)
from ..core.tetromino_adapters import list_capture_adapters, select_capture_adapter
from ..core.tetromino_listener import find_game_connection
from .block_stacker_board import BlockStackerBoardView
from .block_stacker_buffer import BlockStackerBufferView
from .block_stacker_capture_controller import BlockStackerCaptureController
from .block_stacker_search_worker import BlockStackerSearchWorker


_MAX_SNAPSHOT_BYTES = 1024 * 1024
_DEEP_CLEAR_THRESHOLD = 7
_DEEP_CLEAR_LIMITS = FullBufferLimits(1024, 200_000, 60)
_MAX_PENDING_PROTOCOL_MOVES = 16


@dataclass(frozen=True, slots=True)
class _PendingProtocolPlacement:
    card_id: int
    cell_id: int
    merge_waves: tuple[tuple[tuple[int, int], ...], ...] | None = None


class BlockStackerWindow(QMainWindow):
    """Первый рабочий этап Block Stacker: пассивные данные и визуализация, не готовый solver."""

    def __init__(self, parent: QWidget | None = None, *, auto_plan: bool = True) -> None:
        """Создаёт реальное окно монитора без автозахвата или загрузки старого состояния."""
        super().__init__(parent)
        self.setWindowTitle("Block Stacker — поле и подсказки")
        self.setMinimumSize(680, 500)
        self.resize(820, 590)
        central = QWidget()
        root = QVBoxLayout(central)
        root.setContentsMargins(8, 7, 8, 7)
        root.setSpacing(5)
        toolbar = QHBoxLayout()
        toolbar.setContentsMargins(0, 0, 0, 0)
        toolbar.setSpacing(5)
        self.source_label = QLabel("Источник:")
        toolbar.addWidget(self.source_label)
        self.source_combo = QComboBox()
        for label, value in (("Auto — единственный поток", "auto"), ("PC — game.exe", "pc"), ("LDPlayer", "ldplayer")):
            self.source_combo.addItem(label, value)
        self.source_combo.setMaximumWidth(145)
        toolbar.addWidget(self.source_combo)
        self.interface_label = QLabel("Интерфейс:")
        toolbar.addWidget(self.interface_label)
        self.interface_combo = QComboBox()
        self.interface_combo.addItem("Auto — по IP игры", "auto")
        self.interface_combo.setMaximumWidth(135)
        toolbar.addWidget(self.interface_combo)
        self.refresh_button = QPushButton("Обновить")
        self.refresh_button.setMaximumWidth(105)
        self.refresh_button.clicked.connect(self.refresh_interfaces)
        toolbar.addWidget(self.refresh_button)
        toolbar.addStretch(1)
        self.open_snapshot_button = QPushButton("Открыть JSON…")
        self.open_snapshot_button.setMaximumWidth(118)
        self.open_snapshot_button.clicked.connect(self.open_snapshot)
        toolbar.addWidget(self.open_snapshot_button)
        self.start_button = QPushButton("Слушать игру")
        self.start_button.setMaximumWidth(112)
        self.start_button.setToolTip("Начать пассивный захват выбранного игрового потока")
        self.start_button.clicked.connect(self.start_capture)
        self.stop_button = QPushButton("Стоп")
        self.stop_button.setMaximumWidth(52)
        self.stop_button.setEnabled(False)
        self.stop_button.clicked.connect(self.stop_capture)
        toolbar.addWidget(self.start_button)
        toolbar.addWidget(self.stop_button)
        root.addLayout(toolbar)
        self.status = QLabel("Ожидание полного снимка")
        self.status.setWordWrap(True)
        self.snapshot_status = QLabel(
            "Полный снимок сервера обновит поле и автоматически запустит расчёт буфера."
        )
        self.snapshot_status.setTextFormat(Qt.TextFormat.PlainText)
        self.snapshot_status.setWordWrap(True)
        self.snapshot_status.setMaximumHeight(42)
        self.snapshot_status.setToolTip(
            "Отображаются подтверждённые полные снимки сервера. Если сервер ещё не прислал "
            "новое состояние после хода, поле остаётся на последнем снимке."
        )
        root.addWidget(self.snapshot_status)
        self.metrics = QLabel("Захват не запущен")
        self.metrics.setWordWrap(True)
        self.capture_health = QLabel("Capture host не активен.")
        self.capture_health.setWordWrap(True)
        self.tabs = QTabWidget()
        self.board_tab = QWidget()
        workspace = QVBoxLayout(self.board_tab)
        self.board_summary = QLabel("Счёт —   ·   Свободные клетки —   ·   Прогноз —")
        font = self.board_summary.font()
        font.setBold(True)
        self.board_summary.setFont(font)
        workspace.addWidget(self.board_summary)
        self.recommendation = QLabel("Откройте снимок для расчёта.")
        self.recommendation.setWordWrap(True)
        workspace.addWidget(self.recommendation)
        self.plan_progress = QProgressBar()
        self.plan_progress.setRange(0, 0)
        self.plan_progress.setTextVisible(False)
        self.plan_progress.setMaximumHeight(5)
        self.plan_progress.hide()
        workspace.addWidget(self.plan_progress)
        board_layout = QHBoxLayout()
        workspace.addLayout(board_layout, stretch=1)
        field_layout = QVBoxLayout()
        self.board_view = BlockStackerBoardView()
        field_layout.addWidget(self.board_view, stretch=1)
        self.waits_view = BlockStackerBufferView(show_waits=True)
        field_layout.addWidget(self.waits_view)
        board_layout.addLayout(field_layout, stretch=3)
        self.buffer_view = BlockStackerBufferView()
        self.buffer_view.setMaximumWidth(260)
        board_layout.addWidget(self.buffer_view, stretch=1)
        self.tabs.addTab(self.board_tab, "Поле и стеки")
        self.json_view = QPlainTextEdit()
        self.json_view.setReadOnly(True)
        self.tabs.addTab(self.json_view, "Очищенный JSON")
        self.protocol_view = QPlainTextEdit("Структура клиентских и серверных JSON-кадров появится здесь.")
        self.protocol_view.setReadOnly(True)
        self.tabs.addTab(self.protocol_view, "Схемы потока")
        self.plan_view = QPlainTextEdit("Откройте полный снимок, чтобы рассчитать маршрут.")
        self.plan_view.setReadOnly(True)
        self.tabs.addTab(self.plan_view,"План (APK)")
        diagnostics = QWidget()
        diagnostics_layout = QVBoxLayout(diagnostics)
        for label in (self.status, self.capture_health, self.metrics):
            diagnostics_layout.addWidget(label)
        diagnostics_layout.addStretch()
        self.tabs.addTab(diagnostics, "Диагностика")
        # Keep forensic views and their backing widgets for diagnostics/tests, but
        # keep the production window focused on the board and the route.
        self.tabs.setTabVisible(self.tabs.indexOf(self.json_view), False)
        self.tabs.setTabVisible(self.tabs.indexOf(self.protocol_view), False)
        self.tabs.setTabVisible(self.tabs.indexOf(diagnostics), False)
        root.addWidget(self.tabs, stretch=1)
        planning = QHBoxLayout()
        planning.setContentsMargins(0, 0, 0, 0)
        planning.setSpacing(5)
        planning.addWidget(QLabel("Цель:"))
        self.goal_spin = QSpinBox()
        self.goal_spin.setRange(1,100_000)
        self.goal_spin.setValue(600)
        self.goal_spin.setFixedWidth(68)
        planning.addWidget(self.goal_spin)
        self.plan_profile = QComboBox()
        self.plan_profile.addItem("Обычный · 20 с", FullBufferLimits(128, 100_000, 20))
        self.plan_profile.addItem("Глубокий · 60 с", FullBufferLimits(1024, 200_000, 60))
        self.plan_profile.setMaximumWidth(150)
        planning.addWidget(self.plan_profile)
        self.auto_plan_status = QLabel("Авторасчёт буфера: включён")
        self.auto_plan_status.setToolTip(
            "Полный известный буфер рассчитывается автоматически при каждом новом серверном снимке. "
            "Если полный маршрут по очкам оставляет не более 7 свободных клеток, запускается "
            "глубокий поиск с приоритетом максимального свободного места."
        )
        planning.addWidget(self.auto_plan_status)
        planning.addStretch(1)
        self.plan_button = QPushButton("Считать буфер")
        self.plan_button.setEnabled(False)
        self.plan_button.clicked.connect(self.start_plan)
        planning.addWidget(self.plan_button)
        self.cancel_plan_button = QPushButton("Отмена")
        self.cancel_plan_button.setEnabled(False)
        self.cancel_plan_button.clicked.connect(self.cancel_plan)
        planning.addWidget(self.cancel_plan_button)
        root.addLayout(planning)
        self.solver_status = QLabel("Автоматический ввод в игре не активирован. Подсказки рассчитываются по снимкам.")
        self.solver_status.setWordWrap(True)
        root.addWidget(self.solver_status)
        self.setCentralWidget(central)
        self.statusBar()
        self.capture_controller = BlockStackerCaptureController(self)
        self.capture_controller.status_changed.connect(self._show_status_message)
        self.capture_controller.running_changed.connect(self._running_changed)
        self.capture_controller.snapshot_ready.connect(self._snapshot_ready)
        self.capture_controller.diagnostics_changed.connect(self._diagnostics_ready)
        self.capture_controller.protocol_schemas_changed.connect(self._protocol_schemas_ready)
        self.capture_controller.protocol_event.connect(self._placement_protocol_event)
        self.capture_controller.failed.connect(self._capture_failed)
        self.snapshot: BlockStackerSnapshot | None = None
        self._plan_worker = None
        self._plan_generation = 0
        self._pending_plan_reason: str | None = None
        self._pending_plan_objective = "score"
        self._pending_plan_limits: FullBufferLimits | None = None
        self._active_plan_objective = "score"
        self._score_stage_result: FullBufferResult | None = None
        self._plan_result: FullBufferResult | None = None
        # Production UI keeps automatic full-buffer planning on; the constructor switch
        # exists for deterministic widget tests that exercise manual worker lifecycle.
        self._auto_plan_enabled = bool(auto_plan)
        self.goal_spin.valueChanged.connect(self._planning_options_changed)
        self.plan_profile.currentIndexChanged.connect(self._planning_options_changed)
        self._last_diagnostic_write = 0.0
        self._protocol_schemas: list[dict[str, object]] = []
        self._protocol_schema_fingerprints: set[str] = set()
        self._pending_protocol_requests: deque[_PendingProtocolPlacement] = deque(
            maxlen=_MAX_PENDING_PROTOCOL_MOVES,
        )
        self._pending_protocol_base_snapshot: BlockStackerSnapshot | None = None
        self._snapshot_is_provisional = False
        self._provisional_history: deque[BlockStackerSnapshot] = deque(
            maxlen=_MAX_PENDING_PROTOCOL_MOVES,
        )
        self._goal_synced_pending = False
        self._capture_started_at: float | None = None
        self._last_capture_activity: float | None = None
        self._health_timer = QTimer(self)
        self._health_timer.setInterval(1000)
        self._health_timer.timeout.connect(self._update_capture_health)
        self._health_timer.start()
        self._apply_compact_layout()
        self.refresh_interfaces()

    @property
    def _pending_protocol_placement(self) -> tuple[int, int] | None:
        if not self._pending_protocol_requests:
            return None
        head = self._pending_protocol_requests[0]
        return (head.card_id, head.cell_id)

    @property
    def _provisional_snapshot_base(self) -> BlockStackerSnapshot | None:
        return self._provisional_history[-1] if self._provisional_history else None

    def _clear_pending_protocol(self) -> None:
        self._pending_protocol_requests.clear()
        self._pending_protocol_base_snapshot = None

    def _apply_compact_layout(self) -> None:
        """Hide technical controls while retaining their programmatic API."""
        for widget in (
            self.source_label, self.source_combo,
            self.interface_label, self.interface_combo,
            self.refresh_button, self.open_snapshot_button,
            self.plan_profile,
        ):
            widget.hide()
        self.statusBar().hide()

    def _planning_options_changed(self, _value: int) -> None:
        if self.snapshot is not None:
            self._invalidate_plan("Настройки поиска изменились.")
            if self._auto_plan_enabled:
                self._queue_plan()

    def _invalidate_plan(self, message: str = "Снимок изменился. Нужен новый расчёт всего буфера.") -> None:
        self._plan_generation += 1
        self._pending_plan_reason = None
        self._pending_plan_objective = "score"
        self._pending_plan_limits = None
        self._score_stage_result = None
        self._plan_result = None
        if self._plan_worker is not None:
            self._plan_worker.requestInterruption()
        self.cancel_plan_button.setEnabled(False)
        self._plan_message(message)
        self.board_view.draw_snapshot(self.snapshot)
        self.waits_view.draw_snapshot(self.snapshot)
        self._update_board_summary()
        self.plan_button.setEnabled(self.snapshot is not None and self._plan_worker is None)

    def _plan_message(self, message: str, *, searching: bool = False) -> None:
        self.plan_view.setPlainText(message)
        self.solver_status.setText(message)
        self.recommendation.setText(message)
        self.plan_progress.setVisible(searching)

    def _update_board_summary(self) -> None:
        if self.snapshot is None:
            self.board_summary.setText("Счёт —   ·   Свободные клетки —   ·   Прогноз —")
            return
        forecast = "—"
        result = self._plan_result
        if result is not None and (result.moves or result.goal_reached):
            forecast = f"{result.snapshot.score} очков, {len(valid_placements(result.snapshot))} свободных"
        self.board_summary.setText(
            f"Счёт {self.snapshot.score}/{self.goal_spin.value()}   ·   "
            f"Свободные клетки {len(valid_placements(self.snapshot))}   ·   Прогноз {forecast}"
        )

    def _queue_plan(
        self, reason: str = "", *, objective: str = "score", limits: FullBufferLimits | None = None,
    ) -> None:
        if self._plan_worker is None:
            self._start_plan(reason, objective=objective, limits=limits)
        else:
            self._pending_plan_reason = reason
            self._pending_plan_objective = objective
            self._pending_plan_limits = limits
            self.cancel_plan_button.setEnabled(True)
            self._plan_message(f"{reason} Ожидается пересчёт по новому снимку.".strip(), searching=True)

    def start_plan(self) -> None:
        self._start_plan()

    def _start_plan(
        self, reason: str = "", *, objective: str = "score", limits: FullBufferLimits | None = None,
    ) -> None:
        if self.snapshot is None or self._plan_worker is not None:
            return
        self._pending_plan_reason = None
        self._pending_plan_objective = "score"
        self._pending_plan_limits = None
        self._active_plan_objective = objective
        if objective == "score":
            self._score_stage_result = None
        self._plan_result = None
        self._plan_generation += 1
        limits = limits or self.plan_profile.currentData()
        worker = BlockStackerSearchWorker(
            self.snapshot, self.goal_spin.value(), self._plan_generation, self,
            limits=limits, objective=objective,
        )
        self._plan_worker = worker
        worker.result_ready.connect(self._plan_ready)
        worker.failed.connect(self._plan_failed)
        self.plan_button.setEnabled(False)
        self.cancel_plan_button.setEnabled(True)
        count = len(self.snapshot.waits) + sum(map(len, self.snapshot.refreshs))
        objective_text = "максимум свободных клеток" if objective == "space" else "максимум очков"
        message = (
            f"{reason} Расчёт на весь буфер ({count} стопок), приоритет: {objective_text}, "
            f"до {limits.time_limit_seconds:g} с."
        ).strip()
        self.board_view.draw_snapshot(self.snapshot)
        self.waits_view.draw_snapshot(self.snapshot)
        self._update_board_summary()
        self._plan_message(message, searching=True)
        worker.finished.connect(self._plan_finished)
        worker.finished.connect(worker.deleteLater)
        worker.start()

    def cancel_plan(self):
        self._invalidate_plan("Расчёт отменён.")

    def _plan_finished(self):
        worker = self.sender()
        if worker is not None and self._plan_worker is not worker:
            return
        self._plan_worker = None
        if self._pending_plan_reason is not None:
            reason = self._pending_plan_reason
            objective = self._pending_plan_objective
            limits = self._pending_plan_limits
            self._start_plan(reason, objective=objective, limits=limits)
            return
        self.plan_button.setEnabled(self.snapshot is not None)
        self.cancel_plan_button.setEnabled(False)
        self.plan_progress.hide()

    def _plan_failed(self,payload):
        generation,message = payload
        if generation == self._plan_generation:
            fallback = self._score_stage_result if self._active_plan_objective == "space" else None
            if fallback is not None:
                self._score_stage_result = None
                self._display_plan(fallback, extra_note="Глубокий проход не завершился; показан полный маршрут с приоритетом очков.")
            else:
                self._plan_message(message)

    def _plan_ready(self,payload):
        generation,result = payload
        if generation != self._plan_generation or self.snapshot is None:
            return
        if result.stop_reason == 'cancelled':
            return
        free_cells = len(valid_placements(result.snapshot))
        if (result.objective == "score" and result.moves and result.full_buffer_consumed
                and free_cells <= _DEEP_CLEAR_THRESHOLD):
            self._score_stage_result = result
            self._pending_plan_reason = (
                f"После прохода по очкам осталось {free_cells} свободных клеток; "
                "запускаю глубокий поиск очистки."
            )
            self._pending_plan_objective = "space"
            self._pending_plan_limits = _DEEP_CLEAR_LIMITS
            self._plan_message(self._pending_plan_reason, searching=True)
            return
        if result.objective == "space":
            fallback = self._score_stage_result
            self._score_stage_result = None
            if fallback is not None and not (result.moves and result.full_buffer_consumed):
                self._display_plan(
                    fallback,
                    extra_note=(
                        f"Глубокий поиск не нашёл полного маршрута в заданных пределах "
                        f"(остановка: {result.stop_reason}); показан полный маршрут с приоритетом очков."
                    ),
                )
                return
        self._display_plan(result)

    def _display_plan(self, result: FullBufferResult, *, extra_note: str | None = None) -> None:
        if self.snapshot is None:
            return
        self._plan_result = result
        self._update_board_summary()
        if result.goal_reached:
            headline = "Маршрут достигает цели по расчёту." if result.moves else "Цель достигнута на снимке."
        elif result.moves and result.full_buffer_consumed:
            headline = "Найден маршрут через весь известный буфер. Цель пока не достигнута."
        elif result.full_buffer_consumed and not result.moves:
            headline = "Известный буфер пуст; нужны новые данные."
        else:
            headline = "Полный маршрут в заданных пределах не найден. Частичные ходы не предлагаются."
        lines = [
            headline, f"Профиль: {result.rules_id}",
            f"Стопок в маршруте: {len(result.moves)} из {result.known_buffer_cards}.",
        ]
        if result.objective == "space":
            lines.insert(1, "Глубокий приоритет: максимум свободных клеток после всех известных стопок; очки — дополнительный критерий.")
        else:
            lines.insert(1, "Приоритет: максимум очков по всему известному буферу.")
        if extra_note:
            lines.insert(1, extra_note)
        if result.stop_reason == "verified_continuation":
            lines.append("Продолжение рассчитанного маршрута после совпадения снимка.")
        else:
            lines.extend((
                f"Проверено переходов: {result.visited_nodes}.",
                f"Остановка: {result.stop_reason}; отсечено лучом: {result.beam_pruned}.",
            ))
        hint = headline
        if result.moves:
            first = result.moves[0]
            selected = next((card for card in self.snapshot.waits if card.card_id == first.card_id),None)
            if selected is not None and selected.layers:
                slot = self.snapshot.waits.index(selected)+1
                colours = {1:"красный",2:"оранжевый",3:"жёлтый",4:"зелёный",
                           5:"голубой",6:"синий",7:"фиолетовый",8:"розовый"}
                top = selected.layers[-1]
                lines.append(
                    f"Первый ход: карта №{slot} в снимке (id={selected.card_id}), "
                    f"верх {colours.get(top.colour, str(top.colour))} ×{top.count} → клетка {first.cell_id}."
                )
                lines.append("Целевая клетка подсвечена голубым на вкладке «Поле и стеки».")
                self.board_view.draw_snapshot(self.snapshot, highlight_cell=first.cell_id, preview_card=selected)
                self.waits_view.draw_snapshot(self.snapshot, highlight_card=selected.card_id)
                hint = f"Стопка #{selected.card_id} → клетка {first.cell_id}   ·   после хода {first.score_after}"
            lines.append(f"Итог модели: {result.snapshot.score}; свободных клеток: {len(valid_placements(result.snapshot))}.")
            lines.extend(f"{i}. Карта id={move.card_id} → клетка {move.cell_id}; счёт модели {move.score_after}."
                         for i,move in enumerate(result.moves,1))
        if result.unsupported:
            lines.append("Неподдерживаемые ветки: "+str(dict(result.unsupported)))
        lines.append("Прогноз для показанного снимка и известных стопок.")
        self.plan_view.setPlainText("\n".join(lines))
        self.solver_status.setText(
            f"{headline} Приоритет: максимум свободных клеток."
            if result.objective == "space" else headline
        )
        self.recommendation.setText(hint)
        self.plan_progress.hide()

    def refresh_interfaces(self, _checked: bool = False) -> None:
        """Читает локальные Win32-адаптеры без TShark или сетевых запросов."""
        if self.capture_controller.running:
            return
        selected = self.interface_combo.currentData()
        try:
            adapters = list_capture_adapters()
        except (OSError, ValueError):
            self.status.setText("Не удалось прочитать адаптеры Windows")
            return
        self.interface_combo.clear()
        self.interface_combo.addItem("Auto — по IP игры", "auto")
        for adapter in adapters:
            self.interface_combo.addItem(f"{adapter.name} — {adapter.description}", adapter.interface_id)
        self.interface_combo.setCurrentIndex(max(0, self.interface_combo.findData(selected)))

    def start_capture(self) -> None:
        """После подтверждения запускает один exact-flow в обоих направлениях."""
        if self.capture_controller.running:
            return
        try:
            connection = find_game_connection(str(self.source_combo.currentData()))
            choice = self.interface_combo.currentData()
            adapter = select_capture_adapter(list_capture_adapters(), connection.local_ip,
                                             selected_interface=None if choice == "auto" else str(choice))
        except (OSError, ValueError) as exc:
            message = str(exc)
            if str(self.source_combo.currentData()) == "auto" and "выберите источник явно" in message:
                self.source_label.show()
                self.source_combo.show()
            self._show_status_message(message)
            self.snapshot_status.setText(message)
            return
        answer = QMessageBox.question(
            self, "Пассивный монитор Block Stacker",
            f"Источник: {connection.source}/{connection.process_name}. Адаптер: {adapter.name}.\n\n"
            "Один двусторонний exact TCP-поток с серверного порта 8013, до Stop или закрытия окна. "
            "Сохраняется последний очищенный снимок и ограниченная структура JSON-полей/типов; "
            "сырые пакеты, значения запросов, holder/session и токены не сохраняются. "
            "Пакеты не отправляются.\n\n"
            f"Фильтр: {connection.bidirectional_bpf_filter}",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No, QMessageBox.StandardButton.No,
        )
        if answer != QMessageBox.StandardButton.Yes:
            return
        try:
            if find_game_connection(str(self.source_combo.currentData())) != connection:
                self._show_status_message("Поток игры изменился; выберите и подтвердите его заново. Захват не запущен.")
                return
            select_capture_adapter(list_capture_adapters(), connection.local_ip,
                                   selected_interface=adapter.interface_id)
        except (OSError, ValueError):
            self._show_status_message("Поток или адаптер изменился; захват не запущен. Подтвердите новый выбор.")
            return
        self.capture_controller.start(connection, adapter.interface_id)

    def stop_capture(self) -> None:
        """Останавливает только собственный Job-host; другие мини-игры не затрагиваются."""
        self.snapshot_status.setText("Остановка захвата: последний снимок не является текущим полем.")
        self._invalidate_plan("Захват остановлен. Для подсказки нужен актуальный снимок.")
        self.capture_controller.stop()
        self.status.setText("Запрошена остановка собственного capture host.")

    def _running_changed(self, running: bool) -> None:
        """Вход: состояние own процесса; выход: доступность кнопок и селекторов."""
        if running:
            self._capture_started_at = monotonic()
            self._last_capture_activity = None
            self.snapshot = None
            self._invalidate_plan()
            self.buffer_view.draw_snapshot(None)
            self.json_view.clear()
            self._protocol_schemas.clear()
            self._protocol_schema_fingerprints.clear()
            self._clear_pending_protocol()
            self._snapshot_is_provisional = False
            self._provisional_history.clear()
            self._goal_synced_pending = False
            self.protocol_view.setPlainText("Ожидание структур JSON-кадров выбранного соединения.")
            self.metrics.setText("Ожидание пакетов нового захвата")
            self.snapshot_status.setText(
                "Ожидание полного снимка сервера. Поле и расчёт буфера обновятся автоматически, "
                "когда придёт состояние после хода."
            )
        else:
            self._capture_started_at = None
            self._last_capture_activity = None
            self.snapshot_status.setText(
                "Захват неактивен: показан последний снимок, не текущее поле."
                if self.snapshot is not None else "Захват неактивен; полный снимок не получен."
            )
        self.start_button.setEnabled(not running)
        self.stop_button.setEnabled(running)
        self.open_snapshot_button.setEnabled(not running)
        for control in (self.source_combo, self.interface_combo, self.refresh_button):
            control.setEnabled(not running)
        self._update_capture_health()

    def _update_capture_health(self) -> None:
        """Показывает liveness own host отдельно от редких игровых payload."""
        if not self.capture_controller.running:
            self.capture_health.setText("Capture host не активен.")
            return
        now = monotonic()
        if self._last_capture_activity is None:
            started = self._capture_started_at if self._capture_started_at is not None else now
            age = max(0, int(now - started))
            self.capture_health.setText(
                f"Capture host активен: TCP-пакеты ещё не получены ({age} с)."
            )
            return
        age = max(0, int(now - self._last_capture_activity))
        self.capture_health.setText(
            f"Capture host активен: последний TCP-пакет {age} с назад. "
            "Пауза не означает остановку."
        )

    def _diagnostics_ready(self, data: object) -> None:
        """Показывает только числовые счётчики, без сырых строк пакетов."""
        if not isinstance(data, dict):
            return
        allowed = ("packets", "payload_packets", "payload_bytes", "server_payload_packets", "server_payload_bytes",
                   "client_payload_packets", "client_payload_bytes", "buffered_bytes", "json_frames", "stacker_snapshots", "rejected_snapshots", "rejected_envelopes", "invalid_snapshots", "waiting_gap",
                   "waiting_prefix", "blocked_flows", "resync_events", "resync_discarded_bytes",
                   "protocol_json_frames", "protocol_blocked_flows", "protocol_server_json_frames",
                   "protocol_server_blocked_flows", "protocol_client_json_frames", "protocol_client_blocked_flows",
                   "incomplete_frames", "json_depth", "json_string", "invalid_fields", "invalid_cards",
                   "invalid_cells", "invalid_score", "invalid_waits", "invalid_refreshs", "invalid_lock_cells", "invalid_lock_cards")
        values = {key: data[key] for key in allowed if key in data and type(data[key]) is int}
        self.metrics.setText(json.dumps(values, ensure_ascii=False))
        now = monotonic()
        self._last_capture_activity = now
        self._update_capture_health()
        if now - self._last_diagnostic_write < 1.0:
            return
        path = self._snapshot_path().with_name("block_stacker_diagnostics.json")
        temporary: Path | None = None
        try:
            path.parent.mkdir(parents=True, exist_ok=True)
            with tempfile.NamedTemporaryFile("w", dir=path.parent, encoding="utf-8", suffix=".tmp", delete=False) as stream:
                temporary = Path(stream.name)
                json.dump(values, stream, ensure_ascii=False, indent=2)
                stream.write("\n")
            temporary.replace(path)
            self._last_diagnostic_write = now
        except OSError:
            self.status.setText("Не удалось сохранить очищенные счётчики диагностики.")
        finally:
            if temporary is not None:
                try:
                    temporary.unlink(missing_ok=True)
                except OSError:
                    self.status.setText("Не удалось удалить временный файл диагностики.")

    def _protocol_schemas_ready(self, data: object) -> None:
        """Показывает и сохраняет только имена полей и типы, удаляя значения сетевых JSON."""
        if not isinstance(data, dict) or data.get("direction") not in {"client_to_server", "server_to_client"}:
            return
        raw_shapes = data.get("shapes")
        if not isinstance(raw_shapes, (list, tuple)):
            return
        for raw_shape in raw_shapes[:32]:
            if not isinstance(raw_shape, dict) or not isinstance(raw_shape.get("paths"), list):
                continue
            clean_paths: list[dict[str, object]] = []
            for raw_path in raw_shape["paths"][:64]:
                if not isinstance(raw_path, dict):
                    continue
                path = raw_path.get("path")
                keys = raw_path.get("keys")
                types = raw_path.get("types")
                if (not isinstance(path, str) or len(path) > 256
                        or not isinstance(keys, list) or not isinstance(types, dict)):
                    continue
                safe_keys = [key for key in keys[:128] if isinstance(key, str) and len(key) <= 64]
                safe_types = {
                    key: value for key, value in list(types.items())[:128]
                    if key in safe_keys and isinstance(value, str) and value in {
                        "null", "boolean", "integer", "number", "string", "object", "array", "other",
                    }
                }
                clean_path: dict[str, object] = {"path": path, "keys": safe_keys, "types": safe_types}
                container_type = raw_path.get("container_type")
                if isinstance(container_type, str) and container_type in {"object", "array"}:
                    clean_path["container_type"] = container_type
                for count_key in ("field_count", "omitted_key_count", "item_count"):
                    count_value = raw_path.get(count_key)
                    if type(count_value) is int and 0 <= count_value <= 128:
                        clean_path[count_key] = count_value
                sample_types = raw_path.get("sample_item_types")
                if isinstance(sample_types, dict):
                    clean_path["sample_item_types"] = {
                        key: value for key, value in list(sample_types.items())[:8]
                        if isinstance(key, str) and key in {
                            "null", "boolean", "integer", "number", "string", "object", "array", "other",
                        } and type(value) is int and 0 <= value <= 8
                    }
                clean_paths.append(clean_path)
            if not clean_paths:
                continue
            clean_shape: dict[str, object] = {"direction": data["direction"], "paths": clean_paths}
            fingerprint = json.dumps(clean_shape, sort_keys=True, ensure_ascii=True)
            if fingerprint not in self._protocol_schema_fingerprints and len(self._protocol_schemas) < 32:
                self._protocol_schema_fingerprints.add(fingerprint)
                self._protocol_schemas.append(clean_shape)
        if not self._protocol_schemas:
            return
        self.protocol_view.setPlainText(json.dumps(self._protocol_schemas, ensure_ascii=False, indent=2))
        path = self._snapshot_path().with_name("block_stacker_protocol_schemas.json")
        temporary: Path | None = None
        try:
            path.parent.mkdir(parents=True, exist_ok=True)
            with tempfile.NamedTemporaryFile("w", dir=path.parent, encoding="utf-8", suffix=".tmp", delete=False) as stream:
                temporary = Path(stream.name)
                json.dump(self._protocol_schemas, stream, ensure_ascii=False, indent=2)
                stream.write("\n")
            temporary.replace(path)
        except OSError:
            self.status.setText("Не удалось сохранить очищенную структуру JSON-полей.")
        finally:
            if temporary is not None:
                try:
                    temporary.unlink(missing_ok=True)
                except OSError:
                    self.status.setText("Не удалось удалить временную структуру JSON-полей.")

    @staticmethod
    def _snapshot_path() -> Path:
        """Возвращает отдельный путь Block Stacker; снимки принятых игр не перезаписываются."""
        return Path(__file__).resolve().parents[2] / "captures" / "block_stacker_latest.json"

    def open_snapshot(self) -> None:
        """Loads an offline snapshot without publishing it as a capture."""
        if self.capture_controller.running:
            return
        filename, _ = QFileDialog.getOpenFileName(
            self, "Открыть снимок Block Stacker", "", "Снимки JSON (*.json);;Все файлы (*)",
        )
        if not filename or self.capture_controller.running:
            return
        path = Path(filename)
        try:
            with path.open("rb") as stream:
                raw = stream.read(_MAX_SNAPSHOT_BYTES + 1)
            if len(raw) > _MAX_SNAPSHOT_BYTES:
                self._show_status_message("Размер снимка превышает 1 МиБ.")
                return
            raw_data = json.loads(raw)
            snapshot = normalize_snapshot(raw_data)
        except OSError:
            self._show_status_message("Не удалось прочитать файл снимка.")
            return
        except (ValueError, RecursionError):
            self._show_status_message("Файл не содержит полный снимок Block Stacker.")
            return
        if isinstance(raw_data, dict):
            goal = apk_level_goal(raw_data.get("passId"))
            if goal is not None and self.goal_spin.value() != goal:
                with QSignalBlocker(self.goal_spin):
                    self.goal_spin.setValue(goal)
                self._goal_synced_pending = True
        self._clear_pending_protocol()
        self._snapshot_is_provisional = False
        self._provisional_history.clear()
        self._show_snapshot(snapshot)
        self.snapshot_status.setText(f"Офлайн-снимок из файла {path.name}")
        self.statusBar().clearMessage()
        self.tabs.setCurrentWidget(self.board_tab)

    def _show_status_message(self, message: str) -> None:
        self.status.setText(message)
        self.statusBar().showMessage(message, 6000)

    def _continue_plan(self, snapshot: BlockStackerSnapshot) -> FullBufferResult | None:
        result = self._plan_result
        if self.snapshot is None or result is None or len(result.moves) < 2:
            return None
        first = result.moves[0]
        try:
            outcome = simulate_apk_placement(self.snapshot, first.card_id, first.cell_id)
            require_validated_apk_placement(outcome)
        except (InvalidPlacementError, UnsupportedSimulationError):
            return None
        if outcome.snapshot.score != first.score_after:
            return None
        comparison = compare_checkpoint(outcome.snapshot, snapshot)
        if not comparison.matches_known_state or comparison.new_preview_groups:
            return None
        return replace(
            result, moves=result.moves[1:], best_prefix=(),
            known_buffer_cards=len(snapshot.waits) + sum(map(len, snapshot.refreshs)),
            stop_reason="verified_continuation",
        )

    def _placement_change_message(self, snapshot: BlockStackerSnapshot) -> str:
        result = self._plan_result
        if result is None or not result.moves:
            return ""
        first = result.moves[0]
        cells = [card.cell_id for card in snapshot.cards if card.card_id == first.card_id]
        if len(cells) == 1 and cells[0] != first.cell_id:
            return f"Стопка #{first.card_id} в клетке {cells[0]} вместо {first.cell_id}."
        return ""

    def _show_snapshot(self, snapshot: BlockStackerSnapshot) -> None:
        goal_changed = self._goal_synced_pending
        self._goal_synced_pending = False
        comparison = compare_checkpoint(self.snapshot, snapshot) if self.snapshot is not None else None
        same_state = (not goal_changed and comparison is not None and comparison.matches_known_state
                      and not comparison.new_preview_groups)
        auto = self._auto_plan_enabled
        continuation = self._continue_plan(snapshot) if auto and not same_state else None
        old_waits = self.snapshot.waits if self.snapshot is not None else ()
        self.snapshot = snapshot
        payload = snapshot.to_dict()
        self.json_view.setPlainText(json.dumps(payload, ensure_ascii=False, indent=2))
        self.buffer_view.draw_snapshot(snapshot)
        self.status.setText(
            f"Снимок получен: score={snapshot.score}; активных клеток={len(snapshot.cells)}; "
            f"стеков={len(snapshot.cards)}; доступных позиций={len(valid_placements(snapshot))}; "
            f"известных стопок={len(snapshot.waits) + sum(map(len, snapshot.refreshs))}. "
            "Слои: снизу вверх; последний элемент является верхним."
        )
        if same_state:
            self.board_view.snapshot = snapshot
            if old_waits != snapshot.waits and self._plan_result is not None:
                self._display_plan(self._plan_result)
            else:
                self.waits_view.draw_snapshot(snapshot, highlight_card=self.waits_view.highlighted_card)
            return
        reason = self._placement_change_message(snapshot) if continuation is None else ""
        self._invalidate_plan(f"{reason or 'Снимок изменился.'} Нужен новый расчёт всего буфера.")
        if continuation is not None:
            self._display_plan(continuation)
        elif auto:
            self._queue_plan(reason)

    def _snapshot_ready(self, snapshot: object) -> None:
        """Displays and persists the latest snapshot received by the monitor."""
        if not isinstance(snapshot, BlockStackerSnapshot):
            return
        if self._pending_protocol_requests and self.snapshot is not None:
            base = self._pending_protocol_base_snapshot or self.snapshot
            known_states = (base, *self._provisional_history)
            if any(
                (cmp := compare_checkpoint(known, snapshot)).matches_known_state
                and not cmp.new_preview_groups
                for known in known_states
            ):
                # A repeated pre-move DTO may arrive between the client's placement
                # request and its ACK. Keep the request queue paired with its ACKs.
                if not self._snapshot_is_provisional:
                    self._show_snapshot(snapshot)
                self.snapshot_status.setText(
                    "Повторный снимок совпадает с полем до установки; ожидается ответ сервера."
                )
                return
        if self._snapshot_is_provisional and self.snapshot is not None:
            current_comparison = compare_checkpoint(self.snapshot, snapshot)
            if not current_comparison.matches_known_state and any(
                (cmp := compare_checkpoint(ancestor, snapshot)).matches_known_state
                and not cmp.new_preview_groups
                for ancestor in self._provisional_history
            ):
                # An older cached DTO must not undo a score-checked ACK prediction.
                self.snapshot_status.setText(
                    "Получен прежний снимок; подтверждённое поле сохранено до актуального DTO."
                )
                return
        self._clear_pending_protocol()
        self._snapshot_is_provisional = False
        self._provisional_history.clear()
        self._show_snapshot(snapshot)
        self.snapshot_status.setText(
            "Показан последний полный снимок сервера. Если ответ после вашего хода ещё не пришёл, "
            "поле обновится при следующем снимке; буфер пересчитывается автоматически."
            if self.capture_controller.running else
            "Захват неактивен: показан последний снимок сервера, не обязательно текущее поле."
        )
        path = self._snapshot_path()
        temporary: Path | None = None
        try:
            path.parent.mkdir(parents=True, exist_ok=True)
            with tempfile.NamedTemporaryFile("w", dir=path.parent, encoding="utf-8", suffix=".tmp", delete=False) as stream:
                temporary = Path(stream.name)
                json.dump(snapshot.to_dict(), stream, ensure_ascii=False, indent=2)
                stream.write("\n")
            temporary.replace(path)
        except OSError:
            self.status.setText(self.status.text() + " Сохранение снимка не удалось.")
        finally:
            if temporary is not None:
                try:
                    temporary.unlink(missing_ok=True)
                except OSError:
                    self.status.setText(self.status.text() + " Удаление временного снимка не удалось.")

    @staticmethod
    def _validated_merge_waves(
        raw_waves: object,
    ) -> tuple[tuple[tuple[int, int], ...], ...] | None:
        if not isinstance(raw_waves, tuple) or len(raw_waves) > 64:
            return None
        total_pairs = 0
        for wave in raw_waves:
            if not isinstance(wave, tuple) or len(wave) > 64:
                return None
            for pair in wave:
                if (
                    not isinstance(pair, tuple)
                    or len(pair) != 2
                    or type(pair[0]) is not int
                    or type(pair[1]) is not int
                    or not 1 <= pair[0] <= 35
                    or not 1 <= pair[1] <= 35
                    or pair[0] == pair[1]
                ):
                    return None
                total_pairs += 1
                if total_pairs > 256:
                    return None
        return raw_waves

    @staticmethod
    def _resolve_protocol_placement(
        simulation_base: BlockStackerSnapshot,
        pending: _PendingProtocolPlacement,
        target_score: int,
    ) -> tuple[PlacementResult | None, str, str]:
        had_exact_candidate = False
        had_inexact_fallback = False
        validated = False
        try:
            apk_outcome = simulate_apk_placement(
                simulation_base, pending.card_id, pending.cell_id,
            )
        except UnsupportedSimulationError:
            apk_outcome = None
        except (InvalidPlacementError, ValueError):
            return (
                None,
                "",
                "Сервер ответил на установку, но её эффект пока нельзя надёжно отобразить; жду полный снимок.",
            )
        if apk_outcome is not None:
            had_exact_candidate = True
            try:
                require_validated_apk_placement(apk_outcome)
                validated = True
            except UnsupportedSimulationError:
                validated = False
            if apk_outcome.snapshot.score == target_score:
                note = "" if validated else " Использована резервная проверка допустимой ветки."
                return apk_outcome, note, ""

        if apk_outcome is not None and not validated:
            try:
                sat_outcome = simulate_apk_placement(
                    simulation_base, pending.card_id, pending.cell_id, saturate_combo=True,
                )
            except (InvalidPlacementError, UnsupportedSimulationError, ValueError):
                sat_outcome = None
            if sat_outcome is not None:
                had_exact_candidate = True
                if sat_outcome.snapshot.score == target_score:
                    return sat_outcome, " Использована резервная проверка допустимой ветки.", ""

        if pending.merge_waves is not None:
            for saturate_combo in (False, True):
                try:
                    wave_outcome = simulate_apk_merge_waves(
                        simulation_base,
                        pending.card_id,
                        pending.cell_id,
                        pending.merge_waves,
                        saturate_combo=saturate_combo,
                    )
                except (InvalidPlacementError, UnsupportedSimulationError, ValueError):
                    continue
                had_exact_candidate = True
                if wave_outcome.snapshot.score == target_score:
                    return wave_outcome, " Использована резервная проверка допустимой ветки.", ""

        if apk_outcome is None or not validated:
            try:
                fb_outcome = simulate_placement(
                    simulation_base, pending.card_id, pending.cell_id, score_config=APK_SCORE_CONFIG,
                )
            except (InvalidPlacementError, UnsupportedSimulationError, ValueError):
                fb_outcome = None
            if fb_outcome is not None:
                if not fb_outcome.score_exact:
                    had_inexact_fallback = True
                else:
                    had_exact_candidate = True
                    if fb_outcome.snapshot.score == target_score:
                        return fb_outcome, " Использована резервная проверка допустимой ветки.", ""

        if had_exact_candidate:
            return (
                None,
                "",
                "Счёт ответа отличается от локальной проверки; поле остаётся без догадки до полного снимка.",
            )
        if had_inexact_fallback:
            return (
                None,
                "",
                "Ответ на ход получен, но локальная проверка счёта неполна; жду полный снимок сервера.",
            )
        return (
            None,
            "",
            "Сервер ответил на установку, но её эффект пока нельзя надёжно отобразить; жду полный снимок.",
        )

    def _placement_protocol_event(self, event: object) -> None:
        """Применяет request только после ACK, успешной APK-симуляции и совпавшего счёта."""
        if not isinstance(event, dict):
            return
        if event.get("kind") == "level_goal":
            goal = event.get("goal")
            if type(goal) is int and 1 <= goal <= 100_000 and self.goal_spin.value() != goal:
                with QSignalBlocker(self.goal_spin):
                    self.goal_spin.setValue(goal)
                self._goal_synced_pending = True
                self._update_board_summary()
            return
        if event.get("kind") == "placement_request":
            card_id, cell_id = event.get("card_id"), event.get("cell_id")
            if (self.snapshot is None or type(card_id) is not int
                    or type(cell_id) is not int or not 1 <= cell_id <= 35):
                self._clear_pending_protocol()
                return
            merge_waves = self._validated_merge_waves(event.get("merge_waves"))
            if not self._pending_protocol_requests:
                self._pending_protocol_base_snapshot = self.snapshot
            elif len(self._pending_protocol_requests) >= _MAX_PENDING_PROTOCOL_MOVES:
                self._clear_pending_protocol()
                return
            self._pending_protocol_requests.append(
                _PendingProtocolPlacement(card_id, cell_id, merge_waves),
            )
            self.snapshot_status.setText(
                f"Запрос установки #{card_id} → клетка {cell_id} замечен; ожидается ответ сервера."
            )
            return
        if event.get("kind") != "placement_ack":
            return
        pending = (
            self._pending_protocol_requests.popleft()
            if self._pending_protocol_requests else None
        )
        base_snapshot = self._pending_protocol_base_snapshot
        if pending is None:
            self._pending_protocol_base_snapshot = None
            if self.snapshot is not None:
                self.snapshot_status.setText(
                    "Ответ сервера на ход получен, но запрос с фактической клеткой не распознан; "
                    "поле обновится по следующему полному снимку."
                )
            return
        if self.snapshot is None:
            self._clear_pending_protocol()
            return
        if "result" in event and (type(event["result"]) is not int or event["result"] != 0):
            self._clear_pending_protocol()
            self.snapshot_status.setText(
                "Сервер отклонил ход; поле остаётся без изменений до полного снимка."
            )
            return
        if type(event.get("pass_state")) is not bool or type(event.get("score")) is not int:
            self._clear_pending_protocol()
            self.snapshot_status.setText(
                "В ответе на ход нет корректного статуса цели или счёта; жду полный снимок сервера."
            )
            return
        # Always replay the request against the immutable snapshot paired with
        # the head of the in-flight queue. Pipelined placements advance this
        # base step-by-step as each ordered ACK arrives.
        simulation_base = base_snapshot or self.snapshot
        outcome, simulation_note, failure_message = self._resolve_protocol_placement(
            simulation_base, pending, event["score"],
        )
        if outcome is None:
            self._clear_pending_protocol()
            self.snapshot_status.setText(failure_message)
            return
        refresh_groups = event.get("refresh_groups")
        if refresh_groups:
            try:
                refresh_snapshot = normalize_snapshot({
                    "cards": [], "cells": [], "score": 0, "waits": [],
                    "refreshs": [list(group) for group in refresh_groups],
                    "lockScoreCells": {}, "lockScoreCards": {},
                })
            except (TypeError, ValueError):
                self._clear_pending_protocol()
                self.snapshot_status.setText(
                    "Ответ содержит неподдерживаемые новые группы; жду полный снимок сервера."
                )
                return
            current_ids = {
                card.card_id
                for group in outcome.snapshot.refreshs
                for card in group
            }
            incoming_ids = [
                card.card_id
                for group in refresh_snapshot.refreshs
                for card in group
            ]
            if (len(set(incoming_ids)) != len(incoming_ids)
                    or current_ids.intersection(incoming_ids)):
                self._clear_pending_protocol()
                self.snapshot_status.setText(
                    "Новые группы буфера не удалось однозначно сопоставить; жду полный снимок сервера."
                )
                return
            outcome = replace(
                outcome,
                snapshot=replace(
                    outcome.snapshot,
                    refreshs=outcome.snapshot.refreshs + refresh_snapshot.refreshs,
                ),
            )
        if not self._provisional_history or self._provisional_history[-1] != simulation_base:
            self._provisional_history.append(simulation_base)
        self._snapshot_is_provisional = True
        self._pending_protocol_base_snapshot = (
            outcome.snapshot if self._pending_protocol_requests else None
        )
        self._show_snapshot(outcome.snapshot)
        self.status.setText(
            f"Получен ответ на ход #{pending.card_id} → клетка {pending.cell_id}; "
            f"счёт совпал с проверенной моделью.{simulation_note}"
        )
        self.snapshot_status.setText(
            "Ответ на ход получен, счёт совпал; поле и буфер обновлены локально. "
            "Полный серверный снимок заменит их при поступлении."
            if refresh_groups else
            "Ответ на ход получен, счёт совпал; поле обновлено локально. "
            "Полный серверный снимок заменит его при поступлении."
        )
        self.tabs.setCurrentWidget(self.board_tab)

    def _capture_failed(self, message: str) -> None:
        """Показывает только очищенную ошибку собственного инструмента."""
        self._show_status_message(message)
        self.snapshot_status.setText("Ошибка захвата; актуальность последнего снимка не подтверждена.")
        self._invalidate_plan("Источник снимков недоступен.")

    def closeEvent(self, event: QCloseEvent) -> None:
        """Не закрывает окно до подтверждения остановки собственного дерева захвата."""
        self.snapshot_status.setText("Закрытие захвата: последний снимок не является текущим полем.")
        self._pending_plan_reason = None
        if self._plan_worker is not None:
            self._plan_generation += 1
            self._plan_worker.requestInterruption()
            if not self._plan_worker.wait(2000):
                event.ignore()
                self.status.setText("Ожидание остановки расчёта; повторите закрытие.")
                return
        if not self.capture_controller.shutdown():
            event.ignore()
            self.start_button.setEnabled(False)
            self.status.setText("Не удалось подтвердить остановку capture; повторите закрытие")
            return
        super().closeEvent(event)
