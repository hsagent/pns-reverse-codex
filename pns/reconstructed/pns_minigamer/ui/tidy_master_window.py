from __future__ import annotations

from dataclasses import replace
import json
from typing import Any

from PySide6.QtCore import QTimer, Slot
from PySide6.QtGui import QFont
from PySide6.QtWidgets import (
    QCheckBox,
    QComboBox,
    QHBoxLayout,
    QLabel,
    QMainWindow,
    QMessageBox,
    QPlainTextEdit,
    QPushButton,
    QScrollArea,
    QTabWidget,
    QVBoxLayout,
    QWidget,
)

from ..core.tetromino_adapters import list_capture_adapters, select_capture_adapter
from ..core.tetromino_listener import find_game_connection
from ..core.tidy_master import (
    DEFAULT_TIME_LIMIT_SECONDS,
    IllegalTidyMoveError,
    TidyBoardState,
    TidyMasterPlanResult,
    TidyMove,
    color_label,
    parse_tidy_master_payload,
    solve_tidy_master,
)
from ..core.tidy_master_capture import (
    TidyMasterBoardSnapshot,
    TidyMasterClientAction,
    TidyMasterReducerOutcome,
    extract_tidy_master_server_events,
    TidyMasterStateReducer,
)
from ..core.tidy_master_layouts import (
    candidate_layouts_for_boxes,
    lookup_local_boxes_sort_layout_by_digest,
)
from .tidy_master_board import TidyMasterBoardView
from .tidy_master_capture_controller import TidyMasterCaptureController
from .tidy_master_search_worker import TidyMasterSearchWorker
from .search_worker import CallableSearchWorker, start_callable_search


DEFAULT_TIDY_MASTER_EXAMPLE = {
    "pass_id": 999,
    "temp_capacity": 15,
    "temp_shelf": [],
    "shelf_zone": [
        {"color": 1, "capacity": 10, "count": 0, "locked": False},
    ],
    "next_shelf_zone": [
        {"color": 3, "capacity": 5, "count": 0, "locked": False},
        {"color": 6, "capacity": 5, "count": 0, "locked": False},
    ],
    "selection_zone": [
        {"num": 1, "books": [1, 1, 1, 1, 1, 6, 6]},
        {"num": 2, "books": [3, 3, 1, 1, 1, 1, 1]},
        {"num": 3, "books": [6, 6, 6, 3, 3, 3]},
    ],
    "time_limit_seconds": 2.0,
}


class TidyMasterWindow(QMainWindow):
    """Окно визуального помощника и пассивного захвата для «Tidy Master / Сортировка книг»."""

    def __init__(
        self,
        parent: QWidget | None = None,
        *,
        title_id: str = "puzzles_survival",
    ) -> None:
        super().__init__(parent)
        self.setWindowTitle("Tidy Master / Сортировка книг")
        self.resize(1100, 860)

        self._title_id = (
            title_id
            if title_id in ("puzzles_survival", "puzzles_conquest", "pns_theme2")
            else "puzzles_survival"
        )
        self._initial_title_id = self._title_id
        self._palette_manually_selected = False
        self._manual_layout_id: int | None = None
        self._layout_context_key: tuple[int | None, int | None, int] | None = None
        self.capture_controller = TidyMasterCaptureController(self)
        self.search_worker: TidyMasterSearchWorker | None = None
        self._offline_worker: CallableSearchWorker | None = None

        self._current_snapshot: TidyMasterBoardSnapshot | None = None
        self._board_revision: int = 0
        self._pending_search_revision: int | None = None
        self._planned_moves: tuple[TidyMove, ...] = ()
        self._step_index: int = 0
        self._no_moves_left: bool = False
        self._monitor_active: bool = False
        self._last_client_box_num: int | None = None
        self._last_server_event_note: str = ""

        central = QWidget()
        root = QVBoxLayout(central)

        # --- Top Passive Capture Toolbar ---
        top_bar = QHBoxLayout()
        top_bar.addWidget(QLabel("Источник:"))
        self.source_combo = QComboBox()
        self.source_combo.addItem("Auto — единственный поток", "auto")
        self.source_combo.addItem("PC — game.exe", "pc")
        self.source_combo.addItem("LDPlayer", "ldplayer")
        self.source_combo.setCurrentIndex(self.source_combo.findData("auto"))
        top_bar.addWidget(self.source_combo)

        top_bar.addWidget(QLabel("Интерфейс:"))
        self.interface_combo = QComboBox()
        top_bar.addWidget(self.interface_combo, stretch=1)

        self.refresh_interfaces_button = QPushButton("Обновить")
        self.refresh_interfaces_button.clicked.connect(self.refresh_interfaces)
        top_bar.addWidget(self.refresh_interfaces_button)

        top_bar.addWidget(QLabel("Палитра:"))
        self.palette_combo = QComboBox()
        self.palette_combo.addItem("Puzzles & Survival", "puzzles_survival")
        self.palette_combo.addItem("Puzzles & Conquest", "puzzles_conquest")
        self.palette_combo.addItem("PNS — Тема 2 (событие)", "pns_theme2")
        self.palette_combo.setCurrentIndex(
            max(0, self.palette_combo.findData(self._title_id))
        )
        self.palette_combo.currentIndexChanged.connect(self._on_palette_changed)
        top_bar.addWidget(self.palette_combo)

        self.sniff_button = QPushButton("Запустить монитор")
        self.sniff_button.clicked.connect(self.start_sniffer)
        top_bar.addWidget(self.sniff_button)

        self.stop_sniff_button = QPushButton("Остановить")
        self.stop_sniff_button.clicked.connect(self.stop_sniffer)
        self.stop_sniff_button.setEnabled(False)
        self.stop_sniff_button.setVisible(False)
        top_bar.addWidget(self.stop_sniff_button)

        self.auto_recalc = QCheckBox("Автопересчёт")
        self.auto_recalc.setChecked(True)
        top_bar.addWidget(self.auto_recalc)
        root.addLayout(top_bar)

        # --- Status Row ---
        status_row = QHBoxLayout()
        self.monitor_status = QLabel("Монитор выключен")
        self.monitor_status.setStyleSheet("color: #b5bdc9;")
        self.capture_status = QLabel("Пассивный режим чтения TCP :8013 (без отправки пакетов).")
        self.capture_status.setStyleSheet("color: #98a2b3;")
        status_row.addWidget(self.monitor_status)
        status_row.addSpacing(12)
        status_row.addWidget(self.capture_status, stretch=1)
        root.addLayout(status_row)

        self.traffic_status = QLabel("Трафик: нет данных")
        self.traffic_status.setStyleSheet("color: #7f8a9c; font-size: 11px;")
        root.addWidget(self.traffic_status)

        # --- Tabs: Assistant Board + JSON / Manual Sandbox ---
        self.tabs = QTabWidget()
        root.addWidget(self.tabs, stretch=1)

        # Tab 1: Visual Assistant
        board_tab = QWidget()
        board_layout = QVBoxLayout(board_tab)

        self.play_hint = QLabel("Загрузите расклад или запустите пассивный монитор")
        self.play_hint.setStyleSheet("font-size: 16px; font-weight: 700; color: #7ae0a8;")
        self.play_hint.setWordWrap(True)
        board_layout.addWidget(self.play_hint)

        self.play_status = QLabel("Ожидание данных уровня «Сортировка книг»…")
        self.play_status.setStyleSheet("color: #b8c4d6;")
        self.play_status.setWordWrap(True)
        board_layout.addWidget(self.play_status)

        nav_row = QHBoxLayout()
        self.prev_button = QPushButton("◀ Пред. шаг")
        self.prev_button.clicked.connect(self.previous_step)
        self.prev_button.setEnabled(False)
        nav_row.addWidget(self.prev_button)

        self.next_button = QPushButton("След. шаг ▶")
        self.next_button.clicked.connect(self.next_step)
        self.next_button.setEnabled(False)
        nav_row.addWidget(self.next_button)

        self.recalc_button = QPushButton("Пересчитать план")
        self.recalc_button.clicked.connect(self.plan_progress)
        nav_row.addWidget(self.recalc_button)

        self.apply_local_button = QPushButton("Применить шаг локально")
        self.apply_local_button.setToolTip(
            "Локальная симуляция выбранного хода на поле помощника (не отправляет ничего в игру)"
        )
        self.apply_local_button.clicked.connect(self.apply_recommended_step_locally)
        self.apply_local_button.setEnabled(False)
        nav_row.addWidget(self.apply_local_button)

        nav_row.addSpacing(8)
        nav_row.addWidget(QLabel("Раскладка:"))
        self.layout_combo = QComboBox()
        self.layout_combo.addItem("Авто", 0)
        self.layout_combo.setToolTip(
            "Схема расположения стопок на полках (на ПК определяется автоматически из клиента игры)"
        )
        self.layout_combo.currentIndexChanged.connect(self._on_layout_combo_changed)
        nav_row.addWidget(self.layout_combo)

        nav_row.addStretch(1)
        self.plan_summary = QLabel("План: —")
        self.plan_summary.setStyleSheet("color: #ced6e2;")
        nav_row.addWidget(self.plan_summary)
        board_layout.addLayout(nav_row)

        self.solution_status = QLabel("Решатель готов")
        self.solution_status.setStyleSheet("color: #8f9bb0; font-size: 12px;")
        board_layout.addWidget(self.solution_status)

        self.scroll_area = QScrollArea()
        self.scroll_area.setWidgetResizable(True)
        self.board_view = TidyMasterBoardView(title_id=self._title_id)
        self.board_view.stack_clicked.connect(self._on_board_stack_clicked)
        self.scroll_area.setWidget(self.board_view)
        board_layout.addWidget(self.scroll_area, stretch=1)

        self.tabs.addTab(board_tab, "Поле помощника")

        # Tab 2: JSON / Offline Test
        json_tab = QWidget()
        json_layout = QVBoxLayout(json_tab)
        mono = QFont("Consolas", 10)

        json_btn_row = QHBoxLayout()
        self.load_json_button = QPushButton("Загрузить JSON на поле")
        self.load_json_button.clicked.connect(self.load_json_to_board)
        json_btn_row.addWidget(self.load_json_button)

        self.solve_json_button = QPushButton("Решить JSON")
        self.solve_json_button.clicked.connect(self.solve_puzzle)
        json_btn_row.addWidget(self.solve_json_button)
        json_btn_row.addStretch(1)
        json_layout.addLayout(json_btn_row)

        json_layout.addWidget(QLabel("Входной JSON (чистый формат или DTO passDto / content):"))
        self.input = QPlainTextEdit()
        self.input.setFont(mono)
        self.input.setPlainText(
            json.dumps(DEFAULT_TIDY_MASTER_EXAMPLE, ensure_ascii=False, indent=2)
        )
        json_layout.addWidget(self.input, stretch=1)

        json_layout.addWidget(QLabel("Результат расчёта:"))
        self.output = QPlainTextEdit()
        self.output.setFont(mono)
        self.output.setReadOnly(True)
        json_layout.addWidget(self.output, stretch=1)

        self.tabs.addTab(json_tab, "JSON / Ручной тест")
        self.setCentralWidget(central)

        # Wire Capture Signals
        self.capture_controller.status_changed.connect(self.capture_status.setText)
        self.capture_controller.running_changed.connect(self._capture_running_changed)
        self.capture_controller.failed.connect(self._capture_failed)
        self.capture_controller.traffic_changed.connect(self._traffic_changed)
        self.capture_controller.client_action_observed.connect(self._on_client_action_observed)
        self.capture_controller.reducer_outcome_ready.connect(self._on_reducer_outcome)

        self.refresh_interfaces()

    def closeEvent(self, event) -> None:  # noqa: ANN001
        self._stop_worker()
        self.capture_controller.shutdown()
        if self._offline_worker is not None and self._offline_worker.isRunning():
            self._offline_worker.requestInterruption()
            if not self._offline_worker.wait(30000):
                event.ignore()
                return
        super().closeEvent(event)

    def _on_palette_changed(self) -> None:
        self._palette_manually_selected = True
        self._title_id = str(self.palette_combo.currentData() or "puzzles_survival")
        self.board_view.set_title_id(self._title_id)
        self._refresh_board_and_labels()

    def _on_layout_combo_changed(self) -> None:
        val = self.layout_combo.currentData()
        self._manual_layout_id = int(val) if isinstance(val, int) and val > 0 else None
        self._refresh_board_and_labels()

    def _sync_layout_combo_options(self, snapshot: TidyMasterBoardSnapshot) -> None:
        board = snapshot.board
        ctx_key = (snapshot.pass_id, snapshot.sort_type, len(board.stacks))
        if ctx_key != self._layout_context_key:
            self._layout_context_key = ctx_key
            self._manual_layout_id = None

        candidates = candidate_layouts_for_boxes(
            [s.box_num for s in board.stacks],
            pass_id=snapshot.pass_id,
            sort_type=snapshot.sort_type,
        )
        auto_resolved = board.resolve_layout()
        auto_suffix = f" (#{auto_resolved.layout_id})" if auto_resolved.layout_id else ""

        self.layout_combo.blockSignals(True)
        try:
            self.layout_combo.clear()
            self.layout_combo.addItem(f"Авто{auto_suffix}", 0)
            for cand in candidates:
                self.layout_combo.addItem(
                    f"#{cand.layout_id} ({cand.boxes_sort})",
                    cand.layout_id,
                )
            target_data = self._manual_layout_id or 0
            idx = self.layout_combo.findData(target_data)
            if idx < 0:
                self._manual_layout_id = None
                idx = 0
            self.layout_combo.setCurrentIndex(idx)
        finally:
            self.layout_combo.blockSignals(False)

    def _maybe_auto_select_theme_palette(self, pass_id: int | None) -> None:
        if self._palette_manually_selected or self._initial_title_id == "puzzles_conquest":
            return
        desired = "pns_theme2" if pass_id is not None and 2000 <= pass_id < 3000 else "puzzles_survival"
        if desired != self._title_id:
            self._title_id = desired
            self.board_view.set_title_id(self._title_id)
            self.palette_combo.blockSignals(True)
            try:
                idx = self.palette_combo.findData(desired)
                if idx >= 0:
                    self.palette_combo.setCurrentIndex(idx)
            finally:
                self.palette_combo.blockSignals(False)

    def _schedule_local_layout_reprobe(self, snapshot: TidyMasterBoardSnapshot) -> None:
        digest = snapshot.layout_lookup_digest
        if not digest or snapshot.board.layout_id is not None:
            return
        for delay_ms in (200, 700):
            QTimer.singleShot(delay_ms, lambda d=digest: self._reprobe_local_layout(d))

    def _reprobe_local_layout(self, expected_digest: str) -> None:
        snap = self._current_snapshot
        if snap is None or snap.layout_lookup_digest != expected_digest:
            return
        if snap.board.layout_id is not None:
            return
        found_lid = lookup_local_boxes_sort_layout_by_digest(expected_digest)
        if found_lid is None:
            return
        updated_board = replace(snap.board, layout_id=found_lid)
        self._current_snapshot = replace(snap, board=updated_board)
        self._sync_layout_combo_options(self._current_snapshot)
        self._refresh_board_and_labels()

    def refresh_interfaces(self) -> None:
        selected = self.interface_combo.currentData()
        try:
            adapters = list_capture_adapters()
        except (OSError, ValueError) as exc:
            self.capture_status.setText(str(exc))
            self.interface_combo.clear()
            self.interface_combo.addItem("Автоматически по IP игры", "auto")
            return
        self.interface_combo.clear()
        self.interface_combo.addItem("Автоматически по IP игры", "auto")
        for adapter in adapters:
            self.interface_combo.addItem(
                f"{adapter.name} — {adapter.description}",
                adapter.interface_id,
            )
        index = self.interface_combo.findData(selected)
        self.interface_combo.setCurrentIndex(max(0, index))

    def start_sniffer(self) -> None:
        try:
            connection = find_game_connection(str(self.source_combo.currentData()))
            selected = self.interface_combo.currentData()
            adapter = select_capture_adapter(
                list_capture_adapters(),
                connection.local_ip,
                selected_interface=None if selected == "auto" else str(selected),
            )
        except (OSError, ValueError) as exc:
            self._capture_failed(str(exc))
            return
        self.capture_status.setText(
            f"Источник {connection.source}/{connection.process_name}; интерфейс {adapter.name}. Запуск…"
        )
        self.capture_controller.start(connection, adapter.interface_id)

    def stop_sniffer(self) -> None:
        self.capture_controller.stop()

    @Slot(bool)
    def _capture_running_changed(self, running: bool) -> None:
        self._monitor_active = running
        self.sniff_button.setEnabled(not running)
        self.sniff_button.setVisible(not running)
        self.stop_sniff_button.setEnabled(running)
        self.stop_sniff_button.setVisible(running)
        self.source_combo.setEnabled(not running)
        self.interface_combo.setEnabled(not running)
        self.refresh_interfaces_button.setEnabled(not running)
        if running:
            self._current_snapshot = None
            self._planned_moves = ()
            self._step_index = 0
            self._no_moves_left = False
            self._last_client_box_num = None
            self._last_server_event_note = ""
            self.board_view.set_board(None)
            self.monitor_status.setText("Монитор активен")
            self.monitor_status.setStyleSheet("color: #7ae0a8; font-weight: 600;")
            self.play_hint.setText("Ожидание входа в уровень «Сортировка книг»…")
            self.play_hint.setStyleSheet("font-size: 16px; font-weight: 700; color: #7ae0a8;")
            self.play_status.setText("Слушаем TCP-поток :8013 в режиме чтения")
            self.apply_local_button.setEnabled(False)
        else:
            self.monitor_status.setText("Монитор выключен")
            self.monitor_status.setStyleSheet("color: #b5bdc9;")
            self._refresh_board_and_labels()

    @Slot(str)
    def _capture_failed(self, message: str) -> None:
        self.capture_status.setText(f"Ошибка захвата: {message}")
        self.play_status.setText(f"Ошибка монитора: {message}")
        self.monitor_status.setText("Ошибка монитора")
        self.monitor_status.setStyleSheet("color: #ff8787; font-weight: 600;")

    @Slot(object)
    def _traffic_changed(self, stats: object) -> None:
        if not isinstance(stats, dict):
            return
        srv_rec = stats.get("server_records", 0)
        srv_bytes = stats.get("server_bytes", 0)
        cli_rec = stats.get("client_records", 0)
        snaps = stats.get("full_snapshots", 0)
        moves = stats.get("move_confirmations", 0)
        boosters = stats.get("booster_events", 0)
        rej = stats.get("rejected_events", 0)
        markers = ", ".join(stats.get("server_markers", ())[:6]) or "—"
        self.traffic_status.setText(
            f"Трафик S:{srv_rec} ({srv_bytes} B) / C:{cli_rec} | "
            f"снимков: {snaps}, ходов: {moves}, бустеров: {boosters}, откл.: {rej} | маркеры: {markers}"
        )

    @Slot(object)
    def _on_client_action_observed(self, action: object) -> None:
        if isinstance(action, TidyMasterClientAction) and action.box_num is not None:
            self._last_client_box_num = action.box_num

    @Slot(object)
    def _on_reducer_outcome(self, outcome: object) -> None:
        if not isinstance(outcome, TidyMasterReducerOutcome):
            return

        if outcome.status == "sync_required":
            self._last_server_event_note = (
                "Пойман промежуточный ход без начального снимка — перезайдите на уровень в игре."
            )
            self.play_status.setText(self._last_server_event_note)
            return

        if outcome.status == "rejected":
            code = outcome.error_code
            self._last_server_event_note = f"Сервер отклонил действие (код {code})"
            if outcome.snapshot is not None:
                self._apply_snapshot(outcome.snapshot, trigger_search=False)
            else:
                self.play_status.setText(self._last_server_event_note)
            return

        if not outcome.changed or outcome.snapshot is None:
            return

        snap = outcome.snapshot
        if outcome.status == "snapshot_applied":
            level_part = f", уровень #{snap.pass_id}" if snap.pass_id else ""
            self._last_server_event_note = f"Загружен уровень ({snap.source}{level_part}, sn={snap.sn})"
            self._planned_moves = ()
            self._step_index = 0
            self._layout_context_key = None
            self._manual_layout_id = None
            self._apply_snapshot(snap, trigger_search=True)
            self._schedule_local_layout_reprobe(snap)
            return

        if outcome.status == "booster_applied":
            b_name = {
                "magnet": "Магнит",
                "skip": "Смена тележки",
                "recycle": "Возврат с полки",
            }.get(outcome.booster_kind or "", outcome.booster_kind or "бустер")
            self._last_server_event_note = f"Применён бустер «{b_name}» (sn={snap.sn})"
            self._planned_moves = ()
            self._step_index = 0
            self._apply_snapshot(snap, trigger_search=True)
            return

        if outcome.status in ("move_applied", "move_desync"):
            col_txt = (
                color_label(outcome.moved_color, self._title_id)
                if outcome.moved_color is not None
                else "книги"
            )
            adv_txt = ", смена тележки!" if outcome.cart_advanced else ""
            desync_txt = " [требуется сверка]" if outcome.status == "move_desync" else ""
            if outcome.clicked_box_num is not None:
                self._last_server_event_note = (
                    f"Ход sn={snap.sn}: стопка #{outcome.clicked_box_num} "
                    f"({col_txt} ×{outcome.moved_count}{adv_txt}){desync_txt}"
                )
            else:
                self._last_server_event_note = f"Обновление sn={snap.sn}{adv_txt}{desync_txt}"

            remaining = self._planned_moves[self._step_index :]
            matched_plan = (
                outcome.status == "move_applied"
                and not outcome.cart_advanced
                and bool(remaining)
                and remaining[0].kind == "click"
                and remaining[0].box_num == outcome.clicked_box_num
            )
            if matched_plan:
                self._step_index += 1
                self._apply_snapshot(snap, trigger_search=self.auto_recalc.isChecked())
            else:
                self._planned_moves = ()
                self._step_index = 0
                self._apply_snapshot(snap, trigger_search=True)

    def _parse_editor_snapshot(self, raw_payload: Any) -> TidyMasterBoardSnapshot:
        if not isinstance(raw_payload, dict):
            raise ValueError("Корень JSON должен быть объектом")

        # Try wire envelope extraction first if raw APK DTO was pasted
        events = extract_tidy_master_server_events(raw_payload)
        for ev in events:
            if ev.kind == "full_snapshot":
                reducer = TidyMasterStateReducer()
                out = reducer.apply(ev)
                if out.snapshot is not None:
                    self._board_revision += 1
                    return TidyMasterBoardSnapshot(
                        board=out.snapshot.board,
                        revision=self._board_revision,
                        sn=out.snapshot.sn,
                        pass_id=out.snapshot.pass_id,
                        sort_type=out.snapshot.sort_type,
                        source="json_dto",
                        is_win=out.snapshot.is_win,
                        sync_required=False,
                    )

        board, _limit = parse_tidy_master_payload(raw_payload)
        self._board_revision += 1
        return TidyMasterBoardSnapshot(
            board=board,
            revision=self._board_revision,
            sn=0,
            pass_id=board.pass_id,
            sort_type=board.sort_type,
            source="manual_json",
            is_win=board.is_solved,
            sync_required=False,
        )

    def load_json_to_board(self) -> None:
        try:
            payload = json.loads(self.input.toPlainText())
            snap = self._parse_editor_snapshot(payload)
        except (ValueError, TypeError, KeyError, json.JSONDecodeError) as exc:
            QMessageBox.warning(self, "Некорректный ввод", str(exc))
            return
        self._last_server_event_note = "Загружен расклад из JSON"
        self._planned_moves = ()
        self._step_index = 0
        self._apply_snapshot(snap, trigger_search=True, sync_input_editor=False)

    def solve_puzzle(self) -> None:
        if self._offline_worker is not None and self._offline_worker.isRunning():
            return
        try:
            payload = json.loads(self.input.toPlainText())
            if not isinstance(payload, dict):
                raise ValueError("Tidy Master root must be an object")
            snap = self._parse_editor_snapshot(payload)
            _, time_limit = parse_tidy_master_payload(snap.to_solver_payload())
        except (ValueError, TypeError, KeyError, json.JSONDecodeError) as exc:
            QMessageBox.warning(self, "Некорректный ввод", str(exc))
            return

        def on_result(result) -> None:
            self.output.setPlainText(json.dumps(result, ensure_ascii=False, indent=2))
            self._last_server_event_note = "Выполнено офлайн-решение JSON"
            self._planned_moves = ()
            self._step_index = 0
            self._apply_snapshot(snap, trigger_search=True, sync_input_editor=False)

        start_callable_search(
            self,
            self.solve_json_button,
            lambda: solve_tidy_master(snap.board, time_limit_seconds=time_limit),
            on_result,
            lambda message: QMessageBox.warning(self, "Ошибка решения", message),
        )

    def plan_progress(self) -> None:
        if self._current_snapshot is None:
            self.load_json_to_board()
            return
        self._start_search(self._current_snapshot)

    def previous_step(self) -> None:
        if self._step_index > 0:
            self._step_index -= 1
            self._refresh_board_and_labels()

    def next_step(self) -> None:
        if self._step_index + 1 < len(self._planned_moves):
            self._step_index += 1
            self._refresh_board_and_labels()

    def apply_recommended_step_locally(self) -> None:
        if self._monitor_active or self._current_snapshot is None:
            return
        remaining = self._planned_moves[self._step_index :]
        if not remaining:
            return
        mv = remaining[0]
        if mv.box_num is None:
            return
        self._simulate_local_box_click(mv.box_num)

    @Slot(int)
    def _on_board_stack_clicked(self, box_num: int) -> None:
        if self._monitor_active or self._current_snapshot is None:
            return
        self._simulate_local_box_click(box_num)

    def _simulate_local_box_click(self, box_num: int) -> None:
        snap = self._current_snapshot
        if snap is None or self._monitor_active:
            return
        try:
            next_board = snap.board.apply_move(box_num)
        except IllegalTidyMoveError as exc:
            self.play_status.setText(f"Ход недоступен: {exc}")
            return
        self._board_revision += 1
        new_snap = TidyMasterBoardSnapshot(
            board=next_board,
            revision=self._board_revision,
            sn=snap.sn + 1,
            pass_id=snap.pass_id,
            sort_type=snap.sort_type,
            source="local_sim",
            is_win=next_board.is_solved,
            sync_required=False,
        )
        self._last_server_event_note = f"Локально симулирован клик по стопке #{box_num}"
        remaining = self._planned_moves[self._step_index :]
        if remaining and remaining[0].box_num == box_num:
            self._step_index += 1
            self._apply_snapshot(new_snap, trigger_search=self.auto_recalc.isChecked())
        else:
            self._planned_moves = ()
            self._step_index = 0
            self._apply_snapshot(new_snap, trigger_search=True)

    def _apply_snapshot(
        self,
        snapshot: TidyMasterBoardSnapshot,
        *,
        trigger_search: bool,
        sync_input_editor: bool = True,
    ) -> None:
        self._current_snapshot = snapshot
        self._board_revision = max(self._board_revision + 1, snapshot.revision)
        self._maybe_auto_select_theme_palette(snapshot.pass_id)
        self._sync_layout_combo_options(snapshot)
        if sync_input_editor:
            self.input.setPlainText(
                json.dumps(snapshot.to_solver_payload(), ensure_ascii=False, indent=2)
            )
        self._refresh_board_and_labels()
        if snapshot.is_win or snapshot.board.is_phase_complete:
            self._stop_worker()
            return
        if trigger_search:
            self._start_search(snapshot)

    def _start_search(self, snapshot: TidyMasterBoardSnapshot) -> None:
        self._stop_worker()
        rev = self._board_revision
        self._pending_search_revision = rev
        worker = TidyMasterSearchWorker(
            snapshot.board,
            revision=rev,
            time_limit_seconds=DEFAULT_TIME_LIMIT_SECONDS,
            parent=self,
        )
        worker.result_ready.connect(self._on_search_result)
        worker.failed.connect(self._on_search_failed)
        self.search_worker = worker
        worker.start()

    def _stop_worker(self) -> None:
        if self.search_worker is not None:
            if self.search_worker.isRunning():
                self.search_worker.requestInterruption()
                self.search_worker.wait(1500)
            self.search_worker = None

    @Slot(int, object)
    def _on_search_result(self, revision: int, result_obj: object) -> None:
        if revision != self._board_revision or not isinstance(result_obj, TidyMasterPlanResult):
            return
        self._pending_search_revision = None
        self._planned_moves = result_obj.moves
        self._no_moves_left = result_obj.no_moves_left
        self._step_index = 0

        summary_dict = {
            "solved": result_obj.solved,
            "phase_complete": result_obj.phase_complete,
            "termination": result_obj.termination,
            "optimal": result_obj.optimal,
            "no_moves_left": result_obj.no_moves_left,
            "best_box_num": None if result_obj.first_move is None else result_obj.first_move.box_num,
            "box_sequence": list(result_obj.box_sequence),
            "moves": [m.to_dict() for m in result_obj.moves],
            "expansions": result_obj.expansions,
            "elapsed_seconds": round(result_obj.elapsed_seconds, 4),
            "peak_temporary": result_obj.peak_temporary,
            "delivered_to_carts": result_obj.delivered_to_carts,
            "removed_source_books": result_obj.removed_source_books,
            "remaining_source_books": result_obj.remaining_source_books,
            "empty_stacks": result_obj.empty_stacks,
        }
        self.output.setPlainText(json.dumps(summary_dict, ensure_ascii=False, indent=2))
        horizon_note = (
            "полное решение уровня"
            if result_obj.solved
            else "закрытие известных тележек"
            if result_obj.phase_complete
            else "лучшее продвижение"
        )
        self.plan_summary.setText(
            f"План: {len(result_obj.moves)} ход(ов) ({horizon_note}, пик буфера: {result_obj.peak_temporary})"
        )
        opt_label = "оптимально" if result_obj.optimal else result_obj.termination
        self.solution_status.setText(
            f"Узлов проверено: {result_obj.expansions} за {result_obj.elapsed_seconds:.2f} с ({opt_label})"
        )
        self._refresh_board_and_labels()

    @Slot(int, str)
    def _on_search_failed(self, revision: int, error_message: str) -> None:
        if revision != self._board_revision:
            return
        self._pending_search_revision = None
        self.solution_status.setText(f"Ошибка расчёта: {error_message}")
        self.play_status.setText(f"Ошибка решателя: {error_message}")

    def _refresh_board_and_labels(self) -> None:
        snap = self._current_snapshot
        if snap is None:
            self.board_view.set_board(None)
            self.prev_button.setEnabled(False)
            self.next_button.setEnabled(False)
            self.apply_local_button.setEnabled(False)
            return

        board = snap.board
        self.board_view.set_board(
            board,
            planned_moves=self._planned_moves,
            active_step_index=self._step_index,
            layout_override=self._manual_layout_id,
        )

        total_steps = len(self._planned_moves)
        self.prev_button.setEnabled(self._step_index > 0)
        self.next_button.setEnabled(self._step_index + 1 < total_steps)
        self.apply_local_button.setEnabled(
            not self._monitor_active and self._step_index < total_steps
        )

        if snap.is_win or board.is_solved:
            self.play_hint.setText("Уровень полностью пройден! Все книги разложены по тележкам.")
            self.play_hint.setStyleSheet("font-size: 16px; font-weight: 700; color: #69db7c;")
        elif board.active_cart is None:
            self.play_hint.setText(
                "Все известные тележки заполнены — ожидание следующей тележки от сервера."
            )
            self.play_hint.setStyleSheet("font-size: 16px; font-weight: 700; color: #74c0fc;")
        elif self._pending_search_revision is not None and not self._planned_moves:
            self.play_hint.setText("Расчёт оптимальной последовательности стопок…")
            self.play_hint.setStyleSheet("font-size: 16px; font-weight: 700; color: #ffd43b;")
        elif self._step_index < total_steps:
            mv = self._planned_moves[self._step_index]
            col_str = color_label(mv.color or 0, self._title_id)
            dest_parts: list[str] = []
            if mv.direct_to_cart > 0:
                dest_parts.append(f"в тележку: {mv.direct_to_cart}")
            if mv.to_temp_shelf > 0:
                dest_parts.append(f"в буфер: {mv.to_temp_shelf}")
            dest_str = ", ".join(dest_parts) if dest_parts else f"×{mv.count}"
            self.play_hint.setText(
                f"Шаг {self._step_index + 1}/{total_steps}: нажмите стопку #{mv.box_num} — "
                f"{col_str} ×{mv.count} ({dest_str})"
            )
            self.play_hint.setStyleSheet("font-size: 16px; font-weight: 700; color: #69db7c;")
        elif self._no_moves_left or board.is_deadlocked():
            self.play_hint.setText(
                "Легальных кликов без бустеров нет — временная полка заполнена."
            )
            self.play_hint.setStyleSheet("font-size: 16px; font-weight: 700; color: #ff8787;")
        else:
            self.play_hint.setText("Расклад загружен — нажмите «Пересчитать план».")
            self.play_hint.setStyleSheet("font-size: 16px; font-weight: 700; color: #7ae0a8;")

        layout = self.board_view.active_layout or board.resolve_layout()
        meta_parts = [
            f"Стопок: {len(board.stacks)} (раскладка #{layout.layout_id or 'auto'})",
            f"Книг на полках: {board.remaining_stack_books}",
            f"Буфер: {len(board.temp_shelf)}/{board.temp_capacity}",
        ]
        if snap.pass_id:
            meta_parts.insert(0, f"Уровень #{snap.pass_id}")
        if snap.sync_required:
            meta_parts.append("⚠ возможен рассинхрон (перезайдите на экран уровня)")
        if self._last_server_event_note:
            meta_parts.append(self._last_server_event_note)
        self.play_status.setText(" | ".join(meta_parts))
