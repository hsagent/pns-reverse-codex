from __future__ import annotations

from PySide6.QtCore import QThread, Signal

from ..core.chief_collector import CollectorState, solve_collector
from .search_worker import run_search_task


class Match3SearchWorker(QThread):
    result_ready = Signal(int, object)
    failed = Signal(int, str)

    def __init__(self, state: CollectorState, *, revision: int, squares: bool, parent=None) -> None:
        super().__init__(parent)
        self.state = state
        self.revision = revision
        self.squares = squares

    def run(self) -> None:
        run_search_task(
            self,
            lambda: solve_collector(
                self.state, squares=self.squares, cancel_check=self.isInterruptionRequested
            ),
            lambda result: self.result_ready.emit(self.revision, result),
            lambda _exc: self.failed.emit(
                self.revision, "Не удалось рассчитать подсказку для этого поля"
            ),
        )
