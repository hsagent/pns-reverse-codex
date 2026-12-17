"""Source-only разбор полных снимков Block Stacker поверх существующего TCP-фреймера."""

from __future__ import annotations

from collections.abc import Mapping
from typing import Any
import json
import re

from .block_stacker import BlockStackerSnapshot, SnapshotValidationError, _snapshot_candidates, normalize_snapshot
from .block_stacker_apk_rules import apk_level_goal
from .blockudoku_capture import (
    BlockudokuJsonAssembler,
    _FlowBuffer,
    _FrameLimitError,
    _JsonFrame,
    _MAX_FLOWS,
    _MAX_JSON_DEPTH,
    _MAX_OBJECTS,
    _MAX_OBJECT_BYTES,
    _MAX_SEGMENTS,
    _SEQ_MODULUS,
    _json_mapping,
    _nested_json,
)
from .traffic_json import TcpPayloadRecord


class _BlockStackerFrame(_JsonFrame):
    """Observed 47-byte binary header, before any JSON root has begun.

    The big-endian size at +4 counts bytes after +8; the size at +43
    counts the body alone. Their difference must be exactly 39 bytes.
    No header search is performed inside an active JSON object or array.
    """

    def _binary_span(self, payload: bytes | bytearray, position: int) -> tuple[int, int] | None:
        if payload[position] < 128:
            return None
        if len(payload) < position + 2:
            return position + 2, position + 2
        if payload[position + 1] not in b" \t\r\n":
            return None
        if len(payload) < position + 8:
            return position + 8, position + 8
        following = int.from_bytes(payload[position + 4:position + 8], "big")
        if following < 39:
            return None
        body_start = position + 47
        if len(payload) < body_start:
            return body_start, max(body_start, position + 8 + following)
        body_size = int.from_bytes(payload[position + 43:body_start], "big")
        if following != body_size + 39:
            raise _FrameLimitError("Inconsistent transport lengths", "frame_invalid")
        if body_size > _MAX_OBJECT_BYTES:
            raise _FrameLimitError("JSON frame exceeds the object limit")
        return body_start, body_start + body_size


class BlockStackerJsonAssembler(BlockudokuJsonAssembler):
    """Использует только TCP-фреймер родителя, без Tetromino-событий и истории поля."""

    ERROR_FIELDS = ("fields", "cards", "cells", "score", "waits", "refreshs", "lock_cells", "lock_cards")

    def _new_frame(self) -> _JsonFrame:
        return _BlockStackerFrame(validate_root_start=True)

    def __init__(self, *args: Any, **kwargs: Any) -> None:
        super().__init__(*args, **kwargs)
        self._rejected_envelopes = 0
        self._invalid_snapshots = 0
        self._snapshot_errors = dict.fromkeys(self.ERROR_FIELDS, 0)

    def reset(self) -> None:
        super().reset()
        self._rejected_envelopes = 0
        self._invalid_snapshots = 0
        self._snapshot_errors = dict.fromkeys(self.ERROR_FIELDS, 0)

    @staticmethod
    def _is_game_envelope(value: Any) -> bool:
        """Для resync распознаёт только шесть ключей в разрешённых контейнерах hexa_sort."""
        if not isinstance(value, (Mapping, list)):
            return False
        root = {"result": value} if isinstance(value, list) else value
        try:
            return bool(_snapshot_candidates(root))
        except (ValueError, TypeError, UnicodeError, RecursionError):
            return False

    @property
    def statistics(self) -> dict[str, int]:
        """Расширяет безопасные счётчики родителя; его reset сбрасывает и эти значения."""
        return {
            **super().statistics,
            "stacker_snapshots": self._full_states,
            "rejected_snapshots": self._rejected_states,
            "rejected_envelopes": self._rejected_envelopes,
            "invalid_snapshots": self._invalid_snapshots,
            **{f"invalid_{key}": count for key, count in self._snapshot_errors.items()},
            "incomplete_frames": sum(flow.scanner.start is not None for flow in self._flows.values()),
            "json_depth": max((len(flow.scanner.closers) for flow in self._flows.values()), default=0),
            "json_string": int(any(flow.scanner.quoted for flow in self._flows.values())),
        }

    def feed_record(self, record: TcpPayloadRecord) -> tuple[BlockStackerSnapshot, ...]:
        """Возвращает все новые полные серверные снимки в порядке JSON/TCP, без дельт."""
        if record.flow.source_port != 8013:
            return ()
        snapshots: list[BlockStackerSnapshot] = []
        for envelope in self._feed_envelopes(record):
            try:
                candidates = _snapshot_candidates(envelope)
            except (ValueError, TypeError, UnicodeError, RecursionError):
                self._rejected_states += 1
                self._rejected_envelopes += 1
                continue
            for candidate in candidates:
                try:
                    snapshot = normalize_snapshot(candidate)
                except (ValueError, TypeError, UnicodeError, RecursionError) as exc:
                    self._rejected_states += 1
                    self._invalid_snapshots += 1
                    if isinstance(exc, SnapshotValidationError) and exc.field in self._snapshot_errors:
                        self._snapshot_errors[exc.field] += 1
                    continue
                snapshots.append(snapshot)
        self._full_states += len(snapshots)
        self._game_events += len(snapshots)
        return tuple(snapshots)

    def add_record(self, record: TcpPayloadRecord) -> BlockStackerSnapshot | None:
        """Возвращает последний новый снимок либо None, не повторяя ранее выданный."""
        snapshots = self.feed_record(record)
        return snapshots[-1] if snapshots else None


_CLIENT_JSON_WHITESPACE = frozenset(b" \t\r\n")
_CLIENT_JSON_HEX_DIGITS = frozenset(b"0123456789abcdefABCDEF")
_CLIENT_JSON_ESCAPES = frozenset(b'"\\/bfnrtu')
_CLIENT_JSON_SUFFIX_DELIMITERS = frozenset(b'}]":,')


class _BlockStackerClientFrame(_JsonFrame):
    """Extracts bounded client JSON '{...}' objects across 16-byte/47-byte headers and heartbeats."""

    @staticmethod
    def scan_object(
        payload: bytes | bytearray,
        start: int,
    ) -> tuple[str, dict[str, Any] | None, int]:
        """Classifies candidate '{' at start as complete, incomplete, invalid, or suffix_boundary."""
        if start >= len(payload) or payload[start] != ord("{"):
            return ("invalid", None, start + 1)

        stack: list[int] = [ord("}")]
        mode = "OBJECT_START"
        after_string = ""
        escaped = False
        unicode_hex = 0
        utf8_remaining = 0
        utf8_min = 0x80
        utf8_max = 0xBF
        literal = b""
        literal_index = 0
        cursor = start + 1

        while cursor < len(payload):
            if cursor - start >= _MAX_OBJECT_BYTES:
                raise _FrameLimitError("JSON frame exceeds the object limit")
            byte = payload[cursor]

            if mode == "STRING":
                if unicode_hex > 0:
                    if byte not in _CLIENT_JSON_HEX_DIGITS:
                        return ("invalid", None, start + 1)
                    unicode_hex -= 1
                    cursor += 1
                    continue
                if escaped:
                    if byte not in _CLIENT_JSON_ESCAPES:
                        return ("invalid", None, start + 1)
                    escaped = False
                    if byte == ord("u"):
                        unicode_hex = 4
                    cursor += 1
                    continue
                if utf8_remaining > 0:
                    if not (utf8_min <= byte <= utf8_max):
                        return ("invalid", None, start + 1)
                    utf8_remaining -= 1
                    utf8_min = 0x80
                    utf8_max = 0xBF
                    cursor += 1
                    continue
                if byte < 0x20:
                    return ("invalid", None, start + 1)
                if byte == ord('"'):
                    mode = after_string
                    cursor += 1
                    continue
                if byte == ord("\\"):
                    escaped = True
                    cursor += 1
                    continue
                if byte < 0x80:
                    cursor += 1
                    continue
                if 0xC2 <= byte <= 0xDF:
                    utf8_remaining = 1
                    utf8_min, utf8_max = 0x80, 0xBF
                elif byte == 0xE0:
                    utf8_remaining = 2
                    utf8_min, utf8_max = 0xA0, 0xBF
                elif 0xE1 <= byte <= 0xEC or 0xEE <= byte <= 0xEF:
                    utf8_remaining = 2
                    utf8_min, utf8_max = 0x80, 0xBF
                elif byte == 0xED:
                    utf8_remaining = 2
                    utf8_min, utf8_max = 0x80, 0x9F
                elif byte == 0xF0:
                    utf8_remaining = 3
                    utf8_min, utf8_max = 0x90, 0xBF
                elif 0xF1 <= byte <= 0xF3:
                    utf8_remaining = 3
                    utf8_min, utf8_max = 0x80, 0xBF
                elif byte == 0xF4:
                    utf8_remaining = 3
                    utf8_min, utf8_max = 0x80, 0x8F
                else:
                    return ("invalid", None, start + 1)
                cursor += 1
                continue

            if mode == "LITERAL":
                if byte != literal[literal_index]:
                    return ("invalid", None, start + 1)
                literal_index += 1
                cursor += 1
                if literal_index == len(literal):
                    mode = "AFTER_VALUE"
                continue

            if mode == "NUM_MINUS":
                if byte == ord("0"):
                    mode = "NUM_ZERO"
                    cursor += 1
                    continue
                if ord("1") <= byte <= ord("9"):
                    mode = "NUM_INT"
                    cursor += 1
                    continue
                return ("invalid", None, start + 1)

            if mode == "NUM_ZERO":
                if byte == ord("."):
                    mode = "NUM_FRAC_START"
                    cursor += 1
                    continue
                if byte in (ord("e"), ord("E")):
                    mode = "NUM_EXP_SIGN"
                    cursor += 1
                    continue
                if ord("0") <= byte <= ord("9"):
                    return ("invalid", None, start + 1)
                mode = "AFTER_VALUE"
                continue

            if mode == "NUM_INT":
                if ord("0") <= byte <= ord("9"):
                    cursor += 1
                    continue
                if byte == ord("."):
                    mode = "NUM_FRAC_START"
                    cursor += 1
                    continue
                if byte in (ord("e"), ord("E")):
                    mode = "NUM_EXP_SIGN"
                    cursor += 1
                    continue
                mode = "AFTER_VALUE"
                continue

            if mode == "NUM_FRAC_START":
                if ord("0") <= byte <= ord("9"):
                    mode = "NUM_FRAC"
                    cursor += 1
                    continue
                return ("invalid", None, start + 1)

            if mode == "NUM_FRAC":
                if ord("0") <= byte <= ord("9"):
                    cursor += 1
                    continue
                if byte in (ord("e"), ord("E")):
                    mode = "NUM_EXP_SIGN"
                    cursor += 1
                    continue
                mode = "AFTER_VALUE"
                continue

            if mode == "NUM_EXP_SIGN":
                if byte in (ord("+"), ord("-")):
                    mode = "NUM_EXP_START"
                    cursor += 1
                    continue
                if ord("0") <= byte <= ord("9"):
                    mode = "NUM_EXP"
                    cursor += 1
                    continue
                return ("invalid", None, start + 1)

            if mode == "NUM_EXP_START":
                if ord("0") <= byte <= ord("9"):
                    mode = "NUM_EXP"
                    cursor += 1
                    continue
                return ("invalid", None, start + 1)

            if mode == "NUM_EXP":
                if ord("0") <= byte <= ord("9"):
                    cursor += 1
                    continue
                mode = "AFTER_VALUE"
                continue

            if byte in _CLIENT_JSON_WHITESPACE:
                cursor += 1
                continue

            if mode == "OBJECT_START":
                if byte == ord("}"):
                    stack.pop()
                    cursor += 1
                    if not stack:
                        break
                    mode = "AFTER_VALUE"
                    continue
                if byte == ord('"'):
                    mode = "STRING"
                    after_string = "OBJECT_COLON"
                    cursor += 1
                    continue
                return ("invalid", None, start + 1)

            if mode == "OBJECT_KEY":
                if byte == ord('"'):
                    mode = "STRING"
                    after_string = "OBJECT_COLON"
                    cursor += 1
                    continue
                return ("invalid", None, start + 1)

            if mode == "OBJECT_COLON":
                if byte == ord(":"):
                    mode = "VALUE"
                    cursor += 1
                    continue
                return ("invalid", None, start + 1)

            if mode == "ARRAY_START":
                if byte == ord("]"):
                    stack.pop()
                    cursor += 1
                    mode = "AFTER_VALUE"
                    continue
                mode = "VALUE"
                continue

            if mode == "VALUE":
                if byte == ord('"'):
                    mode = "STRING"
                    after_string = "AFTER_VALUE"
                    cursor += 1
                    continue
                if byte == ord("{"):
                    stack.append(ord("}"))
                    if len(stack) > _MAX_JSON_DEPTH:
                        raise _FrameLimitError("JSON frame exceeds the nesting limit")
                    mode = "OBJECT_START"
                    cursor += 1
                    continue
                if byte == ord("["):
                    stack.append(ord("]"))
                    if len(stack) > _MAX_JSON_DEPTH:
                        raise _FrameLimitError("JSON frame exceeds the nesting limit")
                    mode = "ARRAY_START"
                    cursor += 1
                    continue
                if byte == ord("t"):
                    mode = "LITERAL"
                    literal = b"rue"
                    literal_index = 0
                    cursor += 1
                    continue
                if byte == ord("f"):
                    mode = "LITERAL"
                    literal = b"alse"
                    literal_index = 0
                    cursor += 1
                    continue
                if byte == ord("n"):
                    mode = "LITERAL"
                    literal = b"ull"
                    literal_index = 0
                    cursor += 1
                    continue
                if byte == ord("-"):
                    mode = "NUM_MINUS"
                    cursor += 1
                    continue
                if byte == ord("0"):
                    mode = "NUM_ZERO"
                    cursor += 1
                    continue
                if ord("1") <= byte <= ord("9"):
                    mode = "NUM_INT"
                    cursor += 1
                    continue
                return ("invalid", None, start + 1)

            if mode == "AFTER_VALUE":
                closer = stack[-1]
                if byte == closer:
                    stack.pop()
                    cursor += 1
                    if not stack:
                        break
                    continue
                if byte == ord(","):
                    mode = "OBJECT_KEY" if closer == ord("}") else "VALUE"
                    cursor += 1
                    continue
                return ("invalid", None, start + 1)

        if stack:
            if len(payload) - start > _MAX_OBJECT_BYTES:
                raise _FrameLimitError("JSON frame exceeds the object limit")
            return ("incomplete", None, start)

        end = cursor
        following = end
        while following < len(payload) and payload[following] in _CLIENT_JSON_WHITESPACE:
            following += 1
        if following < len(payload) and payload[following] in _CLIENT_JSON_SUFFIX_DELIMITERS:
            if start == 0:
                return ("suffix_boundary", None, start)
            return ("invalid", None, start + 1)

        raw_object = bytes(payload[start:end])
        try:
            value = json.loads(raw_object.decode("utf-8"), object_pairs_hook=_json_mapping)
            if b"\\u" in raw_object or b"\\U" in raw_object:
                json.dumps(value, ensure_ascii=False).encode("utf-8")
        except _FrameLimitError:
            raise
        except (json.JSONDecodeError, ValueError, UnicodeError, RecursionError):
            return ("invalid", None, start + 1)
        if not isinstance(value, dict):
            return ("invalid", None, start + 1)
        return ("complete", value, end)

    def next_action(
        self,
        payload: bytes | bytearray,
        *,
        anchored: bool,
    ) -> tuple[str, dict[str, Any] | None, int]:
        effective_anchored = anchored or (bool(payload) and payload[0] >= 128)
        cursor = 0
        while cursor < len(payload):
            pos = payload.find(b"{", cursor)
            if pos < 0:
                if effective_anchored:
                    return ("discard", None, len(payload))
                if len(payload) > _MAX_OBJECT_BYTES:
                    raise _FrameLimitError("JSON frame exceeds the object limit")
                return ("wait", None, 0)
            status, value, end = self.scan_object(payload, pos)
            if status == "complete":
                return ("complete", value, end)
            if status == "incomplete":
                if effective_anchored:
                    return ("incomplete", None, pos)
                if len(payload) > _MAX_OBJECT_BYTES:
                    raise _FrameLimitError("JSON frame exceeds the object limit")
                return ("incomplete", None, 0)
            if status == "suffix_boundary":
                if not effective_anchored and pos == 0:
                    return ("wait_prefix", None, 0)
                cursor = pos + 1
                continue
            cursor = pos + 1
        if effective_anchored:
            return ("discard", None, len(payload))
        if len(payload) > _MAX_OBJECT_BYTES:
            raise _FrameLimitError("JSON frame exceeds the object limit")
        return ("wait", None, 0)


class _BlockStackerClientAssembler(BlockudokuJsonAssembler):
    """TCP-reassembled client JSON '{...}' extractor for :8013 outbound traffic."""

    def _new_frame(self) -> _JsonFrame:
        return _BlockStackerClientFrame(validate_root_start=True)

    @staticmethod
    def _is_game_envelope(value: Any) -> bool:
        return (
            isinstance(value, Mapping)
            and type(value.get("cardId")) is int
            and type(value.get("cellId")) is int
        )

    @staticmethod
    def _starts_with_transport_frame(payload: bytes | bytearray) -> bool:
        if len(payload) < 47 or payload[0] < 128 or payload[1] not in b" \t\r\n":
            return False
        following = int.from_bytes(payload[4:8], "big")
        body_size = int.from_bytes(payload[43:47], "big")
        frame_end = 47 + body_size
        if (
            body_size < 0
            or body_size > _MAX_OBJECT_BYTES
            or following not in (body_size + 39, body_size + 40)
            or len(payload) < frame_end
        ):
            return False
        if body_size == 0:
            return True
        body = bytes(payload[47:frame_end]).strip(b" \t\r\n")
        if not body.startswith(b"{"):
            return False
        try:
            status, _value, end = _BlockStackerClientFrame.scan_object(body, 0)
        except _FrameLimitError:
            return False
        return status == "complete" and not body[end:].strip(b" \t\r\n")

    @classmethod
    def _can_resync_client_gap(cls, payload: bytes | bytearray) -> bool:
        if len(payload) < 2 or payload[:2] != b"\xfe ":
            return False
        if len(payload) >= 29 and bytes(payload[16:29]).isdigit():
            return True
        if cls._starts_with_transport_frame(payload):
            return True
        scanner = _BlockStackerClientFrame(validate_root_start=True)
        try:
            action, _value, _count = scanner.next_action(payload, anchored=True)
        except _FrameLimitError:
            return False
        if action == "complete":
            return True
        if len(payload) >= 18 and payload[16:18] == b'{"' and action == "incomplete":
            return True
        return False

    def _feed_envelopes(self, record: TcpPayloadRecord) -> tuple[dict[str, Any], ...]:
        if not record.payload:
            return ()
        if (
            not isinstance(record.payload, bytes)
            or len(record.payload) > self._flow_limit
            or type(record.sequence) is not int
            or not 0 <= record.sequence < _SEQ_MODULUS
        ):
            flow = self._flows.get(record.flow)
            if flow is None and len(self._flows) < _MAX_FLOWS:
                flow = self._flows[record.flow] = _FlowBuffer(scanner=self._new_frame())
            if flow is not None and not flow.blocked:
                self._block(flow)
            return ()

        flow = self._flows.get(record.flow)
        if flow is not None and flow.blocked and self._can_resync_client_gap(record.payload):
            del self._flows[record.flow]
            flow = None
        if flow is None:
            if len(self._flows) >= _MAX_FLOWS:
                return ()
            flow = self._flows[record.flow] = _FlowBuffer(scanner=self._new_frame())
        if flow.blocked:
            return ()

        sequence = record.sequence
        if flow.reference is not None:
            sequence = flow.reference + (
                (sequence - flow.reference + _SEQ_MODULUS // 2) % _SEQ_MODULUS
                - _SEQ_MODULUS // 2
            )
        payload = record.payload
        end = sequence + len(payload)
        if flow.consumed is not None:
            if end <= flow.consumed:
                return ()
            if sequence < flow.consumed:
                payload = payload[flow.consumed - sequence:]
                sequence = flow.consumed
            elif not flow.segments and sequence > flow.consumed and self._can_resync_client_gap(payload):
                self._resync_events += 1
                flow.consumed = sequence

        first = min([sequence, *flow.segments])
        last = max([end, *(seg_start + len(chunk) for seg_start, chunk in flow.segments.items())])
        if flow.consumed is not None:
            first = min(first, flow.consumed)
        if last - first > self._flow_limit:
            self._block(flow)
            return ()

        joined: list[tuple[int, bytearray]] = []
        added_bytes = len(payload)
        for seg_start, chunk in sorted(flow.segments.items()):
            chunk_end = seg_start + len(chunk)
            left, right = max(seg_start, sequence), min(chunk_end, end)
            if left < right:
                if chunk[left - seg_start:right - seg_start] != payload[left - sequence:right - sequence]:
                    self._block(flow, "overlap_conflict")
                    return ()
                added_bytes -= right - left
            if seg_start <= end and chunk_end >= sequence:
                joined.append((seg_start, chunk))
        flow_bytes = sum(len(chunk) for chunk in flow.segments.values())
        if (
            flow_bytes + added_bytes > self._flow_limit
            or self._buffered_bytes + added_bytes > self.max_stream_bytes
            or len(flow.segments) - len(joined) + 1 > _MAX_SEGMENTS
        ):
            self._block(flow)
            return ()

        merged_start = min([sequence, *(position for position, _ in joined)])
        merged_end = max([end, *(position + len(chunk) for position, chunk in joined)])
        merged = bytearray(merged_end - merged_start)
        for position, chunk in joined:
            merged[position - merged_start:position - merged_start + len(chunk)] = chunk
            del flow.segments[position]
        merged[sequence - merged_start:end - merged_start] = payload
        flow.segments[merged_start] = merged
        self._buffered_bytes += added_bytes
        flow.reference = end if flow.reference is None else max(flow.reference, end)

        envelopes: list[dict[str, Any]] = []
        scanner = _BlockStackerClientFrame(validate_root_start=True)
        for _ in range(_MAX_OBJECTS):
            if not flow.segments:
                break
            start = min(flow.segments)
            if flow.consumed is not None and start > flow.consumed:
                if not self._can_resync_client_gap(flow.segments[start]):
                    break
                self._resync_events += 1
                flow.consumed = start
                flow.scan_base = None
                flow.waiting_for_prefix = False
            if flow.scan_base != start:
                flow.scan_base = start
                flow.waiting_for_prefix = False
            if flow.waiting_for_prefix:
                break
            chunk = flow.segments[start]
            try:
                action, value, count = scanner.next_action(
                    chunk,
                    anchored=flow.consumed is not None,
                )
            except _FrameLimitError as exc:
                self._block(flow, exc.reason)
                return ()
            if action == "wait_prefix":
                flow.waiting_for_prefix = True
                break
            if action == "wait":
                break
            if count > 0:
                del flow.segments[start]
                if count < len(chunk):
                    flow.segments[start + count] = chunk[count:]
                self._buffered_bytes -= count
                flow.consumed = start + count
                flow.scan_base = None
                flow.waiting_for_prefix = False
            if action == "complete":
                if isinstance(value, dict):
                    envelopes.append(value)
                    self._decoded_frames += 1
                continue
            break
        else:
            if flow.segments:
                self._block(flow)
                return ()
        return tuple(envelopes)


_PROTOCOL_SENSITIVE_MARKERS = (
    "token", "auth", "session", "cookie", "password", "secret", "uid", "user",
    "credential", "api_key", "apikey", "private_key", "holder", "account", "onlyid",
)
_PROTOCOL_CONTAINERS = frozenset({
    "result", "content", "payload", "data", "event", "request", "response", "body", "message",
    "command", "commands", "params", "arguments", "refreshs", "cards", "waits", "passdto", "minigamedto",
})
_PROTOCOL_KEY = re.compile(r"[A-Za-z_][A-Za-z0-9_]{0,63}\Z")
_PROTOCOL_PATHS = 64
_PROTOCOL_SHAPES = 32


def _protocol_type(value: Any) -> str:
    if value is None:
        return "null"
    if type(value) is bool:
        return "boolean"
    if type(value) is int:
        return "integer"
    if type(value) is float:
        return "number"
    if isinstance(value, str):
        return "string"
    if isinstance(value, Mapping):
        return "object"
    if isinstance(value, list):
        return "array"
    return "other"


def _protocol_key(key: Any) -> str | None:
    if not isinstance(key, str) or not _PROTOCOL_KEY.fullmatch(key):
        return None
    lowered = key.lower()
    if any(marker in lowered for marker in _PROTOCOL_SENSITIVE_MARKERS):
        return None
    return key


def _protocol_shape(envelope: Mapping[str, Any]) -> dict[str, Any]:
    """Выход: только безопасные имена полей и типы, без значений из игрового трафика."""
    pending: list[tuple[str, Any, int]] = [("root", envelope, 0)]
    paths: list[dict[str, Any]] = []
    visited = 0
    decoded_bytes = 0
    while pending and len(paths) < _PROTOCOL_PATHS and visited < _PROTOCOL_PATHS * 4:
        path, value, depth = pending.pop()
        visited += 1
        if isinstance(value, str):
            if len(value) > _MAX_OBJECT_BYTES:
                continue
            decoded_bytes += len(value.encode("utf-8"))
            if decoded_bytes > _MAX_OBJECT_BYTES:
                break
            nested = _nested_json(value)
            if nested is not None:
                pending.append((path, nested, depth + 1))
            continue
        if isinstance(value, Mapping):
            fields: list[tuple[str, Any]] = []
            raw_fields = list(value.items())[:128]
            for key, item in raw_fields:
                safe_key = _protocol_key(key)
                if safe_key is None:
                    continue
                fields.append((safe_key, item))
            paths.append({
                "path": path,
                "container_type": "object",
                "field_count": min(len(value), 128),
                "omitted_key_count": max(0, len(raw_fields) - len(fields)),
                "keys": sorted(key for key, _item in fields),
                "types": {key: _protocol_type(item) for key, item in sorted(fields)},
            })
            if depth < 6:
                for key, item in reversed(fields):
                    if key.lower() in _PROTOCOL_CONTAINERS and isinstance(item, (Mapping, list, str)):
                        pending.append((f"{path}/{key}", item, depth + 1))
        elif isinstance(value, list) and depth < 6:
            item_types: dict[str, int] = {}
            for item in value[:8]:
                item_type = _protocol_type(item)
                item_types[item_type] = item_types.get(item_type, 0) + 1
            paths.append({
                "path": path,
                "container_type": "array",
                "item_count": min(len(value), 128),
                "sample_item_types": item_types,
                "keys": [],
                "types": {},
            })
            for item in reversed(value[:8]):
                if isinstance(item, (Mapping, list, str)):
                    pending.append((f"{path}[]", item, depth + 1))
    return {"paths": paths}


class BlockStackerProtocolInspector:
    """Инспектирует обе стороны exact-flow с независимыми правилами фрейминга."""

    def __init__(self) -> None:
        self._server = BlockStackerJsonAssembler()
        # Request framing shares the observed body boundary, but not the
        # redundant length relationship recovered from server DTOs.
        self._client = _BlockStackerClientAssembler()
        self._seen_shapes: set[str] = set()
        self._shapes: list[dict[str, Any]] = []
        self._events: list[dict[str, Any]] = []

    def reset(self) -> None:
        self._server.reset()
        self._client.reset()
        self._seen_shapes.clear()
        self._shapes.clear()
        self._events.clear()

    @property
    def statistics(self) -> dict[str, int]:
        """Выход: только bounded числовые счётчики отдельно для двух направлений."""
        server = self._server.statistics
        client = self._client.statistics
        return {
            "json_frames": server["json_frames"] + client["json_frames"],
            "blocked_flows": server["blocked_flows"] + client["blocked_flows"],
            "server_json_frames": server["json_frames"],
            "server_blocked_flows": server["blocked_flows"],
            "client_json_frames": client["json_frames"],
            "client_blocked_flows": client["blocked_flows"],
        }

    @property
    def protocol_shapes(self) -> tuple[dict[str, Any], ...]:
        """Выход: не более32 уникальных схем; значения JSON никогда не возвращаются."""
        return tuple(self._shapes)

    def drain_events(self) -> tuple[dict[str, Any], ...]:
        """Выход: только typed placement/reply values для обработки в памяти UI."""
        events = tuple(self._events)
        self._events.clear()
        return events

    @staticmethod
    def _refresh_groups(value: Any) -> tuple[tuple[dict[str, Any], ...], ...] | None:
        """Копирует только проверенные DTO новых буферных групп в память UI."""
        if not isinstance(value, list) or len(value) > 32:
            return None

        def card(raw: Any) -> dict[str, Any] | None:
            if not isinstance(raw, Mapping) or not {"id", "cellId", "layers"} <= raw.keys():
                return None
            card_id, cell_id, layers = raw["id"], raw["cellId"], raw["layers"]
            if (type(card_id) is not int or not -(1 << 63) <= card_id < (1 << 63)
                    or type(cell_id) is not int or not 0 <= cell_id <= 35
                    or not isinstance(layers, list) or len(layers) > 64 or not layers):
                return None
            safe_layers: list[dict[str, int]] = []
            for layer in layers:
                if (not isinstance(layer, Mapping) or not {"colour", "count"} <= layer.keys()
                        or type(layer["colour"]) is not int or not 0 <= layer["colour"] <= 8
                        or type(layer["count"]) is not int or not 0 <= layer["count"] <= (1 << 31) - 1):
                    return None
                safe_layers.append({"colour": layer["colour"], "count": layer["count"]})
            return {"id": card_id, "cellId": cell_id, "layers": safe_layers}

        if not value:
            return ()
        if all(isinstance(item, Mapping) for item in value):
            group = tuple(item for item in (card(raw) for raw in value) if item is not None)
            return (group,) if len(group) == len(value) else None
        if not all(isinstance(item, list) for item in value):
            return None
        groups: list[tuple[dict[str, Any], ...]] = []
        for raw_group in value:
            if len(raw_group) > 64:
                return None
            group = tuple(item for item in (card(raw) for raw in raw_group) if item is not None)
            if len(group) != len(raw_group):
                return None
            groups.append(group)
        return tuple(groups)

    @staticmethod
    def _merge_waves(value: Any) -> tuple[tuple[tuple[int, int], ...], ...] | None:
        """Извлекает только проверенные пары клеток 1..35 из wire-строки merges."""
        if not isinstance(value, str) or len(value) > 4096 or not value.isascii():
            return None
        if not value:
            return ()
        raw_waves = value.split("#")
        if len(raw_waves) > 64:
            return None
        waves: list[tuple[tuple[int, int], ...]] = []
        total_pairs = 0
        for raw_wave in raw_waves:
            if not raw_wave:
                waves.append(())
                continue
            raw_pairs = raw_wave.split("|")
            if len(raw_pairs) > 64:
                return None
            pairs: list[tuple[int, int]] = []
            for raw_pair in raw_pairs:
                parts = raw_pair.split("_")
                if len(parts) != 2:
                    return None
                src_text, dst_text = parts
                if (
                    not src_text or not dst_text
                    or len(src_text) > 2 or len(dst_text) > 2
                    or src_text.startswith("0") or dst_text.startswith("0")
                    or not src_text.isdecimal() or not dst_text.isdecimal()
                ):
                    return None
                src, dst = int(src_text), int(dst_text)
                if not 1 <= src <= 35 or not 1 <= dst <= 35 or src == dst:
                    return None
                pairs.append((src, dst))
                total_pairs += 1
                if total_pairs > 256:
                    return None
            waves.append(tuple(pairs))
        return tuple(waves)

    @staticmethod
    def _placement_event(envelope: Mapping[str, Any], direction: str) -> dict[str, Any] | None:
        """Извлекает минимальные значения хода, не возвращая остальные JSON-поля."""
        if direction == "client_to_server":
            card_id = envelope.get("cardId")
            cell_id = envelope.get("cellId")
            merges = envelope.get("merges")
            # ``merges`` is an optional client-side hint.  It is absent/null
            # for some legal placements (notably a placement that differs
            # from the solver hint), while cardId/cellId still identify the
            # actual move.  Keep validating it when present, but never make
            # correlation depend on that optional field.
            merges_valid = (
                merges is None
                or (isinstance(merges, str) and len(merges) <= 64 * 1024)
                or (isinstance(merges, (list, dict)) and len(merges) <= 4096)
            )
            if (type(card_id) is int and -(1 << 63) <= card_id < (1 << 63)
                    and type(cell_id) is int and 1 <= cell_id <= 35
                    and merges_valid):
                request_event: dict[str, Any] = {
                    "kind": "placement_request",
                    "card_id": card_id,
                    "cell_id": cell_id,
                }
                merge_waves = BlockStackerProtocolInspector._merge_waves(merges)
                if merge_waves is not None:
                    request_event["merge_waves"] = merge_waves
                return request_event
            return None
        if not {"bizResult", "content", "pass", "result", "score", "type"} <= envelope.keys():
            return None
        biz_result = envelope["bizResult"]
        if (type(envelope["pass"]) is not bool or type(envelope["score"]) is not int
                or type(envelope["result"]) is not int or type(envelope["type"]) is not int
                or type(envelope["content"]) is not int
                or not (biz_result is None or isinstance(biz_result, Mapping))):
            return None
        event = {
            "kind": "placement_ack",
            # Keep the protocol's boolean separate from per-placement acceptance.
            "pass_state": envelope["pass"],
            "score": envelope["score"],
            "result": envelope["result"],
            "type": envelope["type"],
        }
        refresh_groups = BlockStackerProtocolInspector._refresh_groups(envelope.get("refreshs"))
        if refresh_groups is not None:
            event["refresh_groups"] = refresh_groups
        return event

    @staticmethod
    def _level_goal_events(envelope: Mapping[str, Any]) -> tuple[dict[str, int | str], ...]:
        """Извлекает подтверждённую цель уровня CardMasterPass по passId полного снимка."""
        try:
            candidates = _snapshot_candidates(envelope)
        except (ValueError, TypeError, UnicodeError, RecursionError):
            return ()
        events: list[dict[str, int | str]] = []
        for candidate in candidates:
            raw_pass_id = candidate.get("passId")
            goal = apk_level_goal(raw_pass_id)
            if goal is not None:
                events.append({"kind": "level_goal", "pass_id": int(raw_pass_id), "goal": goal})
        return tuple(events)

    def inspect_record(self, record: TcpPayloadRecord) -> tuple[dict[str, Any], ...]:
        """Вход: одна сторона выбранного TCP-flow; выход: только новые схемы JSON."""
        if record.flow.source_port == 8013:
            direction, assembler = "server_to_client", self._server
        else:
            direction, assembler = "client_to_server", self._client
        discovered: list[dict[str, Any]] = []
        for envelope in assembler._feed_envelopes(record):
            event = self._placement_event(envelope, direction)
            if event is not None:
                if len(self._events) < 128:
                    self._events.append(event)
            elif direction == "server_to_client":
                for goal_event in self._level_goal_events(envelope):
                    if len(self._events) < 128:
                        self._events.append(goal_event)
            shape = _protocol_shape(envelope)
            fingerprint = json.dumps({"direction": direction, **shape}, sort_keys=True, ensure_ascii=True)
            if fingerprint in self._seen_shapes or len(self._shapes) >= _PROTOCOL_SHAPES:
                continue
            self._seen_shapes.add(fingerprint)
            self._shapes.append(shape)
            discovered.append(shape)
        return tuple(discovered)
