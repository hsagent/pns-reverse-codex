from __future__ import annotations

import json
import re
from dataclasses import asdict, dataclass
from typing import Any, Iterable, Mapping


PAYLOAD_FIELD_COUNT = 8
CARDS_MARKER = re.compile(r'"cards"\s*:\s*')
ALLOWED_CARD_FIELDS = frozenset({"id", "configId", "type", "x", "y", "pos", "blockers"})


@dataclass(frozen=True, slots=True)
class TcpFlow:
    source_ip: str
    destination_ip: str
    source_port: int
    destination_port: int


@dataclass(frozen=True, slots=True)
class TcpPayloadRecord:
    frame_number: int
    timestamp: float
    flow: TcpFlow
    sequence: int
    payload: bytes


@dataclass(frozen=True, slots=True)
class PayloadDiagnostics:
    records: int
    payload_records: int
    payload_bytes: int
    flows: int
    printable_ratio: float
    cards_markers: int
    content_markers: int
    block_map_markers: int
    piece_map_markers: int
    event_code_markers: int
    json_object_prefixes: int
    tls_records: int
    gzip_records: int
    zlib_records: int

    def to_dict(self) -> dict[str, int | float]:
        return asdict(self)


def parse_tshark_payload_line(line: str) -> TcpPayloadRecord:
    if len(line) > 1_000_000 or "\x00" in line:
        raise ValueError("TShark payload line is malformed or oversized")
    fields = line.rstrip("\r\n").split("\t")
    if len(fields) != PAYLOAD_FIELD_COUNT:
        raise ValueError(f"Expected {PAYLOAD_FIELD_COUNT} fields, got {len(fields)}")
    frame, timestamp, source_ip, destination_ip, source_port, destination_port, sequence, payload_hex = fields
    if not all((source_ip, destination_ip, source_port, destination_port, sequence)):
        raise ValueError("TShark record lacks a TCP flow tuple")
    if payload_hex and (len(payload_hex) % 2 or not re.fullmatch(r"[0-9A-Fa-f]+", payload_hex)):
        raise ValueError("tcp.payload is not valid hexadecimal data")
    return TcpPayloadRecord(
        frame_number=int(frame),
        timestamp=float(timestamp),
        flow=TcpFlow(source_ip, destination_ip, int(source_port), int(destination_port)),
        sequence=int(sequence),
        payload=bytes.fromhex(payload_hex),
    )


def _bounded_scalar(value: Any, name: str) -> int | str:
    if isinstance(value, bool):
        raise ValueError(f"{name} cannot be boolean")
    if isinstance(value, int):
        return value
    if isinstance(value, str) and len(value) <= 128:
        return value
    raise ValueError(f"Unsupported {name} value")


def sanitize_cards(value: Any) -> tuple[dict[str, Any], ...]:
    if not isinstance(value, list) or len(value) > 1000:
        raise ValueError("cards must be a bounded list")
    cards: list[dict[str, Any]] = []
    for raw_card in value:
        if not isinstance(raw_card, Mapping):
            raise ValueError("Every card must be an object")
        card: dict[str, Any] = {}
        for field in ALLOWED_CARD_FIELDS & raw_card.keys():
            raw_value = raw_card[field]
            if field == "blockers":
                if not isinstance(raw_value, list) or len(raw_value) > 64:
                    raise ValueError("blockers must be a bounded list")
                card[field] = [int(blocker) for blocker in raw_value]
            else:
                card[field] = _bounded_scalar(raw_value, field)
        if "id" not in card or "configId" not in card:
            raise ValueError("Every card needs id and configId")
        cards.append(card)
    return tuple(cards)


def extract_cards_from_stream(payload: bytes) -> tuple[dict[str, Any], ...] | None:
    text = payload.decode("latin-1")
    decoder = json.JSONDecoder()
    latest: tuple[dict[str, Any], ...] | None = None
    for marker in CARDS_MARKER.finditer(text):
        index = marker.end()
        if index >= len(text) or text[index] != "[":
            continue
        try:
            value, _ = decoder.raw_decode(text, index)
        except json.JSONDecodeError:
            continue
        latest = sanitize_cards(value)
    return latest


def diagnose_payload_lines(lines: Iterable[str]) -> PayloadDiagnostics:
    records = 0
    payload_records = 0
    payload_bytes = 0
    printable_bytes = 0
    cards_markers = 0
    content_markers = 0
    block_map_markers = 0
    piece_map_markers = 0
    event_code_markers = 0
    json_object_prefixes = 0
    tls_records = 0
    gzip_records = 0
    zlib_records = 0
    flows: set[TcpFlow] = set()
    for raw_line in lines:
        if not raw_line.strip():
            continue
        record = parse_tshark_payload_line(raw_line)
        records += 1
        flows.add(record.flow)
        payload = record.payload
        if not payload:
            continue
        payload_records += 1
        payload_bytes += len(payload)
        printable_bytes += sum(byte in (9, 10, 13) or 32 <= byte <= 126 for byte in payload)
        cards_markers += payload.count(b'"cards"')
        content_markers += payload.count(b'"content"')
        block_map_markers += payload.count(b'"blockMap"')
        piece_map_markers += payload.count(b'"blockBaseDtoMap"')
        event_code_markers += payload.count(b'"eventCode"') + payload.count(b'"event_code"')
        if payload.lstrip().startswith((b"{", b"[")):
            json_object_prefixes += 1
        if len(payload) >= 3 and payload[0] in range(20, 24) and payload[1] == 3:
            tls_records += 1
        if payload.startswith(b"\x1f\x8b"):
            gzip_records += 1
        if payload.startswith((b"\x78\x01", b"\x78\x5e", b"\x78\x9c", b"\x78\xda")):
            zlib_records += 1
    ratio = 0.0 if payload_bytes == 0 else round(printable_bytes / payload_bytes, 4)
    return PayloadDiagnostics(
        records=records,
        payload_records=payload_records,
        payload_bytes=payload_bytes,
        flows=len(flows),
        printable_ratio=ratio,
        cards_markers=cards_markers,
        content_markers=content_markers,
        block_map_markers=block_map_markers,
        piece_map_markers=piece_map_markers,
        event_code_markers=event_code_markers,
        json_object_prefixes=json_object_prefixes,
        tls_records=tls_records,
        gzip_records=gzip_records,
        zlib_records=zlib_records,
    )


class TcpJsonAssembler:
    def __init__(self, max_stream_bytes: int = 2 * 1024 * 1024) -> None:
        if max_stream_bytes <= 0:
            raise ValueError("max_stream_bytes must be positive")
        self.max_stream_bytes = max_stream_bytes
        self._segments: dict[TcpFlow, dict[int, bytes]] = {}

    def add_record(self, record: TcpPayloadRecord) -> tuple[dict[str, Any], ...] | None:
        if not record.payload:
            return None
        segments = self._segments.setdefault(record.flow, {})
        existing = segments.get(record.sequence)
        if existing is None or len(record.payload) > len(existing):
            segments[record.sequence] = record.payload
        chunks = self._assemble_chunks(segments)
        if sum(len(chunk) for chunk in chunks) > self.max_stream_bytes:
            raise ValueError("TCP stream exceeds the configured memory limit")
        latest: tuple[dict[str, Any], ...] | None = None
        for chunk in chunks:
            cards = extract_cards_from_stream(chunk)
            if cards is not None:
                latest = cards
        return latest

    @staticmethod
    def _assemble(segments: Mapping[int, bytes]) -> bytes:
        chunks = TcpJsonAssembler._assemble_chunks(segments)
        return chunks[0] if chunks else b""

    @staticmethod
    def _assemble_chunks(segments: Mapping[int, bytes]) -> tuple[bytes, ...]:
        if not segments:
            return ()
        chunks: list[bytearray] = []
        result = bytearray()
        cursor: int | None = None
        for sequence, payload in sorted(segments.items()):
            if cursor is None:
                result.extend(payload)
                cursor = sequence + len(payload)
                continue
            if sequence > cursor:
                chunks.append(result)
                result = bytearray(payload)
                cursor = sequence + len(payload)
                continue
            overlap = max(0, cursor - sequence)
            if overlap < len(payload):
                result.extend(payload[overlap:])
                cursor += len(payload) - overlap
        chunks.append(result)
        return tuple(bytes(chunk) for chunk in chunks)
