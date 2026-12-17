from __future__ import annotations

from PySide6.QtCore import QThread, Signal

from ..core.water_sort import WaterSortInput, plan_water_sort_progress


class WaterSortSearchWorker(QThread):
    """Асинхронный поиск маршрута Water Sort вне GUI-потока."""

    result_ready = Signal(int, object)
    failed = Signal(int, str)

    def __init__(self, puzzle: WaterSortInput, revision: int = 0, parent=None) -> None:
        super().__init__(parent)
        self.puzzle = puzzle
        self.revision = revision

    def run(self) -> None:
        try:
            result = plan_water_sort_progress(
                self.puzzle.bottles,
                self.puzzle.capacities,
                time_limit_seconds=self.puzzle.time_limit_seconds,
                node_limit=self.puzzle.node_limit,
            )
        except Exception as exc:
            self.failed.emit(self.revision, str(exc))
            return
        if not self.isInterruptionRequested():
            self.result_ready.emit(self.revision, result)
