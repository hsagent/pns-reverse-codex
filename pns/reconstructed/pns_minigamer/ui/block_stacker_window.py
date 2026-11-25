from __future__ import annotations

import json
import tempfile
from time import monotonic
from pathlib import Path

from PySide6.QtCore import QTimer
from PySide6.QtGui import QCloseEvent
from PySide6.QtWidgets import (
    QComboBox, QHBoxLayout, QLabel, QMainWindow, QMessageBox,
    QPlainTextEdit, QPushButton, QTabWidget, QVBoxLayout, QWidget,
)

from ..core.block_stacker import BlockStackerSnapshot, valid_placements
from ..core.tetromino_adapters import list_capture_adapters, select_capture_adapter
from ..core.tetromino_listener import find_game_connection
from .block_stacker_board import BlockStackerBoardView
from .block_stacker_capture_controller import BlockStackerCaptureController


class BlockStackerWindow(QMainWindow):
    """Первый рабочий этап Block Stacker: пассивные данные и визуализация, не готовый solver."""

    def __init__(self, parent: QWidget | None = None) -> None:
        """Создаёт реальное окно монитора без автозахвата или загрузки старого состояния."""
        super().__init__(parent)
        self.setWindowTitle("Block Stacker — монитор трафика [stage-1 / traffic-4]")
        self.resize(1000, 760)
        central = QWidget()
        root = QVBoxLayout(central)
        warning = QLabel(
            "Puzzles & Survival / порт 8013. Монитор данных готов; solver ещё не готов. "
            "Слои идут снизу вверх, последний слой — верхний. ID и cellId видны только здесь, "
            "не в игре. Полный server DTO может отставать от локальных ходов. Управления игрой нет."
        )
        warning.setWordWrap(True)
        root.addWidget(warning)
        selectors = QHBoxLayout()
        selectors.addWidget(QLabel("Источник:"))
        self.source_combo = QComboBox()
        for label, value in (("Auto — единственный поток", "auto"), ("PC — game.exe", "pc"), ("LDPlayer", "ldplayer")):
            self.source_combo.addItem(label, value)
        selectors.addWidget(self.source_combo)
        self.interface_combo = QComboBox()
        self.interface_combo.addItem("Auto — по IP игры", "auto")
        selectors.addWidget(self.interface_combo)
        self.refresh_button = QPushButton("Обновить интерфейсы")
        self.refresh_button.clicked.connect(self.refresh_interfaces)
        selectors.addWidget(self.refresh_button)
        root.addLayout(selectors)
        buttons = QHBoxLayout()
        self.start_button = QPushButton("Прослушивать Block Stacker")
        self.start_button.clicked.connect(self.start_capture)
        self.stop_button = QPushButton("Стоп")
        self.stop_button.setEnabled(False)
        self.stop_button.clicked.connect(self.stop_capture)
        buttons.addWidget(self.start_button)
        buttons.addWidget(self.stop_button)
        root.addLayout(buttons)
        self.status = QLabel("Ожидание снимка: cards/cells/score/waits/refreshs/lockScoreCells")
        self.status.setWordWrap(True)
        root.addWidget(self.status)
        self.snapshot_status = QLabel("Полный снимок ещё не получен.")
        self.snapshot_status.setWordWrap(True)
        root.addWidget(self.snapshot_status)
        self.metrics = QLabel("Захват не запущен")
        self.metrics.setWordWrap(True)
        root.addWidget(self.metrics)
        self.capture_health = QLabel("Capture host не активен.")
        self.capture_health.setWordWrap(True)
        root.addWidget(self.capture_health)
        self.tabs = QTabWidget()
        board_tab = QWidget()
        board_layout = QHBoxLayout(board_tab)
        self.board_view = BlockStackerBoardView()
        board_layout.addWidget(self.board_view, stretch=2)
        self.waits_view = QPlainTextEdit("Ожидаемые карты ещё не получены")
        self.waits_view.setReadOnly(True)
        board_layout.addWidget(self.waits_view, stretch=1)
        self.tabs.addTab(board_tab, "Поле и стеки")
        self.json_view = QPlainTextEdit()
        self.json_view.setReadOnly(True)
        self.tabs.addTab(self.json_view, "Очищенный JSON")
        root.addWidget(self.tabs, stretch=1)
        self.solver_status = QLabel("Solver не активирован: снимок данных не означает восстановленную логику решения.")
        self.solver_status.setWordWrap(True)
        root.addWidget(self.solver_status)
        self.setCentralWidget(central)
        self.capture_controller = BlockStackerCaptureController(self)
        self.capture_controller.status_changed.connect(self.status.setText)
        self.capture_controller.running_changed.connect(self._running_changed)
        self.capture_controller.snapshot_ready.connect(self._snapshot_ready)
        self.capture_controller.diagnostics_changed.connect(self._diagnostics_ready)
        self.capture_controller.failed.connect(self._capture_failed)
        self.snapshot: BlockStackerSnapshot | None = None
        self._last_diagnostic_write = 0.0
        self._capture_started_at: float | None = None
        self._last_capture_activity: float | None = None
        self._health_timer = QTimer(self)
        self._health_timer.setInterval(1000)
        self._health_timer.timeout.connect(self._update_capture_health)
        self._health_timer.start()
        self.refresh_interfaces()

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
        """После подтверждения запускает один входящий exact-поток Puzzles & Survival."""
        if self.capture_controller.running:
            return
        try:
            connection = find_game_connection(str(self.source_combo.currentData()))
            choice = self.interface_combo.currentData()
            adapter = select_capture_adapter(list_capture_adapters(), connection.local_ip,
                                             selected_interface=None if choice == "auto" else str(choice))
        except (OSError, ValueError) as exc:
            self.status.setText(str(exc))
            return
        answer = QMessageBox.question(
            self, "Пассивный монитор Block Stacker",
            f"Источник: {connection.source}/{connection.process_name}. Адаптер: {adapter.name}.\n\n"
            "Один входящий exact TCP-поток с серверного порта 8013, до Stop или закрытия окна. "
            "Сохраняется только последний очищенный игровой снимок; PCAP, payload, holder/session и токены "
            "не сохраняются. Пакеты не отправляются.\n\n"
            f"Фильтр: {connection.bpf_filter}",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No, QMessageBox.StandardButton.No,
        )
        if answer != QMessageBox.StandardButton.Yes:
            return
        try:
            if find_game_connection(str(self.source_combo.currentData())) != connection:
                self.status.setText("Поток игры изменился; выберите и подтвердите его заново. Захват не запущен.")
                return
            select_capture_adapter(list_capture_adapters(), connection.local_ip,
                                   selected_interface=adapter.interface_id)
        except (OSError, ValueError):
            self.status.setText("Поток или адаптер изменился; захват не запущен. Подтвердите новый выбор.")
            return
        self.capture_controller.start(connection, adapter.interface_id)

    def stop_capture(self) -> None:
        """Останавливает только собственный Job-host; другие мини-игры не затрагиваются."""
        self.snapshot_status.setText("Остановка захвата: последний снимок не является текущим полем.")
        self.capture_controller.stop()
        self.status.setText("Запрошена остановка собственного capture host.")

    def _running_changed(self, running: bool) -> None:
        """Вход: состояние own процесса; выход: доступность кнопок и селекторов."""
        if running:
            self._capture_started_at = monotonic()
            self._last_capture_activity = None
            self.snapshot = None
            self.board_view.draw_snapshot(None)
            self.json_view.clear()
            self.waits_view.setPlainText("Ожидаемые карты ещё не получены")
            self.metrics.setText("Ожидание пакетов нового захвата")
            self.snapshot_status.setText("Новый захват: ожидается полный снимок, старые данные не используются.")
        else:
            self._capture_started_at = None
            self._last_capture_activity = None
            self.snapshot_status.setText(
                "Захват неактивен: показан последний снимок, не текущее поле."
                if self.snapshot is not None else "Захват неактивен; полный снимок не получен."
            )
        self.start_button.setEnabled(not running)
        self.stop_button.setEnabled(running)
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
        allowed = ("packets", "payload_packets", "payload_bytes", "buffered_bytes", "json_frames", "stacker_snapshots", "rejected_snapshots", "rejected_envelopes", "invalid_snapshots", "waiting_gap",
                   "waiting_prefix", "blocked_flows", "resync_events", "resync_discarded_bytes",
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

    @staticmethod
    def _snapshot_path() -> Path:
        """Возвращает отдельный путь Block Stacker; снимки принятых игр не перезаписываются."""
        return Path(__file__).resolve().parents[2] / "captures" / "block_stacker_latest.json"

    def _snapshot_ready(self, snapshot: object) -> None:
        """Применяет проверенный снимок сразу; вывод слоёв не считает JSON-порядок верхом стека."""
        if not isinstance(snapshot, BlockStackerSnapshot):
            return
        self.snapshot = snapshot
        payload = snapshot.to_dict()
        self.snapshot_status.setText(
            "Последний принятый полный server DTO; локальные ходы могут быть новее этого снимка."
            if self.capture_controller.running else "Захват неактивен: показан последний снимок, не текущее поле."
        )
        self.board_view.draw_snapshot(snapshot)
        self.json_view.setPlainText(json.dumps(payload, ensure_ascii=False, indent=2))
        self.waits_view.setPlainText(json.dumps({"waits": payload["waits"], "refreshs": payload["refreshs"],
                                               "layer_order": snapshot.layer_order}, ensure_ascii=False, indent=2))
        self.status.setText(
            f"Снимок получен: score={snapshot.score}; активных клеток={len(snapshot.cells)}; "
            f"стеков={len(snapshot.cards)}; доступных позиций={len(valid_placements(snapshot))}. "
            "Слои: снизу вверх; последний элемент является верхним."
        )
        path = self._snapshot_path()
        temporary: Path | None = None
        try:
            path.parent.mkdir(parents=True, exist_ok=True)
            with tempfile.NamedTemporaryFile("w", dir=path.parent, encoding="utf-8", suffix=".tmp", delete=False) as stream:
                temporary = Path(stream.name)
                json.dump(payload, stream, ensure_ascii=False, indent=2)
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

    def _capture_failed(self, message: str) -> None:
        """Показывает только очищенную ошибку собственного инструмента."""
        self.status.setText(message)
        self.snapshot_status.setText("Ошибка захвата; актуальность последнего снимка не подтверждена.")

    def closeEvent(self, event: QCloseEvent) -> None:
        """Не закрывает окно до подтверждения остановки собственного дерева захвата."""
        self.snapshot_status.setText("Закрытие захвата: последний снимок не является текущим полем.")
        if not self.capture_controller.shutdown():
            event.ignore()
            self.start_button.setEnabled(False)
            self.status.setText("Не удалось подтвердить остановку capture; повторите закрытие")
            return
        super().closeEvent(event)
