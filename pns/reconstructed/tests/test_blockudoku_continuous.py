import os
import tempfile
import unittest
from pathlib import Path
from unittest.mock import Mock, patch

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

from PySide6.QtCore import QObject, QProcess, Signal
from PySide6.QtWidgets import QApplication

from pns_minigamer.core.tetromino_listener import (
    GameConnection, capture_arguments, classify_capture_owner, select_game_connection,
)
from pns_minigamer.ui.blockudoku_capture_controller import BlockudokuCaptureController


INTERFACE = r"\Device\NPF_{C7E6E2FE-A231-4FDB-AE21-A60F3A2EDEAC}"


def packet(payload, sequence):
    return "\t".join([
        "1", "1.0", "203.0.113.10", "192.0.2.10", "8013", "50000",
        str(sequence), payload.hex(),
    ]).encode("ascii") + b"\n"


class FakeProcess(QObject):
    readyReadStandardOutput = Signal()
    readyReadStandardError = Signal()
    started = Signal()
    finished = Signal(int, object)
    errorOccurred = Signal(object)

    def __init__(self):
        super().__init__()
        self.current_state = QProcess.ProcessState.NotRunning
        self.starts = 0
        self.kills = 0
        self.arguments = []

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

    def readAllStandardError(self):
        return b""


class ContinuousCaptureTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.app = QApplication.instance() or QApplication([])

    def test_passive_arguments_are_continuous_and_pin_connection(self):
        connection = GameConnection("192.0.2.10", 50000, "203.0.113.10", 8013, 123)
        args = capture_arguments(INTERFACE, connection)
        self.assertNotIn("-a", args)
        self.assertNotIn("-c", args)
        self.assertNotIn("-w", args)
        self.assertIn("-p", args)
        self.assertIn("tcp.seq_raw", args)
        self.assertEqual(args[args.index("-M") + 1], "10000")
        self.assertEqual(args[args.index("-f") + 1], connection.bpf_filter)
        self.assertIn("dst port 50000", connection.bpf_filter)
        bidirectional = capture_arguments(INTERFACE, connection, bidirectional=True)
        bpf = bidirectional[bidirectional.index("-f") + 1]
        self.assertIn("src port 8013", bpf)
        self.assertIn("src port 50000", bpf)
        self.assertIn("dst port 8013", bpf)
        self.assertIn("dst port 50000", bpf)
        self.assertNotIn("tcp src port 8013", bpf)
        with self.assertRaises(ValueError):
            capture_arguments("any", connection)

    def test_process_sources_are_path_allowlisted_and_selected_explicitly(self):
        self.assertEqual(
            classify_capture_owner(r"C:\Users\hs\AppData\Roaming\37games\Puzzles & Survival\v17\game.exe"),
            "pc",
        )
        self.assertEqual(
            classify_capture_owner(r"C:\Users\hs\AppData\Roaming\37games\Puzzles & Survival\v17\ztmslg\game.exe"),
            "pc",
        )
        self.assertEqual(
            classify_capture_owner(r"C:\Users\hs\AppData\Roaming\37games\Puzzles & Conquest\v1\game.exe"),
            "pc",
        )
        self.assertEqual(
            classify_capture_owner(r"C:\Program Files\ldplayer9box\Ld9BoxHeadless.exe"),
            "ldplayer",
        )
        self.assertEqual(classify_capture_owner(r"C:\Temp\game.exe"), None)
        self.assertEqual(classify_capture_owner(r"C:\Temp\Ld9BoxHeadless.exe"), None)
        pc = GameConnection("192.0.2.10", 50000, "203.0.113.10", 8013, 1, "pc")
        ld = GameConnection("192.0.2.10", 50001, "203.0.113.10", 8013, 2, "ldplayer")
        self.assertEqual(select_game_connection((pc, ld), "pc"), pc)
        self.assertEqual(select_game_connection((pc, ld), "ldplayer"), ld)
        with self.assertRaises(ValueError):
            select_game_connection((pc, ld), "auto")

    def test_controller_does_not_launch_on_construction_and_stops_owned_host(self):
        process = FakeProcess()
        controller = BlockudokuCaptureController(process=process)
        self.assertEqual(process.starts, 0)
        with tempfile.TemporaryDirectory() as folder:
            executable = Path(folder) / "tshark.exe"
            executable.touch()
            with patch("pns_minigamer.ui.blockudoku_capture_controller.DEFAULT_TSHARK", executable):
                controller.start(GameConnection("192.0.2.10", 50000, "203.0.113.10", 8013, 123), INTERFACE)
                config = Path(controller._config_dir.name)
                self.assertTrue(controller.running)
                self.assertIn("pns_minigamer.tetromino_capture_host", process.arguments)
                self.assertNotIn("duration:15", process.arguments)
                self.assertTrue(controller.shutdown())
                self.assertEqual(process.kills, 1)
                self.assertFalse(config.exists())
                self.assertTrue(controller.shutdown())
                self.assertEqual(process.kills, 1)

    def test_new_states_are_emitted_immediately_not_at_process_exit(self):
        controller = BlockudokuCaptureController(process=FakeProcess())
        states = []
        metrics = []
        controller.state_ready.connect(states.append)
        controller.metrics_changed.connect(lambda packets, events: metrics.append((packets, events)))
        first = b'{"blockMap":{},"blockBaseDtoMap":{"1":{"id":10}}}'
        second = b'{"blockMap":{"2_3":true},"blockBaseDtoMap":{"1":{"id":18}}}'
        controller._feed_stdout(packet(first, 100))
        self.assertEqual(len(states), 1)
        self.assertEqual(metrics[-1], (1, 1))
        controller._feed_stdout(packet(second, 100 + len(first)))
        self.assertEqual(len(states), 2)
        self.assertEqual(metrics[-1], (2, 2))
        self.assertEqual(states[-1]["pieces"][0]["shape_id"], 18)
        controller._feed_stdout(packet(first, 100))
        self.assertEqual(len(states), 2)
        controller.shutdown()

    def test_unidentified_outbound_battle_request_is_not_a_game_event(self):
        controller = BlockudokuCaptureController(process=FakeProcess())
        events = []
        controller.state_ready.connect(events.append)
        raw = packet(b'{"battleId":"private","row":2,"col":3}', 900).decode("ascii").rstrip("\n").split("\t")
        raw[2], raw[3] = raw[3], raw[2]
        raw[4], raw[5] = raw[5], raw[4]
        controller._feed_stdout(("\t".join(raw) + "\n").encode("ascii"))
        self.assertEqual(events, [])
        controller.shutdown()

    def test_confirmed_outbound_placement_emits_immediately(self):
        controller = BlockudokuCaptureController(process=FakeProcess())
        events = []
        controller.state_ready.connect(events.append)
        raw = packet(b'{"blockMapKey":2,"coord":"6_8","holderId":"private"}', 900).decode("ascii").rstrip("\n").split("\t")
        raw[2], raw[3] = raw[3], raw[2]
        raw[4], raw[5] = raw[5], raw[4]
        controller._feed_stdout(("\t".join(raw) + "\n").encode("ascii"))
        self.assertEqual(
            events,
            [{"kind": "placement_observed", "slot": 2, "first": 6, "second": 8,
              "coordinate_base": "zero_based_blockMap_axes"}],
        )
        controller.shutdown()

    def test_identical_snapshot_at_new_sequence_emits_without_next_action(self):
        controller = BlockudokuCaptureController(process=FakeProcess())
        events = []
        controller.state_ready.connect(events.append)
        payload = b'{"blockBaseDtoMap":{"1":{"id":18},"2":{"id":10}}}'
        controller._feed_stdout(packet(payload, 100))
        self.assertEqual(len(events), 1)
        controller._feed_stdout(packet(payload, 100 + len(payload)))
        self.assertEqual(len(events), 2)
        self.assertEqual(controller.events_received, 2)
        controller._feed_stdout(packet(payload, 100))
        self.assertEqual(len(events), 2)
        controller.shutdown()

    def test_piece_snapshots_are_emitted_without_controller_batch_metadata(self):
        controller = BlockudokuCaptureController(process=FakeProcess())
        events = []
        controller.state_ready.connect(events.append)
        first = b'{"blockBaseDtoMap":{"1":{"id":26},"3":{"id":16}},"passScore":418}'
        second = b'{"blockBaseDtoMap":{"3":{"id":16}},"passScore":422}'
        late = b'{"blockBaseDtoMap":{"1":{"id":6},"2":{"id":8},"3":{"id":2}},"passScore":426}'
        controller._feed_stdout(packet(first, 100))
        controller._feed_stdout(packet(second, 100 + len(first)))
        controller._feed_stdout(packet(late, 100 + len(first) + len(second)))
        self.assertEqual([value["pieces"][0]["slot"] for value in events[:2]], [1, 3])
        self.assertEqual([value["pieces"][0]["shape_id"] for value in events[:2]], [26, 16])
        self.assertEqual([value["pieces"][-1]["slot"] for value in events], [3, 3, 3])
        self.assertTrue(all("piece_batch_id" not in value for value in events))
        controller.shutdown()

    def test_stop_discards_partial_output_and_emits_no_state(self):
        process = FakeProcess()
        controller = BlockudokuCaptureController(process=process)
        states = []
        controller.state_ready.connect(states.append)
        process.current_state = QProcess.ProcessState.Running
        controller._feed_stdout(b"unfinished")
        controller.stop()
        self.assertFalse(states)
        self.assertFalse(controller._stdout)

    def test_oversized_line_fails_without_forwarding_payload(self):
        controller = BlockudokuCaptureController(process=FakeProcess())
        errors = []
        controller.failed.connect(errors.append)
        controller._feed_stdout(b"private-value" * 20000)
        self.assertEqual(len(errors), 1)
        self.assertNotIn("private-value", errors[0])
        self.assertFalse(controller._stdout)
        controller.shutdown()

    def test_decoder_diagnostics_emit_without_payload_or_addresses(self):
        controller = BlockudokuCaptureController(process=FakeProcess())
        reports = []
        controller.diagnostics_changed.connect(reports.append)
        controller._feed_stdout(packet(b'{"blockBaseDtoMap":{"1":{"id":18}}}', 100))
        self.assertEqual(reports[-1]["json_frames"], 1)
        self.assertEqual(reports[-1]["game_events"], 1)
        self.assertTrue(all(type(value) is int for value in reports[-1].values()))
        self.assertNotIn("203.0.113.10", str(reports))
        self.assertNotIn("blockBaseDtoMap", str(reports))
        controller.shutdown()

    def test_default_capture_selects_current_adapter_by_game_ip(self):
        from pns_minigamer.core.tetromino_adapters import CaptureAdapter

        process = FakeProcess()
        controller = BlockudokuCaptureController(process=process)
        adapter = CaptureAdapter(
            r"\Device\NPF_{93E554F8-F95D-4211-9DC1-5B29932C9629}",
            "Ethernet", "Synthetic adapter", ("192.0.2.10",),
        )
        with tempfile.TemporaryDirectory() as directory:
            executable = Path(directory) / "tshark.exe"
            executable.touch()
            with patch("pns_minigamer.ui.blockudoku_capture_controller.DEFAULT_TSHARK", executable), \
                    patch("pns_minigamer.ui.blockudoku_capture_controller.list_capture_adapters", return_value=(adapter,)):
                controller.start(GameConnection("192.0.2.10", 50000, "203.0.113.10", 8013, 123))
                index = process.arguments.index("--interface")
                self.assertEqual(process.arguments[index + 1], adapter.interface_id)
                self.assertEqual(process.starts, 1)
                controller.shutdown()

    def test_capture_host_requires_job_before_spawning_any_child(self):
        from pns_minigamer import tetromino_capture_host as host
        with tempfile.TemporaryDirectory() as folder:
            executable = Path(folder) / "tshark.exe"
            executable.touch()
            arguments = [
                "--tshark", str(executable), "--interface", INTERFACE,
                "--local-ip", "192.0.2.10", "--local-port", "50000", "--remote-ip", "203.0.113.10",
                "--duration", "5",
            ]
            with patch.object(host, "_create_capture_job", side_effect=OSError), \
                    patch.object(host.subprocess, "Popen") as spawn, patch("sys.stderr"):
                self.assertEqual(host.main(arguments), 2)
                spawn.assert_not_called()
            order = []
            with patch.object(host, "_create_capture_job", side_effect=lambda: order.append("job") or 42), \
                    patch.object(host.subprocess, "Popen") as spawn:
                def launch(*args, **kwargs):
                    order.append("launch")
                    child = Mock()
                    child.wait.return_value = 0
                    return child
                spawn.side_effect = launch
                self.assertEqual(host.main(arguments), 0)
                self.assertEqual(order, ["job", "launch"])
                command = spawn.call_args.args[0]
                self.assertIn("duration:5", command)


if __name__ == "__main__":
    unittest.main()
