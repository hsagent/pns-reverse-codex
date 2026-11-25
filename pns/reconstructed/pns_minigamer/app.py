from __future__ import annotations

import sys

from PySide6.QtWidgets import QApplication

from .core.access import OwnerAccessPolicy
from .core.registry import default_registry
from .ui.main_window import MainWindow
from .ui.theme import DARK_THEME


def run_gui() -> int:
    registry = default_registry()
    access = OwnerAccessPolicy(game_ids=registry.ids())
    app = QApplication.instance() or QApplication(sys.argv)
    app.setApplicationName("PNS MiniGamer Owner")
    app.setStyleSheet(DARK_THEME)
    window = MainWindow(registry=registry, access=access)
    window.show()
    return app.exec()
