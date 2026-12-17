from __future__ import annotations

from collections import deque
from pathlib import Path
import sys
import tempfile

from PySide6.QtCore import QObject, QProcess, QProcessEnvironment, QTimer, Signal

from ..core.tetromino_adapters import list_capture_adapters, select_capture_adapter
from ..core.tetromino_listener import GameConnection, capture_arguments
from ..core.traffic_json import parse_tshark_payload_line
from ..core.water_sort_capture import (
    WaterSortBoardSnapshot,
    WaterSortStateReducer,
    WaterSortTcpAssembler,
    extract_water_sort_client_pours,
    extract_water_sort_server_events,
)


DEFAULT_TSHARK = Path(r"C:\Program Files\Wireshark\tshark.exe")


class WaterSortCaptureController(QObject):
    """Непрерывный Water Sort capture через собственный Job-owned host."""

    status_changed = Signal(str)
    running_changed = Signal(bool)
    reducer_outcome_ready = Signal(object)
    client_pour_candidate = Signal(object)
    traffic_changed = Signal(object)
    failed = Signal(str)

    MAX_LINE_BYTES = 1_000_000
    MAX_SERVER_JSON_SHAPES = 12
    DIAGNOSTIC_MARKERS = (
        b'"bottles"',
        b'"passDto"',
        b'"miniGameDto"',
        b'"pourWaterResult"',
        b'"orgDto"',
        b'"targetDto"',
        b'"bottleInfo"',
        b'"content"',
        b'"targetId"',
        b'"challengePassId"',
    )

    def __init__(self, parent=None, *, process=None) -> None:
        """Создаёт контроллер без запуска дочерних процессов; process внедряется в тестах."""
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
        self._startup_timer.timeout.connect(lambda: self._fail("Процесс захвата не запустился вовремя"))

        self._stdout = bytearray()
        self._assembler = WaterSortTcpAssembler(server_transport=True)
        self._client_assembler = WaterSortTcpAssembler(server_transport=False)
        self._reducer = WaterSortStateReducer()
        self._server_payload_records = 0
        self._server_payload_bytes = 0
        self._client_payload_records = 0
        self._client_payload_bytes = 0
        self._full_snapshots = 0
        self._pour_confirmations = 0
        self._rejected_events = 0
        self._server_json_shapes: deque[tuple[str, ...]] = deque(maxlen=self.MAX_SERVER_JSON_SHAPES)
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
    def snapshot(self) -> WaterSortBoardSnapshot | None:
        return self._reducer.current

    def start(self, connection: GameConnection, interface: str | None = None) -> None:
        """Запускает exact TCP capture выбранного игрового соединения до остановки."""
        if self.running:
            return
        if interface is None:
            interface = select_capture_adapter(list_capture_adapters(), connection.local_ip).interface_id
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
        self._pour_confirmations = 0
        self._rejected_events = 0
        self._server_json_shapes.clear()
        self._observed_markers = {"server": set(), "client": set()}
        self._stopping = False
        self._failed = False
        self.current_connection = connection
        self.current_interface = interface

        self._cleanup_config()
        self._config_dir = tempfile.TemporaryDirectory(prefix="pns-watersort-")
        environment = QProcessEnvironment.systemEnvironment()
        for name in ("SSLKEYLOGFILE", "WIRESHARK_APPDATA", "WIRESHARK_CONFIG_DIR", "PYTHONHOME", "PYTHONPATH"):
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
        self.status_changed.emit("Запуск exact Water Sort capture…")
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
                "Постоянное прослушивание активно до остановки. Откройте или обновите Water Sort."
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
                raise ValueError("Water Sort capture has no selected TCP connection")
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
                raise ValueError("Water Sort capture returned data outside the selected TCP connection")

            if record.payload:
                if direction == "server":
                    self._server_payload_records += 1
                    self._server_payload_bytes += len(record.payload)
                else:
                    self._client_payload_records += 1
                    self._client_payload_bytes += len(record.payload)
                self._observed_markers[direction].update(
                    marker.decode("ascii", errors="ignore").strip('"')
                    for marker in self.DIAGNOSTIC_MARKERS
                    if marker in record.payload
                )

            roots = assembler.feed_record(record)
            if direction == "server":
                shape = assembler.latest_json_shape
                if shape and shape not in self._server_json_shapes:
                    self._server_json_shapes.append(shape)
                outcomes = []
                for root in roots:
                    for event in extract_water_sort_server_events(root):
                        outcome = self._reducer.apply_event(event)
                        if outcome.status == "snapshot_applied":
                            self._full_snapshots += 1
                        elif outcome.status == "pour_applied":
                            self._pour_confirmations += 1
                        elif outcome.status == "rejected":
                            self._rejected_events += 1
                        outcomes.append(outcome)
                client_pours = ()
            else:
                outcomes = []
                parsed_pours = []
                for root in roots:
                    parsed_pours.extend(extract_water_sort_client_pours(root))
                client_pours = tuple(parsed_pours)
        except (UnicodeError, ValueError, TypeError):
            self._fail("Некорректный поток Water Sort")
            return

        if record.payload:
            self.traffic_changed.emit(
                {
                    "server_payload_records": self._server_payload_records,
                    "server_payload_bytes": self._server_payload_bytes,
                    "client_payload_records": self._client_payload_records,
                    "client_payload_bytes": self._client_payload_bytes,
                    "full_snapshots": self._full_snapshots,
                    "pour_confirmations": self._pour_confirmations,
                    "rejected_events": self._rejected_events,
                    "direction": direction,
                    "server_markers": sorted(self._observed_markers["server"]),
                    "client_markers": sorted(self._observed_markers["client"]),
                    "server_json_shape": list(self._assembler.latest_json_shape),
                    "server_json_shapes": [list(item) for item in self._server_json_shapes],
                    "client_json_shape": list(self._client_assembler.latest_json_shape),
                }
            )

        for outcome in outcomes:
            if outcome.status == "snapshot_applied" and outcome.snapshot is not None:
                self.status_changed.emit(
                    f"Получен снимок Water Sort: {len(outcome.snapshot.bottles)} колб; захват продолжает слушать."
                )
            elif outcome.status == "pour_applied":
                self.status_changed.emit(
                    "Подтверждено переливание сервером; содержимое обеих колб обновлено."
                )
            elif outcome.status == "bottle_info_applied":
                self.status_changed.emit("Применено серверное обновление колб (bottleInfo).")
            elif outcome.status == "rejected":
                self.status_changed.emit(
                    f"Сервер отклонил действие (result={outcome.error_code}); состояние колб не изменено."
                )
            elif outcome.status == "sync_required":
                self.status_changed.emit(
                    "Получена дельта без синхронизированного поля; обновите или переоткройте уровень."
                )
            self.reducer_outcome_ready.emit(outcome)

        if client_pours and self._reducer.current is not None and not self._reducer.current.sync_required:
            known_ids = set(self._reducer.current.bottle_ids)
            matched = [
                {"source_bottle_id": src_id, "target_bottle_id": dst_id}
                for src_id, dst_id in client_pours
                if src_id in known_ids and dst_id in known_ids
            ]
            if matched:
                self.client_pour_candidate.emit(matched)

    def _discard_stderr(self) -> None:
        self._process.readAllStandardError()

    def _finished(self, exit_code: int, _exit_status: QProcess.ExitStatus) -> None:
        self._startup_timer.stop()
        self._read_stdout()
        if self._stdout:
            self._consume_line(bytes(self._stdout).rstrip(b"\r\n"))
        self._stdout.clear()
        if not self._failed:
            if exit_code != 0 and not self._stopping:
                self.failed.emit(f"TShark завершился с кодом {exit_code}")
            elif self._reducer.current is not None and self._reducer.current.bottles:
                self.status_changed.emit(
                    f"Последнее подтверждённое поле: {len(self._reducer.current.bottles)} колб"
                )
            elif not self._stopping:
                self.status_changed.emit("Снимок колб не найден. Фильтр не расширен.")
        self.current_connection = None
        self.current_interface = None
        self.running_changed.emit(False)
        self._cleanup_config()

    def _process_error(self, _error: QProcess.ProcessError) -> None:
        if not self._stopping:
            self._fail("Не удалось запустить Water Sort capture")
        if not self.running:
            self.running_changed.emit(False)
            self._cleanup_config()

    def _fail(self, message: str) -> None:
        if not self._failed:
            self._failed = True
            self.failed.emit(message)
        self._stdout.clear()
        self.stop()

    def _cleanup_config(self) -> None:
        if self._config_dir is not None:
            self._config_dir.cleanup()
            self._config_dir = None
