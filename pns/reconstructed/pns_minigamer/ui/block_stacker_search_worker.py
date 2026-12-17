"""Cancellable offline APK-profile search; no capture or game-input APIs."""
from PySide6.QtCore import QThread, Signal

from ..core.block_stacker import BlockStackerSnapshot
from ..core.block_stacker_full_buffer import FullBufferLimits, search_full_buffer


class BlockStackerSearchWorker(QThread):
    result_ready = Signal(object)
    failed = Signal(object)

    def __init__(
        self, snapshot: BlockStackerSnapshot, goal: int, generation: int, parent=None, *,
        limits: FullBufferLimits = FullBufferLimits(time_limit_seconds=20),
        objective: str = "score",
    ) -> None:
        super().__init__(parent)
        self.snapshot = snapshot
        self.goal = goal
        self.generation = generation
        self.limits = limits
        self.objective = objective

    def run(self) -> None:
        try:
            result = search_full_buffer(
                self.snapshot, goal=self.goal, limits=self.limits,
                cancel_check=self.isInterruptionRequested, objective=self.objective,
            )
        except (ValueError, TypeError):
            self.failed.emit((self.generation, 'Снимок не поддерживается профилем APK.'))
            return
        except Exception:
            self.failed.emit((self.generation, 'Расчёт завершился с ошибкой.'))
            return
        self.result_ready.emit((self.generation, result))
