from __future__ import annotations

import json

from PySide6.QtWidgets import QLabel, QMainWindow, QMessageBox, QPlainTextEdit, QPushButton, QVBoxLayout, QWidget

from ..core.match3 import parse_match3_payload, solve_match3


DEFAULT_INPUT = {
    "board": [
        [1, 2, 1, 4, 5],
        [3, 1, 4, 5, 2],
        [2, 3, 5, 1, 4],
        [4, 5, 2, 3, 1],
        [5, 4, 3, 2, 5],
    ]
}


class Match3Window(QMainWindow):
    def __init__(self, parent=None) -> None:
        super().__init__(parent)
        self.setWindowTitle("Match-3 Classic — Owner / Offline")
        self.resize(720, 650)
        central = QWidget()
        layout = QVBoxLayout(central)
        layout.addWidget(QLabel("Классическое поле Match-3 JSON (без obstacles/boosters/refill)"))
        self.input = QPlainTextEdit(json.dumps(DEFAULT_INPUT, ensure_ascii=False, indent=2))
        layout.addWidget(self.input)
        button = QPushButton("Найти лучший swap")
        button.clicked.connect(self.solve_puzzle)
        layout.addWidget(button)
        self.output = QPlainTextEdit()
        self.output.setReadOnly(True)
        layout.addWidget(self.output)
        self.setCentralWidget(central)

    def solve_puzzle(self) -> None:
        try:
            payload = json.loads(self.input.toPlainText())
            board = parse_match3_payload(payload)
            self.output.setPlainText(
                json.dumps(solve_match3(board).to_dict(), ensure_ascii=False, indent=2)
            )
        except (ValueError, TypeError, KeyError, json.JSONDecodeError) as exc:
            QMessageBox.warning(self, "Некорректный ввод", str(exc))
