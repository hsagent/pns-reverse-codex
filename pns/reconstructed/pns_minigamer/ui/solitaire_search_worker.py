from __future__ import annotations

from PySide6.QtCore import QThread, Signal

from ..core.solitaire import SolitaireInput, plan_solitaire_moves
from .search_worker import run_search_task


class SolitaireSearchWorker(QThread):
    """Асинхронный поиск оптимальной серии ходов «Мастера пасьянса» вне GUI-потока."""

    result_ready = Signal(int, object)
    failed = Signal(int, str)

    def __init__(self, puzzle: SolitaireInput, revision: int = 0, parent=None) -> None:
        super().__init__(parent)
        self.puzzle = puzzle
        self.revision = revision

    def run(self) -> None:
        run_search_task(
            self,
            lambda: plan_solitaire_moves(
                self.puzzle, stop_check=self.isInterruptionRequested
            ),
            lambda result: self.result_ready.emit(self.revision, result),
            lambda exc: self.failed.emit(self.revision, str(exc)),
        )
