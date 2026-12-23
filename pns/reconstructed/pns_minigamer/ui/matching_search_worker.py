from __future__ import annotations

from PySide6.QtCore import QThread, Signal

from ..core.matching_master import MatchingMasterInput, plan_matching_progress
from .search_worker import run_search_task


class MatchingSearchWorker(QThread):
    result_ready = Signal(object)
    failed = Signal(str)

    def __init__(self, puzzle: MatchingMasterInput, parent=None) -> None:
        super().__init__(parent)
        self.puzzle = puzzle

    def run(self) -> None:
        run_search_task(
            self,
            lambda: plan_matching_progress(
                self.puzzle.tiles,
                self.puzzle.buffer,
                time_limit_seconds=self.puzzle.time_limit_seconds,
                node_limit=self.puzzle.node_limit,
            ),
            self.result_ready.emit,
            lambda exc: self.failed.emit(str(exc)),
        )
