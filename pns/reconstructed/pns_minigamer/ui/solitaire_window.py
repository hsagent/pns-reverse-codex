from __future__ import annotations

import json

from PySide6.QtWidgets import QLabel, QMainWindow, QMessageBox, QPlainTextEdit, QPushButton, QVBoxLayout, QWidget

from ..core.solitaire import parse_solitaire_payload, solve_solitaire


DEFAULT_INPUT = {
    "active_card": {"id": 900, "cardBaseId": 5},
    "pyramid": [
        {"id": 1, "cardBaseId": 6, "x": 0, "y": 0, "floor": 0, "show": True, "opera": True},
        {"id": 2, "cardBaseId": 7, "x": 1, "y": 0, "floor": 0, "show": True, "opera": True},
    ],
    "deck": [],
    "streak_target": 2,
    "time_limit_seconds": 1.5,
}


class SolitaireWindow(QMainWindow):
    def __init__(self, parent=None) -> None:
        super().__init__(parent)
        self.setWindowTitle("Solitaire — Owner / Offline")
        self.resize(760, 680)
        central = QWidget()
        layout = QVBoxLayout(central)
        layout.addWidget(QLabel("Состояние пасьянса JSON"))
        self.input = QPlainTextEdit(json.dumps(DEFAULT_INPUT, ensure_ascii=False, indent=2))
        layout.addWidget(self.input)
        button = QPushButton("Найти лучшую последовательность")
        button.clicked.connect(self.solve_puzzle)
        layout.addWidget(button)
        self.output = QPlainTextEdit()
        self.output.setReadOnly(True)
        layout.addWidget(self.output)
        self.setCentralWidget(central)

    def solve_puzzle(self) -> None:
        try:
            payload = json.loads(self.input.toPlainText())
            puzzle = parse_solitaire_payload(payload)
            result = solve_solitaire(
                puzzle.pyramid,
                puzzle.active_card,
                puzzle.deck,
                puzzle.streak_target,
                puzzle.time_limit_seconds,
            )
            self.output.setPlainText(json.dumps(result, ensure_ascii=False, indent=2))
        except (ValueError, TypeError, KeyError, json.JSONDecodeError) as exc:
            QMessageBox.warning(self, "Некорректный ввод", str(exc))
