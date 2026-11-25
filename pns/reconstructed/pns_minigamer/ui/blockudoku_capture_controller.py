from __future__ import annotations

import sys
import tempfile
from pathlib import Path

from PySide6.QtCore import QObject, QProcess, QProcessEnvironment, QTimer, Signal

from ..core.blockudoku_capture import BlockudokuJsonAssembler
from ..core.tetromino_listener import GameConnection, capture_arguments
from ..core.tetromino_adapters import list_capture_adapters, select_capture_adapter
from ..core.traffic_json import parse_tshark_payload_line
from .matching_capture_controller import DEFAULT_TSHARK


class BlockudokuCaptureController(QObject):
    status_changed = Signal(str)
    running_changed = Signal(bool)
    state_ready = Signal(object)
    metrics_changed = Signal(int, int)
    diagnostics_changed = Signal(object)
    schema_changed = Signal(object)
    failed = Signal(str)

    MAX_LINE_BYTES = 150_000

    def __init__(self, parent=None, *, process=None) -> None:
        super().__init__(parent)
        self._process = process if process is not None else QProcess(self)
        self._process.setProcessChannelMode(QProcess.ProcessChannelMode.SeparateChannels)
        self._process.readyReadStandardOutput.connect(self._read_stdout)
        self._process.readyReadStandardError.connect(self._read_stderr)
        self._process.started.connect(self._started)
        self._process.finished.connect(self._finished)
        self._process.errorOccurred.connect(self._process_error)
        self._stdout = bytearray()
        self._assembler = BlockudokuJsonAssembler()
        self._latest_state: dict[str, object] | None = None
        self._stopping = False
        self._config_dir: tempfile.TemporaryDirectory | None = None
        self._failed = False
        self._last_diagnostics: dict[str, int] | None = None
        self._last_schema: list[dict[str, object]] = []
        self.packets_seen = 0
        self.events_received = 0
        self.current_connection: GameConnection | None = None
        self.current_interface: str | None = None
        self._startup_timer = QTimer(self)
        self._startup_timer.setSingleShot(True)
        self._startup_timer.setInterval(10000)
        self._startup_timer.timeout.connect(lambda: self._fail("Процесс захвата не запустился вовремя"))

    @property
    def running(self) -> bool:
        return self._process.state() != QProcess.ProcessState.NotRunning

    def start(self, connection: GameConnection, interface: str | None = None) -> None:
        if self.running:
            return
        if interface is None:
            interface = select_capture_adapter(list_capture_adapters(), connection.local_ip).interface_id
        capture_arguments(interface, connection)
        if not DEFAULT_TSHARK.is_file():
            self.failed.emit(f"TShark not found: {DEFAULT_TSHARK}")
            return
        self._stdout.clear()
        self._assembler = BlockudokuJsonAssembler()
        self._latest_state = None
        self._stopping = False
        self._failed = False
        self._last_diagnostics = None
        self._last_schema = []
        self.packets_seen = 0
        self.events_received = 0
        self.metrics_changed.emit(0, 0)
        self.current_connection = connection
        self.current_interface = interface
        self.diagnostics_changed.emit(self._assembler.statistics)
        self.schema_changed.emit([])
        self._cleanup_config()
        self._config_dir = tempfile.TemporaryDirectory(prefix="pns-tetromino-")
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
            "--bidirectional",
            "--tshark", str(DEFAULT_TSHARK), "--interface", interface,
            "--local-ip", connection.local_ip, "--local-port", str(connection.local_port),
            "--remote-ip", connection.remote_ip,
        ])
        self.status_changed.emit("Подключение к выбранному игровому потоку...")
        self.running_changed.emit(True)
        self._startup_timer.start()
        self._process.start()

    def _started(self) -> None:
        self._startup_timer.stop()
        if self._stopping:
            self._process.kill()
        else:
            self.status_changed.emit("Host запущен; ожидание пакетов на выбранном Npcap-адаптере.")

    def stop(self) -> None:
        self._startup_timer.stop()
        if not self.running:
            self._cleanup_config()
            return
        self._stopping = True
        self.status_changed.emit("Остановка прослушивания...")
        # Killing the owned host closes its Job Object and also kills dumpcap.
        self._process.kill()

    def shutdown(self) -> bool:
        self.stop()
        if self.running and not self._process.waitForFinished(3000):
            return False
        self._cleanup_config()
        return True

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
                self._fail("Слишком большая строка захвата; прослушивание остановлено")
                return
            raw_line = bytes(self._stdout[:end]).rstrip(b"\r")
            del self._stdout[:end + 1]
            self._consume_line(raw_line)
            if self._failed:
                return
        if len(self._stdout) > self.MAX_LINE_BYTES:
            self._fail("Слишком большая строка захвата; прослушивание остановлено")

    def _read_stderr(self) -> None:
        # Discard tool diagnostics: never forward packet-related text to the UI/logs.
        self._process.readAllStandardError()

    def _consume_line(self, raw_line: bytes) -> None:
        """Вход: строка TShark; выход: немедленные сигналы всех новых игровых событий."""
        if not raw_line or self._stopping or self._failed:
            return
        try:
            record = parse_tshark_payload_line(raw_line.decode("utf-8", errors="strict"))
            self.packets_seen += 1
            states = self._assembler.feed_record(record)
        except (UnicodeError, ValueError, TypeError, RecursionError):
            self._fail("Некорректный или слишком большой поток. Перезапустите прослушивание.")
            return
        diagnostics = self._assembler.statistics
        if diagnostics != self._last_diagnostics:
            self._last_diagnostics = diagnostics
            self.diagnostics_changed.emit(diagnostics)
        schema = self._assembler.observed_fields
        if schema != self._last_schema:
            self._last_schema = schema
            self.schema_changed.emit(schema)
        if self.packets_seen == 1 or self.packets_seen % 10 == 0:
            self.metrics_changed.emit(self.packets_seen, self.events_received)
        if self.packets_seen == 1:
            self.status_changed.emit("Пакеты принимаются; ожидание состояния поля и фигур Tetromino.")
        for state in states:
            # TCP-повторы отсекает assembler. Одинаковое новое событие не теряем.
            self._latest_state = state
            self.events_received += 1
            self.metrics_changed.emit(self.packets_seen, self.events_received)
            self.state_ready.emit(state)


    def _finished(self, exit_code: int, _exit_status: QProcess.ExitStatus) -> None:
        self._startup_timer.stop()
        self._read_stdout()
        self._stdout.clear()
        self._assembler.reset()
        self._latest_state = None
        self.current_connection = None
        self.current_interface = None
        if not self._failed:
            if self._stopping:
                self.status_changed.emit("Прослушивание остановлено")
            else:
                self.failed.emit(
                    f"Процесс захвата завершился (код {exit_code}). Проверьте Npcap и запустите снова."
                )
        self.running_changed.emit(False)
        self._cleanup_config()

    def _process_error(self, _error: QProcess.ProcessError) -> None:
        if not self._stopping:
            self._fail("Не удалось запустить управляемый процесс захвата")
        if not self.running:
            self._startup_timer.stop()
            self.running_changed.emit(False)
            self._cleanup_config()

    def _fail(self, message: str) -> None:
        if not self._failed:
            self._failed = True
            self.failed.emit(message)
        self._stdout.clear()
        self._assembler.reset()
        self.stop()

    def _cleanup_config(self) -> None:
        if self._config_dir:
            self._config_dir.cleanup()
            self._config_dir = None
