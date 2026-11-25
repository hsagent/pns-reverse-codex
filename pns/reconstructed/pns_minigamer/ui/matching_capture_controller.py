from __future__ import annotations

import sys
import tempfile
from pathlib import Path

from PySide6.QtCore import QObject, QProcess, QProcessEnvironment, QTimer, Signal

from ..core.tetromino_adapters import list_capture_adapters, select_capture_adapter
from ..core.tetromino_listener import GameConnection
from ..core.traffic_json import TcpJsonAssembler, parse_tshark_payload_line


DEFAULT_TSHARK = Path(r"C:\Program Files\Wireshark\tshark.exe")


class MatchingCaptureController(QObject):
    """Запускает ограниченный Matching Master capture через Job-owned host."""

    status_changed = Signal(str)
    running_changed = Signal(bool)
    cards_ready = Signal(object)
    failed = Signal(str)

    MAX_LINE_BYTES = 1_000_000

    def __init__(self, parent=None, *, process=None) -> None:
        """Создаёт controller без запуска процессов; process внедряется только тестами."""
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
        self._assembler = TcpJsonAssembler()
        self._latest_cards: list[dict[str, object]] | None = None
        self._stopping = False
        self._failed = False
        self._config_dir: tempfile.TemporaryDirectory | None = None
        self.current_connection: GameConnection | None = None
        self.current_interface: str | None = None

    @property
    def running(self) -> bool:
        """Выход: выполняется ли собственный capture-host."""
        return self._process.state() != QProcess.ProcessState.NotRunning

    def start(self, connection: GameConnection, interface: str | None = None) -> None:
        """Вход: exact flow/optional GUID; выход: 15-секундный sanitised capture."""
        if self.running:
            return
        if interface is None:
            interface = select_capture_adapter(list_capture_adapters(), connection.local_ip).interface_id
        if not DEFAULT_TSHARK.is_file():
            self.failed.emit("TShark не найден")
            return
        self._stdout.clear()
        self._assembler = TcpJsonAssembler()
        self._latest_cards = None
        self._stopping = False
        self._failed = False
        self.current_connection = connection
        self.current_interface = interface
        self._cleanup_config()
        self._config_dir = tempfile.TemporaryDirectory(prefix="pns-matching-")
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
            "--remote-ip", connection.remote_ip, "--duration", "15",
        ])
        self.status_changed.emit("Запуск exact Matching Master capture…")
        self.running_changed.emit(True)
        self._startup_timer.start()
        self._process.start()

    def stop(self) -> None:
        """Останавливает только собственный host; его Job закрывает TShark/dumpcap."""
        self._startup_timer.stop()
        if not self.running:
            self._cleanup_config()
            return
        self._stopping = True
        self.status_changed.emit("Остановка сниффера…")
        self._process.kill()

    def shutdown(self) -> bool:
        """Останавливает и ожидает host; выход: подтверждена ли остановка."""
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
            self.status_changed.emit("Захват активен 15 секунд. Откройте или обновите Matching Master.")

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
            del self._stdout[:end + 1]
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
            cards = self._assembler.add_record(record)
        except (UnicodeError, ValueError, TypeError):
            self._fail("Некорректный поток Matching Master")
            return
        if cards is not None:
            self._latest_cards = list(cards)
            self.status_changed.emit(f"Получен candidate snapshot: {len(cards)} cards; ожидание конца окна…")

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
            elif self._latest_cards is not None:
                self.cards_ready.emit(self._latest_cards)
                self.status_changed.emit(f"Выбран последний sanitised snapshot: {len(self._latest_cards)} cards")
            elif not self._stopping:
                self.status_changed.emit("Снимок cards не найден. Фильтр не расширен.")
        self.current_connection = None
        self.current_interface = None
        self.running_changed.emit(False)
        self._cleanup_config()

    def _process_error(self, _error: QProcess.ProcessError) -> None:
        if not self._stopping:
            self._fail("Не удалось запустить Matching Master capture")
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
