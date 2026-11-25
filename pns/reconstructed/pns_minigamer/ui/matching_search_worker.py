from __future__ import annotations

from PySide6.QtCore import QThread, Signal

from ..core.matching_master import MatchingMasterInput, plan_matching_progress


class MatchingSearchWorker(QThread):
    result_ready = Signal(object)
    failed = Signal(str)

    def __init__(self, puzzle: MatchingMasterInput, parent=None) -> None:
        super().__init__(parent)
        self.puzzle = puzzle

    def run(self) -> None:
        try:
            result = plan_matching_progress(
                self.puzzle.tiles,
                self.puzzle.buffer,
                time_limit_seconds=self.puzzle.time_limit_seconds,
                node_limit=self.puzzle.node_limit,
            )
        except Exception as exc:
            self.failed.emit(str(exc))
            return
        self.result_ready.emit(result)
