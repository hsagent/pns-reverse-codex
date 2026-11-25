from __future__ import annotations

from PySide6.QtWidgets import QDialog, QDialogButtonBox, QLabel, QVBoxLayout

from ..core.access import AccessCapabilities


class OwnerDialog(QDialog):
    def __init__(self, capabilities: AccessCapabilities, parent=None) -> None:
        super().__init__(parent)
        self.setWindowTitle("Owner / Offline")
        layout = QVBoxLayout(self)
        layout.addWidget(QLabel("Локальный режим правообладателя"))
        layout.addWidget(QLabel("Удалённая авторизация, подписка и HWID не используются."))
        layout.addWidget(QLabel(f"Разрешено игр: {len(capabilities.game_ids)}"))
        layout.addWidget(QLabel("Возможности: " + ", ".join(sorted(capabilities.features))))
        buttons = QDialogButtonBox(QDialogButtonBox.StandardButton.Close)
        buttons.rejected.connect(self.reject)
        layout.addWidget(buttons)
