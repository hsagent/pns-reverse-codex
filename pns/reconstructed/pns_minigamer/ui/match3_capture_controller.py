from __future__ import annotations

from collections import deque
import json
from pathlib import Path
import sys
import tempfile

from PySide6.QtCore import QObject, QProcess, QProcessEnvironment, QTimer, Signal

from ..core.match3_capture import Match3StateReducer, Match3TcpAssembler
from ..core.tetromino_adapters import list_capture_adapters, select_capture_adapter
from ..core.tetromino_listener import GameConnection, capture_arguments
from ..core.traffic_json import parse_tshark_payload_line

DEFAULT_TSHARK = Path(r"C:\Program Files\Wireshark\tshark.exe")


class Match3CaptureController(QObject):
    status_changed = Signal(str)
    running_changed = Signal(bool)
    reducer_outcome_ready = Signal(object)
    traffic_changed = Signal(object)
    failed = Signal(str)
    MAX_LINE_BYTES = 1_000_000
    MAX_TRACE_MOVES = 16
    MAX_TRACE_BYTES = 2_000_000

    def __init__(self, parent=None) -> None:
        super().__init__(parent)
        self._process = QProcess(self)
        self._process.setProcessChannelMode(QProcess.ProcessChannelMode.SeparateChannels)
        self._process.readyReadStandardOutput.connect(self._read_stdout)
        self._process.readyReadStandardError.connect(self._discard_stderr)
        self._process.finished.connect(self._finished)
        self._process.errorOccurred.connect(lambda _error: self._fail("Не удалось запустить захват"))
        self._process.started.connect(self._started)
        self._startup_timer = QTimer(self)
        self._startup_timer.setSingleShot(True)
        self._startup_timer.setInterval(10000)
        self._startup_timer.timeout.connect(lambda: self._fail("Истекло время запуска захвата"))
        self._assembler = Match3TcpAssembler()
        self._client_assembler = Match3TcpAssembler(server_transport=False)
        self._reducer = Match3StateReducer()
        self._stdout = bytearray()
        self._config_dir = None
        self._stopping = False
        self._failed = False
        self._failure_message = ""
        self.current_connection: GameConnection | None = None
        self.current_interface: str | None = None
        self._records = {"server": 0, "client": 0}
        self._snapshots = 0
        self._updates = 0
        self._move_trace: deque[bytes] = deque()
        self._trace_bytes = 0
        self._trace_dropped = 0

    @property
    def running(self) -> bool:
        return self._process.state() != QProcess.ProcessState.NotRunning

    @property
    def snapshot(self):
        return self._reducer.current

    def capture_report(self) -> dict:
        """Independent normalized move replays; no transport or round identity."""
        return {
            "format": "chief-collector-moves-v1",
            "current": self._reducer.board_current,
            "snapshot": None if self.snapshot is None else self.snapshot.to_dict(),
            "dropped_moves": self._trace_dropped,
            "moves": [json.loads(entry) for entry in self._move_trace],
        }

    def _record_move(self, before, event, outcome, action) -> None:
        if outcome.status != "move_applied" or before is None or not outcome.current:
            return
        # Events have already passed extract_match3_server_events: delta fields
        # are allowlisted and round_key is deliberately not copied to the report.
        if all(key in event.data for key in ("row", "col", "type")):
            action = tuple(event.data[key] for key in ("row", "col", "type"))
        entry = json.dumps({
            "before": before.to_dict(), "action": action,
            "delta": event.data, "after": outcome.snapshot.to_dict(),
        }, separators=(",", ":")).encode("utf-8")
        if len(entry) > self.MAX_TRACE_BYTES:
            self._trace_dropped += 1
            return
        while self._move_trace and (len(self._move_trace) >= self.MAX_TRACE_MOVES
                                   or self._trace_bytes + len(entry) > self.MAX_TRACE_BYTES):
            self._trace_bytes -= len(self._move_trace.popleft())
            self._trace_dropped += 1
        self._move_trace.append(entry)
        self._trace_bytes += len(entry)

    def start(self, connection: GameConnection, interface: str | None = None) -> None:
        if self.running:
            return
        try:
            adapters = list_capture_adapters()
            adapter = select_capture_adapter(adapters, connection.local_ip, interface)
            interface = adapter.interface_id
            capture_arguments(interface, connection, bidirectional=True)
            if not DEFAULT_TSHARK.is_file():
                raise ValueError("TShark не найден")
        except (ValueError, OSError) as exc:
            self.failed.emit(str(exc))
            return
        self._stdout.clear()
        self._assembler.reset()
        self._client_assembler.reset()
        self._reducer.reset()
        self._records = {"server": 0, "client": 0}
        self._snapshots = self._updates = 0
        self._move_trace.clear()
        self._trace_bytes = self._trace_dropped = 0
        self._failed = self._stopping = False
        self._failure_message = ""
        self.current_connection = connection
        self.current_interface = interface
        self._cleanup_config()
        self._config_dir = tempfile.TemporaryDirectory(prefix="pns-collector-")
        environment = QProcessEnvironment.systemEnvironment()
        for name in ("SSLKEYLOGFILE", "WIRESHARK_APPDATA", "WIRESHARK_CONFIG_DIR", "PYTHONHOME", "PYTHONPATH"):
            environment.remove(name)
        environment.insert("WIRESHARK_CONFIG_DIR", self._config_dir.name)
        environment.insert("PYTHONPATH", str(Path(__file__).resolve().parents[2]))
        environment.insert("PYTHONDONTWRITEBYTECODE", "1")
        self._process.setProcessEnvironment(environment)
        self._process.setWorkingDirectory(str(Path(__file__).resolve().parents[2]))
        self._process.setProgram(sys.executable)
        self._process.setArguments([
            "-s", "-B", "-m", "pns_minigamer.tetromino_capture_host",
            "--tshark", str(DEFAULT_TSHARK), "--interface", interface,
            "--local-ip", connection.local_ip, "--local-port", str(connection.local_port),
            "--remote-ip", connection.remote_ip, "--remote-port", str(connection.remote_port),
            "--bidirectional",
        ])
        self.status_changed.emit("Запуск пассивного захвата…")
        self._startup_timer.start()
        self._process.start()
        self.running_changed.emit(True)

    def _started(self) -> None:
        self._startup_timer.stop()
        self.status_changed.emit("Прослушивание активно. Откройте Главного Коллекционера в игре.")

    def stop(self) -> None:
        self._startup_timer.stop()
        self._stopping = True
        if self.running:
            self._process.kill()
        else:
            self._cleanup_config()
            self._assembler.reset()
            self._client_assembler.reset()
            self._stdout.clear()

    def shutdown(self) -> bool:
        self.stop()
        if self.running and not self._process.waitForFinished(3000):
            return False
        self._cleanup_config()
        self._assembler.reset()
        self._client_assembler.reset()
        self._stdout.clear()
        return True

    def _read_stdout(self) -> None:
        self._process.setReadChannel(QProcess.ProcessChannel.StandardOutput)
        while self._process.bytesAvailable() > 0:
            self._feed_stdout(bytes(self._process.read(65536)))

    def _feed_stdout(self, chunk: bytes) -> None:
        if self._failed or self._stopping:
            return
        self._stdout.extend(chunk)
        while (end := self._stdout.find(b"\n")) >= 0:
            if end > self.MAX_LINE_BYTES:
                self._fail("Слишком большая строка захвата")
                return
            line = bytes(self._stdout[:end]).rstrip(b"\r")
            del self._stdout[:end + 1]
            self._consume_line(line)
            if self._failed:
                return
        if len(self._stdout) > self.MAX_LINE_BYTES:
            self._fail("Слишком большая строка захвата")

    def _consume_line(self, line: bytes) -> None:
        if not line:
            return
        stage = "строка TShark"
        try:
            record = parse_tshark_payload_line(line.decode("utf-8"))
            stage = "выбор TCP-потока"
            connection = self.current_connection
            if connection is None:
                raise ValueError("Не выбран поток захвата")
            flow = record.flow
            observed = (flow.source_ip, flow.source_port, flow.destination_ip, flow.destination_port)
            server = (connection.remote_ip, connection.remote_port, connection.local_ip, connection.local_port)
            client = (connection.local_ip, connection.local_port, connection.remote_ip, connection.remote_port)
            if observed == server:
                direction, assembler = "server", self._assembler
            elif observed == client:
                direction, assembler = "client", self._client_assembler
            else:
                raise ValueError("Пакет вне выбранного TCP-потока")
            self._records[direction] += bool(record.payload)
            stage = "серверный кадр" if direction == "server" else "клиентский кадр"
            events = assembler.feed_record(record)
            waiting_gap = self._assembler.waiting_gap or self._client_assembler.waiting_gap
            for event in events:
                if direction == "client":
                    outcome = self._reducer.note_client_action(event)
                else:
                    before = self.snapshot
                    action = self._reducer.pending_action
                    outcome = self._reducer.apply(event)
                    self._snapshots += outcome.status == "snapshot_applied"
                    self._updates += outcome.status == "move_applied"
                    if not waiting_gap:
                        self._record_move(before, event, outcome, action)
                if not waiting_gap:
                    self.reducer_outcome_ready.emit(outcome)
            if waiting_gap:
                self.reducer_outcome_ready.emit(self._reducer.invalidate("Пропуск TCP-данных. Ожидание полного поля"))
            self._emit_traffic()
        except (UnicodeError, ValueError, TypeError, KeyError):
            self._emit_traffic(stage)
            self._fail(f"Захват остановлен: не удалось разобрать поток ({stage})")

    def _emit_traffic(self, issue: str = "") -> None:
        self.traffic_changed.emit({
            "server_records": self._records["server"], "client_records": self._records["client"],
            "full_snapshots": self._snapshots, "move_confirmations": self._updates,
            "recorded_moves": len(self._move_trace), "dropped_moves": self._trace_dropped,
            "server_shape": self._assembler.latest_json_shape,
            "client_shape": self._client_assembler.latest_json_shape,
            "stream_issue": issue or self._assembler.last_decode_issue or self._client_assembler.last_decode_issue,
        })

    def _discard_stderr(self) -> None:
        self._process.readAllStandardError()

    def _fail(self, message: str) -> None:
        if self._failed or self._stopping:
            return
        self._failed = True
        self._failure_message = message
        self._startup_timer.stop()
        self.reducer_outcome_ready.emit(self._reducer.invalidate(message))
        self.status_changed.emit(message)
        self.failed.emit(message)
        if self.running:
            self._process.kill()
        else:
            self._cleanup_config()
        self._stdout.clear()
        self._assembler.reset()
        self._client_assembler.reset()

    def _finished(self, code: int, _status) -> None:
        self._startup_timer.stop()
        self._cleanup_config()
        self._stdout.clear()
        self._assembler.reset()
        self._client_assembler.reset()
        self.running_changed.emit(False)
        self.reducer_outcome_ready.emit(self._reducer.invalidate(
            self._failure_message if self._failed else "Прослушивание остановлено"))
        if not self._failed:
            self.status_changed.emit("Монитор остановлен" if self._stopping else f"Захват завершился: {code}")

    def _cleanup_config(self) -> None:
        if self._config_dir is not None:
            self._config_dir.cleanup()
            self._config_dir = None
