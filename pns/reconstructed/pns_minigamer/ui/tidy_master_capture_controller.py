from __future__ import annotations

from collections import deque
from pathlib import Path
import sys
import tempfile

from PySide6.QtCore import QObject, QProcess, QProcessEnvironment, QTimer, Signal

from ..core.tetromino_adapters import list_capture_adapters, select_capture_adapter
from ..core.tetromino_listener import GameConnection, capture_arguments
from ..core.tidy_master_capture import (
    TidyMasterBoardSnapshot,
    TidyMasterStateReducer,
    TidyMasterTcpAssembler,
    extract_tidy_master_client_actions,
    extract_tidy_master_server_events,
    summarize_tidy_master_json_shape,
)
from ..core.traffic_json import parse_tshark_payload_line


DEFAULT_TSHARK = Path(r"C:\Program Files\Wireshark\tshark.exe")


class TidyMasterCaptureController(QObject):
    """Непрерывный пассивный TCP capture «Tidy Master / Сортировка книг» через Job-owned host."""

    status_changed = Signal(str)
    running_changed = Signal(bool)
    reducer_outcome_ready = Signal(object)
    client_action_observed = Signal(object)
    traffic_changed = Signal(object)
    failed = Signal(str)

    MAX_LINE_BYTES = 1_000_000
    MAX_SERVER_JSON_SHAPES = 12
    DIAGNOSTIC_MARKERS = (
        b'"selectionZone"',
        b'"shelfZone"',
        b'"nextShelfZone"',
        b'"tempZone"',
        b'"tempZoneNum"',
        b'"actionDtoList"',
        b'"newShelfZone"',
        b'"newNextShelfZone"',
        b'"boxNum"',
        b'"passDto"',
        b'"miniGameDto"',
    )

    def __init__(self, parent=None, *, process=None) -> None:
        super().__init__(parent)
        self._process = process if process is not None else QProcess(self)
        self._process.setProcessChannelMode(QProcess.ProcessChannelMode.SeparateChannels)
        self._process.readyReadStandardOutput.connect(self._read_stdout)
        self._process.readyReadStandardError.connect(self._discard_stderr)
        self._process.started.connect(self._started)
        self._process.finished.connect(self._finished)
        self._process.errorOccurred.connect(self._process_error)
        self._startup_timer = QTimer(self)
        self._startup_timer.setSingleShot(True)
        self._startup_timer.setInterval(10000)
        self._startup_timer.timeout.connect(
            lambda: self._fail("Процесс захвата не запустился вовремя")
        )

        self._stdout = bytearray()
        self._assembler = TidyMasterTcpAssembler(server_transport=True)
        self._client_assembler = TidyMasterTcpAssembler(server_transport=False)
        self._reducer = TidyMasterStateReducer()
        self._server_payload_records = 0
        self._server_payload_bytes = 0
        self._client_payload_records = 0
        self._client_payload_bytes = 0
        self._full_snapshots = 0
        self._move_confirmations = 0
        self._booster_events = 0
        self._rejected_events = 0
        self._server_json_shapes: deque[tuple[str, ...]] = deque(
            maxlen=self.MAX_SERVER_JSON_SHAPES
        )
        self._observed_markers: dict[str, set[str]] = {"server": set(), "client": set()}
        self._stopping = False
        self._failed = False
        self._config_dir: tempfile.TemporaryDirectory | None = None
        self.current_connection: GameConnection | None = None
        self.current_interface: str | None = None

    @property
    def running(self) -> bool:
        return self._process.state() != QProcess.ProcessState.NotRunning

    @property
    def snapshot(self) -> TidyMasterBoardSnapshot | None:
        return self._reducer.current

    def start(self, connection: GameConnection, interface: str | None = None) -> None:
        if self.running:
            return
        if interface is None:
            interface = select_capture_adapter(
                list_capture_adapters(), connection.local_ip
            ).interface_id
        try:
            capture_arguments(interface, connection, bidirectional=True)
        except ValueError as exc:
            self.failed.emit(str(exc))
            return
        if not DEFAULT_TSHARK.is_file():
            self.failed.emit("TShark не найден")
            return

        self._stdout.clear()
        self._assembler.reset()
        self._client_assembler.reset()
        self._reducer.reset()
        self._server_payload_records = 0
        self._server_payload_bytes = 0
        self._client_payload_records = 0
        self._client_payload_bytes = 0
        self._full_snapshots = 0
        self._move_confirmations = 0
        self._booster_events = 0
        self._rejected_events = 0
        self._server_json_shapes.clear()
        self._observed_markers = {"server": set(), "client": set()}
        self._stopping = False
        self._failed = False
        self.current_connection = connection
        self.current_interface = interface

        self._cleanup_config()
        self._config_dir = tempfile.TemporaryDirectory(prefix="pns-tidy-master-")
        environment = QProcessEnvironment.systemEnvironment()
        for name in (
            "SSLKEYLOGFILE",
            "WIRESHARK_APPDATA",
            "WIRESHARK_CONFIG_DIR",
            "PYTHONHOME",
            "PYTHONPATH",
        ):
            environment.remove(name)
        environment.insert("WIRESHARK_CONFIG_DIR", self._config_dir.name)
        environment.insert("PYTHONPATH", str(Path(__file__).resolve().parents[2]))
        environment.insert("PYTHONDONTWRITEBYTECODE", "1")
        self._process.setProcessEnvironment(environment)
        self._process.setWorkingDirectory(str(Path(__file__).resolve().parents[2]))
        self._process.setProgram(sys.executable)
        self._process.setArguments(
            [
                "-s",
                "-B",
                "-m",
                "pns_minigamer.tetromino_capture_host",
                "--tshark",
                str(DEFAULT_TSHARK),
                "--interface",
                interface,
                "--local-ip",
                connection.local_ip,
                "--local-port",
                str(connection.local_port),
                "--remote-ip",
                connection.remote_ip,
                "--bidirectional",
            ]
        )
        self.status_changed.emit("Запуск пассивного захвата «Сортировка книг»…")
        self.running_changed.emit(True)
        self._startup_timer.start()
        self._process.start()

    def stop(self) -> None:
        self._startup_timer.stop()
        if not self.running:
            self._cleanup_config()
            return
        self._stopping = True
        self.status_changed.emit("Остановка сниффера…")
        self._process.kill()

    def shutdown(self) -> bool:
        self.stop()
        if self.running and not self._process.waitForFinished(3000):
            return False
        self._cleanup_config()
        return True

    def _started(self) -> None:
        self._startup_timer.stop()
        if self._stopping:
            self._process.kill()
        else:
            self.status_changed.emit(
                "Постоянное прослушивание активно. Откройте «Сортировку книг» в игре."
            )

    def _read_stdout(self) -> None:
        self._process.setReadChannel(QProcess.ProcessChannel.StandardOutput)
        while self._process.bytesAvailable() > 0:
            chunk = bytes(self._process.read(65536))
            if not chunk:
                break
            self._feed_stdout(chunk)

    def _feed_stdout(self, chunk: bytes) -> None:
        if self._stopping or self._failed:
            return
        self._stdout.extend(chunk)
        while (end := self._stdout.find(b"\n")) >= 0:
            if end > self.MAX_LINE_BYTES:
                self._fail("Слишком большая строка TShark")
                return
            raw_line = bytes(self._stdout[:end]).rstrip(b"\r")
            del self._stdout[: end + 1]
            self._consume_line(raw_line)
            if self._failed:
                return
        if len(self._stdout) > self.MAX_LINE_BYTES:
            self._fail("Слишком большая строка TShark")

    def _consume_line(self, raw_line: bytes) -> None:
        if not raw_line:
            return
        try:
            record = parse_tshark_payload_line(raw_line.decode("utf-8", errors="strict"))
            connection = self.current_connection
            if connection is None:
                raise ValueError("Tidy Master capture has no selected TCP connection")
            observed_flow = (
                record.flow.source_ip,
                record.flow.source_port,
                record.flow.destination_ip,
                record.flow.destination_port,
            )
            server_flow = (
                connection.remote_ip,
                connection.remote_port,
                connection.local_ip,
                connection.local_port,
            )
            client_flow = (
                connection.local_ip,
                connection.local_port,
                connection.remote_ip,
                connection.remote_port,
            )
            if observed_flow == server_flow:
                direction = "server"
                assembler = self._assembler
            elif observed_flow == client_flow:
                direction = "client"
                assembler = self._client_assembler
            else:
                raise ValueError(
                    "Tidy Master capture returned data outside the selected TCP connection"
                )

            if record.payload:
                if direction == "server":
                    self._server_payload_records += 1
                    self._server_payload_bytes += len(record.payload)
                else:
                    self._client_payload_records += 1
                    self._client_payload_bytes += len(record.payload)
                self._observed_markers[direction].update(
                    marker.decode("ascii").strip('"')
                    for marker in self.DIAGNOSTIC_MARKERS
                    if marker in record.payload
                )

            payloads = assembler.feed_record(record)
            if direction == "client":
                for payload in payloads:
                    actions = extract_tidy_master_client_actions(payload)
                    for action in actions:
                        if self._reducer.note_client_action(action):
                            self.client_action_observed.emit(action)
                self._emit_traffic_diagnostics()
                return

            for payload in payloads:
                shape = summarize_tidy_master_json_shape(payload)
                if shape and (
                    not self._server_json_shapes or self._server_json_shapes[-1] != shape
                ):
                    self._server_json_shapes.append(shape)
                for event in extract_tidy_master_server_events(payload):
                    outcome = self._reducer.apply(event)
                    if outcome.status == "snapshot_applied":
                        self._full_snapshots += 1
                    elif outcome.status in ("move_applied", "move_desync"):
                        self._move_confirmations += 1
                    elif outcome.status == "booster_applied":
                        self._booster_events += 1
                    elif outcome.status == "rejected":
                        self._rejected_events += 1
                    self.reducer_outcome_ready.emit(outcome)
            self._emit_traffic_diagnostics()
        except (UnicodeError, ValueError) as exc:
            self._fail(str(exc))

    def _emit_traffic_diagnostics(self) -> None:
        self.traffic_changed.emit(
            {
                "server_records": self._server_payload_records,
                "server_bytes": self._server_payload_bytes,
                "client_records": self._client_payload_records,
                "client_bytes": self._client_payload_bytes,
                "full_snapshots": self._full_snapshots,
                "move_confirmations": self._move_confirmations,
                "booster_events": self._booster_events,
                "rejected_events": self._rejected_events,
                "server_markers": sorted(self._observed_markers["server"]),
                "client_markers": sorted(self._observed_markers["client"]),
                "recent_server_shapes": list(self._server_json_shapes),
            }
        )

    def _discard_stderr(self) -> None:
        self._process.setReadChannel(QProcess.ProcessChannel.StandardError)
        self._process.readAllStandardError()

    def _process_error(self, _error: QProcess.ProcessError) -> None:
        if not self._stopping and not self._failed:
            self._fail("Не удалось запустить процесс захвата")

    def _finished(self, exit_code: int, _exit_status: QProcess.ExitStatus) -> None:
        self._startup_timer.stop()
        was_stopping = self._stopping
        was_failed = self._failed
        self._stopping = False
        self._cleanup_config()
        self.running_changed.emit(False)
        if was_stopping:
            self.status_changed.emit("Монитор остановлен")
            return
        if not was_failed:
            self._failed = True
            message = (
                "Захват завершился"
                if exit_code == 0
                else f"Захват завершился с кодом {exit_code}. Проверьте права доступа к Npcap."
            )
            self.status_changed.emit(message)
            self.failed.emit(message)

    def _fail(self, message: str) -> None:
        if self._failed:
            return
        self._failed = True
        self._startup_timer.stop()
        self.status_changed.emit(message)
        self.failed.emit(message)
        if self.running:
            self._process.kill()
        else:
            self._cleanup_config()
            self.running_changed.emit(False)

    def _cleanup_config(self) -> None:
        if self._config_dir is not None:
            self._config_dir.cleanup()
            self._config_dir = None
