from __future__ import annotations

from PySide6.QtCore import QThread, Signal

from ..core.solitaire import SolitaireInput, plan_solitaire_moves


class SolitaireSearchWorker(QThread):
    """Асинхронный поиск оптимальной серии ходов «Мастера пасьянса» вне GUI-потока."""

    result_ready = Signal(int, object)
    failed = Signal(int, str)

    def __init__(self, puzzle: SolitaireInput, revision: int = 0, parent=None) -> None:
        super().__init__(parent)
        self.puzzle = puzzle
        self.revision = revision

    def run(self) -> None:
        try:
            result = plan_solitaire_moves(
                self.puzzle,
                stop_check=self.isInterruptionRequested,
            )
        except Exception as exc:
            self.failed.emit(self.revision, str(exc))
            return
        if not self.isInterruptionRequested():
            self.result_ready.emit(self.revision, result)
