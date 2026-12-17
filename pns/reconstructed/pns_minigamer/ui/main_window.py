from __future__ import annotations

from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QComboBox,
    QGroupBox,
    QHBoxLayout,
    QLabel,
    QMainWindow,
    QMessageBox,
    QPushButton,
    QVBoxLayout,
    QWidget,
)

from ..core.access import OwnerAccessPolicy
from ..core.registry import GameRegistry
from .blockudoku_window import BlockudokuWindow
from .block_stacker_window import BlockStackerWindow
from .gem_master_window import GemMasterWindow
from .match3_window import Match3Window
from .matching_master_window import MatchingMasterWindow
from .owner_dialog import OwnerDialog
from .solitaire_window import SolitaireWindow
from .tidy_master_window import TidyMasterWindow
from .water_sort_window import WaterSortWindow


class MainWindow(QMainWindow):
    def __init__(self, registry: GameRegistry, access: OwnerAccessPolicy) -> None:
        super().__init__()
        self.registry = registry
        self.access = access
        self._solver_windows: list[QMainWindow] = []
        self.setWindowTitle("PNS MiniGamer Owner")
        self.resize(620, 430)

        central = QWidget()
        root = QVBoxLayout(central)
        title_row = QHBoxLayout()
        title = QLabel("PNS MiniGamer")
        title.setStyleSheet("font-size: 22px; font-weight: 700;")
        badge = QLabel("OWNER / OFFLINE")
        badge.setObjectName("ownerBadge")
        title_row.addWidget(title)
        title_row.addStretch(1)
        title_row.addWidget(badge)
        root.addLayout(title_row)
        root.addWidget(QLabel("Локальная исходная сборка без удалённой авторизации и подписки."))

        owner_button = QPushButton("Возможности owner-режима")
        owner_button.clicked.connect(self.show_owner_dialog)
        root.addWidget(owner_button, alignment=Qt.AlignmentFlag.AlignLeft)

        game_box = QGroupBox("Мини-игра")
        game_layout = QVBoxLayout(game_box)
        self.game_combo = QComboBox()
        for game in registry:
            suffix = "" if game.implemented else " — монитор, solver в разработке" if game.monitor_available else " — в разработке"
            self.game_combo.addItem(game.name + suffix, game.game_id)
        self.game_combo.currentIndexChanged.connect(self.refresh_state)
        game_layout.addWidget(self.game_combo)
        root.addWidget(game_box)

        title_box = QGroupBox("Основная игра")
        title_layout = QVBoxLayout(title_box)
        self.title_combo = QComboBox()
        self.title_combo.addItem("Puzzles & Survival", "puzzles_survival")
        self.title_combo.addItem("Puzzles & Conquest", "puzzles_conquest")
        self.title_combo.addItem("Ant Legion", "ant_legion")
        title_layout.addWidget(self.title_combo)
        root.addWidget(title_box)

        source_box = QGroupBox("Источник данных")
        source_layout = QVBoxLayout(source_box)
        self.source_combo = QComboBox()
        self.source_combo.addItem("Ручной ввод", "manual")
        self.source_combo.addItem("JSON", "json")
        self.source_combo.addItem("Пассивный трафик (выбор в мониторе)", "traffic")
        source_layout.addWidget(self.source_combo)
        root.addWidget(source_box)

        self.open_button = QPushButton("Открыть решатель")
        self.open_button.clicked.connect(self.open_solver)
        root.addWidget(self.open_button)
        self.status = QLabel()
        self.status.setObjectName("status")
        root.addWidget(self.status)
        self.setCentralWidget(central)
        self.title_combo.currentIndexChanged.connect(self.refresh_state)
        self.refresh_state()

    def current_game_id(self) -> str:
        return str(self.game_combo.currentData())

    def refresh_state(self) -> None:
        game = self.registry.get(self.current_game_id())
        allowed = self.access.capabilities().allows_game(game.game_id)
        supported_title = str(self.title_combo.currentData()) in game.compatible_titles
        self.open_button.setEnabled(allowed and game.launchable and supported_title)
        self.open_button.setText("Открыть монитор данных" if game.monitor_available and not game.implemented else "Открыть решатель")
        self.source_combo.setEnabled(not game.monitor_available)
        if game.monitor_available:
            self.source_combo.setCurrentIndex(self.source_combo.findData("traffic"))
        elif self.source_combo.currentData() == "traffic":
            self.source_combo.setCurrentIndex(0)
        if not allowed:
            self.status.setText("Игра не разрешена owner policy.")
        elif not supported_title:
            if game.game_id == "hexa_sort":
                self.status.setText("Решатель «Укладка Блоков» поддерживает только Puzzles & Survival.")
            else:
                self.status.setText("Эта мини-игра не поддерживается выбранной основной игрой.")
        elif game.monitor_available and not game.implemented:
            self.status.setText(f"Монитор трафика доступен. Решатель «{game.name}» ещё не восстановлен.")
        elif not game.implemented:
            self.status.setText("Модуль находится в разработке и ещё не реконструирован.")
        else:
            self.status.setText("Готово к локальному запуску без сети.")

    def show_owner_dialog(self) -> None:
        OwnerDialog(self.access.capabilities(), self).exec()

    def open_solver(self) -> None:
        game_id = self.current_game_id()
        game = self.registry.get(game_id)
        selected_title = str(self.title_combo.currentData())
        if (
            not game.launchable
            or not self.access.capabilities().allows_game(game_id)
            or selected_title not in game.compatible_titles
        ):
            return
        if game_id == "hexa_sort":
            window = BlockStackerWindow(self)
        elif game_id == "blockudoku":
            window = BlockudokuWindow(self)
        elif game_id == "slidris":
            window = GemMasterWindow(self)
        elif game_id == "flask":
            window = WaterSortWindow(self)
        elif game_id == "match3":
            window = Match3Window(self, title_id=selected_title)
        elif game_id == "sniffer_3_image":
            window = MatchingMasterWindow(self)
        elif game_id == "tidy_master":
            window = TidyMasterWindow(self, title_id=selected_title)
        elif game_id == "solitaire":
            window = SolitaireWindow(self)
        else:
            QMessageBox.information(self, "Не реализовано", "Этот модуль ещё реконструируется.")
            return
        self._solver_windows.append(window)
        window.show()
