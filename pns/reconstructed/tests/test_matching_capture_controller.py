import os
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

from PySide6.QtCore import QObject, QProcess, Signal
from PySide6.QtWidgets import QApplication

from pns_minigamer.core.tetromino_listener import GameConnection
from pns_minigamer.ui.matching_capture_controller import MatchingCaptureController


INTERFACE = r"\Device\NPF_{93E554F8-F95D-4211-9DC1-5B29932C9629}"


def packet(payload: bytes, sequence: int) -> bytes:
    return ("\t".join([
        "1", "1.0", "203.0.113.10", "192.0.2.10", "8013", "50000",
        str(sequence), payload.hex(),
    ]) + "\n").encode("ascii")


class FakeProcess(QObject):
    readyReadStandardOutput = Signal()
    readyReadStandardError = Signal()
    started = Signal()
    finished = Signal(int, object)
    errorOccurred = Signal(object)

    def __init__(self) -> None:
        super().__init__()
        self.current_state = QProcess.ProcessState.NotRunning
        self.arguments = []
        self.starts = 0
        self.kills = 0

    def state(self):
        return self.current_state

    def setProcessChannelMode(self, mode):
        pass

    def setProcessEnvironment(self, environment):
        self.environment = environment

    def setWorkingDirectory(self, directory):
        self.directory = directory

    def setProgram(self, program):
        self.program = program

    def setArguments(self, arguments):
        self.arguments = arguments

    def start(self):
        self.starts += 1
        self.current_state = QProcess.ProcessState.Running
        self.started.emit()

    def kill(self):
        self.kills += 1
        self.current_state = QProcess.ProcessState.NotRunning
        self.finished.emit(1, QProcess.ExitStatus.CrashExit)

    def waitForFinished(self, timeout):
        return self.current_state == QProcess.ProcessState.NotRunning

    def setReadChannel(self, channel):
        pass

    def bytesAvailable(self):
        return 0

    def read(self, size):
        return b""

    def readAllStandardError(self):
        return b""


class MatchingCaptureControllerTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.app = QApplication.instance() or QApplication([])

    def start_controller(self):
        process = FakeProcess()
        controller = MatchingCaptureController(process=process)
        temporary = tempfile.TemporaryDirectory()
        executable = Path(temporary.name) / "tshark.exe"
        executable.touch()
        replacement = patch("pns_minigamer.ui.matching_capture_controller.DEFAULT_TSHARK", executable)
        replacement.start()
        self.addCleanup(replacement.stop)
        self.addCleanup(temporary.cleanup)
        connection = GameConnection("192.0.2.10", 50000, "203.0.113.10", 8013, 123, "ldplayer")
        controller.start(connection, INTERFACE)
        return process, controller

    def test_construction_does_not_start_and_exact_host_args_are_used(self):
        process = FakeProcess()
        controller = MatchingCaptureController(process=process)
        self.assertEqual(process.starts, 0)
        process, controller = self.start_controller()
        self.assertTrue(controller.running)
        self.assertEqual(process.starts, 1)
        self.assertIn("pns_minigamer.tetromino_capture_host", process.arguments)
        self.assertEqual(process.arguments[process.arguments.index("--interface") + 1], INTERFACE)
        self.assertEqual(process.arguments[process.arguments.index("--duration") + 1], "15")
        self.assertNotIn("--bidirectional", process.arguments)
        controller.shutdown()

    def test_nonzero_host_exit_reports_error_and_unpresses_button(self):
        process, controller = self.start_controller()
        failures = []
        states = []
        controller.failed.connect(failures.append)
        controller.running_changed.connect(states.append)
        process.current_state = QProcess.ProcessState.NotRunning
        process.finished.emit(1, QProcess.ExitStatus.NormalExit)
        self.assertEqual(failures, ["TShark завершился с кодом 1"])
        self.assertEqual(states[-1], False)

    def test_latest_snapshot_emits_only_when_window_finishes_successfully(self):
        process, controller = self.start_controller()
        cards = []
        controller.cards_ready.connect(cards.append)
        first = b'{"cards":[{"id":1,"configId":1,"type":1,"x":1,"y":1,"pos":1}]}'
        second = b'{"cards":[{"id":2,"configId":2,"type":1,"x":2,"y":2,"pos":1}]}'
        controller._feed_stdout(packet(first, 100))
        self.assertEqual(cards, [])
        controller._feed_stdout(packet(second, 100 + len(first)))
        self.assertEqual(cards, [])
        process.current_state = QProcess.ProcessState.NotRunning
        process.finished.emit(0, QProcess.ExitStatus.NormalExit)
        self.assertEqual(cards, [[{"id": 2, "configId": 2, "type": 1, "x": 2, "y": 2, "pos": 1}]])

    def test_stop_kills_only_owned_host_and_is_idempotent(self):
        process, controller = self.start_controller()
        controller.stop()
        self.assertEqual(process.kills, 1)
        self.assertTrue(controller.shutdown())
        self.assertEqual(process.kills, 1)


if __name__ == "__main__":
    unittest.main()
