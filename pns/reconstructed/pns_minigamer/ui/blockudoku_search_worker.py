from PySide6.QtCore import QThread, Signal

from ..core.blockudoku import SearchLimits, solve
from ..core.blockudoku_adapter import BlockudokuPuzzle
from .search_worker import run_search_task


class BlockudokuSearchWorker(QThread):
    result_ready = Signal(int, object)
    failed = Signal(int, str)

    def __init__(self, puzzle: BlockudokuPuzzle, revision: int, parent=None):
        super().__init__(parent)
        self.puzzle = puzzle
        self.revision = revision

    def run(self):
        run_search_task(
            self,
            lambda: solve(
                self.puzzle.board, self.puzzle.pieces,
                SearchLimits(time_limit_seconds=10, node_limit=2_000_000),
                cancelled=self.isInterruptionRequested,
            ),
            lambda result: self.result_ready.emit(self.revision, result),
            lambda _exc: self.failed.emit(
                self.revision, "Не удалось рассчитать размещения для этого поля"
            ),
        )
