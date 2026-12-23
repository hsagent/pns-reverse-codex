from __future__ import annotations

from PySide6.QtCore import QThread, Signal

from ..core.gem_master import GemMasterInput, plan_gem_master_progress
from .search_worker import run_search_task


class GemMasterSearchWorker(QThread):
    """Асинхронный поиск маршрута Мастера самоцветов вне GUI-потока."""

    result_ready = Signal(int, object)
    failed = Signal(int, str)

    def __init__(self, puzzle: GemMasterInput, revision: int = 0, parent=None) -> None:
        super().__init__(parent)
        self.puzzle = puzzle
        self.revision = revision

    def run(self) -> None:
        run_search_task(
            self,
            lambda: plan_gem_master_progress(
                self.puzzle.state,
                time_limit_seconds=self.puzzle.time_limit_seconds,
                node_limit=self.puzzle.node_limit,
                early_burn_bonus=self.puzzle.early_burn_bonus,
                strict_height_penalty=self.puzzle.strict_height_penalty,
                stop_check=self.isInterruptionRequested,
            ),
            lambda result: self.result_ready.emit(self.revision, result),
            lambda exc: self.failed.emit(self.revision, str(exc)),
        )
