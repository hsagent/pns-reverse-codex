from __future__ import annotations

import json
from typing import Any

from PySide6.QtCore import Slot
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

from ..core.gem_master import (
    DEFAULT_NODE_LIMIT,
    DEFAULT_TIME_LIMIT_SECONDS,
    GemBlock,
    GemMasterInput,
    GemMasterMove,
    GemMasterPlanResult,
    parse_gem_master_payload,
    solve_gem_master,
)
from ..core.gem_master_capture import (
    GemMasterBoardSnapshot,
    GemMasterReducerOutcome,
)
from ..core.gem_master_data import GEM_MASTER_PALETTE, GRID_WIDTH
from ..core.tetromino_adapters import list_capture_adapters, select_capture_adapter
from ..core.tetromino_listener import find_game_connection
from .gem_master_board import GemMasterBoardView
from .gem_master_capture_controller import GemMasterCaptureController
from .gem_master_search_worker import GemMasterSearchWorker
from .search_worker import CallableSearchWorker, start_callable_search


DEFAULT_INPUT: dict[str, Any] = {
    "floor_mode": "bottom_up",
    "blocks": [
        {"id": 1, "x": 0, "floor": 0, "configId": 3},
        {"id": 2, "x": 3, "floor": 0, "configId": 3},
        {"id": 3, "x": 0, "floor": 1, "configId": 2},
    ],
    "refresh": [1002, 2321],
    "increaseId": 3,
    "passScore": 0,
    "randomSeed": 7,
    "limits": {
        "time_limit_seconds": 3.0,
        "node_limit": 25000,
        "early_burn_bonus": False,
        "strict_height_penalty": False,
    },
}


def _block_color_label(block: GemBlock | None) -> str:
    if block is None:
        return "—"
    if block.is_gray:
        return "серый"
    if block.special:
        return "радужный ★"
    name, _rgb = GEM_MASTER_PALETTE.get(block.color_id, ("самоцвет", (180, 180, 180)))
    return name


def _snapshot_from_input(puzzle: GemMasterInput, revision: int) -> GemMasterBoardSnapshot:
    is_win = puzzle.state.is_target_reached() and not puzzle.state.is_game_over()
    return GemMasterBoardSnapshot(
        state=puzzle.state,
        revision=revision,
        pass_id=puzzle.state.pass_id,
        source="json",
        is_win=is_win,
        sync_required=False,
    )


class GemMasterWindow(QMainWindow):
    """Компактный визуальный решатель и непрерывный монитор Мастера самоцветов."""

    def __init__(self, parent=None) -> None:
        super().__init__(parent)
        self.setFont(QFont("Segoe UI", 10))
        self.setWindowTitle("Мастер самоцветов / Gem Master")
        self.resize(900, 720)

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

        self.auto_recalc = QCheckBox("Автопересчёт")
        self.auto_recalc.setChecked(True)
        self.auto_recalc.setToolTip("Автоматически пересчитывать маршрут при изменении поля не по плану")
        toolbar.addWidget(self.auto_recalc)

        self.progress_button = QPushButton("Пересчитать")
        self.progress_button.setToolTip("Рассчитать оптимальную серию сдвигов от текущего поля")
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

        self.board_view = GemMasterBoardView()
        board_layout.addWidget(self.board_view, stretch=1)

        self.play_hint = QLabel("Включите монитор и откройте «Мастер самоцветов»")
        self.play_hint.setWordWrap(True)
        self.play_hint.setStyleSheet("font-size: 16px; font-weight: 700; color: #7ae0a8;")
        board_layout.addWidget(self.play_hint)

        self.play_status = QLabel("Пассивный перехват TCP без вмешательства в клиент")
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

        heuristics_row = QHBoxLayout()
        self.early_burn_checkbox = QCheckBox("Раннее сжигание (early_burn_bonus)")
        self.strict_height_checkbox = QCheckBox("Строгий штраф высоты (strict_height_penalty)")
        heuristics_row.addWidget(self.early_burn_checkbox)
        heuristics_row.addWidget(self.strict_height_checkbox)
        heuristics_row.addStretch()
        json_layout.addLayout(heuristics_row)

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

        json_layout.addWidget(
            QLabel("JSON поля (поддерживается серверный DTO или floor_mode='bottom_up')")
        )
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
        self._current_snapshot: GemMasterBoardSnapshot | None = None
        self._board_revision = 0
        self._rebase_floor_revision = 0
        self._pending_search_revision: int | None = None
        self._move_history: dict[int, GemMasterMove] = {}
        self._planned_moves: list[GemMasterMove] = []
        self._step_index = 0
        self._last_outcome_kind = "idle"
        self._monitor_active = False
        self._last_traffic_diagnostics: dict[str, object] | None = None
        self._last_client_candidates: tuple[tuple[int, int], ...] = ()
        self._last_server_event_note: str = ""
        self.search_worker: GemMasterSearchWorker | None = None
        self._offline_worker: CallableSearchWorker | None = None

        self.capture_controller = GemMasterCaptureController(self)
        self.capture_controller.status_changed.connect(self.capture_status.setText)
        self.capture_controller.running_changed.connect(self._capture_running_changed)
        self.capture_controller.reducer_outcome_ready.connect(self._on_reducer_outcome)
        self.capture_controller.client_move_candidate.connect(self._on_client_move_candidate)
        self.capture_controller.traffic_changed.connect(self._traffic_changed)
        self.capture_controller.failed.connect(self._capture_failed)

        self.setCentralWidget(central)
        self.refresh_interfaces()
        self.board_view.set_board(())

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
            self._move_history.clear()
            self._last_client_candidates = ()
            self._last_server_event_note = ""
            self._rebase_floor_revision = self._board_revision + 1
            self._pending_search_revision = None
            self._set_remaining_moves([])
            self.board_view.set_board(())
            self.board_view.setEnabled(False)
            self.progress_button.setEnabled(False)
            self.board_counts.setText("Ожидание свежего поля игры")
            self.play_hint.setText("Откройте «Мастер самоцветов» — жду снимок уровня")
            self.play_status.setText("После загрузки уровня подсказка рассчитается автоматически")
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

    def _on_client_move_candidate(self, candidates: object) -> None:
        """Фиксирует исходящий запрос клиента только в диагностике."""
        if not isinstance(candidates, list):
            return
        pairs = tuple(
            dict.fromkeys(
                (int(item["block_id"]), int(item["new_x"]))
                for item in candidates
                if isinstance(item, dict)
                and type(item.get("block_id")) is int
                and type(item.get("new_x")) is int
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
            f"подтверждённых ходов: {diagnostics.get('move_confirmations', 0)}; "
            f"отказов: {diagnostics.get('rejected_events', 0)}; "
            f"маркеры: {marker_text}; структура: {shape_text}"
        )
        if self._last_client_candidates:
            formatted = ", ".join(f"id={bid}→кол.{nx + 1}" for bid, nx in self._last_client_candidates)
            status += f"; последний запрос клиента: {formatted} (ожидает/сверен с ACK сервера)"
        if self._last_server_event_note:
            status += f"; последнее событие сервера: {self._last_server_event_note}"
        self.traffic_status.setText(status)

    def _configured_limits(self) -> tuple[float, int, bool, bool]:
        early_burn = self.early_burn_checkbox.isChecked()
        strict_height = self.strict_height_checkbox.isChecked()
        try:
            raw = json.loads(self.input.toPlainText())
            if isinstance(raw, dict) and isinstance(raw.get("limits"), dict):
                limits = raw["limits"]
                t = float(limits.get("time_limit_seconds", DEFAULT_TIME_LIMIT_SECONDS))
                n = int(limits.get("node_limit", DEFAULT_NODE_LIMIT))
                if isinstance(limits.get("early_burn_bonus"), bool) and not early_burn:
                    early_burn = limits["early_burn_bonus"]
                if isinstance(limits.get("strict_height_penalty"), bool) and not strict_height:
                    strict_height = limits["strict_height_penalty"]
                if t > 0 and n > 0:
                    return t, n, early_burn, strict_height
        except (ValueError, TypeError):
            pass
        return DEFAULT_TIME_LIMIT_SECONDS, DEFAULT_NODE_LIMIT, early_burn, strict_height

    def _render_board_counts(self, snapshot: GemMasterBoardSnapshot) -> None:
        if snapshot.sync_required:
            self.board_counts.setText("Требуется полный снимок уровня")
            return
        state = snapshot.state
        parts = [
            f"Блоков: {len(snapshot.blocks)}",
            f"высота: {state.get_max_height()}/10",
            f"очередь: {snapshot.known_queue_depth}/{len(state.remaining_refresh)}",
        ]
        if state.target_score is not None:
            parts.append(f"очки: {state.pass_score}/{state.target_score}")
        else:
            parts.append(f"очки: {state.pass_score}")
        if snapshot.pass_id is not None:
            parts.append(f"уровень #{snapshot.pass_id}")
        elif snapshot.challenge_pass_id is not None:
            parts.append(f"этап #{snapshot.challenge_pass_id}")
        if snapshot.sn is not None:
            parts.append(f"ход sn={snapshot.sn}")
        self.board_counts.setText(" · ".join(parts))

    def _sync_board_view_and_json(self, snapshot: GemMasterBoardSnapshot) -> None:
        time_limit, node_limit, early_burn, strict_height = self._configured_limits()
        has_content = bool(snapshot.blocks) or bool(snapshot.state.remaining_refresh) or snapshot.is_win
        self.board_view.setEnabled(not snapshot.sync_required and has_content)
        highlight = self._current_highlight()
        next_row = snapshot.state.remaining_refresh[0] if snapshot.state.remaining_refresh else None
        self.board_view.set_board(
            snapshot.blocks,
            next_row_id=next_row,
            refresh_queue=snapshot.state.remaining_refresh,
            extra_refresh=snapshot.state.extra_refresh,
            increase_id=snapshot.state.increase_id,
            random_seed=snapshot.state.random_seed,
            highlight=highlight,
        )
        self._render_board_counts(snapshot)
        if not snapshot.sync_required and has_content:
            self.input.setPlainText(
                json.dumps(
                    snapshot.to_solver_payload(
                        time_limit_seconds=time_limit,
                        node_limit=node_limit,
                        early_burn_bonus=early_burn,
                        strict_height_penalty=strict_height,
                    ),
                    ensure_ascii=False,
                    indent=2,
                )
            )
        active_worker = self.search_worker is not None and self.search_worker.isRunning()
        can_recalc = bool(snapshot.blocks) and not snapshot.sync_required and not active_worker
        self.progress_button.setEnabled(can_recalc)

    def _current_highlight(self) -> tuple[int, int] | None:
        if (
            self._current_snapshot is None
            or self._current_snapshot.sync_required
            or not self._planned_moves
        ):
            return None
        move = self._planned_moves[0]
        for b in self._current_snapshot.blocks:
            if b.block_id == move.block_id and 0 <= move.new_x and move.new_x + b.length <= GRID_WIDTH:
                return (move.block_id, move.new_x)
        return None

    def _find_block(
        self,
        block_id: int,
        snapshot: GemMasterBoardSnapshot | None = None,
    ) -> GemBlock | None:
        snap = snapshot if snapshot is not None else self._current_snapshot
        if snap is None:
            return None
        for b in snap.blocks:
            if b.block_id == block_id:
                return b
        return None

    def _format_move_for_snapshot(
        self,
        move: GemMasterMove,
        snapshot: GemMasterBoardSnapshot | None = None,
    ) -> str:
        blk = self._find_block(move.block_id, snapshot)
        dst_col_human = move.new_x + 1
        if blk is not None:
            direction = "вправо" if move.new_x > blk.x else "влево"
            span_end = move.new_x + blk.length
            span_text = f"кол. {dst_col_human}" if blk.length == 1 else f"кол. {dst_col_human}–{span_end}"
            return (
                f"Блок #{move.block_id} (ряд {blk.floor + 1}, {_block_color_label(blk)}) "
                f"→ {direction} на {span_text}"
            )
        return f"Блок #{move.block_id} → колонка {dst_col_human} (x={move.new_x})"

    def _describe_moves_payload(
        self,
        moves: list[GemMasterMove] | tuple[GemMasterMove, ...],
        snapshot: GemMasterBoardSnapshot | None = None,
    ) -> list[dict[str, Any]]:
        snap = snapshot if snapshot is not None else self._current_snapshot
        sim_state = snap.state if snap is not None else None
        steps: list[dict[str, Any]] = []
        for idx, move in enumerate(moves):
            blk = None
            if sim_state is not None:
                for candidate in sim_state.blocks:
                    if candidate.block_id == move.block_id:
                        blk = candidate
                        break
            entry: dict[str, Any] = {
                "order": idx + 1,
                "block_id": move.block_id,
                "new_x": move.new_x,
                "target_column_1based": move.new_x + 1,
            }
            if blk is not None:
                entry["from_x"] = blk.x
                entry["from_column_1based"] = blk.x + 1
                entry["row_1based"] = blk.floor + 1
                entry["length"] = blk.length
                entry["color"] = _block_color_label(blk)
            steps.append(entry)
            if sim_state is not None and blk is not None:
                try:
                    sim_state = sim_state.apply_move(move.block_id, move.new_x)
                except ValueError:
                    sim_state = None
        return steps

    def _on_reducer_outcome(self, outcome: object) -> None:
        if not isinstance(outcome, GemMasterReducerOutcome):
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

        if outcome.status == "act_info_applied":
            self._last_server_event_note = "метаданные события (GEM_MASTER_INFO)"
            if self._last_traffic_diagnostics is not None:
                self._render_traffic_status(self._last_traffic_diagnostics)
            if outcome.snapshot is not None and outcome.changed:
                self._current_snapshot = outcome.snapshot
                self._render_board_counts(outcome.snapshot)
            elif self._current_snapshot is None:
                self.play_hint.setText("Меню «Мастер самоцветов» открыто — начните или продолжите уровень")
            return

        if outcome.status == "quit_applied":
            self._last_server_event_note = "выход из уровня (QUIT_PASS)"
            if self._last_traffic_diagnostics is not None:
                self._render_traffic_status(self._last_traffic_diagnostics)
            self.play_status.setText("Вы вышли из уровня; откройте уровень для продолжения")
            return

        snapshot = outcome.snapshot
        if snapshot is None:
            return

        if outcome.status == "snapshot_applied":
            self._board_revision += 1
            self._rebase_floor_revision = self._board_revision
            self._move_history.clear()
            self._current_snapshot = snapshot
            self._set_remaining_moves([])
            self._sync_board_view_and_json(snapshot)
            self._last_server_event_note = (
                f"снимок ({snapshot.source}, блоков={len(snapshot.blocks)}, "
                f"очки={snapshot.state.pass_score})"
            )
            if self._last_traffic_diagnostics is not None:
                self._render_traffic_status(self._last_traffic_diagnostics)

            if snapshot.is_win:
                self._pending_search_revision = None
                self._set_solution_status("full_solution", "Уровень пройден: целевой счёт достигнут!")
                self._show_step()
            elif snapshot.state.is_game_over():
                self._pending_search_revision = None
                self._set_solution_status("no_solution", "Поле заполнено до верхнего ряда (Game Over).")
                self._show_step()
            elif outcome.is_initial_or_new_round or self.auto_recalc.isChecked():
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

        if outcome.status == "move_applied":
            prev_snapshot = self._current_snapshot
            self._board_revision += 1
            self._current_snapshot = snapshot
            applied = outcome.applied_move
            move_text = (
                self._format_move_for_snapshot(applied, prev_snapshot)
                if applied is not None
                else "сдвиг блока"
            )
            self._last_server_event_note = (
                f"ACK {move_text} (очки={snapshot.state.pass_score})"
            )
            if self._last_traffic_diagnostics is not None:
                self._render_traffic_status(self._last_traffic_diagnostics)

            if snapshot.is_win:
                self._rebase_floor_revision = self._board_revision
                self._pending_search_revision = None
                self._move_history.clear()
                self._set_remaining_moves([])
                self._sync_board_view_and_json(snapshot)
                self._set_solution_status("full_solution", "Уровень пройден!")
                self._show_step()
                return

            if snapshot.state.is_game_over():
                self._rebase_floor_revision = self._board_revision
                self._pending_search_revision = None
                self._move_history.clear()
                self._set_remaining_moves([])
                self._sync_board_view_and_json(snapshot)
                self._set_solution_status("no_solution", "Поле заполнено до верхнего ряда.")
                self._show_step()
                return

            if self._pending_search_revision is not None:
                self._pending_search_revision = self._board_revision

            if applied is not None:
                self._move_history[self._board_revision] = applied

            if self._planned_moves and applied is not None and applied == self._planned_moves[0]:
                remaining = self._planned_moves[1:]
                self._set_remaining_moves(remaining)
                self._sync_board_view_and_json(snapshot)
                if remaining:
                    self._set_solution_status(
                        self._last_outcome_kind,
                        f"Ход подтверждён; осталось {len(remaining)} ходов по текущему горизонту.",
                    )
                    self._show_step()
                elif self.auto_recalc.isChecked() and snapshot.blocks:
                    self._rebase_floor_revision = self._board_revision
                    self._move_history.clear()
                    self._request_progress_for_current_board()
                else:
                    self._set_solution_status(
                        "manual_required",
                        "Запланированная серия выполнена. Нажмите «Пересчитать» для следующего горизонта.",
                    )
                    self._show_step()
            else:
                self._set_remaining_moves([])
                self._sync_board_view_and_json(snapshot)
                if self.search_worker is not None and self.search_worker.isRunning():
                    self._set_solution_status(
                        "pending",
                        "Поле обновлено; ожидаю результат активного расчёта.",
                    )
                elif self.auto_recalc.isChecked() and snapshot.blocks:
                    self._rebase_floor_revision = self._board_revision
                    self._move_history.clear()
                    self._request_progress_for_current_board()
                else:
                    self.plan_summary.setText(
                        "Прежний маршрут не соответствует полю; доступен ручной пересчёт."
                    )
                    self._set_solution_status(
                        "manual_required",
                        "Ход отличается от маршрута. Поле обновлено — нажмите «Пересчитать».",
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
            puzzle = parse_gem_master_payload(json.loads(self.input.toPlainText()))
        except (ValueError, TypeError, KeyError, json.JSONDecodeError) as exc:
            QMessageBox.warning(self, "Некорректный ввод", str(exc))
            return
        self._board_revision += 1
        self._rebase_floor_revision = self._board_revision
        self._move_history.clear()
        self._current_snapshot = _snapshot_from_input(puzzle, self._board_revision)
        self._set_remaining_moves([])
        self._sync_board_view_and_json(self._current_snapshot)
        if self._current_snapshot.is_win:
            self._set_solution_status("full_solution", "Целевой счёт уровня уже достигнут.")
            self._show_step()
            self.tabs.setCurrentWidget(self.board_tab)
            self.settings_button.setChecked(False)
            return
        self._request_progress_for_current_board(
            override_limits=(
                puzzle.time_limit_seconds,
                puzzle.node_limit,
                puzzle.early_burn_bonus,
                puzzle.strict_height_penalty,
            )
        )

    def plan_progress(self) -> None:
        """Ручной пересчёт маршрута по кнопке «Пересчитать»."""
        if not self._monitor_active and self._current_snapshot is None:
            self.load_json_to_board()
            return
        if (
            self._current_snapshot is None
            or self._current_snapshot.sync_required
            or not self._current_snapshot.blocks
        ):
            return
        self._rebase_floor_revision = self._board_revision
        self._move_history.clear()
        self._set_remaining_moves([])
        self.board_view.set_highlight(None)
        self._request_progress_for_current_board()

    def _request_progress_for_current_board(
        self,
        *,
        override_limits: tuple[float, int, bool, bool] | None = None,
    ) -> None:
        if (
            self._current_snapshot is None
            or self._current_snapshot.sync_required
            or not self._current_snapshot.blocks
        ):
            return
        if self.search_worker is not None and self.search_worker.isRunning():
            self._pending_search_revision = self._board_revision
            self.search_worker.requestInterruption()
            self.plan_summary.setText(
                "Поле обновлено; текущий поиск прерывается для запуска свежего расчёта."
            )
            self._set_solution_status("pending", "Обновление маршрута в очереди…")
            return
        time_limit, node_limit, early_burn, strict_height = (
            override_limits or self._configured_limits()
        )
        puzzle = GemMasterInput(
            state=self._current_snapshot.state,
            time_limit_seconds=time_limit,
            node_limit=node_limit,
            early_burn_bonus=early_burn,
            strict_height_penalty=strict_height,
        )
        self._start_progress_search(puzzle, self._board_revision)

    def _start_progress_search(self, puzzle: GemMasterInput, revision: int) -> None:
        if self.search_worker is not None and self.search_worker.isRunning():
            return
        self._pending_search_revision = None
        self.progress_button.setEnabled(False)
        self.plan_summary.setText("Поиск маршрута запущен в фоне, GUI остаётся отзывчивым…")
        self._set_solution_status("pending", "Выполняется расчёт оптимальных сдвигов…")
        worker = GemMasterSearchWorker(puzzle, revision, self)
        self.search_worker = worker
        worker.result_ready.connect(self._apply_progress_result)
        worker.failed.connect(self._search_failed)
        worker.finished.connect(self._search_finished)
        worker.start()

    def _consumed_moves_since(self, start_revision: int) -> list[GemMasterMove] | None:
        consumed: list[GemMasterMove] = []
        for rev in range(start_revision + 1, self._board_revision + 1):
            move = self._move_history.get(rev)
            if move is None:
                return None
            consumed.append(move)
        return consumed

    @Slot(int, object)
    def _apply_progress_result(self, revision: int, result: object) -> None:
        if not isinstance(result, GemMasterPlanResult):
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
                if self.auto_recalc.isChecked() and self._current_snapshot.blocks:
                    self._pending_search_revision = self._board_revision
                    return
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
            f"Ходов в маршруте: {len(moves)}; очередь: {result.queue_processed}/{result.available_queue_depth}; "
            f"макс. высота: {result.max_height_in_path}; узлов: {result.visited_nodes}; статус={result.termination}"
        )
        self._set_solution_status(result.outcome, result.message)
        self.tabs.setCurrentWidget(self.board_tab)
        self.settings_button.setChecked(False)
        self._show_step()

    @Slot(int, str)
    def _search_failed(self, revision: int, message: str) -> None:
        if revision != self._board_revision:
            return
        self._set_solution_status("no_solution", f"Ошибка поиска: {message}")
        QMessageBox.warning(self, "Gem Master search", message)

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
            and bool(self._current_snapshot.blocks)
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

    def _set_remaining_moves(self, moves: list[GemMasterMove]) -> None:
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
            self.play_hint.setText("Откройте «Мастер самоцветов» — жду снимок уровня")
            self.play_status.setText("После загрузки уровня подсказка рассчитается автоматически")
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
                self.play_hint.setText("Уровень пройден!")
            elif self._current_snapshot is not None and self._current_snapshot.state.is_game_over():
                self.play_hint.setText("Поле переполнено (Game Over)")
            elif "отличается" in self.solution_status.text():
                self.play_hint.setText("Ход мимо маршрута — нажмите «Пересчитать»")
            elif "Нажмите «Пересчитать»" in self.solution_status.text():
                self.play_hint.setText("Поле обновлено — нажмите «Пересчитать»")
            else:
                self.play_hint.setText("Нет активного маршрута — нажмите «Пересчитать»")
            return

        next_move = self._planned_moves[0]
        self.play_hint.setText(self._format_move_for_snapshot(next_move, self._current_snapshot))
        self.board_view.set_highlight(self._current_highlight())

        inspected_idx = max(0, min(self._step_index, len(self._planned_moves) - 1))
        inspected = self._planned_moves[inspected_idx]
        if inspected_idx == 0:
            step_desc = self._format_move_for_snapshot(inspected, self._current_snapshot)
        else:
            step_desc = f"Блок #{inspected.block_id} → колонка {inspected.new_x + 1} (x={inspected.new_x})"
        self.current_step.setText(
            f"Шаг {inspected_idx + 1}/{len(self._planned_moves)}: {step_desc}"
        )

    def _set_solution_status(self, outcome: str, message: str) -> None:
        colors = {
            "full_solution": "#7ae0a8",
            "queue_horizon": "#7ae0a8",
            "gray_horizon": "#ffd166",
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
            compact = "Рассчитываю оптимальную серию сдвигов…"
            self.play_hint.setText("Поле обновлено — идёт расчёт…")
        elif outcome == "sync_required":
            compact = "Нужен полный снимок уровня с сервера"
        elif self._planned_moves:
            if outcome == "gray_horizon":
                compact = f"Ходов до неизвестной строки: {len(self._planned_moves)}"
            elif outcome == "full_solution":
                compact = f"Победная серия: осталось {len(self._planned_moves)} ходов"
            else:
                compact = f"Серия на горизонт очереди: осталось {len(self._planned_moves)} ходов"
        elif self._current_snapshot is not None and self._current_snapshot.is_win:
            compact = "Целевой счёт уровня набран"
        elif outcome == "manual_required":
            compact = "Нажмите «Пересчитать» для расчёта следующего горизонта"
        elif outcome == "limit_reached":
            compact = "Поиск остановлен по лимиту времени/узлов"
        else:
            compact = "Безопасный сдвиг не найден"
        self.play_status.setText(compact)
        self.play_status.setToolTip(message)

    def solve_puzzle(self) -> None:
        if self._offline_worker is not None and self._offline_worker.isRunning():
            return
        try:
            raw = json.loads(self.input.toPlainText())
            early_burn_bonus = self.early_burn_checkbox.isChecked() or None
            strict_height_penalty = self.strict_height_checkbox.isChecked() or None
        except (ValueError, TypeError, KeyError, json.JSONDecodeError) as exc:
            QMessageBox.warning(self, "Некорректный ввод", str(exc))
            return

        def on_result(result) -> None:
            self.output.setPlainText(json.dumps(result.to_dict(), ensure_ascii=False, indent=2))
            if result.moves or result.outcome == "full_solution":
                self._set_solution_status(result.outcome, result.message)
            else:
                self._set_solution_status("no_solution", result.message)

        start_callable_search(
            self,
            self.solve_json_button,
            lambda: solve_gem_master(
                raw,
                early_burn_bonus=early_burn_bonus,
                strict_height_penalty=strict_height_penalty,
            ),
            on_result,
            lambda message: QMessageBox.warning(self, "Ошибка решения", message),
        )

    def closeEvent(self, event) -> None:
        if not self.capture_controller.shutdown():
            event.ignore()
            self.capture_status.setText("Не удалось подтвердить остановку Gem Master capture")
            return
        if self.search_worker is not None and self.search_worker.isRunning():
            self.search_worker.requestInterruption()
            self.search_worker.wait(10000)
        if self._offline_worker is not None and self._offline_worker.isRunning():
            self._offline_worker.requestInterruption()
            if not self._offline_worker.wait(30000):
                event.ignore()
                return
        super().closeEvent(event)
