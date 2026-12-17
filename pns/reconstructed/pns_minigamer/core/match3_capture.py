"""Bounded passive decoding and atomic Chief Collector state updates.

Only normalized board fields leave the decoder. Raw packets and account/session
fields are neither written to disk nor included in diagnostics or exceptions.
"""
from __future__ import annotations

from collections import deque
from dataclasses import dataclass, replace
import hashlib
import json
import re
from typing import Any, Mapping

from .chief_collector import (
    COLS, ROWS, OBSTACLE_TYPES, CollectorElement, CollectorState, counters, integer, parse_collector_payload,
    parse_element, parse_shape, position,
)
from .traffic_json import TcpJsonAssembler, TcpPayloadRecord
from .block_stacker_capture import _BlockStackerClientFrame

_CONTAINERS = ("serverData", "data", "body", "payload", "response", "result",
               "content", "passDto", "miniGameDto", "report", "reportInit", "bizResult")
_CLIENT_CONTAINERS = _CONTAINERS + ("params", "clientData")
_FIELDS = frozenset(_CLIENT_CONTAINERS) | frozenset((
    "dest", "destination", "cmd", "command",
    "elems", "refreshElems", "shapes", "id", "elemType", "colorId", "state", "posList", "row", "col",
    "count", "maxCount", "targets", "targetTypes", "collectTypes", "clears", "type",
    "tripleBatchActions", "elemActions", "elemSupplies", "sn", "supplyType", "from", "to",
))
_DELTA_FIELDS = frozenset(("count", "maxCount", "targets", "clears", "targetTypes", "collectTypes",
                           "row", "col", "type", "tripleBatchActions", "refreshElems"))
_DIRECTIONS = {1: (0, 1), 2: (1, 0), 3: (0, -1), 4: (-1, 0)}
# Static Destination:760 and MinicellcollectCommand:59,78,97,330-390.
_COLLECTOR_DESTINATION = 1253
_CLIENT_COMMAND_DIRECTIONS = {202: 1, 203: 2, 204: 0}
_SERVER_HEADER = re.compile(rb"[\x80-\xff][ \t\r\n]")


def _object(value: Any) -> Any:
    if isinstance(value, str) and len(value) <= 64 * 1024:
        try:
            return json.loads(value)
        except (ValueError, RecursionError):
            return None
    return value


def _command_envelopes(root: Any, containers=_CONTAINERS):
    pending = deque([(root, 0, None, None, False)])
    budget = 128
    while pending and budget:
        value, depth, destination, command, routed = pending.popleft()
        budget -= 1
        value = _object(value)
        if depth > 10 or not isinstance(value, Mapping):
            continue
        destination = value.get("dest", value.get("destination", destination))
        command = value.get("cmd", value.get("command", command))
        routed = routed or any(key in value for key in ("dest", "destination", "cmd", "command"))
        yield value, destination, command, routed
        for key in containers:
            if key in value:
                pending.append((value[key], depth + 1, destination, command, routed))


def _envelopes(root: Any):
    for value, _destination, _command, _routed in _command_envelopes(root):
        yield value


def summarize_match3_json_shape(root: Any) -> tuple[str, ...]:
    paths: list[str] = []

    def visit(value: Any, prefix: str, depth: int) -> None:
        if depth > 8 or len(paths) >= 48:
            return
        if isinstance(value, Mapping):
            for key, child in value.items():
                if key not in _FIELDS:
                    continue
                path = f"{prefix}.{key}" if prefix else key
                kind = ("object" if isinstance(child, Mapping) else "array" if isinstance(child, list)
                        else "string" if isinstance(child, str) else "number" if type(child) is int else "other")
                paths.append(f"{path}:{kind}")
                visit(child, path, depth + 1)
                if len(paths) >= 48:
                    break
        elif isinstance(value, list):
            for child in value[:2]:
                visit(child, prefix + "[]", depth + 1)
    visit(root, "", 0)
    return tuple(dict.fromkeys(paths))


def _refresh_elements(value: Any) -> tuple[CollectorElement, ...]:
    if value is None:
        return ()
    if not isinstance(value, list) or len(value) > ROWS * COLS:
        raise ValueError("Некорректный список итоговых фишек")
    if any(not isinstance(item, Mapping) for item in value):
        raise ValueError("Некорректная итоговая фишка")
    items = tuple(parse_element(item) for item in value)
    if len({item.cell for item in items}) != len(items):
        raise ValueError("Повтор клетки в итоговом обновлении")
    return items


def _clean(value: Any, depth: int = 0) -> Any:
    if depth > 16:
        raise ValueError("Слишком глубокая структура игрового сообщения")
    if isinstance(value, Mapping):
        result = {}
        for key, child in value.items():
            if key not in _FIELDS:
                continue
            if key in ("targets", "clears", "targetTypes", "collectTypes"):
                result[key] = dict(counters(child))
            elif key == "refreshElems":
                result[key] = [item.to_dict() for item in _refresh_elements(child)]
            else:
                result[key] = _clean(_object(child), depth + 1)
        return result
    if isinstance(value, list):
        if len(value) > 2048:
            raise ValueError("Слишком большой список игрового сообщения")
        return [_clean(item, depth + 1) for item in value]
    if value is None or type(value) in (int, bool):
        return value
    return None


@dataclass(frozen=True, slots=True)
class CollectorServerEvent:
    kind: str
    data: Mapping[str, Any]
    round_key: bytes | None = None


def extract_match3_server_events(root: Any) -> tuple[CollectorServerEvent, ...]:
    # Round identity is compared transiently, never displayed or saved.
    round_key = None
    envelopes = tuple(_envelopes(root))
    for env in envelopes:
        bid = env.get("battleId")
        if type(bid) in (int, str) and len(str(bid)) <= 128:
            round_key = hashlib.sha256(str(bid).encode("utf-8")).digest()
            break
    result = []
    for env in envelopes:
        relevant = "tripleBatchActions" in env or all(key in env for key in ("elems", "shapes", "count", "maxCount"))
        if relevant and any(type(parent.get("result")) is int and parent["result"] != 0
                            for parent in envelopes):
            return (CollectorServerEvent("rejected", {}, round_key),)
        if "tripleBatchActions" in env:
            result.append(CollectorServerEvent("delta", _clean({k: v for k, v in env.items()
                                                                  if k in _DELTA_FIELDS}), round_key))
            break
        if all(key in env for key in ("elems", "shapes", "count", "maxCount")):
            result.append(CollectorServerEvent("snapshot", parse_collector_payload(env).to_dict(), round_key))
            break
    return tuple(result)


def extract_match3_client_actions(
    root: Any, *, transport_route: tuple[int, int] | None = None,
) -> tuple[tuple[int, int, int], ...]:
    if transport_route is not None:
        destination, command = transport_route
        if destination != _COLLECTOR_DESTINATION:
            return ()
        # The binary envelope is authoritative. A nested JSON object cannot
        # rebind its destination or reinterpret this frame as a different move.
        for env, _dest, _cmd, _routed in _command_envelopes(root, _CLIENT_CONTAINERS):
            for key, expected in (("dest", destination), ("destination", destination),
                                  ("cmd", command), ("command", command)):
                if key in env and (type(env[key]) is not int or env[key] != expected):
                    raise ValueError("Маршрут JSON не соответствует заголовку хода")
        root = {"dest": destination, "cmd": command, "clientData": root}
    outer = _object(root)
    if isinstance(outer, Mapping):
        destination = outer.get("dest", outer.get("destination"))
        if type(destination) is int and destination != _COLLECTOR_DESTINATION:
            return ()
    result = []
    for env, destination, command, routed in _command_envelopes(root, _CLIENT_CONTAINERS):
        if "battleId" in env and "row" in env and "col" in env:
            if type(destination) is int and destination != _COLLECTOR_DESTINATION:
                continue
            row, col = position(env)
            if routed:
                if (type(destination) is not int or destination != _COLLECTOR_DESTINATION
                        or type(command) is not int or command not in _CLIENT_COMMAND_DIRECTIONS):
                    raise ValueError("Неизвестная команда хода Главного Коллекционера")
                kind = _CLIENT_COMMAND_DIRECTIONS[command]
                if "type" in env and integer(env["type"], maximum=4) != kind:
                    raise ValueError("Направление не соответствует команде хода")
            else:
                # Compatibility with explicit normalized action fixtures only.
                # A native request omits type: direction comes from its command.
                if "type" not in env:
                    raise ValueError("Неизвестное направление хода")
                kind = integer(env["type"], maximum=4)
            result.append((row, col, kind))
    return tuple(dict.fromkeys(result))


class Match3TcpAssembler:
    def __init__(self, *, server_transport: bool = True) -> None:
        self._segments: dict[int, bytes] = {}
        self._consumed: int | None = None
        self._flow = None
        self.server_transport = server_transport
        self.latest_json_shape: tuple[str, ...] = ()
        self.last_decode_issue = ""
        self.waiting_gap = False
        self._native_client_transport = False

    def reset(self) -> None:
        self._segments.clear()
        self._consumed = None
        self._flow = None
        self.latest_json_shape = ()
        self.last_decode_issue = ""
        self.waiting_gap = False
        self._native_client_transport = False

    def _client_frame(self, payload: bytes) -> tuple[str, Any, int, tuple[int, int] | None] | None:
        """Recognize the observed 29-byte envelope before any JSON scanning.

        Native GET_MID established dest at16, command at20, body length at25;
        both declared lengths are checked. The opaque sequence is never parsed.
        None selects the legacy bounded JSON scanner for non-native fixtures.
        """
        if not payload or payload[0] < 128:
            if self._native_client_transport:
                raise ValueError("Нет клиентского заголовка")
            return None
        if len(payload) < 2:
            return ("incomplete", None, 0, None)
        if payload[1] not in b" \t\r\n":
            if self._native_client_transport:
                raise ValueError("Нет клиентской границы кадра")
            return None
        if len(payload) < 8:
            return ("incomplete", None, 0, None)
        following = int.from_bytes(payload[4:8], "big")
        if len(payload) < 29:
            if following >= 21 or self._native_client_transport:
                return ("incomplete", None, 0, None)
            return None
        destination = int.from_bytes(payload[16:20], "big")
        command = int.from_bytes(payload[20:24], "big")
        size = int.from_bytes(payload[25:29], "big")
        native = self._native_client_transport or destination == _COLLECTOR_DESTINATION
        if following != size + 21 or size > 65536:
            if native:
                raise ValueError("Некорректная длина клиентского кадра")
            return None
        self._native_client_transport = True
        if len(payload) < 29 + size:
            return ("incomplete", None, 0, None)
        body = payload[29:29 + size].strip()
        if not body.startswith((b"{", b"[")):
            return ("discard", None, 29 + size, None)
        root = json.loads(body.decode("utf-8"))
        if not isinstance(root, Mapping):
            raise ValueError("Неизвестный корень клиентского кадра")
        return ("complete", root, 29 + size, (destination, command))

    def feed_record(self, record: TcpPayloadRecord) -> tuple[Any, ...]:
        result = []
        try:
            if not record.payload:
                return ()
            if self._flow is not None and record.flow != self._flow:
                raise ValueError("Поток изменился")
            self._flow = record.flow
            start, payload = record.sequence, record.payload
            if self._consumed is not None:
                if start + len(payload) <= self._consumed:
                    return ()
                if start < self._consumed:
                    payload, start = payload[self._consumed - start:], self._consumed
            for offset, existing in self._segments.items():
                lo, hi = max(start, offset), min(start + len(payload), offset + len(existing))
                if lo < hi and payload[lo - start:hi - start] != existing[lo - offset:hi - offset]:
                    raise ValueError("Конфликт TCP-повтора")
            if len(payload) > len(self._segments.get(start, b"")):
                self._segments[start] = payload
            if len(self._segments) > 4096 or sum(map(len, self._segments.values())) > 1024 * 1024:
                raise ValueError("Превышен буфер TCP")
            chunks = TcpJsonAssembler._assemble_chunks_with_offsets(self._segments)
            self.waiting_gap = len(chunks) > 1 or (self._consumed is not None and chunks[0][0] != self._consumed)
            # Never decode a later, disconnected chunk while an earlier root is incomplete.
            offset, chunk = chunks[0]
            if self._consumed is not None and offset != self._consumed:
                return ()
            if self.server_transport and self._consumed is None:
                # Initial capture may start in the middle of a body. Only a complete
                # transport header establishes a server root; nested plain JSON cannot.
                boundary = _SERVER_HEADER.search(chunk)
                if boundary is None:
                    if len(chunk) > 4096:
                        raise ValueError("Нет границы серверного кадра")
                    return ()
                marker = boundary.start()
                if marker > 4096:
                    raise ValueError("Слишком длинный префикс")
                offset += marker
                chunk = chunk[marker:]
            if self.server_transport:
                # Server roots must always be declared by the binary envelope,
                # including after a previously consumed frame.
                bodies, end = [], None
                cursor = 0
                while cursor < len(chunk):
                    remaining = chunk[cursor:]
                    if remaining[0] < 128 or (len(remaining) >= 2 and remaining[1] not in b" \t\r\n"):
                        raise ValueError("Нет серверного заголовка")
                    if len(remaining) < 47:
                        break
                    size = int.from_bytes(remaining[43:47], "big")
                    if int.from_bytes(remaining[4:8], "big") != size + 39 or size > 65536:
                        raise ValueError("Некорректная длина серверного кадра")
                    if len(remaining) < 47 + size:
                        break
                    body = remaining[47:47 + size].strip()
                    if body.startswith((b"{", b"[")):
                        bodies.append(body)
                    cursor += 47 + size
                    end = cursor
            else:
                # Native outbound headers carry direction outside the JSON.
                # Keep the header until its entire declared body has arrived;
                # only legacy unframed/short-header fixtures use JSON scanning.
                scanner = _BlockStackerClientFrame(validate_root_start=True)
                bodies, end = [], None
                cursor = 0
                while cursor < len(chunk):
                    native = self._client_frame(chunk[cursor:])
                    if native is None:
                        action, root, consumed = scanner.next_action(
                            chunk[cursor:], anchored=self._consumed is not None or cursor > 0)
                        route = None
                    else:
                        action, root, consumed, route = native
                    if action == "complete":
                        bodies.append((root, route))
                    if action in ("complete", "discard"):
                        cursor += consumed
                        end = cursor
                        continue
                    if action == "incomplete" and consumed:
                        end = cursor + consumed
                    break
            if end is not None:
                self._consumed = offset + end
                retained = {}
                for seq, data in self._segments.items():
                    if seq + len(data) > self._consumed:
                        trim = max(0, self._consumed - seq)
                        retained[seq + trim] = data[trim:]
                self._segments = retained
            for body in bodies:
                if self.server_transport:
                    root, route = json.loads(body.decode("utf-8")), None
                else:
                    root, route = body
                self.latest_json_shape = summarize_match3_json_shape(root)
                try:
                    events = (extract_match3_server_events(root) if self.server_transport
                              else extract_match3_client_actions(root, transport_route=route))
                    if events:
                        self.last_decode_issue = ""
                    result.extend(events)
                except (ValueError, TypeError, KeyError):
                    # A valid transport frame with an unsupported board schema
                    # invalidates recommendations, but does not kill listening.
                    self.last_decode_issue = "board_schema" if self.server_transport else "action_schema"
                    result.append(CollectorServerEvent("invalid", {}) if self.server_transport else None)
        except (ValueError, TypeError, RecursionError, KeyError, UnicodeError):
            raise ValueError("Не удалось разобрать сообщение Главного Коллекционера") from None
        return tuple(result)


@dataclass(frozen=True, slots=True)
class CollectorReducerOutcome:
    status: str
    snapshot: CollectorState | None
    revision: int
    current: bool
    message: str = ""


class Match3StateReducer:
    def __init__(self) -> None:
        self.reset()

    def reset(self) -> None:
        self.current: CollectorState | None = None
        self.revision = 0
        self.board_current = False
        self._round_key: bytes | None = None
        self._pending: tuple[int, int, int] | None = None
        self._seen: deque[bytes] = deque(maxlen=128)
        self._supply_sns: set[int] = set()
        self._sync_required = True

    def _outcome(self, status: str, message: str = "") -> CollectorReducerOutcome:
        return CollectorReducerOutcome(status, self.current, self.revision, self.board_current, message)

    @property
    def pending_action(self) -> tuple[int, int, int] | None:
        return self._pending

    def invalidate(self, message: str, *, require_snapshot: bool = True) -> CollectorReducerOutcome:
        self.revision += 1
        self.board_current = False
        if require_snapshot:
            self._sync_required = True
            self._pending = None
        return self._outcome("waiting", message)

    def note_client_action(self, action: tuple[int, int, int]) -> CollectorReducerOutcome:
        if action is None:
            return self.invalidate("Неизвестный формат хода. Ожидание полного поля")
        if self.current is None or self._sync_required:
            return self.invalidate("Ожидание полного поля перед обработкой хода")
        if self._pending is not None:
            self._pending = None
            return self.invalidate("Несколько ходов без подтверждения; нужен полный снимок")
        self._pending = action
        return self.invalidate("Ход замечен. Ожидание серверного поля…", require_snapshot=False)

    def apply(self, event: CollectorServerEvent) -> CollectorReducerOutcome:
        signature = hashlib.sha256(json.dumps(event.data, sort_keys=True).encode()).digest()
        if event.round_key != self._round_key and event.round_key is not None:
            self.current = None
            self.board_current = False
            self._pending = None
            self._seen.clear()
            self._supply_sns.clear()
            self._sync_required = True
            self._round_key = event.round_key
        if signature in self._seen and (event.kind != "snapshot" or self.board_current or self._pending is not None):
            return self._outcome("duplicate")
        try:
            if event.kind == "invalid":
                return self.invalidate("Неизвестная структура игрового поля. Ожидание полного снимка")
            if event.kind == "rejected":
                return self.invalidate("Ход отклонён. Ожидание полного поля")
            if event.kind == "snapshot":
                candidate = parse_collector_payload(event.data)
                if self.current is not None and candidate.count < self.current.count:
                    return self._outcome("ignored")
                if self._pending is not None and self.current is not None and candidate.count <= self.current.count:
                    return self._outcome("ignored")
            elif event.kind == "delta":
                if self.current is None or self._sync_required:
                    return self.invalidate("Ожидание полного поля: обновление пришло раньше снимка")
                count = integer(event.data.get("count"))
                if count <= self.current.count:
                    return self._outcome("ignored")
                if count != self.current.count + 1:
                    return self.invalidate("Пропущено обновление. Откройте поле заново для полного снимка")
                candidate, supply_sns = self._delta(event.data)
            else:
                return self._outcome("ignored")
        except (ValueError, TypeError, KeyError, AttributeError):
            return self.invalidate("Неполное или неизвестное обновление. Ожидание полного поля")
        self.current = candidate
        self.board_current = True
        self._sync_required = False
        if event.kind == "snapshot":
            self._supply_sns.clear()
        else:
            self._supply_sns = supply_sns
        self.revision += 1
        self._pending = None
        self._seen.append(signature)
        return self._outcome("snapshot_applied" if event.kind == "snapshot" else "move_applied")

    def _delta(self, data: Mapping[str, Any]) -> tuple[CollectorState, set[int]]:
        assert self.current is not None
        elements = {item.cell: item for item in self.current.elements}
        shapes = {item.shape_id: item for item in self.current.shapes}
        swap = self._pending
        if "row" in data and "col" in data and "type" in data:
            r, c = position(data)
            swap = (r, c, integer(data["type"], maximum=4))
            if self._pending is not None and swap != self._pending:
                raise ValueError("Ответ не соответствует ожидаемому ходу")
        if swap is None:
            raise ValueError("Неизвестный исходный обмен")
        r, c, direction = swap
        if direction:
            dr, dc = _DIRECTIONS[direction]
            first, second = (r, c), (r + dr, c + dc)
            if first not in elements or second not in elements:
                raise ValueError("Нет фишек обмена")
            a, b = elements[first], elements[second]
            elements[first] = replace(b, row=r, col=c)
            elements[second] = replace(a, row=r + dr, col=c + dc)
        batches = data.get("tripleBatchActions")
        if not isinstance(batches, list) or len(batches) > 128:
            raise ValueError("Нет списка обновлений")
        seen_sn = set(self._supply_sns)
        for batch in batches:
            if not isinstance(batch, Mapping):
                raise ValueError("Нет объекта обновления")
            actions, supplies = batch.get("elemActions", []), batch.get("elemSupplies", [])
            if not isinstance(actions, list) or not isinstance(supplies, list):
                raise ValueError("Некорректные списки обновлений")
            for action in actions:
                if not isinstance(action, Mapping) or not isinstance(action.get("elems"), list):
                    raise ValueError("Нет списка действий")
                for raw in action["elems"]:
                    if not isinstance(raw, Mapping):
                        raise ValueError("Некорректное действие")
                    body = raw.get("content")
                    if not isinstance(body, Mapping):
                        raise ValueError("Нет тела обновления")
                    if raw.get("type") == 0:
                        cell = position(body)
                        if cell not in elements:
                            raise ValueError("Нет удаляемой фишки")
                        del elements[cell]
                    elif raw.get("type") == 1:
                        shape_id = integer(body.get("id"))
                        if shape_id not in shapes:
                            raise ValueError("Нет изменяемой фигуры")
                        previous = shapes[shape_id]
                        updated = previous.to_dict()
                        updated.update({key: body[key] for key in ("state", "elemType", "colorId", "posList")
                                        if key in body})
                        shape = parse_shape(updated)
                        # Blocking obstacles can be represented in both collections.
                        # Keep their underlying elems in sync when a shape disappears
                        # or the server removes a segment from its position list.
                        for cell in previous.cells:
                            item = elements.get(cell)
                            if previous.kind in OBSTACLE_TYPES and item is not None and item.kind in OBSTACLE_TYPES:
                                if shape.state and cell in shape.cells and shape.kind in OBSTACLE_TYPES:
                                    elements[cell] = replace(item, kind=shape.kind, color=shape.color, state=shape.state)
                                else:
                                    del elements[cell]
                        shapes[shape_id] = shape
                    else:
                        raise ValueError("Неизвестное действие")
            for supply in supplies:
                if not isinstance(supply, Mapping):
                    raise ValueError("Некорректное пополнение")
                if "sn" in supply:
                    sn = integer(supply["sn"])
                    if sn and sn in seen_sn:
                        continue
                    if sn:
                        seen_sn.add(sn)
                body = supply.get("content")
                if not isinstance(body, Mapping):
                    raise ValueError("Нет тела пополнения")
                if supply.get("supplyType") == 0:
                    item = parse_element(body)
                    elements[item.cell] = item
                elif supply.get("supplyType") == 1:
                    source, target = position(body.get("from")), position(body.get("to"))
                    if source not in elements or (source != target and target in elements):
                        raise ValueError("Неизвестное перемещение")
                    elements[target] = replace(elements.pop(source), row=target[0], col=target[1])
                else:
                    raise ValueError("Неизвестное пополнение")
        if len(seen_sn) > 8192:
            raise ValueError("Нужен новый снимок для сброса номеров пополнений")
        # Native ParseRoundInfo/RefreshPuzzleBoard applies these cell styles
        # after all removal and supply batches. This can be a partial overlay,
        # so untouched cells and obstacle shapes must remain in place.
        for item in _refresh_elements(data.get("refreshElems")):
            elements[item.cell] = item
        candidate = parse_collector_payload({
            "elems": [item.to_dict() for item in elements.values()],
            "shapes": [item.to_dict() for item in shapes.values() if item.state],
            "count": data["count"], "maxCount": data.get("maxCount", self.current.max_count),
            "targets": {**dict(self.current.targets), **data.get("targets", {})},
            "clears": {**dict(self.current.clears), **data.get("clears", {})},
            "targetTypes": {**dict(self.current.target_types), **data.get("targetTypes", {})},
            "collectTypes": {**dict(self.current.collect_types), **data.get("collectTypes", {})},
        })
        return candidate, seen_sn
