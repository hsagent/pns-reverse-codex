from __future__ import annotations

import sys
import tempfile
from pathlib import Path

from PySide6.QtCore import QObject, QProcess, QProcessEnvironment, QTimer, Signal

from ..core.block_stacker_capture import BlockStackerJsonAssembler, BlockStackerProtocolInspector
from ..core.tetromino_listener import GameConnection, capture_arguments
from ..core.traffic_json import parse_tshark_payload_line


TSHARK_PATH = Path(r"C:\Program Files\Wireshark\tshark.exe")


class BlockStackerCaptureController(QObject):
    """Независимый пассивный монитор Block Stacker; принятые модули не модифицируются."""

    snapshot_ready = Signal(object)
    status_changed = Signal(str)
    running_changed = Signal(bool)
    diagnostics_changed = Signal(object)
    protocol_schemas_changed = Signal(object)
    protocol_event = Signal(object)
    failed = Signal(str)

    MAX_LINE_BYTES = 150000

    def __init__(self, parent: QObject | None = None, *, process: QProcess | None = None) -> None:
        """Вход: родитель/тестовый процесс; выход: controller без запуска capture."""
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
        self._startup_timer.timeout.connect(lambda: self._fail("Host захвата не запустился вовремя"))
        self._assembler = BlockStackerJsonAssembler()
        self._protocol_inspector = BlockStackerProtocolInspector()
        self._stdout = bytearray()
        self._config: tempfile.TemporaryDirectory | None = None
        self._stopping = False
        self._failed = False
        self._run_id = 0
        self._awaiting_terminal = False
        self.packets_seen = 0
        self.payload_packets_seen = 0
        self.payload_bytes_seen = 0
        self.server_payload_packets_seen = 0
        self.server_payload_bytes_seen = 0
        self.client_payload_packets_seen = 0
        self.client_payload_bytes_seen = 0
        self.current_connection: GameConnection | None = None

    @property
    def running(self) -> bool:
        """Выход: собственный host активен либо ещё ожидается его terminal signal."""
        return self._awaiting_terminal or self._process.state() != QProcess.ProcessState.NotRunning

    def start(self, connection: GameConnection, interface: str) -> None:
        """Запускает один разрешённый входящий TCP-поток до Stop/закрытия окна."""
        if self.running:
            return
        try:
            capture_arguments(interface, connection)
        except ValueError:
            self.failed.emit("Некорректный интерфейс; захват не запущен")
            return
        if not TSHARK_PATH.is_file():
            self.failed.emit("TShark не найден; захват не запущен")
            return
        if not self._cleanup():
            self.status_changed.emit("Очистка временной конфигурации не удалась; новый захват не запущен")
            return
        self._run_id += 1
        run_id = self._run_id
        self._assembler.reset()
        self._protocol_inspector.reset()
        self._stdout.clear()
        self._stopping = self._failed = False
        self.packets_seen = 0
        self.payload_packets_seen = 0
        self.payload_bytes_seen = 0
        self.server_payload_packets_seen = 0
        self.server_payload_bytes_seen = 0
        self.client_payload_packets_seen = 0
        self.client_payload_bytes_seen = 0
        self.current_connection = connection
        try:
            self._config = tempfile.TemporaryDirectory(prefix="pns-block-stacker-")
        except OSError:
            self.current_connection = None
            self._stopping = self._failed = True
            self.failed.emit("Не удалось создать временную конфигурацию; захват не запущен")
            return
        root = Path(__file__).resolve().parents[2]
        environment = QProcessEnvironment.systemEnvironment()
        for name in ("SSLKEYLOGFILE", "WIRESHARK_APPDATA", "WIRESHARK_CONFIG_DIR", "PYTHONHOME", "PYTHONPATH"):
            environment.remove(name)
        environment.insert("WIRESHARK_CONFIG_DIR", self._config.name)
        environment.insert("PYTHONPATH", str(root))
        environment.insert("PYTHONDONTWRITEBYTECODE", "1")
        self._process.setProcessEnvironment(environment)
        self._process.setWorkingDirectory(str(root))
        self._process.setProgram(sys.executable)
        self._process.setArguments([
            "-s", "-B", "-m", "pns_minigamer.tetromino_capture_host",
            "--tshark", str(TSHARK_PATH), "--interface", interface,
            "--local-ip", connection.local_ip, "--local-port", str(connection.local_port),
            "--remote-ip", connection.remote_ip, "--bidirectional",
        ])
        self.running_changed.emit(True)
        if run_id != self._run_id or self._stopping or self._failed:
            return
        self.status_changed.emit("Запуск собственного Job-host; ожидание пакетов")
        if run_id != self._run_id or self._stopping or self._failed:
            return
        self._startup_timer.start()
        self._awaiting_terminal = True
        self._process.start()

    def _started(self) -> None:
        """Вход: событие host; выход: ожидание открытия адаптера, не ложная гарантия capture."""
        self._startup_timer.stop()
        if self._stopping:
            self._process.kill()
        else:
            self.status_changed.emit("Host запущен. Войдите в Block Stacker для получения снимка.")

    def _read_stdout(self) -> None:
        """Читает ограниченные порции stdout; содержимое в журналы не передаётся."""
        run_id = self._run_id
        self._process.setReadChannel(QProcess.ProcessChannel.StandardOutput)
        while self._process.bytesAvailable() > 0:
            chunk = bytes(self._process.read(65536))
            if not chunk:
                break
            self._feed_stdout(chunk)
            if run_id != self._run_id:
                return

    def _feed_stdout(self, chunk: bytes) -> None:
        """Вход: bytes stdout; выход: bounded строки для TCP/JSON parser."""
        if self.current_connection is None or self._stopping or self._failed:
            return
        run_id = self._run_id
        self._stdout.extend(chunk)
        while (end := self._stdout.find(b"\n")) >= 0:
            if end > self.MAX_LINE_BYTES:
                self._fail("Превышен лимит строки захвата")
                return
            line = bytes(self._stdout[:end]).rstrip(b"\r")
            del self._stdout[:end + 1]
            self._consume_line(line, run_id)
            if run_id != self._run_id or self._failed or self._stopping:
                return
        if len(self._stdout) > self.MAX_LINE_BYTES:
            self._fail("Превышен лимит строки захвата")

    def _consume_line(self, line: bytes, run_id: int) -> None:
        """Вход: точный двусторонний flow; выход: DTO или очищенная схема кадра."""
        if not line or run_id != self._run_id:
            return
        try:
            record = parse_tshark_payload_line(line.decode("ascii"))
            connection = self.current_connection
            observed_flow = (
                record.flow.source_ip, record.flow.source_port,
                record.flow.destination_ip, record.flow.destination_port,
            )
            inbound_flow = (
                connection.remote_ip, connection.remote_port, connection.local_ip, connection.local_port,
            ) if connection is not None else None
            outbound_flow = (
                connection.local_ip, connection.local_port, connection.remote_ip, connection.remote_port,
            ) if connection is not None else None
            if connection is None or observed_flow not in (inbound_flow, outbound_flow):
                self._fail("Host вернул данные вне выбранного TCP-потока; захват остановлен")
                return
            direction = "server_to_client" if observed_flow == inbound_flow else "client_to_server"
            self.packets_seen += 1
            if record.payload:
                self.payload_packets_seen += 1
                self.payload_bytes_seen += len(record.payload)
                if direction == "server_to_client":
                    self.server_payload_packets_seen += 1
                    self.server_payload_bytes_seen += len(record.payload)
                else:
                    self.client_payload_packets_seen += 1
                    self.client_payload_bytes_seen += len(record.payload)
            protocol_shapes = self._protocol_inspector.inspect_record(record)
            protocol_events = self._protocol_inspector.drain_events()
            snapshots = self._assembler.feed_record(record) if direction == "server_to_client" else ()
        except (ValueError, TypeError, UnicodeError, RecursionError):
            self._fail("Некорректный или слишком большой поток захвата")
            return
        statistics = self._assembler.statistics
        protocol_statistics = self._protocol_inspector.statistics
        self.diagnostics_changed.emit({
            "packets": self.packets_seen,
            "payload_packets": self.payload_packets_seen,
            "payload_bytes": self.payload_bytes_seen,
            "server_payload_packets": self.server_payload_packets_seen,
            "server_payload_bytes": self.server_payload_bytes_seen,
            "client_payload_packets": self.client_payload_packets_seen,
            "client_payload_bytes": self.client_payload_bytes_seen,
            "protocol_json_frames": protocol_statistics["json_frames"],
            "protocol_blocked_flows": protocol_statistics["blocked_flows"],
            "protocol_server_json_frames": protocol_statistics["server_json_frames"],
            "protocol_server_blocked_flows": protocol_statistics["server_blocked_flows"],
            "protocol_client_json_frames": protocol_statistics["client_json_frames"],
            "protocol_client_blocked_flows": protocol_statistics["client_blocked_flows"],
            **statistics,
        })
        if protocol_shapes:
            self.protocol_schemas_changed.emit({"direction": direction, "shapes": protocol_shapes})
        for protocol_event in protocol_events:
            if run_id != self._run_id or self._failed or self._stopping:
                return
            self.protocol_event.emit(protocol_event)
        if run_id != self._run_id or self._failed or self._stopping:
            return
        if statistics["blocked_flows"]:
            self._fail("TCP/JSON-поток заблокирован parser; перезапустите точечный захват")
            return
        if not statistics["stacker_snapshots"]:
            if not self.payload_packets_seen:
                message = "Служебные TCP-пакеты принимаются; игровых данных ещё нет."
            elif statistics["waiting_prefix"]:
                message = "Данные принимаются, но отсутствует начало TCP/JSON."
            elif statistics["waiting_gap"]:
                message = "Данные принимаются; ожидается пропущенный фрагмент TCP, полный снимок ещё не собран."
            elif not statistics["json_frames"]:
                message = "Данные принимаются; полный JSON ещё не собран."
            elif statistics["invalid_snapshots"]:
                message = "JSON принимается, но снимок Block Stacker не прошёл проверку схемы."
            else:
                message = "JSON принимается; полного снимка Block Stacker ещё нет."
            self.status_changed.emit(message)
        for snapshot in snapshots:
            # Signal callback может явно запустить новый capture до возврата из emit.
            if run_id != self._run_id or self._failed or self._stopping:
                break
            self.snapshot_ready.emit(snapshot)

    def _discard_stderr(self) -> None:
        """Удаляет диагностический текст инструмента без сохранения данных пакетов."""
        self._process.readAllStandardError()

    def stop(self) -> None:
        """Убивает только свой host; закрытие его Job прекращает TShark/dumpcap."""
        had_connection = self.current_connection is not None
        self._startup_timer.stop()
        self._stopping = True
        self._stdout.clear()
        self._assembler.reset()
        self.current_connection = None
        if self.running:
            self._process.kill()
        else:
            if had_connection:
                self._finish_run(self._run_id, None)
            else:
                self._cleanup()

    def shutdown(self) -> bool:
        """Выход: подтверждена ли остановка собственного дерева перед закрытием GUI."""
        run_id = self._run_id
        self.stop()
        if run_id != self._run_id:
            return False
        if self.running and not self._process.waitForFinished(3000):
            return False
        if run_id != self._run_id or self.running:
            return False
        self._cleanup()
        return True

    def _finished(self, exit_code: int, _exit_status: QProcess.ExitStatus) -> None:
        """Очищает память и сообщает неожиданный выход непрерывного host."""
        run_id = self._run_id
        self._startup_timer.stop()
        self._read_stdout()
        if run_id != self._run_id:
            return
        message = (f"Host захвата завершился с кодом {exit_code}; снимок не подменён"
                   if not self._stopping and not self._failed else None)
        self._finish_run(run_id, message)

    def _finish_run(self, run_id: int, message: str | None) -> None:
        """Завершает только данный run; ошибки cleanup не подавляют terminal notifications."""
        if run_id != self._run_id:
            return
        self._awaiting_terminal = False
        self._startup_timer.stop()
        self._stopping = True
        self._stdout.clear()
        self._assembler.reset()
        self.current_connection = None
        if not self._cleanup():
            warning = "Очистка временной конфигурации не удалась"
            message = f"{message}. {warning}" if message is not None else warning
        if message is not None:
            self._failed = True
            self.failed.emit(message)
            if run_id != self._run_id:
                return
        self.running_changed.emit(False)

    def _process_error(self, error: QProcess.ProcessError) -> None:
        """Показывает безопасную ошибку запуска/чтения только один раз."""
        run_id = self._run_id
        if error == QProcess.ProcessError.FailedToStart:
            message = None if self._stopping else "Не удалось запустить Block Stacker capture host"
            self._finish_run(run_id, message)
            return
        if not self._stopping:
            self._fail("Не удалось запустить Block Stacker capture host")

    def _fail(self, message: str) -> None:
        """Вход: статический текст ошибки; выход: остановленный own host без raw-логов."""
        run_id = self._run_id
        if not self._failed:
            self._failed = True
            self.failed.emit(message)
        if run_id != self._run_id:
            return
        self._stdout.clear()
        self.stop()

    def _cleanup(self) -> bool:
        """Удаляет только own config; при OSError сохраняет его для безопасного retry."""
        if self._config is not None:
            try:
                self._config.cleanup()
            except OSError:
                return False
            self._config = None
        return True
