from __future__ import annotations

from PySide6.QtCore import QThread, Signal

from ..core.tidy_master import (
    DEFAULT_TIME_LIMIT_SECONDS,
    TidyBoardState,
    TidySearchLimits,
    plan_tidy_master,
)


class TidyMasterSearchWorker(QThread):
    """Фоновый расчёт плана ходов для «Tidy Master / Сортировка книг»."""

    result_ready = Signal(int, object)
    failed = Signal(int, str)

    def __init__(
        self,
        board: TidyBoardState,
        *,
        revision: int,
        time_limit_seconds: float = DEFAULT_TIME_LIMIT_SECONDS,
        parent=None,
    ) -> None:
        super().__init__(parent)
        self._board = board
        self._revision = revision
        self._time_limit_seconds = time_limit_seconds

    def run(self) -> None:
        try:
            plan = plan_tidy_master(
                self._board,
                limits=TidySearchLimits(max_seconds=self._time_limit_seconds),
                full_queue=True,
                cancel_check=self.isInterruptionRequested,
            )
            if not self.isInterruptionRequested():
                self.result_ready.emit(self._revision, plan)
        except Exception as exc:  # noqa: BLE001
            if not self.isInterruptionRequested():
                self.failed.emit(self._revision, str(exc))
