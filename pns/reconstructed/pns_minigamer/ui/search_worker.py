"""Shared lifecycle for background solver tasks."""
from __future__ import annotations

from collections.abc import Callable
from typing import Protocol, TypeVar

from PySide6.QtCore import QObject, QThread, Signal, Slot


Result = TypeVar("Result")


class Interruptible(Protocol):
    def isInterruptionRequested(self) -> bool: ...


def run_search_task(
    worker: Interruptible,
    compute: Callable[[], Result],
    on_result: Callable[[Result], None],
    on_error: Callable[[Exception], None],
) -> None:
    """Run one solver call and suppress callbacks after a requested cancel."""
    try:
        result = compute()
    except Exception as exc:
        if not worker.isInterruptionRequested():
            on_error(exc)
        return

    if not worker.isInterruptionRequested():
        on_result(result)


class CallableSearchWorker(QThread):
    """Run an immutable offline job in a QThread and return its value."""

    result_ready = Signal(object)
    failed = Signal(str)

    def __init__(self, task: Callable[[], Result], parent=None) -> None:
        super().__init__(parent)
        self._task = task

    def run(self) -> None:
        run_search_task(
            self,
            self._task,
            self.result_ready.emit,
            lambda exc: self.failed.emit(str(exc)),
        )


class _CallableSearchRelay(QObject):
    """Deliver worker results on the owning GUI thread."""

    def __init__(self, owner, worker, button, on_result, on_error) -> None:
        super().__init__(owner)
        self._owner = owner
        self._worker = worker
        self._button = button
        self._on_result = on_result
        self._on_error = on_error

    @Slot(object)
    def result_ready(self, result) -> None:
        if getattr(self._owner, "_offline_worker", None) is self._worker:
            self._on_result(result)

    @Slot(str)
    def failed(self, message: str) -> None:
        if getattr(self._owner, "_offline_worker", None) is self._worker:
            self._on_error(message)

    @Slot()
    def finished(self) -> None:
        if getattr(self._owner, "_offline_worker", None) is self._worker:
            setattr(self._owner, "_offline_worker", None)
            self._button.setEnabled(True)
        self.deleteLater()


def start_callable_search(
    owner: QObject,
    button,
    task: Callable[[], Result],
    on_result: Callable[[Result], None],
    on_error: Callable[[str], None],
) -> CallableSearchWorker:
    """Start one button-owned job and safely ignore callbacks from an old worker."""
    current = getattr(owner, "_offline_worker", None)
    if current is not None and current.isRunning():
        return current

    worker = CallableSearchWorker(task, owner)
    setattr(owner, "_offline_worker", worker)
    button.setEnabled(False)
    relay = _CallableSearchRelay(owner, worker, button, on_result, on_error)
    worker.result_ready.connect(relay.result_ready)
    worker.failed.connect(relay.failed)
    worker.finished.connect(relay.finished)
    worker.start()
    return worker
