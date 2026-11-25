from __future__ import annotations

import json

from PySide6.QtWidgets import QLabel, QMainWindow, QMessageBox, QPlainTextEdit, QPushButton, QVBoxLayout, QWidget

from ..core.water_sort import parse_water_sort_payload, solve_water_sort


DEFAULT_INPUT = {
    "bottles": [["R", "B"], ["B", "R"], []],
    "capacities": [2, 2, 2],
    "limits": {"time_limit_seconds": 5, "node_limit": 100000},
}


class WaterSortWindow(QMainWindow):
    def __init__(self, parent=None) -> None:
        super().__init__(parent)
        self.setWindowTitle("Water Sort — Owner / Offline")
        self.resize(720, 650)
        central = QWidget()
        layout = QVBoxLayout(central)
        layout.addWidget(QLabel("Пробирки JSON, цвета перечислены снизу вверх"))
        self.input = QPlainTextEdit(json.dumps(DEFAULT_INPUT, ensure_ascii=False, indent=2))
        layout.addWidget(self.input)
        button = QPushButton("Найти решение")
        button.clicked.connect(self.solve_puzzle)
        layout.addWidget(button)
        self.output = QPlainTextEdit()
        self.output.setReadOnly(True)
        layout.addWidget(self.output)
        self.setCentralWidget(central)

    def solve_puzzle(self) -> None:
        try:
            puzzle = parse_water_sort_payload(json.loads(self.input.toPlainText()))
            result = solve_water_sort(
                puzzle.bottles,
                puzzle.capacities,
                time_limit_seconds=puzzle.time_limit_seconds,
                node_limit=puzzle.node_limit,
            )
            self.output.setPlainText(json.dumps(result.to_dict(), ensure_ascii=False, indent=2))
        except (ValueError, TypeError, KeyError, json.JSONDecodeError) as exc:
            QMessageBox.warning(self, "Некорректный ввод", str(exc))
