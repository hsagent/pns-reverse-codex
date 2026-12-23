from __future__ import annotations

import json
from collections import Counter
from pathlib import Path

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

from ..core.matching_capture import prepare_matching_snapshot
from ..core.tetromino_adapters import list_capture_adapters, select_capture_adapter
from ..core.tetromino_listener import find_game_connection
from ..core.matching_master import (
    clear_triples,
    parse_matching_master_payload,
    parse_matching_progress_payload,
    describe_matching_path,
    solve_matching_master,
)
from .matching_board import MatchingBoardView
from .matching_capture_controller import MatchingCaptureController
from .matching_search_worker import MatchingSearchWorker
from .search_worker import CallableSearchWorker, start_callable_search
from .tile_crop_dialog import TileCropDialog


DEFAULT_INPUT = {
    "tiles": [
        {"id": 1, "configId": "A", "blockers": []},
        {"id": 2, "configId": "A", "blockers": []},
        {"id": 3, "configId": "A", "blockers": []},
        {"id": 4, "configId": "B", "blockers": [1]},
        {"id": 5, "configId": "B", "blockers": [2]},
        {"id": 6, "configId": "B", "blockers": [3]},
    ],
    "buffer": [],
    "limits": {"time_limit_seconds": 5, "node_limit": 100000},
}


def _remaining_route_steps(steps, before_tiles, before_buffer, after_tiles, after_buffer):
    """Replay only the consumed prefix; this never starts a new search."""
    if not set(after_tiles) <= set(before_tiles):
        return None
    removed = set(before_tiles) - set(after_tiles)
    for tile_id, tile in after_tiles.items():
        previous = before_tiles[tile_id]
        if any(tile.get(key) != previous.get(key) for key in ("configId", "x", "y", "pos", "type")):
            return None
        if set(tile.get("blockers", ())) != set(previous.get("blockers", ())) - removed:
            return None
    prefix = steps[:len(removed)]
    if len(prefix) != len(removed) or {step.get("tile_id") for step in prefix} != removed:
        return None
    remaining = set(before_tiles)
    buffer = tuple(before_buffer)
    for step in prefix:
        tile_id = step["tile_id"]
        tile = before_tiles[tile_id]
        config_id = tile.get("configId")
        if config_id in (0, None, "") or set(tile.get("blockers", ())) & remaining:
            return None
        if step.get("config_id") != config_id:
            return None
        buffer = clear_triples((*buffer, config_id))
        if len(buffer) >= 7:
            return None
        remaining.remove(tile_id)
    # Capture orders tray cards by ID, while the planner appends colors.
    if Counter(buffer) != Counter(after_buffer):
        return None
    return [dict(step, order=index + 1) for index, step in enumerate(steps[len(prefix):])]


class MatchingMasterWindow(QMainWindow):
    def __init__(self, parent=None) -> None:
        super().__init__(parent)
        self.setFont(QFont("Segoe UI", 10))
        self.setWindowTitle("Matching Master")
        self.resize(820, 700)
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
        toolbar.addWidget(self.monitor_status)
        toolbar.addStretch()
        self.progress_button = QPushButton("Пересчитать")
        self.progress_button.setToolTip("Заново рассчитать маршрут от текущего поля и буфера")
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

        self.board_tab = QWidget()
        board_layout = QVBoxLayout(self.board_tab)
        board_layout.setContentsMargins(0, 8, 0, 0)
        self.board_counts = QLabel("Ожидание поля игры")
        self.board_counts.setStyleSheet("color: #b5bdc9; font-size: 13px;")
        board_layout.addWidget(self.board_counts)
        self.board_view = MatchingBoardView()
        board_layout.addWidget(self.board_view, stretch=1)
        self.play_hint = QLabel("Включите монитор и откройте Matching Master")
        self.play_hint.setWordWrap(True)
        self.play_hint.setStyleSheet("font-size: 16px; font-weight: 700; color: #7ae0a8;")
        board_layout.addWidget(self.play_hint)
        self.play_status = QLabel("Пересчёт при раскрытии карты или по кнопке")
        self.play_status.setStyleSheet("color: #b5bdc9;")
        board_layout.addWidget(self.play_status)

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
        capture_actions = QHBoxLayout()
        capture_button = QPushButton("Загрузить сохранённый snapshot")
        capture_button.clicked.connect(self.load_capture)
        icon_button = QPushButton("Нарезать иконки 1–16")
        icon_button.clicked.connect(self.open_icon_cropper)
        capture_actions.addWidget(capture_button)
        capture_actions.addWidget(icon_button)
        json_layout.addLayout(capture_actions)
        self.capture_status = QLabel("Npcap snapshot не загружен")
        self.capture_status.setWordWrap(True)
        json_layout.addWidget(self.capture_status)
        self.traffic_status = QLabel("Трафик: прослушивание не запущено")
        self.traffic_status.setWordWrap(True)
        json_layout.addWidget(self.traffic_status)
        self.icon_status = QLabel()
        json_layout.addWidget(self.icon_status)
        self.plan_summary = QLabel("Маршрут ещё не рассчитан")
        self.plan_summary.setWordWrap(True)
        json_layout.addWidget(self.plan_summary)
        self.solution_status = QLabel("Статус полного решения ещё не определён")
        self.solution_status.setWordWrap(True)
        json_layout.addWidget(self.solution_status)
        self.current_step = QLabel("Пошаговая подсказка ещё не рассчитана")
        self.current_step.setWordWrap(True)
        self.current_step.setStyleSheet("font-size: 16px; font-weight: 700; color: #7ae0a8;")
        json_layout.addWidget(self.current_step)
        navigation = QHBoxLayout()
        previous_button = QPushButton("Назад")
        previous_button.clicked.connect(self.previous_step)
        next_button = QPushButton("Следующая")
        next_button.clicked.connect(self.next_step)
        navigation.addWidget(previous_button)
        navigation.addWidget(next_button)
        json_layout.addLayout(navigation)
        json_layout.addWidget(QLabel("Диагностический JSON; blocker graph уже вычислен из Npcap snapshot"))
        self.input = QPlainTextEdit(json.dumps(DEFAULT_INPUT, ensure_ascii=False, indent=2))
        self.input.setMinimumHeight(160)
        json_layout.addWidget(self.input)
        button = QPushButton("Полное решение для полностью известных плиток")
        button.clicked.connect(self.solve_puzzle)
        self.solve_json_button = button
        json_layout.addWidget(button)
        self.output = QPlainTextEdit()
        self.output.setReadOnly(True)
        self.output.setMinimumHeight(160)
        json_layout.addWidget(self.output)

        self.tabs.addTab(self.board_tab, "Доска")
        self.tabs.addTab(self.json_tab, "Настройки")
        self._manual_steps: list[dict[str, object]] = []
        self._step_index = 0
        self.search_worker: MatchingSearchWorker | None = None
        self._offline_worker: CallableSearchWorker | None = None
        self._snapshot_fingerprint: str | None = None
        self._last_field_tiles: dict[int, dict[str, object]] | None = None
        self._last_buffer: list[int] | None = None
        self._snapshot_revision = 0
        self._pending_progress_revision: int | None = None
        self._rebase_floor_revision = 0
        self._last_traffic_diagnostics: dict[str, object] | None = None
        self._client_tile_id_candidates: tuple[tuple[str, int], ...] = ()
        self._last_server_select_result: dict[str, object] | None = None
        self._monitor_active = False
        self.capture_controller = MatchingCaptureController(self)
        self.capture_controller.status_changed.connect(self.capture_status.setText)
        self.capture_controller.running_changed.connect(self._capture_running_changed)
        self.capture_controller.cards_ready.connect(self._capture_cards_ready)
        self.capture_controller.client_tile_id_candidate.connect(self._client_tile_id_candidate)
        self.capture_controller.server_card_event_candidate.connect(self._server_select_result_candidate)
        self.capture_controller.server_state_delta.connect(self._capture_select_result_state_delta)
        self.capture_controller.traffic_changed.connect(self._traffic_changed)
        self.capture_controller.failed.connect(self._capture_failed)
        self.setCentralWidget(central)
        self.refresh_interfaces()
        self.board_view.set_snapshot({"tiles": [], "buffer": []})
        capture_path = self._capture_root() / "matching_master_puzzle.json"
        if capture_path.exists():
            self.load_capture(silent=True)
        self._refresh_icon_status()

    def _toggle_diagnostics(self, visible: bool) -> None:
        self.tabs.setCurrentWidget(self.json_tab if visible else self.board_tab)
        self.settings_button.setText("К игре" if visible else "Настройки")

    def load_capture(self, _checked: bool = False, *, silent: bool = False) -> None:
        path = self._capture_root() / "matching_master_puzzle.json"
        try:
            payload = json.loads(path.read_text(encoding="utf-8"))
            self._install_capture_snapshot(payload)
        except (OSError, ValueError, TypeError, KeyError, json.JSONDecodeError) as exc:
            if not silent:
                QMessageBox.warning(self, "Npcap snapshot", str(exc))

    def _install_capture_snapshot(
        self,
        payload: dict[str, object],
        *,
        server_confirmed: bool = False,
    ) -> None:
        """Refresh every confirmed state; search only initially or on a reveal."""
        summary = payload["capture_summary"]
        current_tiles = {
            int(tile["id"]): dict(tile)
            for tile in payload.get("tiles", [])
        }
        current_buffer = [int(value) for value in payload.get("buffer", [])]
        removed_ids: list[int] = []
        revealed_ids: list[int] = []
        had_previous_field = self._last_field_tiles is not None
        previous_tiles = self._last_field_tiles
        if had_previous_field:
            removed_ids = sorted(set(self._last_field_tiles) - set(current_tiles))
            revealed_ids = sorted(
                tile_id
                for tile_id in set(self._last_field_tiles) & set(current_tiles)
                if self._last_field_tiles[tile_id].get("configId") in (0, None, "")
                and current_tiles[tile_id].get("configId") not in (0, None, "")
            )
        pending_candidates = self._client_tile_id_candidates if server_confirmed else ()
        confirmed_candidates = tuple(
            (path, tile_id)
            for path, tile_id in pending_candidates
            if tile_id in removed_ids
        )
        self._last_field_tiles = current_tiles
        previous_buffer = self._last_buffer
        self._last_buffer = current_buffer
        solver_payload = {
            "tiles": payload["tiles"],
            "buffer": payload["buffer"],
            "limits": payload.get(
                "limits",
                {"time_limit_seconds": 20, "node_limit": 1000000},
            ),
        }
        fingerprint = json.dumps(solver_payload, ensure_ascii=True, sort_keys=True, separators=(",", ":"))
        changed = fingerprint != self._snapshot_fingerprint
        self._snapshot_fingerprint = fingerprint
        if changed or not had_previous_field:
            self._snapshot_revision += 1
        self.input.setPlainText(json.dumps(solver_payload, ensure_ascii=False, indent=2))
        self.board_view.set_snapshot(payload)
        self.board_view.setEnabled(True)
        hidden_count = sum(tile.get("configId") in (0, None, "") for tile in current_tiles.values())
        self.board_counts.setText(
            f"На поле: {len(current_tiles)}  ·  Скрыто: {hidden_count}  ·  Буфер: {len(current_buffer)}/7"
        )
        self.tabs.setCurrentWidget(self.board_tab)
        self.settings_button.setChecked(False)
        self.capture_status.setText(
            "Npcap: "
            f"{summary['total_cards']} cards, {summary['known_tiles']} known, "
            f"{summary['unknown_tiles']} hidden; solver_ready={summary['solver_ready']}"
        )
        changes = []
        if had_previous_field and removed_ids:
            changes.append("с поля сняты карты id=" + ", ".join(map(str, removed_ids)))
        if previous_buffer is not None and previous_buffer != current_buffer:
            changes.append(
                "изменился буфер: "
                f"{len(previous_buffer)}→{len(current_buffer)} плитки"
            )
        if revealed_ids:
            changes.append("открыты карты id=" + ", ".join(map(str, revealed_ids)))
        if confirmed_candidates:
            details = ", ".join(
                f"#{tile_id} по {path}" for path, tile_id in confirmed_candidates
            )
            changes.append("сервер подтвердил снятие карты из кандидата хода: " + details)
        elif server_confirmed and pending_candidates:
            details = ", ".join(f"#{tile_id}" for _path, tile_id in pending_candidates)
            changes.append("снимок сервера не подтвердил снятие кандидата хода " + details)
        if changed and changes:
            self.capture_status.setText(self.capture_status.text() + "; " + "; ".join(changes))
        if server_confirmed:
            self._client_tile_id_candidates = ()
        if not changed and had_previous_field:
            self._show_step()
            return
        if not had_previous_field or revealed_ids:
            self._rebase_floor_revision = self._snapshot_revision
            self._set_remaining_route([])
            self.output.clear()
            self._set_solution_status("pending", "Начальное поле или новая раскрытая карта: рассчитываю маршрут.")
            self._request_progress_for_latest_snapshot()
            return
        # A reveal/manual request already queued must follow the latest state,
        # even when the next packet only removes an ordinary known card.
        if self._pending_progress_revision is not None:
            self._pending_progress_revision = self._snapshot_revision
        suffix = _remaining_route_steps(
            self._manual_steps, previous_tiles, previous_buffer or (), current_tiles, current_buffer,
        )
        if suffix is not None and self._manual_steps:
            self._set_remaining_route(suffix)
            self.plan_summary.setText(f"Осталось ходов маршрута: {len(suffix)}; новый поиск не запускался.")
            self._set_solution_status("route", "Подтверждённые ходы пройдены по готовому маршруту.")
            self._show_step()
        else:
            self._set_remaining_route([])
            self.output.clear()
            self.plan_summary.setText("Прежний маршрут не соответствует полю; доступен ручной пересчёт.")
            if self.search_worker is not None and self.search_worker.isRunning():
                self._set_solution_status("pending", "Поле обновлено; ожидаю результат уже запущенного поиска.")
            else:
                self._set_solution_status("manual_required", "Поле обновлено. Для нового маршрута нажмите «Пересчитать».")
                self._show_step()

    def start_sniffer(self) -> None:
        try:
            connection = find_game_connection(str(self.source_combo.currentData()))
            selected = self.interface_combo.currentData()
            adapter = select_capture_adapter(
                list_capture_adapters(), connection.local_ip,
                selected_interface=None if selected == "auto" else str(selected),
            )
        except (OSError, ValueError) as exc:
            self._capture_failed(str(exc))
            return
        self.capture_status.setText(
            f"Источник {connection.source}/{connection.process_name}; интерфейс {adapter.name}. Запуск…"
        )
        self.capture_controller.start(connection, adapter.interface_id)

    def refresh_interfaces(self, _checked: bool = False) -> None:
        """Обновляет локальные Win32-адаптеры, не запуская TShark или capture."""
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
            self.interface_combo.addItem(f"{adapter.name} — {adapter.description}", adapter.interface_id)
        index = self.interface_combo.findData(selected)
        self.interface_combo.setCurrentIndex(max(0, index))

    def open_icon_cropper(self) -> None:
        assets = Path(__file__).resolve().parents[2] / "assets" / "matching_master" / "tiles"
        dialog = TileCropDialog(assets, self)
        dialog.icon_saved.connect(self._icon_saved)
        dialog.exec()
        self.board_view.reload_icons()
        self._refresh_icon_status()

    def _icon_saved(self, _config_id: int, _path: str) -> None:
        self.board_view.reload_icons()
        self._refresh_icon_status()

    def _refresh_icon_status(self) -> None:
        assets = Path(__file__).resolve().parents[2] / "assets" / "matching_master" / "tiles"
        count = sum((assets / f"{config_id:02d}.png").is_file() for config_id in range(1, 17))
        self.icon_status.setText(f"Иконки Matching Master: {count}/16")

    def stop_sniffer(self) -> None:
        self.capture_controller.stop()

    def _capture_running_changed(self, running: bool) -> None:
        self._monitor_active = running
        if running:
            # A saved snapshot may predate capture; only report removals after
            # the live listener starts observing the current board.
            self._last_field_tiles = None
            self._last_buffer = None
            self._client_tile_id_candidates = ()
            self._last_server_select_result = None
            self._rebase_floor_revision = self._snapshot_revision + 1
            self._pending_progress_revision = None
            self._set_remaining_route([])
            self.traffic_status.setText("Трафик: слушаю выбранное игровое TCP-подключение; жду пакет сервера.")
            self.board_counts.setText("Ожидание свежего поля игры")
            self.board_view.setEnabled(False)
            self.progress_button.setEnabled(False)
            self.board_view.set_plan(())
            self.play_hint.setText("Откройте Matching Master — жду поле")
            self.play_status.setText("После загрузки подсказки появятся автоматически")
        elif self.traffic_status.text().startswith("Трафик: слушаю"):
            self.traffic_status.setText("Трафик: прослушивание остановлено.")
        self.sniff_button.setEnabled(not running)
        self.stop_sniff_button.setEnabled(running)
        self.sniff_button.setVisible(not running)
        self.stop_sniff_button.setVisible(running)
        self.monitor_status.setText("● Монитор работает" if running else "Монитор выключен")
        self.monitor_status.setStyleSheet("color: #7ae0a8;" if running else "color: #b5bdc9;")
        self.source_combo.setEnabled(not running)
        self.interface_combo.setEnabled(not running)
        self.refresh_interfaces_button.setEnabled(not running)

    def _traffic_changed(self, diagnostics: object) -> None:
        if not isinstance(diagnostics, dict):
            return
        self._last_traffic_diagnostics = dict(diagnostics)
        self._render_traffic_status(diagnostics)

    def _client_tile_id_candidate(self, candidates: object) -> None:
        if not isinstance(candidates, list):
            return
        matches = tuple(dict.fromkeys(
            (str(item["path"]), int(item["tile_id"]))
            for item in candidates
            if isinstance(item, dict)
            and isinstance(item.get("path"), str)
            and type(item.get("tile_id")) is int
        ))
        if not matches:
            return
        self._client_tile_id_candidates = matches
        if self._last_traffic_diagnostics is not None:
            self._render_traffic_status(self._last_traffic_diagnostics)

    def _render_traffic_status(self, diagnostics: dict[str, object]) -> None:
        server_markers = diagnostics.get("server_markers", [])
        client_markers = diagnostics.get("client_markers", [])
        marker_text = (
            "сервер: " + (", ".join(str(marker) for marker in server_markers) or "—") +
            "; клиент: " + (", ".join(str(marker) for marker in client_markers) or "—")
        )
        server_shape = diagnostics.get("server_json_shape", [])
        server_shapes = diagnostics.get("server_json_shapes", [])
        if not isinstance(server_shapes, list) or not server_shapes:
            server_shapes = [server_shape]
        client_shape = diagnostics.get("client_json_shape", [])

        def format_shapes(shapes: list[object]) -> str:
            rendered = []
            for shape in shapes[-8:]:
                if isinstance(shape, (list, tuple)):
                    paths = [str(path) for path in shape[:16]]
                    rendered.append("{" + " | ".join(paths) + "}")
            return " ⇢ ".join(rendered) or "—"

        shape_text = (
            "сервер [" + format_shapes(server_shapes) +
            "]; клиент [" + (" | ".join(str(path) for path in client_shape) or "—") + "]"
        )
        status = (
            "Трафик потока: сервер "
            f"{diagnostics.get('server_payload_records', 0)} payload / "
            f"{diagnostics.get('server_payload_bytes', 0)} байт; "
            f"клиент: {diagnostics.get('client_payload_records', 0)} payload / "
            f"{diagnostics.get('client_payload_bytes', 0)} байт; "
            f"полных cards-снимков: {diagnostics.get('cards_snapshots', 0)}; "
            f"маркеры: {marker_text}; структура: {shape_text}"
        )
        if self._client_tile_id_candidates:
            paths = ", ".join(dict.fromkeys(path for path, _tile_id in self._client_tile_id_candidates))
            status += f"; клиентский id-кандидат совпал с плиткой снимка по {paths}; ожидается подтверждение сервера"
        if self._last_server_select_result is not None:
            event = self._last_server_select_result
            details = []
            for field, label in (("target_tile_id", "targetCardId"), ("retract_tile_id", "retractCardId")):
                tile_id = event.get(field)
                if type(tile_id) is int:
                    details.append(f"{label}=#{tile_id} совпал с картой поля")
            shown = event.get("shown_tiles", [])
            if isinstance(shown, list):
                for item in shown:
                    if not isinstance(item, dict) or type(item.get("tile_id")) is not int:
                        continue
                    if item.get("was_hidden") is True and type(item.get("config_id")) is int:
                        details.append(
                            f"showCards: ранее скрытая карта поля #{item['tile_id']} "
                            f"(configId={item['config_id']})"
                        )
                    else:
                        details.append(
                            f"showCards: карта поля #{item['tile_id']} "
                            f"(configId={item['config_id']})"
                        )
            if details:
                status += "; последний selectResult: " + ", ".join(details)
            if event.get("event_seen") is True and event.get("state_delta_applied") is True:
                status += "; поле/буфер обновлены по подтверждённому ответу"
            elif details and event.get("event_seen") is True:
                status += "; дельта выбора не применена: требуется совпадение targetCardId с известной картой поля"
            elif not details and event.get("event_seen") is True:
                if event.get("board_available") is not True:
                    status += "; последний selectResult получен, но live cards-снимок ещё не доступен для сопоставления"
                else:
                    observed = event.get("observed_fields", [])
                    fields = ", ".join(
                        str(field)
                        for field in observed
                        if field in ("targetCardId", "retractCardId", "showCards")
                    )
                    status += "; последний selectResult получен, но ID не совпали с текущими картами поля"
                    if fields:
                        status += f" ({fields})"
        self.traffic_status.setText(status)

    def _server_select_result_candidate(self, candidate: object) -> None:
        if not isinstance(candidate, dict):
            return
        target_tile_id = candidate.get("target_tile_id")
        retract_tile_id = candidate.get("retract_tile_id")
        shown_tiles = candidate.get("shown_tiles", [])
        if target_tile_id is not None and type(target_tile_id) is not int:
            return
        if retract_tile_id is not None and type(retract_tile_id) is not int:
            return
        if not isinstance(shown_tiles, list):
            return
        event_seen = candidate.get("event_seen") is True
        board_available = candidate.get("board_available") is True
        observed_fields = candidate.get("observed_fields", [])
        matched_fields = candidate.get("matched_fields", [])
        if not isinstance(observed_fields, list) or not isinstance(matched_fields, list):
            return
        clean_fields = [
            field for field in observed_fields
            if field in ("targetCardId", "retractCardId", "showCards")
        ]
        clean_matches = [
            field for field in matched_fields
            if field in ("targetCardId", "retractCardId", "showCards")
        ]
        clean_shown = [
            {
                "tile_id": item["tile_id"],
                "config_id": item["config_id"],
                "was_hidden": bool(item.get("was_hidden")),
            }
            for item in shown_tiles
            if isinstance(item, dict)
            and type(item.get("tile_id")) is int
            and type(item.get("config_id")) is int
        ]
        if not event_seen and target_tile_id is None and retract_tile_id is None and not clean_shown:
            return
        self._last_server_select_result = {
            "event_seen": event_seen,
            "state_delta_applied": candidate.get("state_delta_applied") is True,
            "board_available": board_available,
            "observed_fields": clean_fields,
            "matched_fields": clean_matches,
            "target_tile_id": target_tile_id,
            "retract_tile_id": retract_tile_id,
            "shown_tiles": clean_shown,
        }
        if self._last_traffic_diagnostics is not None:
            self._render_traffic_status(self._last_traffic_diagnostics)

    def _capture_cards_ready(self, cards: object) -> None:
        if not isinstance(cards, list):
            self._capture_failed("Capture вернул некорректный cards payload")
            return
        try:
            prepared = prepare_matching_snapshot(cards)
            self._install_capture_snapshot(prepared, server_confirmed=True)
            if self._last_traffic_diagnostics is not None:
                self._render_traffic_status(self._last_traffic_diagnostics)
        except (OSError, ValueError, TypeError, KeyError) as exc:
            self._capture_failed(str(exc))

    def _capture_select_result_state_delta(self, payload: object) -> None:
        if not isinstance(payload, dict) or payload.get("source") != "selectResult":
            return
        cards = payload.get("cards")
        if not isinstance(cards, list):
            return
        before_revision = self._snapshot_revision
        self._capture_cards_ready(cards)
        if self._snapshot_revision != before_revision:
            self.capture_status.setText(
                self.capture_status.text()
                + "; поле и буфер обновлены по selectResult без нового полного cards-снимка"
            )

    @staticmethod
    def _capture_root() -> Path:
        return Path(__file__).resolve().parents[2] / "captures"

    def _capture_failed(self, message: str) -> None:
        self.capture_status.setText(f"Ошибка capture: {message}")
        self.monitor_status.setText("Ошибка монитора")
        self.play_status.setText("Проверьте подключение в настройках")
        self.play_status.setToolTip(message)
        QMessageBox.warning(self, "Npcap capture", message)

    def solve_puzzle(self) -> None:
        if self._offline_worker is not None and self._offline_worker.isRunning():
            return
        try:
            puzzle = parse_matching_master_payload(json.loads(self.input.toPlainText()))
        except (ValueError, TypeError, KeyError, json.JSONDecodeError) as exc:
            QMessageBox.warning(self, "Некорректный ввод", str(exc))
            return

        def on_result(result) -> None:
            self.output.setPlainText(json.dumps(result.to_dict(), ensure_ascii=False, indent=2))
            if result.solved:
                self._set_solution_status("full_solution", "Полное решение найдено: все плитки можно снять.")
            else:
                self._set_solution_status("no_solution", "Решение не найдено: нет допустимого варианта снять все плитки.")

        start_callable_search(
            self,
            self.solve_json_button,
            lambda: solve_matching_master(
                puzzle.tiles,
                puzzle.buffer,
                time_limit_seconds=puzzle.time_limit_seconds,
                node_limit=puzzle.node_limit,
            ),
            on_result,
            lambda message: QMessageBox.warning(self, "Ошибка решения", message),
        )

    def plan_progress(self) -> None:
        try:
            parse_matching_progress_payload(json.loads(self.input.toPlainText()))
        except (ValueError, TypeError, KeyError, json.JSONDecodeError) as exc:
            QMessageBox.warning(self, "Некорректный ввод", str(exc))
            return
        self._set_remaining_route([])
        self._request_progress_for_latest_snapshot()

    def _request_progress_for_latest_snapshot(self) -> None:
        """Queues a fresh search if an older worker is still finishing."""
        if self.search_worker is not None and self.search_worker.isRunning():
            self._pending_progress_revision = self._snapshot_revision
            self.plan_summary.setText(
                "Поле обновлено; прежний поиск заканчивается, затем автоматически запустится новый."
            )
            return
        try:
            puzzle = parse_matching_progress_payload(json.loads(self.input.toPlainText()))
        except (ValueError, TypeError, KeyError, json.JSONDecodeError) as exc:
            self._search_failed(str(exc), self._snapshot_revision)
            return
        self._start_progress_search(puzzle, self._snapshot_revision)

    def _start_progress_search(self, puzzle, revision: int) -> None:
        if self.search_worker is not None and self.search_worker.isRunning():
            return
        self._pending_progress_revision = None
        self.progress_button.setEnabled(False)
        self.plan_summary.setText("JIT-поиск запущен: до 20 секунд, GUI остаётся активным…")
        self._set_solution_status("pending", "Выполняется поиск максимального известного маршрута.")
        worker = MatchingSearchWorker(puzzle, self)
        self.search_worker = worker
        worker.result_ready.connect(lambda result, p=puzzle, r=revision: self._apply_progress_result(p, result, r))
        worker.failed.connect(lambda message, r=revision: self._search_failed(message, r))
        worker.finished.connect(lambda w=worker, r=revision: self._search_finished(w, r))
        worker.start()

    def _apply_progress_result(self, puzzle, result, revision: int | None = None) -> None:
        if self._monitor_active and self._last_field_tiles is None:
            return
        if self._pending_progress_revision is not None:
            return
        if revision is not None and revision < self._rebase_floor_revision:
            return
        if puzzle is None:
            return
        steps = describe_matching_path(puzzle.tiles, result.path)
        if revision is not None and revision != self._snapshot_revision:
            before_tiles = {
                tile.tile_id: {
                    "id": tile.tile_id, "configId": tile.config_id,
                    "blockers": tile.blockers, "x": tile.x, "y": tile.y,
                    "pos": tile.pos, "type": tile.tile_type,
                }
                for tile in puzzle.tiles
            }
            steps = _remaining_route_steps(
                steps, before_tiles, puzzle.buffer,
                self._last_field_tiles or {}, self._last_buffer or (),
            )
            if steps is None:
                self._set_solution_status("manual_required", "Ход отличается от найденного маршрута. Нажмите «Пересчитать».")
                self._show_step()
                return
        payload = result.to_dict()
        payload["assistant_only"] = True
        payload["manual_steps"] = steps
        payload["path"] = [step["tile_id"] for step in steps]
        self.output.setPlainText(json.dumps(payload, ensure_ascii=False, indent=2))
        self._set_remaining_route(steps)
        self.plan_summary.setText(
            f"Ручных ходов: {len(steps)}; buffer: {len(result.final_buffer)}/7; "
            f"раскрыто unknown: {len(result.revealed_unknown_ids)}; "
            f"search_complete={result.search_complete}; next={result.termination}"
        )
        message = result.message
        if result.outcome == "recapture_required":
            message = "Маршрут рассчитан по известным картам. При раскрытии скрытой карты пересчёт запустится автоматически."
        self._set_solution_status(result.outcome, message)
        self.tabs.setCurrentWidget(self.board_tab)
        self.settings_button.setChecked(False)
        self._show_step()

    def _search_failed(self, message: str, revision: int | None = None) -> None:
        if revision is not None and revision != self._snapshot_revision:
            if (
                self._pending_progress_revision is None
                and revision >= self._rebase_floor_revision
                and not (self._monitor_active and self._last_field_tiles is None)
            ):
                self._set_solution_status("manual_required", f"Ошибка поиска: {message}. Нажмите «Пересчитать».")
                self._show_step()
            return
        self._set_solution_status("no_solution", f"Ошибка поиска: {message}")
        QMessageBox.warning(self, "Matching Master search", message)

    def _search_finished(self, worker=None, _revision: int | None = None) -> None:
        if worker is None:
            worker = self.search_worker
        if worker is not None:
            worker.deleteLater()
        if self.search_worker is worker:
            self.search_worker = None
        active_worker = self.search_worker is not None and self.search_worker.isRunning()
        waiting_for_field = self._monitor_active and self._last_field_tiles is None
        self.progress_button.setEnabled(not active_worker and not waiting_for_field)
        if self._pending_progress_revision == self._snapshot_revision:
            self._pending_progress_revision = None
            self._request_progress_for_latest_snapshot()

    def previous_step(self) -> None:
        if self._manual_steps and self._step_index > 0:
            self._step_index -= 1
            self._show_step()

    def next_step(self) -> None:
        if self._manual_steps and self._step_index < len(self._manual_steps) - 1:
            self._step_index += 1
            self._show_step()

    def _set_remaining_route(self, steps) -> None:
        self._manual_steps = list(steps)
        self._step_index = 0
        self.board_view.set_plan(self._manual_steps, 0)
        try:
            payload = json.loads(self.output.toPlainText())
        except (ValueError, TypeError):
            return
        if isinstance(payload, dict):
            payload["path"] = [step["tile_id"] for step in steps]
            payload["manual_steps"] = list(steps)
            self.output.setPlainText(json.dumps(payload, ensure_ascii=False, indent=2))

    def _show_step(self) -> None:
        if self._monitor_active and self._last_field_tiles is None:
            self.play_hint.setText("Откройте Matching Master — жду поле")
            self.play_status.setText("После загрузки подсказки появятся автоматически")
            self.board_view.set_plan(())
            return
        if not self._manual_steps:
            self.current_step.setText("Пошаговая подсказка ещё не рассчитана")
            if self._last_field_tiles == {} and not self._last_buffer:
                self.play_hint.setText("Поле очищено")
                self.play_status.setText("Все карты сняты")
            elif self.play_status.text() == "Рассчитываю подсказку…":
                self.play_hint.setText("Рассчитываю подсказку…")
            else:
                self.play_hint.setText("Нажмите «Пересчитать» для новой подсказки")
            self.play_hint.setToolTip("")
            self.board_view.set_plan(())
            return
        step = self._manual_steps[self._step_index]
        self.board_view.set_plan(self._manual_steps, self._step_index)
        self.current_step.setText(
            f"Шаг {self._step_index + 1}/{len(self._manual_steps)}: "
            f"вручную снять tile={step['tile_id']}, цвет={step['config_id']}, "
            f"координаты x={step.get('x', '?')}, y={step.get('y', '?')}, "
            f"уровень pos={step.get('pos', '?')}"
        )
        self.play_hint.setText("Снимите карту в зелёной рамке")
        self.play_hint.setToolTip(self.current_step.text())

    def _set_solution_status(self, outcome: str, message: str) -> None:
        colors = {
            "full_solution": "#7ae0a8",
            "recapture_required": "#ffd166",
            "search_incomplete": "#ffb86b",
            "no_solution": "#ff6b6b",
            "pending": "#aab1bc",
        }
        self.solution_status.setStyleSheet(
            f"font-size: 15px; font-weight: 700; color: {colors.get(outcome, '#aab1bc')};"
        )
        self.solution_status.setText(message)
        if outcome == "pending":
            compact_message = "Рассчитываю подсказку…"
            self.play_hint.setText("Поле обновлено")
            self.play_hint.setToolTip("")
        elif self._manual_steps:
            compact_message = f"Осталось: {len(self._manual_steps)} ходов · пересчёт при раскрытии карты"
        elif outcome == "full_solution":
            compact_message = "Поле очищено"
        elif outcome in ("manual_required", "route"):
            compact_message = "Пересчёт при раскрытии карты или по кнопке"
        else:
            compact_message = "Подходящий маршрут пока не найден"
        self.play_status.setText(compact_message)
        self.play_status.setToolTip(message)

    def closeEvent(self, event) -> None:
        if not self.capture_controller.shutdown():
            event.ignore()
            self.capture_status.setText("Не удалось подтвердить остановку Matching Master capture")
            return
        if self.search_worker is not None and self.search_worker.isRunning():
            self.search_worker.wait(30000)
        if self._offline_worker is not None and self._offline_worker.isRunning():
            self._offline_worker.requestInterruption()
            if not self._offline_worker.wait(30000):
                event.ignore()
                return
        super().closeEvent(event)
