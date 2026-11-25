from __future__ import annotations

import json
from pathlib import Path

from PySide6.QtWidgets import (
    QComboBox,
    QHBoxLayout,
    QLabel,
    QMainWindow,
    QMessageBox,
    QPlainTextEdit,
    QPushButton,
    QTabWidget,
    QVBoxLayout,
    QWidget,
)

from ..core.matching_capture import prepare_matching_snapshot
from ..core.tetromino_adapters import list_capture_adapters, select_capture_adapter
from ..core.tetromino_listener import find_game_connection
from ..core.matching_master import (
    parse_matching_master_payload,
    parse_matching_progress_payload,
    describe_matching_path,
    solve_matching_master,
)
from .matching_board import MatchingBoardView
from .matching_capture_controller import MatchingCaptureController
from .matching_search_worker import MatchingSearchWorker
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


class MatchingMasterWindow(QMainWindow):
    def __init__(self, parent=None) -> None:
        super().__init__(parent)
        self.setWindowTitle("Matching Master — Owner / Offline")
        self.resize(1160, 820)
        central = QWidget()
        root = QVBoxLayout(central)
        root.addWidget(QLabel("ASSISTANT ONLY: визуальные подсказки выполняются вручную; управление игрой и отправка пакетов отсутствуют"))
        self.tabs = QTabWidget()
        root.addWidget(self.tabs)

        self.board_tab = QWidget()
        board_layout = QVBoxLayout(self.board_tab)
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
        board_layout.addLayout(source_actions)
        capture_actions = QHBoxLayout()
        self.sniff_button = QPushButton("Сниффер: получить новые данные (15 сек)")
        self.sniff_button.clicked.connect(self.start_sniffer)
        self.stop_sniff_button = QPushButton("Остановить сниффер")
        self.stop_sniff_button.setEnabled(False)
        self.stop_sniff_button.clicked.connect(self.stop_sniffer)
        capture_button = QPushButton("Загрузить сохранённый snapshot")
        capture_button.clicked.connect(self.load_capture)
        icon_button = QPushButton("Нарезать иконки 1–16")
        icon_button.clicked.connect(self.open_icon_cropper)
        capture_actions.addWidget(self.sniff_button)
        capture_actions.addWidget(self.stop_sniff_button)
        capture_actions.addWidget(capture_button)
        capture_actions.addWidget(icon_button)
        board_layout.addLayout(capture_actions)
        self.capture_status = QLabel("Npcap snapshot не загружен")
        board_layout.addWidget(self.capture_status)
        self.board_view = MatchingBoardView()
        board_layout.addWidget(self.board_view, stretch=1)
        self.icon_status = QLabel()
        board_layout.addWidget(self.icon_status)
        self.progress_button = QPushButton("Рассчитать максимальный известный маршрут")
        self.progress_button.clicked.connect(self.plan_progress)
        board_layout.addWidget(self.progress_button)
        self.plan_summary = QLabel("Маршрут ещё не рассчитан")
        self.plan_summary.setWordWrap(True)
        board_layout.addWidget(self.plan_summary)
        self.solution_status = QLabel("Статус полного решения ещё не определён")
        self.solution_status.setWordWrap(True)
        board_layout.addWidget(self.solution_status)
        self.current_step = QLabel("Пошаговая подсказка ещё не рассчитана")
        self.current_step.setWordWrap(True)
        self.current_step.setStyleSheet("font-size: 16px; font-weight: 700; color: #7ae0a8;")
        board_layout.addWidget(self.current_step)
        navigation = QHBoxLayout()
        previous_button = QPushButton("Назад")
        previous_button.clicked.connect(self.previous_step)
        next_button = QPushButton("Следующая")
        next_button.clicked.connect(self.next_step)
        navigation.addWidget(previous_button)
        navigation.addWidget(next_button)
        board_layout.addLayout(navigation)

        self.json_tab = QWidget()
        json_layout = QVBoxLayout(self.json_tab)
        json_layout.addWidget(QLabel("Диагностический JSON; blocker graph уже вычислен из Npcap snapshot"))
        self.input = QPlainTextEdit(json.dumps(DEFAULT_INPUT, ensure_ascii=False, indent=2))
        json_layout.addWidget(self.input)
        button = QPushButton("Полное решение для полностью известных плиток")
        button.clicked.connect(self.solve_puzzle)
        json_layout.addWidget(button)
        self.output = QPlainTextEdit()
        self.output.setReadOnly(True)
        json_layout.addWidget(self.output)

        self.tabs.addTab(self.board_tab, "Доска")
        self.tabs.addTab(self.json_tab, "JSON / Диагностика")
        self._manual_steps: list[dict[str, object]] = []
        self._step_index = 0
        self.search_worker: MatchingSearchWorker | None = None
        self.capture_controller = MatchingCaptureController(self)
        self.capture_controller.status_changed.connect(self.capture_status.setText)
        self.capture_controller.running_changed.connect(self._capture_running_changed)
        self.capture_controller.cards_ready.connect(self._capture_cards_ready)
        self.capture_controller.failed.connect(self._capture_failed)
        self.setCentralWidget(central)
        self.refresh_interfaces()
        self.board_view.set_snapshot(DEFAULT_INPUT)
        capture_path = Path(__file__).resolve().parents[2] / "captures" / "matching_master_puzzle.json"
        if capture_path.exists():
            self.load_capture(silent=True)
        self._refresh_icon_status()

    def load_capture(self, _checked: bool = False, *, silent: bool = False) -> None:
        path = Path(__file__).resolve().parents[2] / "captures" / "matching_master_puzzle.json"
        try:
            payload = json.loads(path.read_text(encoding="utf-8"))
            summary = payload["capture_summary"]
            solver_payload = {
                "tiles": payload["tiles"],
                "buffer": payload["buffer"],
                "limits": payload.get(
                    "limits",
                    {"time_limit_seconds": 20, "node_limit": 1000000},
                ),
            }
            self.input.setPlainText(json.dumps(solver_payload, ensure_ascii=False, indent=2))
            self.board_view.set_snapshot(payload)
            self.tabs.setCurrentWidget(self.board_tab)
            self.capture_status.setText(
                "Npcap: "
                f"{summary['total_cards']} cards, {summary['known_tiles']} known, "
                f"{summary['unknown_tiles']} hidden; solver_ready={summary['solver_ready']}"
            )
            self._manual_steps = []
            self._step_index = 0
            self._set_solution_status("pending", "Новый snapshot загружен; запустите расчёт маршрута.")
            self._show_step()
        except (OSError, ValueError, TypeError, KeyError, json.JSONDecodeError) as exc:
            if not silent:
                QMessageBox.warning(self, "Npcap snapshot", str(exc))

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
        self.sniff_button.setEnabled(not running)
        self.stop_sniff_button.setEnabled(running)
        self.source_combo.setEnabled(not running)
        self.interface_combo.setEnabled(not running)
        self.refresh_interfaces_button.setEnabled(not running)

    def _capture_cards_ready(self, cards: object) -> None:
        if not isinstance(cards, list):
            self._capture_failed("Capture вернул некорректный cards payload")
            return
        try:
            root = Path(__file__).resolve().parents[2] / "captures"
            root.mkdir(parents=True, exist_ok=True)
            capture_payload = {"status": "cards", "count": len(cards), "cards": cards}
            prepared = prepare_matching_snapshot(cards)
            self._write_json_atomic(root / "matching_master_latest.json", capture_payload)
            self._write_json_atomic(root / "matching_master_puzzle.json", prepared)
            self.load_capture(silent=True)
            summary = prepared["capture_summary"]
            self.capture_status.setText(
                f"Новый snapshot: {summary['total_cards']} cards, "
                f"{summary['known_tiles']} known, {summary['unknown_tiles']} hidden"
            )
        except (OSError, ValueError, TypeError, KeyError) as exc:
            self._capture_failed(str(exc))

    def _capture_failed(self, message: str) -> None:
        self.capture_status.setText(f"Ошибка capture: {message}")
        QMessageBox.warning(self, "Npcap capture", message)

    @staticmethod
    def _write_json_atomic(path: Path, payload: object) -> None:
        temporary = path.with_suffix(path.suffix + ".tmp")
        temporary.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        temporary.replace(path)

    def solve_puzzle(self) -> None:
        try:
            puzzle = parse_matching_master_payload(json.loads(self.input.toPlainText()))
            result = solve_matching_master(
                puzzle.tiles,
                puzzle.buffer,
                time_limit_seconds=puzzle.time_limit_seconds,
                node_limit=puzzle.node_limit,
            )
            self.output.setPlainText(json.dumps(result.to_dict(), ensure_ascii=False, indent=2))
            if result.solved:
                self._set_solution_status("full_solution", "Полное решение найдено: все плитки можно снять.")
            else:
                self._set_solution_status("no_solution", "Решение не найдено: нет допустимого варианта снять все плитки.")
        except (ValueError, TypeError, KeyError, json.JSONDecodeError) as exc:
            QMessageBox.warning(self, "Некорректный ввод", str(exc))

    def plan_progress(self) -> None:
        try:
            puzzle = parse_matching_progress_payload(json.loads(self.input.toPlainText()))
        except (ValueError, TypeError, KeyError, json.JSONDecodeError) as exc:
            QMessageBox.warning(self, "Некорректный ввод", str(exc))
            return
        if self.search_worker is not None and self.search_worker.isRunning():
            return
        self.progress_button.setEnabled(False)
        self.plan_summary.setText("JIT-поиск запущен: до 20 секунд, GUI остаётся активным…")
        self._set_solution_status("pending", "Выполняется поиск максимального известного маршрута.")
        worker = MatchingSearchWorker(puzzle, self)
        self.search_worker = worker
        worker.result_ready.connect(lambda result: self._apply_progress_result(puzzle, result))
        worker.failed.connect(self._search_failed)
        worker.finished.connect(self._search_finished)
        worker.start()

    def _apply_progress_result(self, puzzle, result) -> None:
        payload = result.to_dict()
        payload["assistant_only"] = True
        payload["manual_steps"] = describe_matching_path(puzzle.tiles, result.path)
        self.output.setPlainText(json.dumps(payload, ensure_ascii=False, indent=2))
        self._manual_steps = payload["manual_steps"]
        self._step_index = 0
        self.board_view.set_plan(self._manual_steps, self._step_index)
        self.plan_summary.setText(
            f"Ручных ходов: {len(result.path)}; buffer: {len(result.final_buffer)}/7; "
            f"раскрыто unknown: {len(result.revealed_unknown_ids)}; "
            f"search_complete={result.search_complete}; next={result.termination}"
        )
        self._set_solution_status(result.outcome, result.message)
        self.tabs.setCurrentWidget(self.board_tab)
        self._show_step()

    def _search_failed(self, message: str) -> None:
        self._set_solution_status("no_solution", f"Ошибка поиска: {message}")
        QMessageBox.warning(self, "Matching Master search", message)

    def _search_finished(self) -> None:
        self.progress_button.setEnabled(True)
        if self.search_worker is not None:
            self.search_worker.deleteLater()
            self.search_worker = None

    def previous_step(self) -> None:
        if self._manual_steps and self._step_index > 0:
            self._step_index -= 1
            self._show_step()

    def next_step(self) -> None:
        if self._manual_steps and self._step_index < len(self._manual_steps) - 1:
            self._step_index += 1
            self._show_step()

    def _show_step(self) -> None:
        if not self._manual_steps:
            self.current_step.setText("Пошаговая подсказка ещё не рассчитана")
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

    def closeEvent(self, event) -> None:
        if not self.capture_controller.shutdown():
            event.ignore()
            self.capture_status.setText("Не удалось подтвердить остановку Matching Master capture")
            return
        if self.search_worker is not None and self.search_worker.isRunning():
            self.search_worker.wait(30000)
        super().closeEvent(event)
