from __future__ import annotations

import json
import math
import re
from dataclasses import asdict, dataclass
from typing import Any, Iterable, Mapping


PAYLOAD_FIELD_COUNT = 8
CARDS_MARKER = re.compile(r'"cards"\s*:\s*')
ALLOWED_CARD_FIELDS = frozenset({"id", "configId", "type", "x", "y", "pos", "blockers"})
JSON_SHAPE_KEY_TERMS = (
    "card", "tile", "board", "field", "remove", "delete", "clear", "buffer",
    "event", "code", "type", "action", "update", "change", "content", "data",
    "payload", "result", "state", "id", "list", "pos", "map", "row", "col",
    "x", "y", "before", "after", "add", "insert", "take", "pop",
)
JSON_SHAPE_SENSITIVE_TERMS = ("token", "auth", "session", "cookie", "password", "secret", "user", "account")
JSON_SHAPE_KEY = re.compile(r"[A-Za-z][A-Za-z0-9_]{0,63}\Z")
JSON_INTEGER_CANDIDATE_FIELDS = frozenset({"id", "actId", "configId", "targetCardId", "retractCardId"})
MAX_JSON_INTEGER_CANDIDATES = 32
MAX_SERVER_JSON_BODY_BYTES = 64 * 1024
MAX_SERVER_PREFIX_BYTES = 4096
MAX_SERVER_JSON_FRAMES = 128


def _server_transport_json_bodies(
    payload: bytes,
) -> tuple[tuple[bytes, ...], int | None]:
    """Extract complete roots from the observed redundant-length server envelope.

    This opt-in policy recognizes the 47-byte envelope before looking for
    JSON punctuation. A partial root/body is retained as a whole: its nested
    objects must never be promoted to standalone selection acknowledgements.
    """
    decoder = json.JSONDecoder()
    bodies: list[bytes] = []
    cursor = 0
    prefix_start = 0
    plain_allowed = True
    frame_count = 0
    consumed_end: int | None = None
    while cursor < len(payload):
        if cursor - prefix_start > MAX_SERVER_PREFIX_BYTES:
            raise ValueError("Server JSON prefix exceeds the framing limit")
        byte = payload[cursor]
        if byte >= 128:
            if len(payload) < cursor + 2:
                break
            if payload[cursor + 1] in b" \t\r\n":
                if len(payload) < cursor + 47:
                    break
                following = int.from_bytes(payload[cursor + 4:cursor + 8], "big")
                body_size = int.from_bytes(payload[cursor + 43:cursor + 47], "big")
                if following != body_size + 39:
                    raise ValueError("Inconsistent server transport lengths")
                if body_size > MAX_SERVER_JSON_BODY_BYTES:
                    raise ValueError("Server JSON body exceeds the framing limit")
                body_start = cursor + 47
                end = body_start + body_size
                if len(payload) < end:
                    break
                frame_count += 1
                if frame_count > MAX_SERVER_JSON_FRAMES:
                    raise ValueError("Too many server JSON frames")
                body = payload[body_start:end].strip(b" \t\r\n")
                if body.startswith((b"{", b"[")):
                    try:
                        text = body.decode("utf-8")
                        _value, json_end = decoder.raw_decode(text)
                    except (UnicodeError, json.JSONDecodeError, RecursionError) as exc:
                        raise ValueError("Malformed server transport JSON body") from exc
                    if text[json_end:].strip():
                        raise ValueError("Server transport body contains trailing JSON data")
                    bodies.append(body)
                # A complete declared opaque body is a transport message, not
                # a search region for nested JSON-looking byte sequences.
                consumed_end = end
                cursor = end
                prefix_start = end
                plain_allowed = True
                continue
        if byte not in (ord("{"), ord("[")) or not plain_allowed:
            if byte not in b" \t\r\n":
                plain_allowed = False
            cursor += 1
            continue
        # Plain JSON remains supported in this mode, but only at its first
        # root boundary. Failure retains the entire root until more TCP data.
        text = payload[cursor:cursor + MAX_SERVER_JSON_BODY_BYTES + 1].decode("latin-1")
        try:
            _value, json_end = decoder.raw_decode(text)
        except (json.JSONDecodeError, RecursionError):
            if len(payload) - cursor > MAX_SERVER_JSON_BODY_BYTES:
                raise ValueError("Server JSON root exceeds the framing limit")
            break
        if json_end > MAX_SERVER_JSON_BODY_BYTES:
            raise ValueError("Server JSON root exceeds the framing limit")
        frame_count += 1
        if frame_count > MAX_SERVER_JSON_FRAMES:
            raise ValueError("Too many server JSON frames")
        end = cursor + json_end
        following = end
        while following < len(payload) and payload[following] in b" \t\r\n":
            following += 1
        if following < len(payload) and payload[following] in b'}]":,':
            # A suffix captured before its TCP prefix can begin at a nested
            # object. Keep that chunk pending until the prefix establishes
            # the actual root; never emit it or abort the passive listener.
            break
        bodies.append(payload[cursor:end])
        consumed_end = end
        cursor = end
        prefix_start = end
    return tuple(bodies), consumed_end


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
    cards, _end = _extract_cards_from_stream_with_end(payload)
    return cards


def _extract_cards_from_stream_with_end(
    payload: bytes,
) -> tuple[tuple[dict[str, Any], ...] | None, int | None]:
    text = payload.decode("latin-1")
    decoder = json.JSONDecoder()
    latest: tuple[dict[str, Any], ...] | None = None
    latest_end: int | None = None
    for marker in CARDS_MARKER.finditer(text):
        index = marker.end()
        if index >= len(text) or text[index] != "[":
            continue
        try:
            value, end = decoder.raw_decode(text, index)
        except json.JSONDecodeError:
            continue
        latest = sanitize_cards(value)
        latest_end = end
    return latest, latest_end


def extract_json_shape(payload: bytes, *, max_paths: int = 48) -> tuple[str, ...]:
    """Returns relevant JSON paths and value types, never field values."""
    shape, _consumed_end = _extract_json_shape_and_end(payload, max_paths=max_paths)
    return shape


def _extract_json_shape_and_end(
    payload: bytes,
    *,
    max_paths: int = 48,
) -> tuple[tuple[str, ...], int | None]:
    if max_paths <= 0:
        return (), None
    text = payload.decode("latin-1")
    decoder = json.JSONDecoder()
    latest_shape: tuple[str, ...] = ()
    latest_end = -1
    safe_end: int | None = None
    safe_prefix = True
    first_candidate = True

    def value_kind(value: Any) -> str:
        if value is None:
            return "null"
        if isinstance(value, bool):
            return "bool"
        if isinstance(value, (int, float)):
            return "number"
        if isinstance(value, str):
            return "string"
        if isinstance(value, Mapping):
            return "object"
        if isinstance(value, list):
            return "array"
        return "other"

    def summarize(value: Any) -> tuple[str, ...]:
        paths: list[str] = []

        def visit(item: Any, prefix: str, depth: int) -> None:
            if len(paths) >= max_paths or depth > 6:
                return
            if isinstance(item, Mapping):
                for key, child in item.items():
                    name = str(key)
                    lower = name.lower()
                    if not JSON_SHAPE_KEY.fullmatch(name):
                        continue
                    if any(term in lower for term in JSON_SHAPE_SENSITIVE_TERMS):
                        continue
                    if not any(term in lower for term in JSON_SHAPE_KEY_TERMS):
                        continue
                    path = f"{prefix}.{name}" if prefix else name
                    paths.append(f"{path}:{value_kind(child)}")
                    if isinstance(child, Mapping):
                        visit(child, path, depth + 1)
                    elif isinstance(child, list):
                        for array_item in child[:4]:
                            item_path = path + "[]"
                            item_shape = f"{item_path}:{value_kind(array_item)}"
                            if item_shape not in paths:
                                paths.append(item_shape)
                            if isinstance(array_item, (Mapping, list)):
                                visit(array_item, item_path, depth + 1)
                            if len(paths) >= max_paths:
                                break
                    if len(paths) >= max_paths:
                        break

        visit(value, "", 0)
        return tuple(dict.fromkeys(paths))

    cursor = 0
    while cursor < len(text):
        object_start = text.find("{", cursor)
        array_start = text.find("[", cursor)
        starts = [start for start in (object_start, array_start) if start >= 0]
        if not starts:
            break
        index = min(starts)
        try:
            value, end = decoder.raw_decode(text, index)
        except (json.JSONDecodeError, RecursionError):
            if first_candidate:
                safe_prefix = False
            first_candidate = False
            cursor = index + 1
            continue
        shape = summarize(value)
        if shape and end > latest_end:
            latest_shape = shape
            latest_end = end
        if safe_prefix:
            safe_end = end
        first_candidate = False
        cursor = max(end, index + 1)
    return latest_shape, safe_end


def _extract_json_integer_candidates_and_end(
    payload: bytes,
    *,
    fields: frozenset[str],
    priority_roots: frozenset[str] = frozenset(),
) -> tuple[tuple[tuple[str, str, int], ...], int | None]:
    """Reads only bounded integer values for explicitly allowed JSON keys."""
    if not fields:
        return (), None
    if not fields <= JSON_INTEGER_CANDIDATE_FIELDS:
        raise ValueError("Unsupported JSON integer candidate field")
    text = payload.decode("latin-1")
    decoder = json.JSONDecoder()
    candidates: list[tuple[str, str, int]] = []
    safe_end: int | None = None
    cursor = 0
    visited = 0

    def visit(
        value: Any,
        prefix: str,
        depth: int,
        *,
        skip_root_keys: frozenset[str] = frozenset(),
    ) -> None:
        nonlocal visited
        if len(candidates) >= MAX_JSON_INTEGER_CANDIDATES or depth > 6 or visited >= 512:
            return
        visited += 1
        if isinstance(value, Mapping):
            for key, child in list(value.items())[:128]:
                if not isinstance(key, str) or not JSON_SHAPE_KEY.fullmatch(key):
                    continue
                if not prefix and key in skip_root_keys:
                    continue
                if any(term in key.lower() for term in JSON_SHAPE_SENSITIVE_TERMS):
                    continue
                path = f"{prefix}.{key}" if prefix else key
                candidate_value: int | None = None
                if key in fields:
                    if type(child) is int and -(1 << 63) <= child < (1 << 63):
                        candidate_value = child
                    elif (
                        type(child) is float
                        and math.isfinite(child)
                        and child.is_integer()
                        and abs(child) <= (1 << 53) - 1
                    ):
                        # Only exact, safe integral JSON decimals can be IDs.
                        candidate_value = int(child)
                if candidate_value is not None:
                    candidates.append((path, key, candidate_value))
                if isinstance(child, (Mapping, list)):
                    visit(child, path, depth + 1)
                if len(candidates) >= MAX_JSON_INTEGER_CANDIDATES:
                    break
        elif isinstance(value, list):
            for index, child in enumerate(value[:64]):
                if isinstance(child, (Mapping, list)):
                    visit(child, f"{prefix}[{index}]", depth + 1)
                if len(candidates) >= MAX_JSON_INTEGER_CANDIDATES:
                    break

    while cursor < len(text):
        object_start = text.find("{", cursor)
        array_start = text.find("[", cursor)
        starts = [start for start in (object_start, array_start) if start >= 0]
        if not starts:
            break
        index = min(starts)
        try:
            value, end = decoder.raw_decode(text, index)
        except (json.JSONDecodeError, RecursionError):
            # A partial root is retained by TcpJsonAssembler until its next
            # segment; never promote a nested object from that partial root.
            break
        if isinstance(value, Mapping) and priority_roots:
            for root in priority_roots:
                subtree = value.get(root)
                if isinstance(subtree, (Mapping, list)):
                    visit(subtree, root, 1)
        visit(value, "", 0, skip_root_keys=priority_roots)
        safe_end = end
        cursor = max(end, index + 1)
        if len(candidates) >= MAX_JSON_INTEGER_CANDIDATES:
            break
    return tuple(candidates), safe_end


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
    def __init__(
        self,
        max_stream_bytes: int = 2 * 1024 * 1024,
        *,
        integer_candidate_fields: Iterable[str] = (),
        integer_candidate_priority_roots: Iterable[str] = (),
        server_transport: bool = False,
    ) -> None:
        if max_stream_bytes <= 0:
            raise ValueError("max_stream_bytes must be positive")
        if type(server_transport) is not bool:
            raise ValueError("server_transport must be boolean")
        candidate_fields = frozenset(integer_candidate_fields)
        if not candidate_fields <= JSON_INTEGER_CANDIDATE_FIELDS:
            raise ValueError("Unsupported JSON integer candidate field")
        candidate_priority_roots = frozenset(integer_candidate_priority_roots)
        if any(
            not isinstance(root, str)
            or not JSON_SHAPE_KEY.fullmatch(root)
            or any(term in root.lower() for term in JSON_SHAPE_SENSITIVE_TERMS)
            for root in candidate_priority_roots
        ):
            raise ValueError("Unsupported JSON integer candidate priority root")
        self.max_stream_bytes = max_stream_bytes
        self._server_transport = server_transport
        self._integer_candidate_fields = candidate_fields
        self._integer_candidate_priority_roots = candidate_priority_roots
        self._new_integer_candidates: tuple[tuple[str, str, int], ...] = ()
        self._segments: dict[TcpFlow, dict[int, bytes]] = {}
        self._consumed_until: dict[TcpFlow, int] = {}
        self._latest_json_shape: tuple[str, ...] = ()
        self._new_json_shape: tuple[str, ...] = ()

    @property
    def latest_json_shape(self) -> tuple[str, ...]:
        """Paths/types from the most recent complete relevant JSON object."""
        return self._latest_json_shape

    def take_new_json_shape(self) -> tuple[str, ...]:
        """Consumes paths/types parsed from the current TCP feed only."""
        shape = self._new_json_shape
        self._new_json_shape = ()
        return shape

    def reset(self) -> None:
        """Drops buffered TCP bytes after a complete state snapshot was consumed."""
        self._segments.clear()
        self._consumed_until.clear()
        self._latest_json_shape = ()
        self._new_json_shape = ()
        self._new_integer_candidates = ()

    def take_integer_candidates(self) -> tuple[tuple[str, str, int], ...]:
        """Consumes current-feed candidates; call only on a narrowly configured assembler."""
        candidates = self._new_integer_candidates
        self._new_integer_candidates = ()
        return candidates

    def add_record(self, record: TcpPayloadRecord) -> tuple[dict[str, Any], ...] | None:
        self._new_integer_candidates = ()
        self._new_json_shape = ()
        if not record.payload:
            return None
        consumed_until = self._consumed_until.get(record.flow)
        if consumed_until is not None:
            record_end = record.sequence + len(record.payload)
            if record_end <= consumed_until:
                return None
            if record.sequence < consumed_until:
                trim = consumed_until - record.sequence
                record = TcpPayloadRecord(
                    record.frame_number,
                    record.timestamp,
                    record.flow,
                    consumed_until,
                    record.payload[trim:],
                )
        segments = self._segments.setdefault(record.flow, {})
        existing = segments.get(record.sequence)
        if existing is None or len(record.payload) > len(existing):
            segments[record.sequence] = record.payload
        chunks = self._assemble_chunks_with_offsets(segments)
        if sum(len(chunk) for _start, chunk in chunks) > self.max_stream_bytes:
            raise ValueError("TCP stream exceeds the configured memory limit")
        latest: tuple[dict[str, Any], ...] | None = None
        consumed_end: int | None = None
        integer_candidates: list[tuple[str, str, int]] = []
        for start_sequence, chunk in chunks:
            if self._server_transport:
                inputs, transport_end = _server_transport_json_bodies(chunk)
                if transport_end is not None:
                    absolute_end = start_sequence + transport_end
                    consumed_end = max(consumed_end or absolute_end, absolute_end)
            else:
                inputs = (chunk,)
            for body in inputs:
                shape, json_end = _extract_json_shape_and_end(body)
                if shape:
                    self._latest_json_shape = shape
                    self._new_json_shape = shape
                if json_end is not None and not self._server_transport:
                    absolute_end = start_sequence + json_end
                    consumed_end = max(consumed_end or absolute_end, absolute_end)
                if self._integer_candidate_fields:
                    candidates, candidate_end = _extract_json_integer_candidates_and_end(
                        body,
                        fields=self._integer_candidate_fields,
                        priority_roots=self._integer_candidate_priority_roots,
                    )
                    integer_candidates.extend(candidates)
                    if candidate_end is not None and not self._server_transport:
                        absolute_end = start_sequence + candidate_end
                        consumed_end = max(consumed_end or absolute_end, absolute_end)
                cards, end = _extract_cards_from_stream_with_end(body)
                if cards is not None:
                    latest = cards
                    if not self._server_transport:
                        cards_end = start_sequence + int(end)
                        consumed_end = max(consumed_end or cards_end, cards_end)
        if consumed_end is not None:
            self._discard_before(record.flow, consumed_end)
        if self._server_transport and self._integer_candidate_priority_roots:
            # Several complete envelopes may share one TCP record. Reserve
            # the bounded candidate budget for ACK fields across all bodies,
            # rather than filling it with IDs from an earlier snapshot.
            def candidate_priority(item: tuple[str, str, int]) -> int:
                path = item[0]
                return int(not any(
                    path.startswith(root + ".") or ("." + root + ".") in path
                    for root in self._integer_candidate_priority_roots
                ))
            integer_candidates.sort(key=candidate_priority)
        self._new_integer_candidates = tuple(integer_candidates[:MAX_JSON_INTEGER_CANDIDATES])
        return latest

    def _discard_before(self, flow: TcpFlow, sequence: int) -> None:
        segments = self._segments.get(flow)
        if not segments:
            self._consumed_until[flow] = sequence
            return
        trimmed: dict[int, bytes] = {}
        for start, payload in segments.items():
            end = start + len(payload)
            if end <= sequence:
                continue
            if start < sequence:
                payload = payload[sequence - start:]
                start = sequence
            existing = trimmed.get(start)
            if existing is None or len(payload) > len(existing):
                trimmed[start] = payload
        self._segments[flow] = trimmed
        self._consumed_until[flow] = sequence

    @staticmethod
    def _assemble(segments: Mapping[int, bytes]) -> bytes:
        chunks = TcpJsonAssembler._assemble_chunks(segments)
        return chunks[0] if chunks else b""

    @staticmethod
    def _assemble_chunks(segments: Mapping[int, bytes]) -> tuple[bytes, ...]:
        return tuple(chunk for _start, chunk in TcpJsonAssembler._assemble_chunks_with_offsets(segments))

    @staticmethod
    def _assemble_chunks_with_offsets(segments: Mapping[int, bytes]) -> tuple[tuple[int, bytes], ...]:
        if not segments:
            return ()
        chunks: list[tuple[int, bytes]] = []
        result = bytearray()
        start_sequence: int | None = None
        cursor: int | None = None
        for sequence, payload in sorted(segments.items()):
            if cursor is None:
                start_sequence = sequence
                result.extend(payload)
                cursor = sequence + len(payload)
                continue
            if sequence > cursor:
                chunks.append((int(start_sequence), bytes(result)))
                result = bytearray(payload)
                start_sequence = sequence
                cursor = sequence + len(payload)
                continue
            overlap = max(0, cursor - sequence)
            if overlap < len(payload):
                result.extend(payload[overlap:])
                cursor += len(payload) - overlap
        chunks.append((int(start_sequence), bytes(result)))
        return tuple(chunks)
