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

from ..core.solitaire import (
    DEFAULT_TIME_LIMIT_SECONDS,
    SolitaireCard,
    SolitaireInput,
    SolitairePlanResult,
    parse_solitaire_payload,
    solve_solitaire,
)
from ..core.solitaire_capture import (
    SolitaireBoardSnapshot,
    SolitaireClientAction,
    SolitaireReducerOutcome,
    extract_solitaire_server_events,
)
from ..core.tetromino_adapters import list_capture_adapters, select_capture_adapter
from ..core.tetromino_listener import find_game_connection
from .solitaire_board import SolitaireBoardView
from .solitaire_capture_controller import SolitaireCaptureController
from .solitaire_search_worker import SolitaireSearchWorker
from .search_worker import CallableSearchWorker, start_callable_search


DEFAULT_INPUT: dict[str, Any] = {
    "active_card": {"id": 900, "cardBaseId": 105, "colour": 1, "cardType": 1},
    "pyramid": [
        {"id": 1, "cardBaseId": 206, "x": 0, "y": 2, "floor": 1, "show": True, "opera": True, "colour": 2},
        {"id": 2, "cardBaseId": 307, "x": 2, "y": 2, "floor": 1, "show": True, "opera": True, "colour": 3},
        {"id": 3, "cardBaseId": 0, "x": 1, "y": 1, "floor": 2, "show": False, "opera": False, "colour": 0},
    ],
    "deck": [
        {"id": 101, "cardBaseId": 0, "floor": 1, "show": False, "opera": False},
        {"id": 102, "cardBaseId": 0, "floor": 2, "show": False, "opera": False},
    ],
    "streak_current": 1,
    "streak_target": 5,
    "reward_id": 2,
    "time_limit_seconds": 1.5,
}


def _snapshot_from_input(puzzle: SolitaireInput, revision: int) -> SolitaireBoardSnapshot:
    return SolitaireBoardSnapshot(
        pyramid=puzzle.pyramid,
        active_card=puzzle.active_card,
        deck=puzzle.deck,
        revision=revision,
        streak_current=puzzle.streak_current,
        reward_id=puzzle.reward_id,
        source="json",
        is_win=len(puzzle.pyramid) == 0 and puzzle.active_card is not None,
        sync_required=False,
    )


class SolitaireWindow(QMainWindow):
    """Визуальный помощник и пассивный TCP-монитор «Мастера пасьянса» (Solitaire Master)."""

    def __init__(self, parent=None) -> None:
        super().__init__(parent)
        self.setFont(QFont("Segoe UI", 10))
        self.setWindowTitle("Мастер пасьянса / Solitaire Master")
        self.resize(920, 720)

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
        self.auto_recalc.setToolTip("Автоматически пересчитывать оптимальную серию после каждого хода и добора")
        toolbar.addWidget(self.auto_recalc)

        self.progress_button = QPushButton("Пересчитать")
        self.progress_button.setToolTip("Рассчитать самую длинную цепочку ходов от текущего поля")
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

        # Main visual board tab
        self.board_tab = QWidget()
        board_layout = QVBoxLayout(self.board_tab)
        board_layout.setContentsMargins(0, 8, 0, 0)

        self.board_counts = QLabel("Ожидание расклада «Мастер пасьянса»")
        self.board_counts.setStyleSheet("color: #b5bdc9; font-size: 13px;")
        board_layout.addWidget(self.board_counts)

        self.board_view = SolitaireBoardView()
        board_layout.addWidget(self.board_view, stretch=1)

        self.play_hint = QLabel("Включите монитор и откройте «Мастер пасьянса»")
        self.play_hint.setWordWrap(True)
        self.play_hint.setStyleSheet("font-size: 16px; font-weight: 700; color: #7ae0a8;")
        board_layout.addWidget(self.play_hint)

        self.play_status = QLabel("Пассивный перехват TCP без вмешательства в игровой клиент")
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

        self.plan_summary = QLabel("Серия ещё не рассчитана")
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
            QLabel("JSON состояния пасьянса (поддерживается формат решателя или серверный passDto)")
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
        self.output.setMinimumHeight(140)
        json_layout.addWidget(self.output)

        self.tabs.addTab(self.board_tab, "Доска")
        self.tabs.addTab(self.json_tab, "Настройки")

        # Internal state
        self._current_snapshot: SolitaireBoardSnapshot | None = None
        self._board_revision = 0
        self._pending_search_revision: int | None = None
        self._planned_sequence: tuple[int, ...] = ()
        self._immediate_sequence: tuple[int, ...] = ()
        self._recommend_draw = False
        self._no_moves_left = False
        self._step_index = 0
        self._monitor_active = False
        self._last_server_event_note = ""
        self._last_client_card_id: int | None = None
        self.search_worker: SolitaireSearchWorker | None = None
        self._offline_worker: CallableSearchWorker | None = None

        self.capture_controller = SolitaireCaptureController(self)
        self.capture_controller.status_changed.connect(self.capture_status.setText)
        self.capture_controller.running_changed.connect(self._capture_running_changed)
        self.capture_controller.reducer_outcome_ready.connect(self._on_reducer_outcome)
        self.capture_controller.client_action_observed.connect(self._on_client_action_observed)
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
            self._planned_sequence = ()
            self._immediate_sequence = ()
            self._recommend_draw = False
            self._no_moves_left = False
            self._step_index = 0
            self._last_client_card_id = None
            self._last_server_event_note = ""
            self.board_view.set_board(())
            self.monitor_status.setText("Монитор активен")
            self.monitor_status.setStyleSheet("color: #7ae0a8; font-weight: 600;")
            self.play_hint.setText("Ожидание входа в уровень «Мастер пасьянса»…")
            self.play_hint.setStyleSheet("font-size: 16px; font-weight: 700; color: #7ae0a8;")
            self.play_status.setText("Слушаем TCP-поток :8013 в режиме чтения")
        else:
            self.monitor_status.setText("Монитор выключен")
            self.monitor_status.setStyleSheet("color: #b5bdc9;")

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
        draws = stats.get("stock_draws", 0)
        rej = stats.get("rejected_events", 0)
        markers = ", ".join(stats.get("server_markers", ())[:6]) or "—"
        self.traffic_status.setText(
            f"Трафик S:{srv_rec} ({srv_bytes} B) / C:{cli_rec} | "
            f"снимков: {snaps}, ходов: {moves}, доборов: {draws}, откл.: {rej} | маркеры: {markers}"
        )

    @Slot(object)
    def _on_client_action_observed(self, action: object) -> None:
        if isinstance(action, SolitaireClientAction):
            self._last_client_card_id = action.card_id

    @Slot(object)
    def _on_reducer_outcome(self, outcome: object) -> None:
        if not isinstance(outcome, SolitaireReducerOutcome):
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
            self._last_server_event_note = (
                f"Загружен расклад ({snap.source}"
                f"{f', уровень #{snap.pass_id}' if snap.pass_id else ''})"
            )
            self._planned_sequence = ()
            self._immediate_sequence = ()
            self._step_index = 0
            self._apply_snapshot(snap, trigger_search=True)
            return

        if outcome.status == "draw_applied":
            card_str = outcome.drawn_card.short_label if outcome.drawn_card else "?"
            self._last_server_event_note = f"Взята из колоды: {card_str} (осталось в колоде: {len(snap.deck)})"
            self._planned_sequence = ()
            self._immediate_sequence = ()
            self._step_index = 0
            self._apply_snapshot(snap, trigger_search=True)
            return

        if outcome.status in ("move_applied", "move_desync"):
            played = outcome.applied_card
            extra_parts: list[str] = []
            if outcome.revealed_count > 0:
                extra_parts.append(f"открыто карт: {outcome.revealed_count}")
            if outcome.added_stock_count > 0:
                extra_parts.append(f"+{outcome.added_stock_count} в колоду")
            suffix = f" ({', '.join(extra_parts)})" if extra_parts else ""
            if played is not None:
                self._last_server_event_note = f"Снята карта {played.short_label} #{played.card_id}{suffix}"
            else:
                self._last_server_event_note = f"Ход применён с неполной корреляцией{suffix}"

            # Fast-forward existing sequence if exact planned step was played with no new info
            remaining = self._immediate_sequence[self._step_index :]
            matched_plan = (
                played is not None
                and bool(remaining)
                and remaining[0] == played.card_id
                and outcome.revealed_count == 0
                and outcome.added_stock_count == 0
            )
            if matched_plan:
                self._step_index += 1
                self._apply_snapshot(snap, trigger_search=self.auto_recalc.isChecked())
            else:
                self._planned_sequence = ()
                self._immediate_sequence = ()
                self._step_index = 0
                self._apply_snapshot(snap, trigger_search=True)
            return

        if outcome.status == "booster_applied":
            self._last_server_event_note = f"Применён бустер ({snap.source})"
            self._planned_sequence = ()
            self._immediate_sequence = ()
            self._step_index = 0
            self._apply_snapshot(snap, trigger_search=True)

    def _parse_editor_snapshot(self, raw_payload: Any, *, allow_server_dto: bool) -> SolitaireBoardSnapshot:
        if not isinstance(raw_payload, dict):
            raise ValueError("Корень JSON должен быть объектом")
        if allow_server_dto and ("waitCardList" in raw_payload or "passDto" in raw_payload or "content" in raw_payload):
            events = extract_solitaire_server_events(raw_payload)
            for ev in events:
                if ev.kind == "full_snapshot":
                    self._board_revision += 1
                    return SolitaireBoardSnapshot(
                        pyramid=ev.pyramid,
                        active_card=ev.active_card,
                        deck=ev.deck,
                        revision=self._board_revision,
                        streak_current=max(0, ev.streak_num or 0),
                        reward_id=ev.reward_id or 0,
                        act_id=ev.act_id,
                        game_id=ev.game_id,
                        pass_id=ev.pass_id,
                        source="json_dto",
                        is_win=ev.is_win,
                        sync_required=False,
                    )
        puzzle = parse_solitaire_payload(raw_payload)
        self._board_revision += 1
        return _snapshot_from_input(puzzle, self._board_revision)

    def load_json_to_board(self) -> None:
        try:
            payload = json.loads(self.input.toPlainText())
            snap = self._parse_editor_snapshot(payload, allow_server_dto=True)
        except (ValueError, TypeError, KeyError, json.JSONDecodeError) as exc:
            QMessageBox.warning(self, "Некорректный ввод", str(exc))
            return
        self._last_server_event_note = "Загружен расклад из JSON"
        self._planned_sequence = ()
        self._immediate_sequence = ()
        self._step_index = 0
        self._apply_snapshot(snap, trigger_search=True, sync_input_editor=False)

    def solve_puzzle(self) -> None:
        if self._offline_worker is not None and self._offline_worker.isRunning():
            return
        try:
            payload = json.loads(self.input.toPlainText())
            if not isinstance(payload, dict):
                raise ValueError("Solitaire root must be an object")
            puzzle = parse_solitaire_payload(payload)
        except (ValueError, TypeError, KeyError, json.JSONDecodeError) as exc:
            QMessageBox.warning(self, "Некорректный ввод", str(exc))
            return

        def on_result(result) -> None:
            self.output.setPlainText(json.dumps(result, ensure_ascii=False, indent=2))
            self._board_revision += 1
            snap = _snapshot_from_input(puzzle, self._board_revision)
            self._last_server_event_note = "Выполнено офлайн-решение JSON"
            self._apply_snapshot(snap, trigger_search=True, sync_input_editor=False)

        start_callable_search(
            self,
            self.solve_json_button,
            lambda: solve_solitaire(
                puzzle.pyramid,
                puzzle.active_card,
                puzzle.deck,
                puzzle.streak_target,
                puzzle.time_limit_seconds,
            ),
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
        if self._step_index + 1 < len(self._immediate_sequence):
            self._step_index += 1
            self._refresh_board_and_labels()

    def _apply_snapshot(
        self,
        snapshot: SolitaireBoardSnapshot,
        *,
        trigger_search: bool,
        sync_input_editor: bool = True,
    ) -> None:
        self._current_snapshot = snapshot
        self._board_revision = max(self._board_revision + 1, snapshot.revision)
        if sync_input_editor:
            self.input.setPlainText(
                json.dumps(snapshot.to_solver_payload(), ensure_ascii=False, indent=2)
            )
        self._refresh_board_and_labels()
        if snapshot.is_win:
            self._stop_worker()
            return
        if trigger_search:
            self._start_search(snapshot)

    def _start_search(self, snapshot: SolitaireBoardSnapshot) -> None:
        self._stop_worker()
        rev = self._board_revision
        self._pending_search_revision = rev
        puzzle = snapshot.to_solitaire_input(time_limit_seconds=DEFAULT_TIME_LIMIT_SECONDS)
        worker = SolitaireSearchWorker(puzzle, revision=rev, parent=self)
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
        if revision != self._board_revision or not isinstance(result_obj, SolitairePlanResult):
            return
        self._pending_search_revision = None
        self._planned_sequence = result_obj.sequence
        self._immediate_sequence = result_obj.immediate_sequence
        self._recommend_draw = result_obj.recommend_draw
        self._no_moves_left = result_obj.no_moves_left
        self._step_index = 0

        summary_dict = {
            "total_cards": result_obj.total_cards,
            "operable_cards": result_obj.operable_cards,
            "hidden_cards": result_obj.hidden_cards,
            "stock_count": result_obj.stock_count,
            "sequence_length": len(result_obj.sequence),
            "immediate_sequence": list(result_obj.immediate_sequence),
            "sequence": list(result_obj.sequence),
            "best_move": result_obj.best_move,
            "recommend_draw": result_obj.recommend_draw,
            "nodes_visited": result_obj.nodes_visited,
            "termination": result_obj.termination,
            "optimal": result_obj.optimal,
        }
        self.output.setPlainText(json.dumps(summary_dict, ensure_ascii=False, indent=2))
        self.plan_summary.setText(
            f"Цепочка со стола: {len(result_obj.immediate_sequence)} карт "
            f"(всего с известной колодой: {len(result_obj.sequence)})"
        )
        opt_label = "оптимально" if result_obj.optimal else result_obj.termination
        self.solution_status.setText(
            f"Узлов проверено: {result_obj.nodes_visited} ({opt_label})"
        )
        self._refresh_board_and_labels(nodes_visited=result_obj.nodes_visited, optimal=result_obj.optimal)

    @Slot(int, str)
    def _on_search_failed(self, revision: int, error_message: str) -> None:
        if revision != self._board_revision:
            return
        self._pending_search_revision = None
        self.solution_status.setText(f"Ошибка расчёта: {error_message}")
        self.play_status.setText(f"Ошибка решателя: {error_message}")

    def _format_card_ref(self, card: SolitaireCard | None, card_id: int) -> str:
        if card is None:
            return f"#{card_id}"
        return f"{card.short_label} (#{card.card_id})"

    def _refresh_board_and_labels(
        self,
        *,
        nodes_visited: int | None = None,
        optimal: bool | None = None,
    ) -> None:
        snap = self._current_snapshot
        if snap is None:
            self.board_view.set_board(())
            return

        self.board_view.set_board(
            snap.pyramid,
            active_card=snap.active_card,
            deck=snap.deck,
            planned_sequence=self._immediate_sequence,
            active_step_index=self._step_index,
            recommend_draw=self._recommend_draw and self._step_index >= len(self._immediate_sequence),
            streak_current=snap.streak_current,
            streak_target=snap.streak_target,
            reward_card_id=snap.streak_reward_card_id,
            is_win=snap.is_win,
        )

        active_text = snap.active_card.short_label if snap.active_card is not None else "—"
        target = snap.streak_target or 5
        pass_part = f"Уровень #{snap.pass_id} | " if snap.pass_id else ""
        self.board_counts.setText(
            f"{pass_part}Поле: {len(snap.pyramid)} карт "
            f"(открыто: {snap.operable_count}, скрыто: {snap.hidden_count}) | "
            f"Активная: {active_text} | Колода: {len(snap.deck)} | Серия: {snap.streak_current}/{target}"
        )

        by_id = snap.pyramid_by_id
        remaining = self._immediate_sequence[self._step_index :]

        if snap.is_win or (len(snap.pyramid) == 0 and snap.active_card is not None):
            hint = "🎉 ПОБЕДА! Все карты со стола успешно убраны."
            color = "#7ef0b2"
        elif snap.sync_required:
            hint = (
                "⚠ Обнаружен пропуск пакета хода — возьмите карту из колоды или перезайдите в уровень для синхронизации."
            )
            color = "#ffd166"
        elif remaining:
            target_id = remaining[0]
            target_card = by_id.get(target_id)
            chain_preview = " → ".join(
                self._format_card_ref(by_id.get(cid), cid) for cid in remaining[:5]
            )
            if len(remaining) > 5:
                chain_preview += f" … (+{len(remaining) - 5})"
            pos_note = (
                f" [x={target_card.x:g}, y={target_card.y:g}]" if target_card is not None else ""
            )
            hint = (
                f"Шаг {self._step_index + 1}/{len(self._immediate_sequence)}: "
                f"нажмите карту {self._format_card_ref(target_card, target_id)}{pos_note}  |  Серия: {chain_preview}"
            )
            color = "#7ae0a8"
        elif self._recommend_draw and len(snap.deck) > 0:
            hint = f"Ходов на столе нет — нажмите колоду запаса, чтобы открыть новую карту (осталось: {len(snap.deck)})"
            color = "#ffd166"
        elif self._no_moves_left:
            hint = "Доступных ходов и карт в колоде не осталось — используйте бустер (★ Джокер / +Карты / ⚡ Молния)"
            color = "#ff9b85"
        else:
            hint = "Ожидание расчёта серии…"
            color = "#b5bdc9"

        self.play_hint.setText(hint)
        self.play_hint.setStyleSheet(f"font-size: 16px; font-weight: 700; color: {color};")
        self.current_step.setText(hint)

        status_parts: list[str] = []
        if self._last_server_event_note:
            status_parts.append(self._last_server_event_note)
        if nodes_visited is not None:
            status_parts.append(
                f"решатель: {nodes_visited} узлов ({'точно' if optimal else 'лимит времени'})"
            )
        if status_parts:
            self.play_status.setText(" • ".join(status_parts))

    def closeEvent(self, event) -> None:
        self._stop_worker()
        self.capture_controller.shutdown()
        if self._offline_worker is not None and self._offline_worker.isRunning():
            self._offline_worker.requestInterruption()
            if not self._offline_worker.wait(30000):
                event.ignore()
                return
        super().closeEvent(event)
