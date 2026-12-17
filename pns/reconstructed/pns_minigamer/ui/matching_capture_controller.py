from __future__ import annotations

import sys
import tempfile
from collections import Counter, deque
from pathlib import Path

from PySide6.QtCore import QObject, QProcess, QProcessEnvironment, QTimer, Signal

from ..core.tetromino_adapters import list_capture_adapters, select_capture_adapter
from ..core.tetromino_listener import GameConnection, capture_arguments
from ..core.traffic_json import TcpJsonAssembler, parse_tshark_payload_line


DEFAULT_TSHARK = Path(r"C:\Program Files\Wireshark\tshark.exe")


class MatchingCaptureController(QObject):
    """Запускает непрерывный Matching Master capture через Job-owned host."""

    status_changed = Signal(str)
    running_changed = Signal(bool)
    cards_ready = Signal(object)
    client_tile_id_candidate = Signal(object)
    server_card_event_candidate = Signal(object)
    server_state_delta = Signal(object)
    traffic_changed = Signal(object)
    failed = Signal(str)

    MAX_LINE_BYTES = 1_000_000
    MAX_SERVER_JSON_SHAPES = 12
    DIAGNOSTIC_MARKERS = (
        b'"cards"', b'"content"', b'"eventCode"', b'"event_code"',
        b'"remove"', b'"removed"', b'"delete"', b'"cardId"',
        b'"card_id"', b'"configId"', b'"config_id"',
    )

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
        self._assembler = TcpJsonAssembler(
            integer_candidate_fields=("id", "configId", "targetCardId", "retractCardId"),
            integer_candidate_priority_roots=("selectResult",),
            server_transport=True,
        )
        self._client_assembler = TcpJsonAssembler(integer_candidate_fields=("id", "actId"))
        self._latest_cards: list[dict[str, object]] | None = None
        self._last_emitted_cards: list[dict[str, object]] | None = None
        self._server_payload_records = 0
        self._server_payload_bytes = 0
        self._server_json_shapes: deque[tuple[str, ...]] = deque(maxlen=self.MAX_SERVER_JSON_SHAPES)
        self._client_payload_records = 0
        self._client_payload_bytes = 0
        self._cards_snapshots = 0
        self._observed_markers: dict[str, set[str]] = {"server": set(), "client": set()}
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
        """Вход: exact flow/optional GUID; capture работает до Stop или закрытия окна."""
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
        self._assembler = TcpJsonAssembler(
            integer_candidate_fields=("id", "configId", "targetCardId", "retractCardId"),
            integer_candidate_priority_roots=("selectResult",),
            server_transport=True,
        )
        self._client_assembler = TcpJsonAssembler(integer_candidate_fields=("id", "actId"))
        self._latest_cards = None
        self._last_emitted_cards = None
        self._server_payload_records = 0
        self._server_payload_bytes = 0
        self._server_json_shapes.clear()
        self._client_payload_records = 0
        self._client_payload_bytes = 0
        self._cards_snapshots = 0
        self._observed_markers = {"server": set(), "client": set()}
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
            "--remote-ip", connection.remote_ip, "--bidirectional",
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
            self.status_changed.emit("Постоянное прослушивание активно до остановки. Откройте или обновите Matching Master.")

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
            connection = self.current_connection
            if connection is None:
                raise ValueError("Matching capture has no selected TCP connection")
            observed_flow = (
                record.flow.source_ip, record.flow.source_port,
                record.flow.destination_ip, record.flow.destination_port,
            )
            server_flow = (
                connection.remote_ip, connection.remote_port,
                connection.local_ip, connection.local_port,
            )
            client_flow = (
                connection.local_ip, connection.local_port,
                connection.remote_ip, connection.remote_port,
            )
            if observed_flow == server_flow:
                direction = "server"
                assembler = self._assembler
            elif observed_flow == client_flow:
                direction = "client"
                assembler = self._client_assembler
            else:
                raise ValueError("Matching capture returned data outside the selected TCP connection")
            client_candidates = ()
            server_candidates = ()
            select_result_seen = False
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
            cards = assembler.add_record(record)
            if direction == "client":
                client_candidates = assembler.take_integer_candidates()
            else:
                server_candidates = assembler.take_integer_candidates()
                shape = assembler.latest_json_shape
                new_shape = assembler.take_new_json_shape()
                select_result_seen = any(
                    path == "selectResult:object" or path.endswith(".selectResult:object")
                    for path in new_shape
                )
                if shape and shape not in self._server_json_shapes:
                    self._server_json_shapes.append(shape)
        except (UnicodeError, ValueError, TypeError):
            self._fail("Некорректный поток Matching Master")
            return
        if cards is not None and direction == "server":
            self._cards_snapshots += 1
            latest = list(cards)
            self._latest_cards = latest
        if record.payload:
            self.traffic_changed.emit({
                "server_payload_records": self._server_payload_records,
                "server_payload_bytes": self._server_payload_bytes,
                "client_payload_records": self._client_payload_records,
                "client_payload_bytes": self._client_payload_bytes,
                "cards_snapshots": self._cards_snapshots,
                "direction": direction,
                "server_markers": sorted(self._observed_markers["server"]),
                "client_markers": sorted(self._observed_markers["client"]),
                "server_json_shape": list(self._assembler.latest_json_shape),
                "server_json_shapes": [list(shape) for shape in self._server_json_shapes],
                "client_json_shape": list(self._client_assembler.latest_json_shape),
            })
        if cards is not None and direction == "server":
            if latest != self._last_emitted_cards:
                # Publish the baseline before any ACK coalesced into the same
                # TCP feed; otherwise this snapshot would undo its own delta.
                self._last_emitted_cards = [dict(card) for card in latest]
                self.status_changed.emit(
                    f"Получено обновление доски: {len(cards)} карт; захват продолжает слушать."
                )
                self.cards_ready.emit([dict(card) for card in latest])
        if client_candidates and self._latest_cards is not None:
            known_tile_ids = {
                card["id"]
                for card in self._latest_cards
                if type(card.get("id")) is int
            }
            matches = tuple(dict.fromkeys(
                (path, value)
                for path, field, value in client_candidates
                if field == "id" and value in known_tile_ids
            ))
            if matches:
                self.client_tile_id_candidate.emit([
                    {"path": path, "tile_id": tile_id}
                    for path, tile_id in matches
                ])
        if direction == "server" and (server_candidates or select_result_seen):
            event = self._match_server_select_result_candidates(
                server_candidates,
                event_present=select_result_seen,
                observed_shape=new_shape,
            )
            if event is not None:
                updated_cards = self._apply_select_result_to_cards(event)
                event["state_delta_applied"] = updated_cards is not None
                self.server_card_event_candidate.emit(event)
                if updated_cards is not None:
                    self.server_state_delta.emit({"source": "selectResult", "cards": updated_cards})
    def _match_server_select_result_candidates(
        self,
        candidates,
        *,
        event_present: bool = False,
        observed_shape=(),
    ) -> dict[str, object] | None:
        """Keeps only selectResult card IDs already present on the captured field."""
        field_cards = {
            card["id"]: card
            for card in self._latest_cards or []
            if type(card.get("id")) is int and card.get("type") in (1, 2)
        }
        target_tile_id = None
        retract_tile_id = None
        shown_by_path: dict[str, dict[str, int]] = {}
        observed_fields: set[str] = set()
        matched_fields: set[str] = set()

        def select_result_path(path: str) -> str | None:
            if path.startswith("selectResult."):
                return path[len("selectResult."):]
            marker = ".selectResult."
            if marker in path:
                return path.split(marker, 1)[1]
            return None

        # Shapes are value-free and let diagnostics distinguish absent fields
        # from fields whose ID types cannot be safely correlated.
        for item in observed_shape:
            path, separator, _kind = item.rpartition(":")
            if not separator:
                continue
            relative_path = select_result_path(path)
            if relative_path in ("targetCardId", "retractCardId"):
                observed_fields.add(relative_path)
            elif relative_path is not None and (
                relative_path == "showCards" or relative_path.startswith("showCards[")
            ):
                observed_fields.add("showCards")

        for path, field, value in candidates:
            relative_path = select_result_path(path)
            if type(value) is not int or relative_path is None:
                continue
            if relative_path == "targetCardId" and field == "targetCardId":
                observed_fields.add("targetCardId")
                if value in field_cards:
                    target_tile_id = value
                    matched_fields.add("targetCardId")
                continue
            if relative_path == "retractCardId" and field == "retractCardId":
                observed_fields.add("retractCardId")
                if value in field_cards:
                    retract_tile_id = value
                    matched_fields.add("retractCardId")
                continue
            if not relative_path.startswith("showCards[") or field not in ("id", "configId"):
                continue
            observed_fields.add("showCards")
            parent, separator, leaf = relative_path.rpartition(".")
            if not separator or leaf != field or not parent.endswith("]"):
                continue
            shown_by_path.setdefault(parent, {})[field] = value

        shown_tiles = []
        for values in shown_by_path.values():
            tile_id = values.get("id")
            config_id = values.get("configId")
            if type(tile_id) is not int or tile_id not in field_cards or type(config_id) is not int:
                continue
            was_hidden = field_cards[tile_id].get("configId") in (0, None, "")
            matched_fields.add("showCards")
            shown_tiles.append({
                "tile_id": tile_id,
                "config_id": config_id,
                "was_hidden": was_hidden,
            })
        if not event_present and not observed_fields:
            return None
        return {
            "event_seen": True,
            "board_available": self._latest_cards is not None,
            "observed_fields": sorted(observed_fields),
            "matched_fields": sorted(matched_fields),
            "target_tile_id": target_tile_id,
            "retract_tile_id": retract_tile_id,
            "shown_tiles": shown_tiles,
        }

    def _apply_select_result_to_cards(self, event: dict[str, object]) -> list[dict[str, object]] | None:
        """Build a board/buffer delta only from a matched selection ACK."""
        if self._latest_cards is None or event.get("board_available") is not True:
            return None
        target_tile_id = event.get("target_tile_id")
        # MiniEliminateMasterActData:SelectedAction stores retractCardId as
        # undo metadata (lasetId), then moves targetCardId independently.
        # A cleared triple can make these IDs differ; it is not a rejection
        # of the server-confirmed target selection.
        shown_tiles = event.get("shown_tiles", [])
        if type(target_tile_id) is not int or not isinstance(shown_tiles, list):
            return None
        cards_by_id = {
            card.get("id"): card
            for card in self._latest_cards
            if type(card.get("id")) is int
        }
        target = cards_by_id.get(target_tile_id)
        if not isinstance(target, dict) or target.get("type") not in (1, 2):
            return None
        color = target.get("configId")
        if type(color) is not int or color <= 0:
            return None
        shown_by_id = {
            item["tile_id"]: item["config_id"]
            for item in shown_tiles
            if isinstance(item, dict)
            and type(item.get("tile_id")) is int
            and type(item.get("config_id")) is int
        }
        output: list[dict[str, object]] = []
        buffer_cards: list[dict[str, object]] = []
        selected_card: dict[str, object] | None = None
        changed = False
        for raw_card in self._latest_cards:
            card = dict(raw_card)
            card_id = card.get("id")
            if card_id == target_tile_id:
                card["type"] = 3
                card["x"] = 0
                card["y"] = 0
                card["pos"] = max(
                    (item.get("pos", -1) for item in self._latest_cards if item.get("type") == 3),
                    default=-1,
                ) + 1
                changed = True
            elif card.get("type") in (1, 2) and card_id in shown_by_id:
                config_id = shown_by_id[card_id]
                if card.get("configId") != config_id:
                    card["configId"] = config_id
                    changed = True
            if card_id == target_tile_id:
                selected_card = card
            elif card.get("type") == 3:
                buffer_cards.append(card)
            else:
                output.append(card)
        if not changed:
            return None

        # The solver's established buffer rule clears each group of three equal
        # colors. Preserve captured card IDs for the remaining tray entries.
        if selected_card is None or any(
            type(card.get("configId")) is not int or card["configId"] <= 0
            for card in buffer_cards
        ):
            return None
        tray = [(card["configId"], card) for card in buffer_cards]
        tray.append((color, selected_card))
        while True:
            counts = Counter(tile_color for tile_color, _card in tray)
            triple = next((tile_color for tile_color, _card in tray if counts[tile_color] >= 3), None)
            if triple is None:
                break
            removed = 0
            kept = []
            for tile_color, card in tray:
                if tile_color == triple and removed < 3:
                    removed += 1
                else:
                    kept.append((tile_color, card))
            tray = kept
        retained_cards = [card for _tile_color, card in tray]
        output.extend(retained_cards)
        self._latest_cards = [dict(card) for card in output]
        self._last_emitted_cards = [dict(card) for card in output]
        return [dict(card) for card in output]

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
                if self._latest_cards != self._last_emitted_cards:
                    self._last_emitted_cards = [dict(card) for card in self._latest_cards]
                    self.cards_ready.emit([dict(card) for card in self._latest_cards])
                self.status_changed.emit(f"Последний sanitised snapshot: {len(self._latest_cards)} cards")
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
