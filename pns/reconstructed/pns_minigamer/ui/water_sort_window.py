from __future__ import annotations

import json
from typing import Any

from PySide6.QtCore import Slot
from PySide6.QtGui import QFont
from PySide6.QtWidgets import (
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
from ..core.water_sort import (
    UNKNOWN_COLOR,
    WATER_SORT_PALETTE,
    WaterSortInput,
    WaterSortMove,
    WaterSortPlanResult,
    _is_solved,
    count_unknown_layers,
    is_unknown_color,
    parse_water_sort_payload,
    solve_water_sort,
)
from ..core.water_sort_capture import (
    WaterSortBoardSnapshot,
    WaterSortBottle,
    WaterSortReducerOutcome,
)
from .water_sort_board import WaterSortBoardView
from .water_sort_capture_controller import WaterSortCaptureController
from .water_sort_search_worker import WaterSortSearchWorker
from .search_worker import CallableSearchWorker, start_callable_search


DEFAULT_INPUT: dict[str, Any] = {
    "bottles": [["R", "B"], ["B", "R"], []],
    "capacities": [2, 2, 2],
    "limits": {"time_limit_seconds": 5.0, "node_limit": 200000},
}


def _color_display_name(color: Any) -> str:
    if is_unknown_color(color):
        return "?"
    if type(color) is int and color in WATER_SORT_PALETTE:
        name, _rgb = WATER_SORT_PALETTE[color]
        return f"{color} ({name})"
    return str(color)


def _snapshot_from_input(puzzle: WaterSortInput, revision: int) -> WaterSortBoardSnapshot:
    ids = puzzle.bottle_ids or tuple(range(1, len(puzzle.bottles) + 1))
    bottles = tuple(
        WaterSortBottle(
            bottle_id=ids[index],
            display_number=index + 1,
            capacity=puzzle.capacities[index],
            layers=tuple(
                UNKNOWN_COLOR if is_unknown_color(layer) else layer
                for layer in bottle
            ),
        )
        for index, bottle in enumerate(puzzle.bottles)
    )
    is_win = _is_solved(puzzle.bottles, puzzle.capacities) and count_unknown_layers(puzzle.bottles) == 0
    return WaterSortBoardSnapshot(
        bottles=bottles,
        revision=revision,
        is_win=is_win,
        sync_required=False,
    )


class WaterSortWindow(QMainWindow):
    """Компактный визуальный решатель и непрерывный монитор Water Sort."""

    def __init__(self, parent=None) -> None:
        super().__init__(parent)
        self.setFont(QFont("Segoe UI", 10))
        self.setWindowTitle("Water Sort")
        self.resize(820, 680)

        central = QWidget()
        root = QVBoxLayout(central)
        root.setContentsMargins(12, 10, 12, 10)

        toolbar = QHBoxLayout()
        self.sniff_button = QPushButton("Включить монитор")
        self.sniff_button.clicked.connect(self.start_sniffer)
        self.stop_sniff_button = QPushButton("Остановить монитор")
        self.stop_sniff_button.setEnabled(False)
        self.stop_sniff_button.setVisible(False)
        self.stop_sniff_button.clicked.connect(self.stop_sniffer)
        toolbar.addWidget(self.sniff_button)
        toolbar.addWidget(self.stop_sniff_button)

        self.monitor_status = QLabel("Монитор выключен")
        self.monitor_status.setStyleSheet("color: #b5bdc9;")
        toolbar.addWidget(self.monitor_status)
        toolbar.addStretch()

        self.progress_button = QPushButton("Пересчитать")
        self.progress_button.setToolTip("Рассчитать маршрут от текущего подтверждённого состояния колб")
        self.progress_button.clicked.connect(self.plan_progress)
        toolbar.addWidget(self.progress_button)

        self.settings_button = QPushButton("Настройки")
        self.settings_button.setCheckable(True)
        self.settings_button.toggled.connect(self._toggle_diagnostics)
        toolbar.addWidget(self.settings_button)
        root.addLayout(toolbar)

        self.tabs = QTabWidget()
        self.tabs.tabBar().hide()
        root.addWidget(self.tabs)

        # Main compact board tab
        self.board_tab = QWidget()
        board_layout = QVBoxLayout(self.board_tab)
        board_layout.setContentsMargins(0, 8, 0, 0)
        self.board_counts = QLabel("Ожидание поля игры")
        self.board_counts.setStyleSheet("color: #b5bdc9; font-size: 13px;")
        board_layout.addWidget(self.board_counts)

        self.board_view = WaterSortBoardView()
        board_layout.addWidget(self.board_view, stretch=1)

        self.play_hint = QLabel("Включите монитор и откройте Water Sort")
        self.play_hint.setWordWrap(True)
        self.play_hint.setStyleSheet("font-size: 16px; font-weight: 700; color: #7ae0a8;")
        board_layout.addWidget(self.play_hint)

        self.play_status = QLabel("Пересчёт при старте поля, раскрытии «?» или по кнопке")
        self.play_status.setStyleSheet("color: #b5bdc9;")
        board_layout.addWidget(self.play_status)

        # Settings & diagnostics tab
        self.json_tab = QScrollArea()
        self.json_tab.setWidgetResizable(True)
        diagnostics = QWidget()
        json_layout = QVBoxLayout(diagnostics)
        self.json_tab.setWidget(diagnostics)

        json_layout.addWidget(QLabel("Настройки и диагностика"))
        source_actions = QHBoxLayout()
        source_actions.addWidget(QLabel("Источник:"))
        self.source_combo = QComboBox()
        self.source_combo.addItem("Auto — единственный поток", "auto")
        self.source_combo.addItem("PC — game.exe", "pc")
        self.source_combo.addItem("LDPlayer", "ldplayer")
        self.source_combo.setCurrentIndex(self.source_combo.findData("ldplayer"))
        source_actions.addWidget(self.source_combo)

        source_actions.addWidget(QLabel("Npcap-интерфейс:"))
        self.interface_combo = QComboBox()
        self.interface_combo.addItem("Автоматически по IP игры", "auto")
        source_actions.addWidget(self.interface_combo)

        self.refresh_interfaces_button = QPushButton("Обновить интерфейсы")
        self.refresh_interfaces_button.clicked.connect(self.refresh_interfaces)
        source_actions.addWidget(self.refresh_interfaces_button)
        json_layout.addLayout(source_actions)

        self.capture_status = QLabel("Npcap монитор не запущен")
        self.capture_status.setWordWrap(True)
        json_layout.addWidget(self.capture_status)

        self.traffic_status = QLabel("Трафик: прослушивание не запущено")
        self.traffic_status.setWordWrap(True)
        json_layout.addWidget(self.traffic_status)

        self.plan_summary = QLabel("Маршрут ещё не рассчитан")
        self.plan_summary.setWordWrap(True)
        json_layout.addWidget(self.plan_summary)

        self.solution_status = QLabel("Статус решения ещё не определён")
        self.solution_status.setWordWrap(True)
        json_layout.addWidget(self.solution_status)

        self.current_step = QLabel("Пошаговая подсказка ещё не рассчитана")
        self.current_step.setWordWrap(True)
        self.current_step.setStyleSheet("font-size: 15px; font-weight: 700; color: #7ae0a8;")
        json_layout.addWidget(self.current_step)

        navigation = QHBoxLayout()
        previous_button = QPushButton("Назад")
        previous_button.clicked.connect(self.previous_step)
        next_button = QPushButton("Следующая")
        next_button.clicked.connect(self.next_step)
        navigation.addWidget(previous_button)
        navigation.addWidget(next_button)
        json_layout.addLayout(navigation)

        json_layout.addWidget(QLabel("JSON пробирок (слои снизу вверх, '?' или 0 — скрытый слой)"))
        self.input = QPlainTextEdit(json.dumps(DEFAULT_INPUT, ensure_ascii=False, indent=2))
        self.input.setMinimumHeight(150)
        json_layout.addWidget(self.input)

        offline_buttons = QHBoxLayout()
        apply_json_button = QPushButton("Показать JSON на доске и рассчитать")
        apply_json_button.clicked.connect(self.load_json_to_board)
        solve_button = QPushButton("Полное решение JSON (офлайн)")
        solve_button.clicked.connect(self.solve_puzzle)
        self.solve_json_button = solve_button
        offline_buttons.addWidget(apply_json_button)
        offline_buttons.addWidget(solve_button)
        json_layout.addLayout(offline_buttons)

        self.output = QPlainTextEdit()
        self.output.setReadOnly(True)
        self.output.setMinimumHeight(150)
        json_layout.addWidget(self.output)

        self.tabs.addTab(self.board_tab, "Доска")
        self.tabs.addTab(self.json_tab, "Настройки")

        # Internal state
        self._current_snapshot: WaterSortBoardSnapshot | None = None
        self._board_revision = 0
        self._rebase_floor_revision = 0
        self._pending_search_revision: int | None = None
        self._pour_history: dict[int, WaterSortMove] = {}  # target_rev -> move applied from target_rev-1
        self._planned_moves: list[WaterSortMove] = []
        self._step_index = 0
        self._last_outcome_kind = "idle"
        self._monitor_active = False
        self._last_traffic_diagnostics: dict[str, object] | None = None
        self._last_client_candidates: tuple[tuple[int, int], ...] = ()
        self._last_server_event_note: str = ""
        self.search_worker: WaterSortSearchWorker | None = None
        self._offline_worker: CallableSearchWorker | None = None

        self.capture_controller = WaterSortCaptureController(self)
        self.capture_controller.status_changed.connect(self.capture_status.setText)
        self.capture_controller.running_changed.connect(self._capture_running_changed)
        self.capture_controller.reducer_outcome_ready.connect(self._on_reducer_outcome)
        self.capture_controller.client_pour_candidate.connect(self._on_client_pour_candidate)
        self.capture_controller.traffic_changed.connect(self._traffic_changed)
        self.capture_controller.failed.connect(self._capture_failed)

        self.setCentralWidget(central)
        self.refresh_interfaces()
        self.board_view.set_bottles(())

    def _toggle_diagnostics(self, visible: bool) -> None:
        self.tabs.setCurrentWidget(self.json_tab if visible else self.board_tab)
        self.settings_button.setText("К игре" if visible else "Настройки")

    def refresh_interfaces(self, _checked: bool = False) -> None:
        if self.capture_controller.running:
            return
        selected = self.interface_combo.currentData()
        try:
            adapters = list_capture_adapters()
        except (OSError, ValueError) as exc:
            self.capture_status.setText(str(exc))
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

    def _capture_running_changed(self, running: bool) -> None:
        self._monitor_active = running
        if running:
            self._current_snapshot = None
            self._pour_history.clear()
            self._last_client_candidates = ()
            self._last_server_event_note = ""
            self._rebase_floor_revision = self._board_revision + 1
            self._pending_search_revision = None
            self._set_remaining_moves([])
            self.board_view.set_bottles(())
            self.board_view.setEnabled(False)
            self.progress_button.setEnabled(False)
            self.board_counts.setText("Ожидание свежего поля игры")
            self.play_hint.setText("Откройте Water Sort — жду снимок колб")
            self.play_status.setText("После загрузки подсказка появится автоматически")
            self.traffic_status.setText(
                "Трафик: слушаю выбранное игровое TCP-подключение; жду пакет сервера."
            )
        else:
            if self.traffic_status.text().startswith("Трафик: слушаю"):
                self.traffic_status.setText("Трафик: прослушивание остановлено.")
            self.board_view.setEnabled(True)
            active_worker = self.search_worker is not None and self.search_worker.isRunning()
            self.progress_button.setEnabled(not active_worker)
        self.sniff_button.setEnabled(not running)
        self.stop_sniff_button.setEnabled(running)
        self.sniff_button.setVisible(not running)
        self.stop_sniff_button.setVisible(running)
        self.monitor_status.setText("● Монитор работает" if running else "Монитор выключен")
        self.monitor_status.setStyleSheet("color: #7ae0a8;" if running else "color: #b5bdc9;")
        self.source_combo.setEnabled(not running)
        self.interface_combo.setEnabled(not running)
        self.refresh_interfaces_button.setEnabled(not running)

    def _capture_failed(self, message: str) -> None:
        self.capture_status.setText(f"Ошибка capture: {message}")
        self.monitor_status.setText("Ошибка монитора")
        self.play_status.setText("Проверьте подключение в настройках")
        self.play_status.setToolTip(message)
        QMessageBox.warning(self, "Npcap capture", message)

    def _on_client_pour_candidate(self, candidates: object) -> None:
        """Фиксирует исходящий запрос только в диагностике; поле не меняет без ACK сервера."""
        if not isinstance(candidates, list):
            return
        pairs = tuple(
            dict.fromkeys(
                (int(item["source_bottle_id"]), int(item["target_bottle_id"]))
                for item in candidates
                if isinstance(item, dict)
                and type(item.get("source_bottle_id")) is int
                and type(item.get("target_bottle_id")) is int
            )
        )
        if not pairs:
            return
        self._last_client_candidates = pairs
        if self._last_traffic_diagnostics is not None:
            self._render_traffic_status(self._last_traffic_diagnostics)

    def _traffic_changed(self, diagnostics: object) -> None:
        if not isinstance(diagnostics, dict):
            return
        self._last_traffic_diagnostics = dict(diagnostics)
        self._render_traffic_status(diagnostics)

    def _render_traffic_status(self, diagnostics: dict[str, object]) -> None:
        server_markers = diagnostics.get("server_markers", [])
        client_markers = diagnostics.get("client_markers", [])
        marker_text = (
            "сервер: "
            + (", ".join(str(m) for m in server_markers) or "—")
            + "; клиент: "
            + (", ".join(str(m) for m in client_markers) or "—")
        )
        server_shapes = diagnostics.get("server_json_shapes", [])
        if not isinstance(server_shapes, list) or not server_shapes:
            server_shapes = [diagnostics.get("server_json_shape", [])]
        client_shape = diagnostics.get("client_json_shape", [])

        rendered_shapes = []
        for shape in server_shapes[-6:]:
            if isinstance(shape, (list, tuple)):
                paths = [str(p) for p in shape[:14]]
                rendered_shapes.append("{" + " | ".join(paths) + "}")
        shape_text = (
            "сервер ["
            + (" ⇢ ".join(rendered_shapes) or "—")
            + "]; клиент ["
            + (" | ".join(str(p) for p in client_shape) or "—")
            + "]"
        )
        status = (
            "Трафик потока: сервер "
            f"{diagnostics.get('server_payload_records', 0)} payload / "
            f"{diagnostics.get('server_payload_bytes', 0)} байт; "
            f"клиент: {diagnostics.get('client_payload_records', 0)} payload / "
            f"{diagnostics.get('client_payload_bytes', 0)} байт; "
            f"снимков: {diagnostics.get('full_snapshots', 0)}; "
            f"подтверждённых переливаний: {diagnostics.get('pour_confirmations', 0)}; "
            f"отказов: {diagnostics.get('rejected_events', 0)}; "
            f"маркеры: {marker_text}; структура: {shape_text}"
        )
        if self._last_client_candidates:
            formatted = ", ".join(f"id={s}→{d}" for s, d in self._last_client_candidates)
            status += f"; последний запрос клиента: {formatted} (ожидает/сверен с ACK сервера)"
        if self._last_server_event_note:
            status += f"; последнее событие сервера: {self._last_server_event_note}"
        self.traffic_status.setText(status)

    def _configured_limits(self) -> tuple[float, int]:
        try:
            raw = json.loads(self.input.toPlainText())
            if isinstance(raw, dict) and isinstance(raw.get("limits"), dict):
                limits = raw["limits"]
                t = float(limits.get("time_limit_seconds", 5.0))
                n = int(limits.get("node_limit", 200_000))
                if t > 0 and n > 0:
                    return t, n
        except (ValueError, TypeError):
            pass
        return 5.0, 200_000

    def _render_board_counts(self, snapshot: WaterSortBoardSnapshot) -> None:
        if snapshot.sync_required or not snapshot.bottles:
            self.board_counts.setText("Требуется полный снимок поля (перезайдите на уровень)")
            return
        parts = [
            f"Колб: {len(snapshot.bottles)}",
            f"пустых: {snapshot.empty_bottles_count}",
            f"скрытых «?»: {snapshot.unknown_layers_count}",
        ]
        if snapshot.challenge_pass_id is not None:
            parts.append(f"уровень #{snapshot.challenge_pass_id}")
        self.board_counts.setText(" · ".join(parts))

    def _sync_board_view_and_json(self, snapshot: WaterSortBoardSnapshot) -> None:
        time_limit, node_limit = self._configured_limits()
        self.board_view.setEnabled(not snapshot.sync_required and bool(snapshot.bottles))
        highlight = self._current_highlight()
        self.board_view.set_bottles(snapshot.bottles, highlight=highlight)
        self._render_board_counts(snapshot)
        if snapshot.bottles and not snapshot.sync_required:
            self.input.setPlainText(
                json.dumps(
                    snapshot.to_solver_payload(
                        time_limit_seconds=time_limit,
                        node_limit=node_limit,
                    ),
                    ensure_ascii=False,
                    indent=2,
                )
            )
        active_worker = self.search_worker is not None and self.search_worker.isRunning()
        can_recalc = bool(snapshot.bottles) and not snapshot.sync_required and not active_worker
        self.progress_button.setEnabled(can_recalc)

    def _current_highlight(self) -> tuple[int, int] | None:
        if (
            self._current_snapshot is None
            or self._current_snapshot.sync_required
            or not self._planned_moves
        ):
            return None
        move = self._planned_moves[0]
        count = len(self._current_snapshot.bottles)
        if 0 <= move.source < count and 0 <= move.destination < count:
            return (move.source, move.destination)
        return None

    def _format_move_for_snapshot(
        self,
        move: WaterSortMove,
        snapshot: WaterSortBoardSnapshot | None = None,
    ) -> str:
        snap = snapshot if snapshot is not None else self._current_snapshot
        if snap is not None and 0 <= move.source < len(snap.bottles) and 0 <= move.destination < len(snap.bottles):
            src_num = snap.bottles[move.source].display_number
            dst_num = snap.bottles[move.destination].display_number
        else:
            src_num = move.source + 1
            dst_num = move.destination + 1
        return f"Колба {src_num} → {dst_num}"

    def _describe_moves_payload(
        self,
        moves: list[WaterSortMove] | tuple[WaterSortMove, ...],
        snapshot: WaterSortBoardSnapshot | None = None,
    ) -> list[dict[str, Any]]:
        snap = snapshot if snapshot is not None else self._current_snapshot
        steps: list[dict[str, Any]] = []
        for idx, move in enumerate(moves):
            if snap is not None and 0 <= move.source < len(snap.bottles) and 0 <= move.destination < len(snap.bottles):
                src_bottle = snap.bottles[move.source]
                dst_bottle = snap.bottles[move.destination]
                src_num = src_bottle.display_number
                dst_num = dst_bottle.display_number
                src_id = src_bottle.bottle_id
                dst_id = dst_bottle.bottle_id
            else:
                src_num = move.source + 1
                dst_num = move.destination + 1
                src_id = src_num
                dst_id = dst_num
            steps.append(
                {
                    "order": idx + 1,
                    "source_number": src_num,
                    "destination_number": dst_num,
                    "source_bottle_id": src_id,
                    "destination_bottle_id": dst_id,
                    "source_index": move.source,
                    "destination_index": move.destination,
                    "count": move.count,
                    "color": "?" if is_unknown_color(move.color) else move.color,
                }
            )
        return steps

    def _on_reducer_outcome(self, outcome: object) -> None:
        if not isinstance(outcome, WaterSortReducerOutcome):
            return

        if outcome.status in ("duplicate", "ignored_stale"):
            self._last_server_event_note = outcome.status
            if self._last_traffic_diagnostics is not None:
                self._render_traffic_status(self._last_traffic_diagnostics)
            return

        if outcome.status == "rejected":
            self._last_server_event_note = f"отказ (result={outcome.error_code})"
            if self._last_traffic_diagnostics is not None:
                self._render_traffic_status(self._last_traffic_diagnostics)
            self.play_status.setToolTip(
                f"Последний запрос отклонён сервером (код {outcome.error_code}); поле не изменено."
            )
            return

        snapshot = outcome.snapshot
        if snapshot is None:
            return

        if outcome.status == "sync_required" or snapshot.sync_required:
            self._board_revision += 1
            self._rebase_floor_revision = self._board_revision + 1
            self._pending_search_revision = None
            self._pour_history.clear()
            self._current_snapshot = snapshot
            self._set_remaining_moves([])
            self._sync_board_view_and_json(snapshot)
            self._last_server_event_note = "sync_required"
            if self._last_traffic_diagnostics is not None:
                self._render_traffic_status(self._last_traffic_diagnostics)
            self._set_solution_status(
                "sync_required",
                "Пропущено базовое состояние или несопоставленная дельта. Переоткройте уровень в игре.",
            )
            self._show_step()
            return

        if outcome.status == "snapshot_applied":
            self._board_revision += 1
            self._rebase_floor_revision = self._board_revision
            self._pour_history.clear()
            self._current_snapshot = snapshot
            self._set_remaining_moves([])
            self._sync_board_view_and_json(snapshot)
            self._last_server_event_note = (
                f"полный снимок ({len(snapshot.bottles)} колб, скрытых={snapshot.unknown_layers_count})"
            )
            if self._last_traffic_diagnostics is not None:
                self._render_traffic_status(self._last_traffic_diagnostics)

            if snapshot.is_win:
                self._pending_search_revision = None
                self._set_solution_status("full_solution", "Уровень завершён: все колбы собраны.")
                self._show_step()
            elif outcome.is_initial_or_new_round or outcome.revealed_layers:
                self._request_progress_for_current_board()
            else:
                if self._pending_search_revision is not None:
                    self._pending_search_revision = self._board_revision
                self._set_solution_status(
                    "manual_required",
                    "Поле обновлено снимком. Для расчёта маршрута нажмите «Пересчитать».",
                )
                self._show_step()
            return

        if outcome.status == "pour_applied":
            self._board_revision += 1
            self._current_snapshot = snapshot
            applied = outcome.applied_move
            move_text = self._format_move_for_snapshot(applied, snapshot) if applied else "переливание"
            reveal_count = len(outcome.revealed_layers)
            self._last_server_event_note = (
                f"ACK {move_text}" + (f", раскрыто слоёв: {reveal_count}" if reveal_count else "")
            )
            if self._last_traffic_diagnostics is not None:
                self._render_traffic_status(self._last_traffic_diagnostics)

            if snapshot.is_win:
                self._rebase_floor_revision = self._board_revision
                self._pending_search_revision = None
                self._pour_history.clear()
                self._set_remaining_moves([])
                self._sync_board_view_and_json(snapshot)
                self._set_solution_status("full_solution", "Уровень завершён!")
                self._show_step()
                return

            if outcome.revealed_layers:
                self._rebase_floor_revision = self._board_revision
                self._pour_history.clear()
                self._set_remaining_moves([])
                self._sync_board_view_and_json(snapshot)
                self._request_progress_for_current_board()
                return

            # If a reveal/manual search is already queued behind an active worker,
            # ensure it runs against this latest board revision once the worker stops.
            if self._pending_search_revision is not None:
                self._pending_search_revision = self._board_revision

            # Ordinary pour without newly revealed layers: record in history for in-flight worker rebasing
            if applied is not None:
                self._pour_history[self._board_revision] = applied

            if self._planned_moves and applied is not None and applied == self._planned_moves[0]:
                remaining = self._planned_moves[1:]
                self._set_remaining_moves(remaining)
                self._sync_board_view_and_json(snapshot)
                if remaining:
                    self._set_solution_status(
                        self._last_outcome_kind,
                        f"Ход {move_text} подтверждён; осталось {len(remaining)} ходов по маршруту.",
                    )
                else:
                    self._set_solution_status(
                        "manual_required",
                        "Запланированные ходы выполнены. Нажмите «Пересчитать» при необходимости.",
                    )
                self._show_step()
            else:
                self._set_remaining_moves([])
                self._sync_board_view_and_json(snapshot)
                if self.search_worker is not None and self.search_worker.isRunning():
                    self._set_solution_status(
                        "pending",
                        "Поле обновлено; ожидаю результат уже запущенного расчёта.",
                    )
                else:
                    self.plan_summary.setText(
                        "Прежний маршрут не соответствует полю; доступен ручной пересчёт."
                    )
                    self._set_solution_status(
                        "manual_required",
                        "Ход отличается от маршрута. Поле обновлено — нажмите «Пересчитать».",
                    )
                    self._show_step()
            return

        if outcome.status == "bottle_info_applied":
            self._board_revision += 1
            self._rebase_floor_revision = self._board_revision
            self._pour_history.clear()
            self._current_snapshot = snapshot
            self._set_remaining_moves([])
            self._sync_board_view_and_json(snapshot)
            self._last_server_event_note = (
                f"bottleInfo (колб={len(snapshot.bottles)}, раскрыто={len(outcome.revealed_layers)})"
            )
            if self._last_traffic_diagnostics is not None:
                self._render_traffic_status(self._last_traffic_diagnostics)

            if snapshot.is_win:
                self._pending_search_revision = None
                self._set_solution_status("full_solution", "Уровень завершён!")
                self._show_step()
            elif outcome.revealed_layers:
                self._request_progress_for_current_board()
            else:
                if self._pending_search_revision is not None:
                    self._pending_search_revision = self._board_revision
                self._set_solution_status(
                    "manual_required",
                    "Состояние колб изменено предметом. Нажмите «Пересчитать».",
                )
                self._show_step()

    def load_json_to_board(self) -> None:
        """Загружает JSON из вкладки настроек на визуальную доску и запускает расчёт."""
        if self._monitor_active:
            QMessageBox.information(
                self,
                "Монитор активен",
                "Остановите монитор перед ручной загрузкой JSON на доску.",
            )
            return
        try:
            puzzle = parse_water_sort_payload(json.loads(self.input.toPlainText()))
        except (ValueError, TypeError, KeyError, json.JSONDecodeError) as exc:
            QMessageBox.warning(self, "Некорректный ввод", str(exc))
            return
        self._board_revision += 1
        self._rebase_floor_revision = self._board_revision
        self._pour_history.clear()
        self._current_snapshot = _snapshot_from_input(puzzle, self._board_revision)
        self._set_remaining_moves([])
        self._sync_board_view_and_json(self._current_snapshot)
        if self._current_snapshot.is_win:
            self._set_solution_status("full_solution", "Все колбы уже собраны.")
            self._show_step()
            self.tabs.setCurrentWidget(self.board_tab)
            self.settings_button.setChecked(False)
            return
        self._request_progress_for_current_board(
            override_limits=(puzzle.time_limit_seconds, puzzle.node_limit)
        )

    def plan_progress(self) -> None:
        """Ручной пересчёт маршрута по кнопке «Пересчитать»."""
        if not self._monitor_active and self._current_snapshot is None:
            self.load_json_to_board()
            return
        if self._current_snapshot is None or self._current_snapshot.sync_required or not self._current_snapshot.bottles:
            return
        self._rebase_floor_revision = self._board_revision
        self._pour_history.clear()
        self._set_remaining_moves([])
        self.board_view.set_highlight(None)
        self._request_progress_for_current_board()

    def _request_progress_for_current_board(
        self,
        *,
        override_limits: tuple[float, int] | None = None,
    ) -> None:
        if self._current_snapshot is None or self._current_snapshot.sync_required or not self._current_snapshot.bottles:
            return
        if self.search_worker is not None and self.search_worker.isRunning():
            self._pending_search_revision = self._board_revision
            self.plan_summary.setText(
                "Поле обновлено; текущий поиск завершается, затем автоматически запустится новый."
            )
            self._set_solution_status("pending", "Обновление маршрута в очереди…")
            return
        time_limit, node_limit = override_limits or self._configured_limits()
        puzzle = WaterSortInput(
            bottles=self._current_snapshot.puzzle_state,
            capacities=self._current_snapshot.capacities,
            time_limit_seconds=time_limit,
            node_limit=node_limit,
            bottle_ids=self._current_snapshot.bottle_ids,
        )
        self._start_progress_search(puzzle, self._board_revision)

    def _start_progress_search(self, puzzle: WaterSortInput, revision: int) -> None:
        if self.search_worker is not None and self.search_worker.isRunning():
            return
        self._pending_search_revision = None
        self.progress_button.setEnabled(False)
        self.plan_summary.setText("Поиск маршрута запущен в фоне, GUI остаётся отзывчивым…")
        self._set_solution_status("pending", "Выполняется расчёт маршрута по известным слоям…")
        worker = WaterSortSearchWorker(puzzle, revision, self)
        self.search_worker = worker
        worker.result_ready.connect(self._apply_progress_result)
        worker.failed.connect(self._search_failed)
        worker.finished.connect(self._search_finished)
        worker.start()

    def _consumed_moves_since(self, start_revision: int) -> list[WaterSortMove] | None:
        consumed: list[WaterSortMove] = []
        for rev in range(start_revision + 1, self._board_revision + 1):
            move = self._pour_history.get(rev)
            if move is None:
                return None
            consumed.append(move)
        return consumed

    @Slot(int, object)
    def _apply_progress_result(
        self,
        revision: int,
        result: object,
    ) -> None:
        if not isinstance(result, WaterSortPlanResult):
            return
        if self._current_snapshot is None or self._current_snapshot.sync_required:
            return
        if self._pending_search_revision is not None:
            return
        if revision < self._rebase_floor_revision:
            return

        moves = list(result.moves)
        if revision != self._board_revision:
            consumed = self._consumed_moves_since(revision)
            if consumed is None or moves[: len(consumed)] != consumed:
                self._set_remaining_moves([])
                self.board_view.set_highlight(None)
                self._set_solution_status(
                    "manual_required",
                    "Ход отличается от найденного маршрута. Нажмите «Пересчитать».",
                )
                self._show_step()
                return
            moves = moves[len(consumed) :]

        self._last_outcome_kind = result.outcome
        steps_payload = self._describe_moves_payload(moves, self._current_snapshot)
        out_dict = result.to_dict()
        out_dict["planned_steps"] = steps_payload
        self.output.setPlainText(json.dumps(out_dict, ensure_ascii=False, indent=2))

        self._set_remaining_moves(moves)
        self.board_view.set_highlight(self._current_highlight())
        self.plan_summary.setText(
            f"Ходов в маршруте: {len(moves)}; скрытых слоёв: {result.unknown_layers}; "
            f"узлов проверено: {result.visited_nodes}; статус={result.termination}"
        )
        self._set_solution_status(result.outcome, result.message)
        self.tabs.setCurrentWidget(self.board_tab)
        self.settings_button.setChecked(False)
        self._show_step()

    @Slot(int, str)
    def _search_failed(self, revision: int, message: str) -> None:
        if revision != self._board_revision:
            if (
                self._pending_search_revision is None
                and revision >= self._rebase_floor_revision
                and self._current_snapshot is not None
                and not self._current_snapshot.sync_required
            ):
                self._set_solution_status(
                    "manual_required",
                    f"Ошибка поиска: {message}. Нажмите «Пересчитать».",
                )
                self._show_step()
            return
        self._set_solution_status("no_solution", f"Ошибка поиска: {message}")
        QMessageBox.warning(self, "Water Sort search", message)

    @Slot()
    def _search_finished(self, worker=None) -> None:
        if worker is None:
            worker = self.sender() or self.search_worker
        if self.search_worker is worker:
            self.search_worker = None
        if worker is not None:
            worker.deleteLater()
        active_worker = self.search_worker is not None and self.search_worker.isRunning()
        can_recalc = (
            self._current_snapshot is not None
            and not self._current_snapshot.sync_required
            and bool(self._current_snapshot.bottles)
            and not active_worker
        )
        if not self._monitor_active and self._current_snapshot is None:
            can_recalc = not active_worker
        self.progress_button.setEnabled(can_recalc)
        if self._pending_search_revision is not None:
            pending_rev = self._pending_search_revision
            self._pending_search_revision = None
            if pending_rev == self._board_revision:
                self._request_progress_for_current_board()

    def _set_remaining_moves(self, moves: list[WaterSortMove]) -> None:
        self._planned_moves = list(moves)
        self._step_index = 0
        try:
            payload = json.loads(self.output.toPlainText())
        except (ValueError, TypeError):
            return
        if isinstance(payload, dict):
            payload["planned_steps"] = self._describe_moves_payload(
                self._planned_moves,
                self._current_snapshot,
            )
            self.output.setPlainText(json.dumps(payload, ensure_ascii=False, indent=2))

    def previous_step(self) -> None:
        if self._planned_moves and self._step_index > 0:
            self._step_index -= 1
            self._show_step()

    def next_step(self) -> None:
        if self._planned_moves and self._step_index < len(self._planned_moves) - 1:
            self._step_index += 1
            self._show_step()

    def _show_step(self) -> None:
        if self._monitor_active and self._current_snapshot is None:
            self.play_hint.setText("Откройте Water Sort — жду снимок колб")
            self.play_status.setText("После загрузки подсказка появится автоматически")
            self.board_view.set_highlight(None)
            return

        if self._current_snapshot is not None and self._current_snapshot.sync_required:
            self.play_hint.setText("Требуется обновление поля — переоткройте уровень")
            self.current_step.setText("Подсказка снята до получения полного снимка")
            self.board_view.set_highlight(None)
            return

        if not self._planned_moves:
            self.current_step.setText("Пошаговая подсказка отсутствует")
            self.board_view.set_highlight(None)
            if self._current_snapshot is not None and self._current_snapshot.is_win:
                self.play_hint.setText("Уровень завершён")
            elif "отличается" in self.solution_status.text():
                self.play_hint.setText("Ход мимо маршрута — нажмите «Пересчитать»")
            elif "Нажмите «Пересчитать»" in self.solution_status.text():
                self.play_hint.setText("Поле обновлено — нажмите «Пересчитать»")
            elif self._last_outcome_kind == "limit_reached":
                self.play_hint.setText("Лимит поиска исчерпан — сделайте ход или «Пересчитать»")
            else:
                self.play_hint.setText("Нет активного маршрута — нажмите «Пересчитать»")
            return

        next_move = self._planned_moves[0]
        next_arrow = self._format_move_for_snapshot(next_move, self._current_snapshot)
        color_label = _color_display_name(next_move.color)
        self.play_hint.setText(f"{next_arrow}  (слоёв: {next_move.count}, цвет: {color_label})")
        self.board_view.set_highlight(self._current_highlight())

        inspected_idx = max(0, min(self._step_index, len(self._planned_moves) - 1))
        inspected = self._planned_moves[inspected_idx]
        inspected_arrow = self._format_move_for_snapshot(inspected, self._current_snapshot)
        self.current_step.setText(
            f"Шаг {inspected_idx + 1}/{len(self._planned_moves)}: {inspected_arrow} "
            f"(×{inspected.count}, цвет {_color_display_name(inspected.color)})"
        )

    def _set_solution_status(self, outcome: str, message: str) -> None:
        colors = {
            "full_solution": "#7ae0a8",
            "reveal_required": "#ffd166",
            "limit_reached": "#ffb86b",
            "no_solution": "#ff6b6b",
            "sync_required": "#ff8f70",
            "manual_required": "#aab1bc",
            "pending": "#aab1bc",
        }
        self.solution_status.setStyleSheet(
            f"font-size: 14px; font-weight: 700; color: {colors.get(outcome, '#aab1bc')};"
        )
        self.solution_status.setText(message)

        if outcome == "pending":
            compact = "Рассчитываю маршрут…"
            self.play_hint.setText("Поле обновлено — идёт расчёт…")
        elif outcome == "sync_required":
            compact = "Нужен полный снимок колб с сервера"
        elif self._planned_moves:
            if outcome == "reveal_required":
                compact = f"Осталось до раскрытия: {len(self._planned_moves)} ходов · пересчёт при новом цвете"
            else:
                compact = f"Осталось ходов: {len(self._planned_moves)} · полное решение"
        elif self._current_snapshot is not None and self._current_snapshot.is_win:
            compact = "Все колбы отсортированы"
        elif outcome == "manual_required":
            compact = "Пересчёт при раскрытии «?» или по кнопке «Пересчитать»"
        elif outcome == "limit_reached":
            compact = "Поиск остановлен по лимиту времени/узлов"
        else:
            compact = "Допустимый маршрут из текущей позиции не найден"
        self.play_status.setText(compact)
        self.play_status.setToolTip(message)

    def solve_puzzle(self) -> None:
        """Parse JSON on the GUI thread and search in a cancellable worker."""
        if self._offline_worker is not None and self._offline_worker.isRunning():
            return
        try:
            puzzle = parse_water_sort_payload(json.loads(self.input.toPlainText()))
        except (ValueError, TypeError, KeyError, json.JSONDecodeError) as exc:
            QMessageBox.warning(self, "Некорректный ввод", str(exc))
            return

        def on_result(result) -> None:
            self.output.setPlainText(json.dumps(result.to_dict(), ensure_ascii=False, indent=2))
            if result.solved:
                self._set_solution_status("full_solution", "Полное офлайн-решение найдено.")
            else:
                self._set_solution_status(
                    "no_solution" if result.termination == "exhausted" else "limit_reached",
                    f"Офлайн-решение не найдено ({result.termination}).",
                )

        start_callable_search(
            self,
            self.solve_json_button,
            lambda: solve_water_sort(
                puzzle.bottles,
                puzzle.capacities,
                time_limit_seconds=puzzle.time_limit_seconds,
                node_limit=puzzle.node_limit,
            ),
            on_result,
            lambda message: QMessageBox.warning(self, "Ошибка решения", message),
        )

    def closeEvent(self, event) -> None:
        if not self.capture_controller.shutdown():
            event.ignore()
            self.capture_status.setText("Не удалось подтвердить остановку Water Sort capture")
            return
        if self.search_worker is not None and self.search_worker.isRunning():
            self.search_worker.wait(30000)
        if self._offline_worker is not None and self._offline_worker.isRunning():
            self._offline_worker.requestInterruption()
            self._offline_worker.wait(10000)
        super().closeEvent(event)
