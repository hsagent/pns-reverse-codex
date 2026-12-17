from __future__ import annotations

import json
import hashlib
from copy import deepcopy
from collections import deque
from dataclasses import dataclass, field
from typing import Any, Iterable, Mapping

from .traffic_json import TcpFlow, TcpPayloadRecord, parse_tshark_payload_line


SHAPE_CATALOG_XY: dict[int, tuple[tuple[int, int], ...]] = {
    1: ((0, 0),),
    2: ((0, 0), (1, 0)),
    3: ((0, 0), (0, 1)),
    4: ((0, 0), (1, 1)),
    5: ((1, 0), (0, 1)),
    6: ((0, 0), (1, 0), (2, 0)),
    7: ((0, 0), (1, 0), (0, 1)),
    8: ((0, 0), (1, 0), (1, 1)),
    9: ((0, 1), (1, 1), (0, 0)),
    10: ((0, 0), (0, 1), (0, 2)),
    11: ((0, 0), (1, 1), (2, 2)),
    12: ((0, 1), (1, 1), (1, 0)),
    13: ((2, 0), (1, 1), (0, 2)),
    14: ((0, 0), (1, 0), (2, 0), (3, 0)),
    15: ((0, 0), (1, 0), (2, 0), (0, 1)),
    16: ((0, 0), (1, 0), (2, 0), (1, 1)),
    17: ((0, 0), (1, 0), (2, 0), (2, 1)),
    18: ((0, 0), (1, 0), (0, 1), (1, 1)),
    19: ((0, 0), (0, 1), (0, 2), (1, 0)),
    20: ((0, 0), (1, 0), (1, 1), (2, 1)),
    21: ((0, 0), (1, 0), (1, 1), (1, 2)),
    22: ((0, 0), (0, 1), (1, 1), (2, 1)),
    23: ((0, 0), (0, 1), (0, 2), (1, 1)),
    24: ((0, 0), (0, 1), (1, 1), (1, 2)),
    25: ((0, 0), (0, 1), (0, 2), (1, 2)),
    26: ((0, 0), (0, 1), (0, 2), (0, 3)),
    27: ((0, 0), (1, 1), (2, 2), (3, 3)),
    28: ((0, 1), (1, 1), (1, 0), (2, 0)),
    29: ((0, 1), (1, 1), (2, 1), (1, 0)),
    30: ((0, 1), (0, 2), (1, 1), (1, 0)),
    31: ((1, 0), (1, 1), (1, 2), (0, 1)),
    32: ((0, 2), (1, 2), (1, 1), (1, 0)),
    33: ((0, 1), (1, 1), (2, 1), (2, 0)),
    34: ((0, 3), (1, 2), (2, 1), (3, 0)),
    35: ((0, 0), (1, 0), (2, 0), (3, 0), (4, 0)),
    36: ((0, 0), (0, 1), (1, 0), (2, 0), (3, 0)),
    37: ((0, 0), (1, 0), (2, 0), (3, 0), (3, 1)),
    38: ((0, 0), (1, 0), (2, 0), (0, 1), (2, 1)),
    39: ((0, 0), (1, 0), (2, 0), (0, 1), (0, 2)),
    40: ((0, 0), (1, 0), (2, 0), (1, 1), (1, 2)),
    41: ((0, 0), (1, 0), (2, 0), (2, 1), (2, 2)),
    42: ((0, 0), (1, 0), (0, 1), (0, 2), (1, 2)),
    43: ((0, 0), (0, 1), (0, 2), (0, 3), (1, 0)),
    44: ((0, 0), (1, 0), (1, 1), (0, 2), (1, 2)),
    45: ((0, 0), (1, 0), (1, 1), (1, 2), (2, 2)),
    46: ((0, 0), (1, 0), (1, 1), (1, 2), (1, 3)),
    47: ((0, 0), (0, 1), (1, 1), (2, 0), (2, 1)),
    48: ((0, 1), (1, 1), (2, 1), (3, 1), (0, 0)),
    49: ((0, 0), (0, 1), (0, 2), (1, 1), (2, 1)),
    50: ((0, 0), (0, 1), (1, 1), (2, 1), (2, 2)),
    51: ((0, 0), (0, 1), (0, 2), (1, 2), (2, 2)),
    52: ((0, 0), (0, 1), (0, 2), (0, 3), (1, 3)),
    53: ((0, 0), (0, 1), (0, 2), (0, 3), (0, 4)),
    54: ((0, 2), (1, 0), (1, 1), (1, 2), (2, 0)),
    55: ((0, 1), (1, 1), (2, 1), (1, 0), (1, 2)),
    56: ((0, 2), (1, 2), (2, 2), (1, 1), (1, 0)),
    57: ((0, 3), (1, 3), (1, 2), (1, 1), (1, 0)),
    58: ((0, 1), (1, 1), (2, 1), (0, 2), (2, 0)),
    59: ((0, 1), (1, 1), (2, 1), (2, 0), (2, 2)),
    60: ((0, 2), (1, 2), (2, 2), (2, 1), (2, 0)),
    61: ((0, 1), (1, 1), (2, 1), (3, 1), (3, 0)),
    62: ((0, 0), (1, 0), (2, 0), (0, 1), (1, 1), (2, 1)),
    63: ((0, 0), (1, 0), (0, 1), (1, 1), (0, 2), (1, 2)),
    111: ((0, 0), (1, 0), (2, 0), (0, 1), (1, 1), (2, 1), (0, 2), (1, 2), (2, 2)),
}


def normalize_shape_id(shape_id: int) -> int:
    return shape_id - 900 if shape_id > 900 else shape_id


_MAX_STREAM_BYTES = 2 * 1024 * 1024
_MAX_FLOW_BYTES = 128 * 1024
_MAX_FLOWS = 16
_MAX_SEGMENTS = 64
_MAX_OBJECT_BYTES = 64 * 1024
_MAX_OBJECTS = 128
_MAX_PREFIX_BYTES = 4096
_MAX_JSON_DEPTH = 32
_MAX_CANDIDATES = 128
_MAX_EVENT_ARRAY_ITEMS = 32
_MAX_INTEGER = (1 << 31) - 1
_SEQ_MODULUS = 1 << 32


class _FrameLimitError(ValueError):
    def __init__(self, message: str, reason: str = "frame_limit") -> None:
        """Передаёт только внутренний код лимита, без данных сетевого сообщения."""
        super().__init__(message)
        self.reason = reason


class _FrameSyntaxError(ValueError):
    def __init__(self, reason: str) -> None:
        """Передаёт только безопасный код синтаксиса, без текста сетевого кадра."""
        super().__init__(reason)
        self.reason = reason


def _json_mapping(pairs: list[tuple[str, Any]]) -> dict[str, Any]:
    if len(pairs) > 128:
        raise _FrameLimitError("JSON object has too many fields")
    result: dict[str, Any] = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("JSON object has duplicate fields")
        result[key] = value
    return result


@dataclass(slots=True)
class _JsonFrame:
    cursor: int = 0
    start: int | None = None
    prefix_start: int = 0
    closers: list[int] = field(default_factory=list)
    quoted: bool = False
    escaped: bool = False
    validate_root_start: bool = False
    root_pending: bool = False

    def _binary_span(self, payload: bytes | bytearray, position: int) -> tuple[int, int] | None:
        """Optional transport policy: body start/end, or an unavailable header end."""
        return None

    def next_value(self, payload: bytes | bytearray) -> tuple[Any, int] | None:
        while self.cursor < len(payload):
            if self.start is None:
                span = self._binary_span(payload, self.cursor)
                if span is not None:
                    body_start, end = span
                    if body_start - self.prefix_start > _MAX_PREFIX_BYTES:
                        raise _FrameLimitError("JSON prefix exceeds the framing limit", "prefix_limit")
                    if end > len(payload):
                        return None
                    body = bytes(payload[body_start:end]).strip(b" \t\r\n")
                    # Recovery may inspect only bytes after this declared
                    # transport body, never a nested JSON candidate in it.
                    self.cursor = end
                    value = None
                    if body.startswith((b"{", b"[")):
                        frame = _JsonFrame(validate_root_start=self.validate_root_start).next_value(body)
                        if frame is None or body[frame[1]:].strip(b" \t\r\n"):
                            raise _FrameSyntaxError("transport_body")
                        value = frame[0]
                    self.cursor = end
                    self.prefix_start = end
                    return value, end
            byte = payload[self.cursor]
            self.cursor += 1
            if self.start is None:
                prefix_bytes = self.cursor - self.prefix_start - (1 if byte in b"{[" else 0)
                if prefix_bytes > _MAX_PREFIX_BYTES:
                    raise _FrameLimitError("JSON prefix exceeds the framing limit", "prefix_limit")
                if byte not in (ord("{"), ord("[")):
                    continue
                self.start = self.cursor - 1
                self.closers.append(ord("}") if byte == ord("{") else ord("]"))
                self.root_pending = self.validate_root_start
                continue

            if self.cursor - self.start > _MAX_OBJECT_BYTES:
                raise _FrameLimitError("JSON frame exceeds the object limit")
            if self.root_pending:
                if byte in b" \r\n\t":
                    continue
                allowed = b'"}' if payload[self.start] == ord("{") else b'{["-0123456789tfn]'
                self.root_pending = False
                if byte not in allowed:
                    # A binary header can contain '['/'{'. It is not a JSON
                    # root when its first token is impossible. Reconsider
                    # this byte as prefix; keep the original prefix budget.
                    self.start = None
                    self.closers.clear()
                    self.cursor -= 1
                    continue
            if self.quoted:
                if self.escaped:
                    self.escaped = False
                elif byte == ord("\\"):
                    self.escaped = True
                elif byte == ord('"'):
                    self.quoted = False
                continue
            if byte == ord('"'):
                self.quoted = True
            elif byte in (ord("{"), ord("[")):
                self.closers.append(ord("}") if byte == ord("{") else ord("]"))
                if len(self.closers) > _MAX_JSON_DEPTH:
                    raise _FrameLimitError("JSON frame exceeds the nesting limit")
            elif byte in (ord("}"), ord("]")):
                if byte != self.closers.pop():
                    raise _FrameSyntaxError("delimiter")
                if self.closers:
                    continue
                end = self.cursor
                following = end
                while following < len(payload) and payload[following] in b" \r\n\t":
                    following += 1
                if following < len(payload) and payload[following] in b'}]":,':
                    raise _FrameSyntaxError("boundary")
                # Never search inside an incomplete or malformed outer object.
                try:
                    value = json.loads(
                        bytes(payload[self.start:end]).decode("utf-8"),
                        object_pairs_hook=_json_mapping,
                    )
                except (json.JSONDecodeError, UnicodeError, RecursionError) as exc:
                    raise _FrameSyntaxError("json_decode") from exc
                self.start = None
                self.prefix_start = end
                return value, end
        return None


def extract_json_objects(payload: bytes) -> tuple[dict[str, Any], ...]:
    if len(payload) > _MAX_FLOW_BYTES:
        return ()
    scanner = _JsonFrame()
    objects: list[dict[str, Any]] = []
    for _ in range(_MAX_OBJECTS):
        try:
            frame = scanner.next_value(payload)
        except (ValueError, UnicodeError, RecursionError):
            break
        if frame is None:
            break
        value, _ = frame
        if isinstance(value, dict):
            objects.append(value)
    return tuple(objects)


def _nested_json(value: str) -> Any:
    if len(value) > _MAX_OBJECT_BYTES:
        return None
    payload = value.encode("utf-8")
    if len(payload) > _MAX_OBJECT_BYTES or not payload.lstrip().startswith((b"{", b"[")):
        return None
    try:
        frame = _JsonFrame().next_value(payload)
    except (ValueError, UnicodeError, RecursionError):
        return None
    if frame is None or payload[frame[1]:].strip():
        return None
    return frame[0]


def _candidate_payloads(value: Mapping[str, Any]) -> Iterable[Mapping[str, Any]]:
    """Вход: оболочка; выход: её игровые контейнеры в исходном порядке с лимитом обхода."""
    queue: deque[tuple[Any, int]] = deque([(value, 0)])
    seen = 0
    decoded_bytes = 0
    while queue and seen < _MAX_CANDIDATES:
        # Обход в глубину сохраняет порядок событий в result/content-массивах.
        current, depth = queue.pop()
        seen += 1
        if isinstance(current, Mapping):
            yield current
            if depth >= 4:
                continue
            # Only documented envelope containers, never arbitrary auth/API fields.
            for key in ("result", "content"):
                nested = current.get(key)
                if isinstance(nested, str):
                    if len(nested) > _MAX_OBJECT_BYTES:
                        continue
                    decoded_bytes += len(nested.encode("utf-8"))
                    if decoded_bytes > _MAX_OBJECT_BYTES:
                        continue
                    nested = _nested_json(nested)
                if isinstance(nested, (Mapping, list)):
                    queue.append((nested, depth + 1))
        elif isinstance(current, list) and depth < 4:
            if len(current) > _MAX_EVENT_ARRAY_ITEMS:
                continue
            for nested in reversed(current):
                if isinstance(nested, (Mapping, list, str)):
                    queue.append((nested, depth + 1))
        elif isinstance(current, str) and depth < 4:
            if len(current) <= _MAX_OBJECT_BYTES:
                decoded_bytes += len(current.encode("utf-8"))
                if decoded_bytes <= _MAX_OBJECT_BYTES:
                    nested = _nested_json(current)
                    if isinstance(nested, (Mapping, list)):
                        queue.append((nested, depth + 1))
    if queue:
        raise ValueError("Слишком много вложенных объектов состояния")


def _bounded_integer(value: Any, message: str) -> int:
    if type(value) is int:
        result = value
    elif isinstance(value, str) and len(value) <= 10 and value.isascii() and value.isdecimal():
        result = int(value)
    else:
        raise ValueError(message)
    if not 0 <= result <= _MAX_INTEGER:
        raise ValueError(message)
    return result


def _copy_board(board: Mapping[str, Any]) -> dict[str, Any]:
    occupied = board.get("occupied_pairs")
    if board.get("size", 9) != 9 or not isinstance(occupied, list) or len(occupied) > 81:
        raise ValueError("Last-known board is invalid")
    pairs: list[list[int]] = []
    for pair in occupied:
        if not isinstance(pair, list) or len(pair) != 2:
            raise ValueError("Last-known board coordinate is invalid")
        if any(type(value) is not int or not 0 <= value < 9 for value in pair):
            raise ValueError("Last-known board coordinate is invalid")
        pairs.append(list(pair))
    if len({tuple(pair) for pair in pairs}) != len(pairs):
        raise ValueError("Last-known board has duplicate coordinates")
    axis_order = board.get("axis_order", "unconfirmed")
    if not isinstance(axis_order, str) or axis_order not in {"xy", "rc", "unconfirmed"}:
        axis_order = "unconfirmed"
    return {"size": 9, "occupied_pairs": sorted(pairs), "axis_order": axis_order}


def normalize_blockudoku_state(
    envelope: Mapping[str, Any],
    previous_board: Mapping[str, Any] | None = None,
) -> dict[str, Any] | None:
    """Вход: оболочка/последнее поле; выход: первый очищенный снимок, счёт необязателен."""
    for candidate in _candidate_payloads(envelope):
        block_map = candidate.get("blockMap")
        piece_map = candidate.get("blockBaseDtoMap")
        if not isinstance(block_map, Mapping) and not isinstance(piece_map, Mapping):
            continue
        if "blockMap" in candidate and not isinstance(block_map, Mapping):
            raise ValueError("blockMap must be an object")
        if "blockBaseDtoMap" in candidate and not isinstance(piece_map, Mapping):
            raise ValueError("blockBaseDtoMap must be an object")

        board: dict[str, Any] | None = None
        if isinstance(block_map, Mapping):
            if len(block_map) > 81:
                raise ValueError("blockMap exceeds the 9x9 board limit")
            occupied: list[list[int]] = []
            for raw_key, raw_value in block_map.items():
                if (
                    not isinstance(raw_key, str)
                    or len(raw_key) != 3
                    or raw_key[1] != "_"
                    or raw_key[0] not in "012345678"
                    or raw_key[2] not in "012345678"
                ):
                    raise ValueError("Invalid blockMap coordinate outside 9x9")
                if isinstance(raw_value, Mapping):
                    # Живой протокол передаёт разреженную карту объектов блоков.
                    # Координата записи обозначает занятую клетку, содержимое DTO не сохраняем.
                    is_occupied = True
                elif type(raw_value) in (bool, int) and raw_value in (0, 1):
                    is_occupied = bool(raw_value)
                else:
                    raise ValueError("blockMap values must be occupancy flags or block objects")
                if is_occupied:
                    occupied.append([int(raw_key[0]), int(raw_key[2])])
            board = {
                "size": 9,
                "occupied_pairs": sorted(occupied),
                "axis_order": "unconfirmed",
            }
        elif previous_board is not None:
            board = _copy_board(previous_board)

        pieces: list[dict[str, Any]] = []
        unknown_shape_ids: list[int] = []
        if isinstance(piece_map, Mapping):
            if len(piece_map) > 3:
                raise ValueError("blockBaseDtoMap exceeds the slot limit")
            slots: set[int] = set()
            for raw_slot, raw_dto in piece_map.items():
                slot = _bounded_integer(raw_slot, "Invalid piece slot")
                if not 1 <= slot <= 3 or slot in slots:
                    raise ValueError("Piece slots must be unique and between one and three")
                slots.add(slot)
                if not isinstance(raw_dto, Mapping) or "id" not in raw_dto:
                    raise ValueError("Piece must contain a shape id")
                wire_shape_id = _bounded_integer(raw_dto["id"], "Invalid piece shape id")
                shape_id = normalize_shape_id(wire_shape_id)
                cells = SHAPE_CATALOG_XY.get(shape_id)
                if cells is None:
                    unknown_shape_ids.append(wire_shape_id)
                    continue
                pieces.append(
                    {
                        "slot": slot,
                        "wire_shape_id": wire_shape_id,
                        "shape_id": shape_id,
                        "cells_xy_unconfirmed": [list(cell) for cell in cells],
                    }
                )

        event_code = candidate.get("eventCode", candidate.get("event_code"))
        if type(event_code) is int and -(1 << 31) <= event_code <= _MAX_INTEGER:
            pass
        elif (
            isinstance(event_code, str)
            and len(event_code) <= 10
            and event_code.isascii()
            and event_code.isdecimal()
            and int(event_code) <= _MAX_INTEGER
        ):
            pass
        else:
            event_code = None
        state = {
            "kind": "full_state" if isinstance(block_map, Mapping) else "pieces_update",
            "event_code": event_code,
            "board": board,
            "board_current": isinstance(block_map, Mapping),
            "pieces": sorted(pieces, key=lambda piece: piece["slot"]),
            "pieces_current": isinstance(piece_map, Mapping),
            "unknown_shape_ids": sorted(unknown_shape_ids),
        }
        pass_score = candidate.get("passScore")
        if type(pass_score) in (int, float) and 0 <= pass_score <= _MAX_INTEGER:
            state["passScore"] = int(pass_score)
        # Отсутствие/невалидное значение не обозначает сброс счёта в ноль.
        return state
    return None


def normalize_tetromino_move(envelope: Mapping[str, Any]) -> dict[str, Any] | None:
    for candidate in _candidate_payloads(envelope):
        if not {"battleId", "row", "col"} <= candidate.keys():
            continue
        row = _bounded_integer(candidate["row"], "Invalid placement coordinate")
        column = _bounded_integer(candidate["col"], "Invalid placement coordinate")
        if row > 9 or column > 9:
            raise ValueError("Invalid placement coordinate")
        return {
            "kind": "placement_observed",
            "row": row,
            "column": column,
            "coordinate_base": "unconfirmed",
        }
    return None


def normalize_tetromino_placement(envelope: Mapping[str, Any]) -> dict[str, Any] | None:
    """Извлекает slot и coord Tetromino; holderId и прочие поля не возвращаются."""
    for candidate in _candidate_payloads(envelope):
        if not {"blockMapKey", "coord", "holderId"} <= candidate.keys():
            continue
        slot = _bounded_integer(candidate["blockMapKey"], "Invalid placement slot")
        if slot not in (1, 2, 3):
            raise ValueError("Invalid placement slot")
        coordinate = candidate["coord"]
        if (
            not isinstance(coordinate, str)
            or len(coordinate) != 3
            or coordinate[1] != "_"
            or coordinate[0] not in "012345678"
            or coordinate[2] not in "012345678"
        ):
            raise ValueError("Invalid placement coordinate")
        return {
            "kind": "placement_observed",
            "slot": slot,
            "first": int(coordinate[0]),
            "second": int(coordinate[2]),
            "coordinate_base": "zero_based_blockMap_axes",
        }
    return None


def normalize_blockudoku_events(
    envelope: Mapping[str, Any],
    previous_board: Mapping[str, Any] | None = None,
    *,
    allow_partial: bool = False,
) -> tuple[dict[str, Any], ...]:
    """Преобразует ограниченную оболочку в упорядоченный набор игровых событий.

    Вход: JSON-оболочка и последнее серверное поле этого потока.
    Выход: все распознанные состояния; поле обновляется между элементами списка.
    """
    events: list[dict[str, Any]] = []
    board = previous_board
    for candidate in _candidate_payloads(envelope):
        if "blockMap" not in candidate and "blockBaseDtoMap" not in candidate:
            continue
        # Здесь candidate сам содержит состояние: повторного обхода детей нет.
        try:
            state = normalize_blockudoku_state(candidate, board)
        except (ValueError, TypeError, UnicodeError, RecursionError):
            if not allow_partial:
                raise
            state = _normalize_partial_state(candidate, board)
        if state is None and allow_partial:
            state = _normalize_partial_state(candidate, board)
        if state is None:
            continue
        if any(issue.startswith("board_") for issue in state.get("validation_issues", [])):
            board = None
        if state["board_current"]:
            board = state["board"]
        events.append(state)
    return tuple(events)


def _validation_code(exc: Exception) -> str:
    """Возвращает известный код проверки без включения произвольного текста исключения."""
    codes = {
        "blockMap values must be boolean occupancy": "board_values",
        "blockMap values must be occupancy flags or block objects": "board_values",
        "Invalid blockMap coordinate outside 9x9": "board_coordinates",
        "blockMap must be an object": "board_map",
        "blockMap exceeds the 9x9 board limit": "board_size",
        "blockBaseDtoMap must be an object": "piece_map",
        "blockBaseDtoMap exceeds the slot limit": "piece_map",
        "Piece slots must be unique and between one and three": "piece_map",
        "Piece must contain a shape id": "piece_map",
        "Invalid piece shape id": "piece_map",
    }
    return codes.get(str(exc), "invalid_data")


def _normalize_partial_state(candidate: Mapping[str, Any], previous_board: Mapping[str, Any] | None) -> dict[str, Any]:
    """Проверяет поле и фигуры отдельно; неверный компонент не скрывает верный."""
    common = {key: candidate[key] for key in ("eventCode", "event_code", "passScore") if key in candidate}
    issues: list[str] = []
    board_state = None
    pieces_state = None
    if "blockMap" in candidate:
        try:
            board_state = normalize_blockudoku_state({**common, "blockMap": candidate["blockMap"]})
            if board_state is None:
                issues.append("board_map")
        except (ValueError, TypeError, UnicodeError, RecursionError) as exc:
            code = _validation_code(exc)
            issues.append("board_map" if code == "invalid_data" else code)
    retained_board = previous_board if "blockMap" not in candidate else None
    if board_state is not None:
        retained_board = board_state["board"]
    if "blockBaseDtoMap" in candidate:
        try:
            pieces_state = normalize_blockudoku_state(
                {**common, "blockBaseDtoMap": candidate["blockBaseDtoMap"]}, retained_board,
            )
            if pieces_state is None:
                issues.append("piece_map")
        except (ValueError, TypeError, UnicodeError, RecursionError) as exc:
            issues.append("piece_map")
    event = {
        "kind": "full_state" if board_state is not None else "pieces_update" if pieces_state is not None else "state_invalidated",
        "board": retained_board,
        "board_current": board_state is not None,
        "pieces": pieces_state["pieces"] if pieces_state is not None else [],
        "pieces_current": pieces_state is not None,
        "unknown_shape_ids": pieces_state["unknown_shape_ids"] if pieces_state is not None else [],
        "validation_issues": sorted(set(issues)),
    }
    for value in (board_state, pieces_state):
        if value is not None:
            for key in ("event_code", "passScore"):
                if key in value:
                    event[key] = value[key]
    return event


@dataclass(slots=True)
class _FlowBuffer:
    segments: dict[int, bytearray] = field(default_factory=dict)
    consumed: int | None = None
    reference: int | None = None
    scan_base: int | None = None
    scanner: _JsonFrame = field(default_factory=_JsonFrame)
    waiting_for_prefix: bool = False
    blocked: bool = False
    block_reason: str | None = None
    last_board: dict[str, Any] | None = None


class BlockudokuJsonAssembler:
    def _new_frame(self) -> _JsonFrame:
        """Default framing policy; specialized monitors may validate root tokens."""
        return _JsonFrame()

    def __init__(self, max_stream_bytes: int = _MAX_STREAM_BYTES) -> None:
        if type(max_stream_bytes) is not int or not 1 <= max_stream_bytes <= _MAX_STREAM_BYTES:
            raise ValueError("max_stream_bytes must be between one byte and 2 MiB")
        self.max_stream_bytes = max_stream_bytes
        self._flow_limit = min(max_stream_bytes, _MAX_FLOW_BYTES)
        self._flows: dict[TcpFlow, _FlowBuffer] = {}
        self._buffered_bytes = 0
        self._decoded_frames = 0
        self._game_events = 0
        self._full_states = 0
        self._rejected_states = 0
        self._observed_fields: dict[str, dict[str, Any]] = {}
        self._rejection_reasons: dict[str, int] = {}
        self._resync_events = 0
        self._resync_discarded_bytes = 0

    @property
    def buffered_bytes(self) -> int:
        return self._buffered_bytes

    def reset(self) -> None:
        self._flows.clear()
        self._buffered_bytes = 0
        self._decoded_frames = 0
        self._game_events = 0
        self._full_states = 0
        self._rejected_states = 0
        self._observed_fields = {}
        self._rejection_reasons = {}
        self._resync_events = 0
        self._resync_discarded_bytes = 0

    @property
    def observed_fields(self) -> list[dict[str, Any]]:
        """Выход: последняя структура каждой карты; выдача фигур не стирает диагностику поля."""
        return deepcopy([self._observed_fields[key] for key in sorted(self._observed_fields)])

    @property
    def statistics(self) -> dict[str, int]:
        """Выход: только счётчики decoder, без адресов, ключей потока и байтов пакетов."""
        return {
            "json_frames": self._decoded_frames,
            "game_events": self._game_events,
            "full_states": self._full_states,
            "rejected_states": self._rejected_states,
            "blocked_flows": sum(flow.blocked for flow in self._flows.values()),
            "waiting_prefix": sum(flow.waiting_for_prefix for flow in self._flows.values()),
            "waiting_gap": sum(
                bool(flow.segments) and flow.consumed is not None and min(flow.segments) != flow.consumed
                for flow in self._flows.values()
            ),
            "buffered_bytes": self.buffered_bytes,
            "block_prefix_limit": sum(flow.block_reason == "prefix_limit" for flow in self._flows.values()),
            "block_frame_limit": sum(flow.block_reason == "frame_limit" for flow in self._flows.values()),
            "block_frame_invalid": sum(flow.block_reason == "frame_invalid" for flow in self._flows.values()),
            "block_overlap_conflict": sum(flow.block_reason == "overlap_conflict" for flow in self._flows.values()),
            "block_stream_limit": sum(flow.block_reason == "stream_limit" for flow in self._flows.values()),
            "rejected_board_values": self._rejection_reasons.get("board_values", 0),
            "rejected_board_coordinates": self._rejection_reasons.get("board_coordinates", 0),
            "rejected_piece_map": self._rejection_reasons.get("piece_map", 0),
            "resync_events": self._resync_events,
            "resync_discarded_bytes": self._resync_discarded_bytes,
        }

    def _block(self, flow: _FlowBuffer, reason: str = "stream_limit") -> None:
        self._buffered_bytes -= sum(len(chunk) for chunk in flow.segments.values())
        flow.segments.clear()
        flow.last_board = None
        flow.scanner = self._new_frame()
        flow.scan_base = None
        flow.blocked = True
        flow.block_reason = reason

    def _record_rejection(self, exc: Exception) -> None:
        """Учитывает только известный код ошибки, не сохраняет текст из сетевых данных."""
        self._record_issue(_validation_code(exc))

    def _record_issue(self, code: str) -> None:
        """Сохраняет счётчик заранее нормализованного кода повреждённого компонента."""
        self._rejected_states += 1
        self._rejection_reasons[code] = self._rejection_reasons.get(code, 0) + 1

    @staticmethod
    def _is_game_envelope(value: Any) -> bool:
        """Проверяет только документированные игровые ключи в bounded container traversal."""
        if not isinstance(value, (Mapping, list)):
            return False
        root = {"result": value} if isinstance(value, list) else value
        try:
            return any(
                "blockMap" in candidate or "blockBaseDtoMap" in candidate
                for candidate in _candidate_payloads(root)
            )
        except (ValueError, TypeError, RecursionError):
            return False

    def _consume_chunk_prefix(
        self, flow: _FlowBuffer, start: int, chunk: bytearray, count: int,
    ) -> None:
        """Удаляет подтверждённо пропускаемый префикс и сохраняет bounded suffix."""
        if not 0 < count <= len(chunk):
            raise ValueError("Invalid resync prefix")
        del flow.segments[start]
        if count < len(chunk):
            flow.segments[start + count] = chunk[count:]
        self._buffered_bytes -= count
        self._resync_discarded_bytes += count
        flow.consumed = start + count
        flow.scan_base = None
        flow.scanner = self._new_frame()
        flow.waiting_for_prefix = False

    def _resync_json(
        self, flow: _FlowBuffer, start: int, chunk: bytearray,
    ) -> dict[str, Any] | None:
        """После syntax error ищет следующий полный игровой root, не обходя TCP gap/limits."""
        search_from = max(1, flow.scanner.cursor)
        positions = [
            index for index in range(search_from, len(chunk))
            if chunk[index] in (ord("{"), ord("["))
        ][:128]
        incomplete_start: int | None = None
        for position in positions:
            scanner = self._new_frame()
            try:
                frame = scanner.next_value(chunk[position:])
            except (_FrameLimitError, _FrameSyntaxError, ValueError, UnicodeError, RecursionError):
                continue
            if frame is None:
                if incomplete_start is None:
                    incomplete_start = position
                continue
            value, consumed = frame
            if not self._is_game_envelope(value):
                continue
            self._consume_chunk_prefix(flow, start, chunk, position + consumed)
            self._resync_events += 1
            return value if isinstance(value, dict) else {"result": value}
        if incomplete_start is not None:
            self._consume_chunk_prefix(flow, start, chunk, incomplete_start)
        else:
            self._consume_chunk_prefix(flow, start, chunk, len(chunk))
        self._resync_events += 1
        return None

    def _feed_envelopes(self, record: TcpPayloadRecord) -> tuple[dict[str, Any], ...]:
        if not record.payload:
            return ()
        flow = self._flows.get(record.flow)
        if flow is None:
            if len(self._flows) >= _MAX_FLOWS:
                return ()
            flow = self._flows[record.flow] = _FlowBuffer(scanner=self._new_frame())
        if flow.blocked:
            return ()
        if (
            not isinstance(record.payload, bytes)
            or len(record.payload) > self._flow_limit
            or type(record.sequence) is not int
            or not 0 <= record.sequence < _SEQ_MODULUS
        ):
            self._block(flow)
            return ()

        sequence = record.sequence
        if flow.reference is not None:
            # Nearest seq32 epoch; accepted spans are far smaller than half an epoch.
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

        first = min([sequence, *flow.segments])
        last = max([end, *(start + len(chunk) for start, chunk in flow.segments.items())])
        if flow.consumed is not None:
            first = min(first, flow.consumed)
        if last - first > self._flow_limit:
            self._block(flow)
            return ()

        joined: list[tuple[int, bytearray]] = []
        added_bytes = len(payload)
        for start, chunk in sorted(flow.segments.items()):
            chunk_end = start + len(chunk)
            left, right = max(start, sequence), min(chunk_end, end)
            if left < right:
                if chunk[left - start:right - start] != payload[left - sequence:right - sequence]:
                    self._block(flow, "overlap_conflict")
                    return ()
                added_bytes -= right - left
            if start <= end and chunk_end >= sequence:
                joined.append((start, chunk))
        flow_bytes = sum(len(chunk) for chunk in flow.segments.values())
        if (
            flow_bytes + added_bytes > self._flow_limit
            or self._buffered_bytes + added_bytes > self.max_stream_bytes
            or len(flow.segments) - len(joined) + 1 > _MAX_SEGMENTS
        ):
            self._block(flow)
            return ()

        start = min([sequence, *(position for position, _ in joined)])
        finish = max([end, *(position + len(chunk) for position, chunk in joined)])
        merged = bytearray(finish - start)
        for position, chunk in joined:
            merged[position - start:position - start + len(chunk)] = chunk
            del flow.segments[position]
        merged[sequence - start:end - start] = payload
        flow.segments[start] = merged
        self._buffered_bytes += added_bytes
        flow.reference = end if flow.reference is None else max(flow.reference, end)

        envelopes: list[dict[str, Any]] = []
        for _ in range(_MAX_OBJECTS):
            if not flow.segments:
                break
            start = min(flow.segments)
            if flow.consumed is not None and start != flow.consumed:
                break  # Do not treat bytes after an unresolved gap as a new frame.
            if flow.scan_base != start:
                flow.scan_base = start
                flow.scanner = self._new_frame()
                flow.waiting_for_prefix = False
            if flow.waiting_for_prefix:
                break
            chunk = flow.segments[start]
            try:
                frame = flow.scanner.next_value(chunk)
            except _FrameLimitError as exc:
                self._block(flow, exc.reason)
                return ()
            except _FrameSyntaxError:
                if flow.consumed is None:
                    # An initial out-of-order suffix may need earlier bytes, not inner-object scanning.
                    flow.waiting_for_prefix = True
                    break
                recovered = self._resync_json(flow, start, chunk)
                if recovered is not None:
                    envelopes.append(recovered)
                    self._decoded_frames += 1
                continue
            except (ValueError, UnicodeError, RecursionError):
                if flow.consumed is None:
                    flow.waiting_for_prefix = True
                    break
                self._block(flow, "frame_invalid")
                return ()
            if frame is None:
                break
            value, consumed_bytes = frame
            del flow.segments[start]
            if consumed_bytes < len(chunk):
                flow.segments[start + consumed_bytes] = chunk[consumed_bytes:]
            self._buffered_bytes -= consumed_bytes
            flow.consumed = start + consumed_bytes
            flow.scan_base = None
            if isinstance(value, dict):
                envelopes.append(value)
                self._decoded_frames += 1
            elif isinstance(value, list) and len(value) <= _MAX_EVENT_ARRAY_ITEMS:
                envelopes.append({"result": value})
                self._decoded_frames += 1
        else:
            if flow.segments:
                self._block(flow)
                return ()
        return tuple(envelopes)

    def feed_record(self, record: TcpPayloadRecord) -> tuple[dict[str, Any], ...]:
        """Вход: TCP-сегмент; выход: все новые входящие игровые события без TCP-повторов."""
        if record.flow.destination_port == 8013:
            events: list[dict[str, Any]] = []
            for envelope in self._feed_envelopes(record):
                try:
                    placement = normalize_tetromino_placement(envelope)
                except (ValueError, TypeError, UnicodeError, RecursionError):
                    continue
                if placement is not None:
                    events.append(placement)
            self._game_events += len(events)
            return tuple(events)
        envelopes = self._feed_envelopes(record)
        if not envelopes:
            return ()
        flow = self._flows[record.flow]
        events: list[dict[str, Any]] = []
        for envelope in envelopes:
            fields = inspect_game_fields(envelope)
            for info in fields:
                self._observed_fields[info["field"]] = info
            try:
                states = normalize_blockudoku_events(envelope, flow.last_board, allow_partial=True)
            except (ValueError, TypeError, UnicodeError, RecursionError) as exc:
                flow.last_board = None
                self._record_rejection(exc)
                continue
            for state in states:
                for issue in state.get("validation_issues", []):
                    self._record_issue(issue)
                    if issue.startswith("board_"):
                        flow.last_board = None
                if state["board_current"]:
                    flow.last_board = _copy_board(state["board"])
                    self._full_states += 1
                events.append(state)
        self._game_events += len(events)
        return tuple(events)

    def add_record(self, record: TcpPayloadRecord) -> dict[str, Any] | None:
        events = self.feed_record(record)
        return events[-1] if events else None


def find_latest_blockudoku_state(lines: Iterable[str]) -> dict[str, Any] | None:
    assembler = BlockudokuJsonAssembler()
    latest: dict[str, Any] | None = None
    for raw_line in lines:
        if not raw_line.strip():
            continue
        state = assembler.add_record(parse_tshark_payload_line(raw_line))
        if state is not None:
            latest = state
    return latest


def find_latest_tetromino_move(lines: Iterable[str]) -> dict[str, Any] | None:
    assembler = BlockudokuJsonAssembler()
    latest: dict[str, Any] | None = None
    for raw_line in lines:
        if not raw_line.strip():
            continue
        record = parse_tshark_payload_line(raw_line)
        if record.flow.destination_port != 8013:
            continue
        for envelope in assembler._feed_envelopes(record):
            event = normalize_tetromino_move(envelope)
            if event is not None:
                latest = event
    return latest


def trace_blockudoku_events(lines: Iterable[str], limit: int = 32) -> list[dict[str, Any]]:
    """Вход: строки TShark; выход: ограниченная последовательность слотов/счёта без payload."""
    if type(limit) is not int or not 1 <= limit <= 128:
        raise ValueError("Некорректный лимит трассировки")
    assembler = BlockudokuJsonAssembler()
    trace: list[dict[str, Any]] = []
    for raw_line in lines:
        if not raw_line.strip():
            continue
        record = parse_tshark_payload_line(raw_line)
        for event in assembler.feed_record(record):
            trace.append({
                "ordinal": len(trace) + 1,
                "kind": event["kind"],
                "board_current": bool(event.get("board_current")),
                "pieces_current": bool(event.get("pieces_current")),
                "slots": [piece["slot"] for piece in event.get("pieces", [])],
                "shape_ids": [piece["shape_id"] for piece in event.get("pieces", [])],
                "passScore": event.get("passScore"),
                "event_code": event.get("event_code"),
                "validation_issues": list(event.get("validation_issues", [])),
            })
            if len(trace) > limit:
                del trace[0]
    return trace


def trace_tetromino_interactions(lines: Iterable[str], limit: int = 32) -> list[dict[str, Any]]:
    """Вход: оба направления TShark; выход: row/col и снимки слотов без идентификаторов боя."""
    if type(limit) is not int or not 1 <= limit <= 128:
        raise ValueError("Некорректный лимит трассировки")
    assembler = BlockudokuJsonAssembler()
    trace: list[dict[str, Any]] = []
    for raw_line in lines:
        if not raw_line.strip():
            continue
        record = parse_tshark_payload_line(raw_line)
        if record.flow.destination_port == 8013:
            for envelope in assembler._feed_envelopes(record):
                move = normalize_tetromino_placement(envelope)
                if move is not None:
                    trace.append({
                        "ordinal": len(trace) + 1,
                        "kind": "placement_observed",
                        "slot": move["slot"],
                        "first": move["first"],
                        "second": move["second"],
                        "coordinate_base": move["coordinate_base"],
                    })
        else:
            for event in assembler.feed_record(record):
                board = event.get("board")
                occupied = board.get("occupied_pairs", []) if isinstance(board, Mapping) else []
                board_hash = None
                if isinstance(occupied, list):
                    canonical = json.dumps(sorted(occupied), separators=(",", ":"), ensure_ascii=True)
                    board_hash = hashlib.sha256(canonical.encode("ascii")).hexdigest()[:16]
                trace.append({
                    "ordinal": len(trace) + 1,
                    "kind": event["kind"],
                    "board_current": bool(event.get("board_current")),
                    "slots": [piece["slot"] for piece in event.get("pieces", [])],
                    "shape_ids": [piece["shape_id"] for piece in event.get("pieces", [])],
                    "passScore": event.get("passScore"),
                    "occupied_count": len(occupied) if isinstance(occupied, list) else None,
                    "board_hash": board_hash,
                })
        if len(trace) > limit:
            del trace[:-limit]
    return trace


def _safe_keys(value: Mapping[str, Any]) -> list[str]:
    sensitive = ("token", "auth", "session", "cookie", "password", "secret", "uid", "user", "credential", "api_key", "apikey", "private_key")
    keys: list[str] = []
    for index, raw_key in enumerate(value):
        if index >= 128:
            break
        if not isinstance(raw_key, str):
            keys.append("<other_key>")
        elif any(marker in raw_key.lower() for marker in sensitive):
            keys.append("<sensitive_key>")
        else:
            keys.append(raw_key if len(raw_key) <= 128 and raw_key.isprintable() else "<other_key>")
    return sorted(set(keys))


def inspect_game_fields(envelope: Mapping[str, Any]) -> list[dict[str, Any]]:
    """Вход: полный JSON; выход: ограниченная структура игровых карт без посторонних значений."""
    stack: list[tuple[Any, str, int]] = [(envelope, "root", 0)]
    inspected: list[dict[str, Any]] = []
    nodes = 0
    decoded_bytes = 0
    sensitive = ("token", "auth", "session", "cookie", "password", "secret", "uid", "user", "credential", "api_key", "apikey", "private_key")
    while stack and nodes < 512 and len(inspected) < 32:
        value, path, depth = stack.pop()
        nodes += 1
        if isinstance(value, str):
            if len(value) > _MAX_OBJECT_BYTES:
                continue
            decoded_bytes += len(value.encode("utf-8"))
            if decoded_bytes > _MAX_OBJECT_BYTES:
                continue
            value = _nested_json(value)
        if isinstance(value, Mapping):
            for key, item in list(value.items())[:128]:
                if not isinstance(key, str) or any(marker in key.lower() for marker in sensitive):
                    continue
                safe_key = key if len(key) <= 64 and key.isidentifier() else "<container>"
                item_path = f"{path}/{safe_key}"
                if key in {"blockMap", "blockBaseDtoMap"}:
                    summary: dict[str, Any] = {"path": item_path, "field": key, "type": type(item).__name__}
                    if isinstance(item, Mapping):
                        summary["entries"] = len(item)
                        counts: dict[str, int] = {}
                        for element in list(item.values())[:128]:
                            name = type(element).__name__
                            counts[name] = counts.get(name, 0) + 1
                        summary["value_types"] = counts
                        if key == "blockMap":
                            pairs = []
                            for coordinate in list(item.keys())[:128]:
                                if (isinstance(coordinate, str) and len(coordinate) == 3
                                        and coordinate[1] == "_"
                                        and coordinate[0] in "0123456789" and coordinate[2] in "0123456789"):
                                    pairs.append((int(coordinate[0]), int(coordinate[2])))
                            summary["coordinate_keys"] = len(pairs)
                            summary["contains_zero"] = any(0 in pair for pair in pairs)
                            summary["contains_nine"] = any(9 in pair for pair in pairs)
                            summary["binary_occupancy_values"] = sum(
                                type(element) in (int, bool) and element in (0, 1)
                                for element in list(item.values())[:128]
                            )
                        else:
                            shapes = []
                            for slot, dto in list(item.items())[:3]:
                                if str(slot) not in {"1", "2", "3"} or not isinstance(dto, Mapping):
                                    continue
                                shape = dto.get("id")
                                if type(shape) is int and normalize_shape_id(shape) in SHAPE_CATALOG_XY:
                                    shapes.append({"slot": int(slot), "shape_id": normalize_shape_id(shape)})
                            summary["known_shapes"] = shapes
                    inspected.append(summary)
                elif depth < 6 and isinstance(item, (Mapping, list, str)):
                    stack.append((item, item_path, depth + 1))
        elif isinstance(value, list) and depth < 6:
            for index, item in reversed(list(enumerate(value[:32]))):
                if isinstance(item, (Mapping, list, str)):
                    stack.append((item, f"{path}[{index}]", depth + 1))
    return inspected


def diagnose_blockudoku_lines(lines: Iterable[str]) -> dict[str, Any]:
    assembler = BlockudokuJsonAssembler()
    records = 0
    schemas: list[dict[str, Any]] = []
    game_fields: list[dict[str, Any]] = []
    seen_fields: set[str] = set()
    recognized_states = 0
    normalization_errors = 0
    seen: set[str] = set()
    directions: dict[str, dict[str, int]] = {
        "server_to_client": {
            "records": 0, "payload_records": 0, "payload_bytes": 0,
            "printable_bytes": 0, "json_objects": 0,
        },
        "client_to_server": {
            "records": 0, "payload_records": 0, "payload_bytes": 0,
            "printable_bytes": 0, "json_objects": 0,
        },
    }
    for raw_line in lines:
        if not raw_line.strip():
            continue
        record = parse_tshark_payload_line(raw_line)
        records += 1
        direction = "server_to_client" if record.flow.source_port == 8013 else "client_to_server"
        summary = directions[direction]
        summary["records"] += 1
        if record.payload:
            summary["payload_records"] += 1
            summary["payload_bytes"] += len(record.payload)
            summary["printable_bytes"] += sum(
                byte in (9, 10, 13) or 32 <= byte <= 126 for byte in record.payload
            )
        envelopes = assembler._feed_envelopes(record)
        summary["json_objects"] += len(envelopes)
        for envelope in envelopes:
            if direction == "server_to_client":
                try:
                    decoded_states = normalize_blockudoku_events(envelope, allow_partial=True)
                    recognized_states += len(decoded_states)
                    for value in decoded_states:
                        if value["board_current"]:
                            assembler._full_states += 1
                        for issue in value.get("validation_issues", []):
                            normalization_errors += 1
                            assembler._record_issue(issue)
                except (ValueError, TypeError, RecursionError) as exc:
                    normalization_errors += 1
                    assembler._record_rejection(exc)
                for field_info in inspect_game_fields(envelope):
                    key = json.dumps(field_info, sort_keys=True)
                    if key not in seen_fields and len(game_fields) < 32:
                        seen_fields.add(key)
                        game_fields.append(field_info)
            content = envelope.get("content")
            schema: dict[str, Any] = {
                "direction": direction,
                "top_keys": _safe_keys(envelope),
                "content_type": type(content).__name__,
            }
            if isinstance(content, Mapping):
                schema["content_keys"] = _safe_keys(content)
            elif isinstance(content, str):
                schema["content_length"] = len(content)
                schema["content_starts_json"] = content.lstrip().startswith(("{", "["))
                nested = _nested_json(content)
                schema["content_json_decoded"] = nested is not None
                if isinstance(nested, Mapping):
                    schema["content_keys"] = _safe_keys(nested)
            fingerprint = json.dumps(schema, sort_keys=True)
            if fingerprint not in seen and len(schemas) < _MAX_OBJECTS:
                seen.add(fingerprint)
                schemas.append(schema)
    safe_directions: dict[str, dict[str, int | float]] = {}
    for direction, summary in directions.items():
        payload_bytes = summary["payload_bytes"]
        safe_directions[direction] = {
            "records": summary["records"],
            "payload_records": summary["payload_records"],
            "payload_bytes": payload_bytes,
            "printable_ratio": (
                0.0 if payload_bytes == 0
                else round(summary["printable_bytes"] / payload_bytes, 4)
            ),
            "json_objects": summary["json_objects"],
        }
    decoder = assembler.statistics
    decoder["game_events"] = recognized_states
    decoder["rejected_states"] = normalization_errors
    return {
        "records": records,
        "flows": len(assembler._flows),
        "directions": safe_directions,
        "schemas": schemas,
        "game_fields": game_fields,
        "recognized_states": recognized_states,
        "normalization_errors": normalization_errors,
        "decoder": decoder,
    }
