from __future__ import annotations

from collections import deque
from dataclasses import dataclass
import json
import re
from typing import Any, Mapping

from .tidy_master import (
    DEFAULT_TEMP_CAPACITY,
     DEFAULT_TIME_LIMIT_SECONDS,
    TidyBoardState,
    TidyCart,
    TidyCartSection,
    TidyStack,
)
from .tidy_master_layouts import (
    battle_layout_digest,
    infer_sort_type_from_raw,
    lookup_local_boxes_sort_layout_by_digest,
    sort_type_for_pass_id,
)
from .traffic_json import (
    TcpFlow,
    TcpJsonAssembler,
    TcpPayloadRecord,
    _server_transport_json_bodies,
)


TIDY_MASTER_DESTINATION = 1135
MINIGAMECENTER_DESTINATION = 1113
TIDY_MASTER_MINIGAME_TYPE = 9

TIDY_CMD_START = 2
TIDY_CMD_VIEW = 101
TIDY_CMD_CLICK = 102
TIDY_CMD_MAGNET = 103
TIDY_CMD_SKIP = 104
TIDY_CMD_RECYCLE = 105
TIDY_CMD_QUIT = 107

MAX_BOXES = 32
MAX_BOOKS_PER_BOX = 64
MAX_TEMP_CAPACITY = 64
MAX_CLIENT_BODY_BYTES = 64 * 1024

_SHAPE_KEY = re.compile(r"[A-Za-z][A-Za-z0-9_]{0,63}\Z")
_SENSITIVE_TERMS = (
    "holder",
    "only",
    "token",
    "auth",
    "session",
    "cookie",
    "password",
    "secret",
    "user",
    "account",
    "uid",
    "player",
)
_ENVELOPE_CONTAINERS = (
    "serverData",
    "data",
    "body",
    "payload",
    "response",
    "message",
    "content",
    "instructions",
    "events",
    "list",
)
_TIDY_DIAGNOSTIC_KEYS = frozenset(
    {
        "selectionZone",
        "shelfZone",
        "nextShelfZone",
        "tempZone",
        "tempZoneNum",
        "actionDtoList",
        "newShelfZone",
        "newNextShelfZone",
        "boxNum",
    }
)


@dataclass(frozen=True, slots=True)
class TidyMasterClientAction:
    kind: str  # "click" | "magnet" | "skip" | "recycle"
    box_num: int | None = None


@dataclass(frozen=True, slots=True)
class _WireBook:
    wire_id: int
    color: int


@dataclass(frozen=True, slots=True)
class _WireShelfSection:
    color: int
    capacity: int
    locked: bool
    books: tuple[_WireBook, ...]


@dataclass(frozen=True, slots=True)
class _WireActionDto:
    action_type: int
    box_to_card_ids: tuple[tuple[int, tuple[int, ...]], ...] = ()
    card_ids: tuple[int, ...] = ()
    new_shelf: tuple[_WireShelfSection, ...] | None = None
    new_next_shelf: tuple[_WireShelfSection, ...] | None = None


@dataclass(frozen=True, slots=True)
class _TidyWireEvent:
    kind: str  # "full_snapshot" | "round_actions" | "rejected"
    source: str = "snapshot"
    sn: int | None = None
    pass_id: int | None = None
    sort_type: int | None = None
    layout_id: int | None = None
    layout_lookup_digest: str | None = None
    temp_capacity: int = DEFAULT_TEMP_CAPACITY
    boxes: tuple[tuple[int, tuple[_WireBook, ...]], ...] = ()
    temp_books: tuple[_WireBook, ...] = ()
    shelf: tuple[_WireShelfSection, ...] = ()
    next_shelf: tuple[_WireShelfSection, ...] = ()
    actions: tuple[_WireActionDto, ...] = ()
    pass_status: int = 0
    error_code: int | None = None


@dataclass(frozen=True, slots=True)
class TidyMasterBoardSnapshot:
    """Secret-free Tidy Master board snapshot safe for UI and solver."""

    board: TidyBoardState
    revision: int
    sn: int = 0
    pass_id: int | None = None
    sort_type: int | None = None
    layout_lookup_digest: str | None = None
    source: str = "snapshot"
    is_win: bool = False
    sync_required: bool = False

    def to_solver_payload(
        self,
        *,
        time_limit_seconds: float = DEFAULT_TIME_LIMIT_SECONDS,
    ) -> dict[str, Any]:
        return self.board.to_solver_payload(time_limit_seconds=time_limit_seconds)


@dataclass(frozen=True, slots=True)
class TidyMasterReducerOutcome:
    status: str
    # "snapshot_applied" | "move_applied" | "booster_applied" | "move_desync"
    # | "sync_required" | "duplicate" | "rejected"
    snapshot: TidyMasterBoardSnapshot | None
    changed: bool
    clicked_box_num: int | None = None
    moved_color: int | None = None
    moved_count: int = 0
    cart_advanced: bool = False
    booster_kind: str | None = None
    error_code: int | None = None


def _optional_int(mapping: Mapping[str, Any], key: str) -> int | None:
    value = mapping.get(key)
    if type(value) is int and -(1 << 62) <= value <= (1 << 62):
        return value
    return None


def summarize_tidy_master_json_shape(value: Any, *, max_paths: int = 40) -> tuple[str, ...]:
    """Extracts value-free JSON key paths and types, stripping holderId, onlyId, and account fields."""
    paths: list[str] = []

    def kind_of(item: Any) -> str:
        if item is None:
            return "null"
        if type(item) is bool:
            return "bool"
        if isinstance(item, (int, float)):
            return "number"
        if isinstance(item, str):
            return "string"
        if isinstance(item, Mapping):
            return "object"
        if isinstance(item, list):
            return "array"
        return "other"

    def visit(node: Any, prefix: str, depth: int) -> None:
        if len(paths) >= max_paths or depth > 6:
            return
        if isinstance(node, Mapping):
            for raw_key in list(node.keys())[:24]:
                if len(paths) >= max_paths:
                    return
                key = str(raw_key)
                lowered = key.lower()
                if not _SHAPE_KEY.match(key) or any(term in lowered for term in _SENSITIVE_TERMS):
                    continue
                child = node[raw_key]
                path = f"{prefix}.{key}" if prefix else key
                paths.append(f"{path}:{kind_of(child)}")
                visit(child, path, depth + 1)
        elif isinstance(node, list) and node:
            first = node[0]
            path = f"{prefix}[]"
            paths.append(f"{path}:{kind_of(first)}")
            visit(first, path, depth + 1)

    visit(value, "", 0)
    return tuple(paths)


def _parse_wire_book(raw: Any, fallback_id: int) -> _WireBook:
    if not isinstance(raw, Mapping):
        raise ValueError("cardDto entry must be an object")
    color = _optional_int(raw, "color")
    if color is None or not (1 <= color <= 32):
        raise ValueError(f"Invalid book color in wire DTO: {raw.get('color')!r}")
    wire_id = _optional_int(raw, "onlyId")
    if wire_id is None:
        wire_id = fallback_id
    return _WireBook(wire_id=wire_id, color=color)


def _parse_wire_shelf(raw_list: Any, id_seed: int) -> tuple[tuple[_WireShelfSection, ...], int]:
    if not isinstance(raw_list, list):
        raise ValueError("Shelf zone must be a list")
    sections: list[_WireShelfSection] = []
    cur_seed = id_seed
    for entry in raw_list[:8]:
        if not isinstance(entry, Mapping):
            raise ValueError("shelfGridDto must be an object")
        color = _optional_int(entry, "color")
        num = _optional_int(entry, "num")
        if color is None or color < 0:
            raise ValueError("Invalid shelfGridDto.color")
        if num is None or not (1 <= num <= 64):
            raise ValueError("Invalid shelfGridDto.num")
        lock_status = _optional_int(entry, "lockStatus")
        locked = bool(lock_status == 1)
        raw_cards = entry.get("cardDtoList")
        books: list[_WireBook] = []
        if isinstance(raw_cards, list):
            for item in raw_cards[:num]:
                cur_seed -= 1
                books.append(_parse_wire_book(item, cur_seed))
        sections.append(
            _WireShelfSection(
                color=color,
                capacity=num,
                locked=locked,
                books=tuple(books),
            )
        )
    return tuple(sections), cur_seed


def _is_full_snapshot_node(node: Mapping[str, Any]) -> bool:
    return (
        isinstance(node.get("selectionZone"), list)
        and isinstance(node.get("shelfZone"), list)
        and ("tempZone" in node or "tempZoneNum" in node)
    )


def _is_round_action_node(node: Mapping[str, Any]) -> bool:
    return isinstance(node.get("actionDtoList"), list)


def _parse_full_snapshot_event(
    node: Mapping[str, Any],
    *,
    source: str,
    outer_pass_id: int | None = None,
    outer_battle_digest: str | None = None,
) -> _TidyWireEvent:
    seed = -1
    raw_selection = node.get("selectionZone")
    if not isinstance(raw_selection, list) or len(raw_selection) > MAX_BOXES:
        raise ValueError("Invalid selectionZone list")

    boxes: list[tuple[int, tuple[_WireBook, ...]]] = []
    seen_boxes: set[int] = set()
    for idx, box_dto in enumerate(raw_selection, start=1):
        if not isinstance(box_dto, Mapping):
            raise ValueError("boxDto must be an object")
        box_num = _optional_int(box_dto, "num")
        if box_num is None:
            box_num = idx
        if not (1 <= box_num <= 64) or box_num in seen_boxes:
            raise ValueError(f"Invalid or duplicate boxDto.num: {box_num}")
        seen_boxes.add(box_num)
        raw_cards = box_dto.get("cardDtoList", [])
        if not isinstance(raw_cards, list) or len(raw_cards) > MAX_BOOKS_PER_BOX:
            raise ValueError("Invalid boxDto.cardDtoList")
        books: list[_WireBook] = []
        for item in raw_cards:
            seed -= 1
            books.append(_parse_wire_book(item, seed))
        boxes.append((box_num, tuple(books)))
    boxes.sort(key=lambda pair: pair[0])

    temp_capacity = _optional_int(node, "tempZoneNum") or DEFAULT_TEMP_CAPACITY
    if not (1 <= temp_capacity <= MAX_TEMP_CAPACITY):
        temp_capacity = DEFAULT_TEMP_CAPACITY

    raw_temp = node.get("tempZone", [])
    if not isinstance(raw_temp, list) or len(raw_temp) > MAX_TEMP_CAPACITY:
        raise ValueError("Invalid tempZone")
    temp_books: list[_WireBook] = []
    for item in raw_temp:
        seed -= 1
        temp_books.append(_parse_wire_book(item, seed))

    shelf, seed = _parse_wire_shelf(node.get("shelfZone", []), seed)
    next_shelf_raw = node.get("nextShelfZone", [])
    next_shelf, seed = (
        _parse_wire_shelf(next_shelf_raw, seed)
        if isinstance(next_shelf_raw, list)
        else ((), seed)
    )

    pass_id = _optional_int(node, "passId") or outer_pass_id
    sort_type = infer_sort_type_from_raw(node) or sort_type_for_pass_id(pass_id)
    local_digest = battle_layout_digest(_optional_int(node, "holderId")) or outer_battle_digest
    explicit_layout_id = (
        _optional_int(node, "layoutId")
        or _optional_int(node, "layout_id")
        or lookup_local_boxes_sort_layout_by_digest(local_digest)
    )
    sn = _optional_int(node, "sn")
    pass_status = _optional_int(node, "passStatus") or 0

    return _TidyWireEvent(
        kind="full_snapshot",
        source=source,
        sn=0 if sn is None else sn,
        pass_id=pass_id,
        sort_type=sort_type,
        layout_id=explicit_layout_id,
        layout_lookup_digest=local_digest,
        temp_capacity=temp_capacity,
        boxes=tuple(boxes),
        temp_books=tuple(temp_books),
        shelf=shelf,
        next_shelf=next_shelf,
        pass_status=pass_status,
    )


def _parse_card_id_list(raw: Any) -> tuple[int, ...]:
    if not isinstance(raw, list):
        return ()
    out: list[int] = []
    for item in raw[:128]:
        if type(item) is int:
            out.append(item)
        elif isinstance(item, str) and item.strip().lstrip("-").isdigit():
            out.append(int(item.strip()))
    return tuple(out)


def _parse_box_to_card_ids(raw: Any) -> tuple[tuple[int, tuple[int, ...]], ...]:
    if not isinstance(raw, Mapping):
        return ()
    pairs: list[tuple[int, tuple[int, ...]]] = []
    for raw_key, raw_ids in raw.items():
        key_str = str(raw_key).strip()
        if not key_str.isdigit():
            continue
        box_num = int(key_str)
        if not (1 <= box_num <= 64):
            continue
        pairs.append((box_num, _parse_card_id_list(raw_ids)))
    pairs.sort(key=lambda item: item[0])
    return tuple(pairs)


def _parse_round_action_event(node: Mapping[str, Any], *, source: str) -> _TidyWireEvent:
    raw_actions = node.get("actionDtoList")
    if not isinstance(raw_actions, list):
        raise ValueError("actionDtoList must be a list")
    seed = -10_000
    parsed_actions: list[_WireActionDto] = []
    for raw_act in raw_actions[:64]:
        if not isinstance(raw_act, Mapping):
            continue
        act_type = _optional_int(raw_act, "type")
        if act_type is None or not (1 <= act_type <= 9):
            continue
        data = raw_act.get("data")
        data_map: Mapping[str, Any] = data if isinstance(data, Mapping) else {}
        box_map = _parse_box_to_card_ids(data_map.get("boxNum2CardIdList"))
        card_ids = _parse_card_id_list(data_map.get("cardIdList"))
        new_shelf: tuple[_WireShelfSection, ...] | None = None
        new_next_shelf: tuple[_WireShelfSection, ...] | None = None
        if act_type == 4:
            if isinstance(data_map.get("newShelfZone"), list):
                new_shelf, seed = _parse_wire_shelf(data_map["newShelfZone"], seed)
            else:
                new_shelf = ()
            if isinstance(data_map.get("newNextShelfZone"), list):
                new_next_shelf, seed = _parse_wire_shelf(data_map["newNextShelfZone"], seed)
            else:
                new_next_shelf = ()
        parsed_actions.append(
            _WireActionDto(
                action_type=act_type,
                box_to_card_ids=box_map,
                card_ids=card_ids,
                new_shelf=new_shelf,
                new_next_shelf=new_next_shelf,
            )
        )

    sn = _optional_int(node, "sn")
    pass_status = _optional_int(node, "passStatus") or 0
    if node.get("bizResult") is not None and pass_status == 0:
        # In APK UpdateWins: bizResult accompanies terminal round result if passStatus==1
        biz = node.get("bizResult")
        if isinstance(biz, Mapping) and _optional_int(biz, "passStatus") == 1:
            pass_status = 1

    return _TidyWireEvent(
        kind="round_actions",
        source=source,
        sn=sn,
        actions=tuple(parsed_actions),
        pass_status=pass_status,
    )


def _extract_error_code(node: Mapping[str, Any]) -> int | None:
    for key in ("errorCode", "errCode", "ret", "result", "code"):
        val = _optional_int(node, key)
        if val is not None and val != 0:
            return val
    return None


def _has_tidy_context(root: Mapping[str, Any]) -> bool:
    dest = _optional_int(root, "dest") or _optional_int(root, "destination")
    if dest == TIDY_MASTER_DESTINATION:
        return True
    cmd = _optional_int(root, "cmd") or _optional_int(root, "command")
    if dest == MINIGAMECENTER_DESTINATION and cmd == 3:
        server_data = root.get("serverData")
        if isinstance(server_data, Mapping):
            pass_dto = server_data.get("passDto")
            if isinstance(pass_dto, Mapping) and _optional_int(pass_dto, "type") == TIDY_MASTER_MINIGAME_TYPE:
                return True
    if any(k in root for k in _TIDY_DIAGNOSTIC_KEYS):
        return True
    for key in ("serverData", "data", "content", "passDto"):
        sub = root.get(key)
        if isinstance(sub, Mapping) and any(k in sub for k in _TIDY_DIAGNOSTIC_KEYS):
            return True
    return False


def extract_tidy_master_server_events(payload: Any) -> list[_TidyWireEvent]:
    """Extracts normalized Tidy Master wire events from decoded server JSON."""
    if isinstance(payload, str):
        stripped = payload.strip()
        if not stripped.startswith("{"):
            return []
        try:
            payload = json.loads(stripped)
        except json.JSONDecodeError:
            return []

    if not isinstance(payload, Mapping):
        return []

    events: list[_TidyWireEvent] = []
    visited: set[int] = set()

    dest = _optional_int(payload, "dest") or _optional_int(payload, "destination")
    cmd = _optional_int(payload, "cmd") or _optional_int(payload, "command")

    def walk(
        node: Any,
        source_hint: str,
        outer_pass_id: int | None,
        outer_battle_digest: str | None,
        depth: int,
    ) -> None:
        if depth > 6 or not isinstance(node, Mapping):
            return
        obj_id = id(node)
        if obj_id in visited:
            return
        visited.add(obj_id)

        local_pass_id = _optional_int(node, "passId") or outer_pass_id
        local_digest = battle_layout_digest(_optional_int(node, "holderId")) or outer_battle_digest

        # Check Minigamecenter passDto wrapper (type == 9 -> miniGameDto)
        pass_dto = node.get("passDto")
        if isinstance(pass_dto, Mapping):
            p_type = _optional_int(pass_dto, "type")
            p_pass_id = _optional_int(pass_dto, "passId") or local_pass_id
            p_digest = battle_layout_digest(_optional_int(pass_dto, "holderId")) or local_digest
            mini_dto = pass_dto.get("miniGameDto")
            if isinstance(mini_dto, Mapping) and (
                p_type == TIDY_MASTER_MINIGAME_TYPE or _is_full_snapshot_node(mini_dto)
            ):
                if _is_full_snapshot_node(mini_dto):
                    events.append(
                        _parse_full_snapshot_event(
                            mini_dto,
                            source="minigamecenter_start",
                            outer_pass_id=p_pass_id,
                            outer_battle_digest=p_digest,
                        )
                    )
                    return
            if _is_full_snapshot_node(pass_dto):
                events.append(
                    _parse_full_snapshot_event(
                        pass_dto,
                        source="tidymaster_start",
                        outer_pass_id=p_pass_id,
                        outer_battle_digest=p_digest,
                    )
                )
                return

        if _is_full_snapshot_node(node):
            src = (
                "tidymaster_view"
                if cmd == TIDY_CMD_VIEW
                else "tidymaster_start"
                if cmd == TIDY_CMD_START
                else source_hint
            )
            events.append(
                _parse_full_snapshot_event(
                    node,
                    source=src,
                    outer_pass_id=local_pass_id,
                    outer_battle_digest=local_digest,
                )
            )
            return

        if _is_round_action_node(node):
            src = (
                "magnet"
                if cmd == TIDY_CMD_MAGNET
                else "skip"
                if cmd == TIDY_CMD_SKIP
                else "recycle"
                if cmd == TIDY_CMD_RECYCLE
                else "click"
            )
            # Notice outer serverData may hold bizResult alongside content
            merged = node
            if "bizResult" in payload and "bizResult" not in node:
                merged = dict(node)
                merged["bizResult"] = payload["bizResult"]
            events.append(_parse_round_action_event(merged, source=src))
            return

        # Support TidyMasterTutorial stringified serverData if ever passed
        raw_srv_str = node.get("serverData")
        if isinstance(raw_srv_str, str) and raw_srv_str.strip().startswith("{"):
            try:
                decoded = json.loads(raw_srv_str)
            except json.JSONDecodeError:
                decoded = None
            if isinstance(decoded, Mapping):
                walk(decoded, "tutorial", local_pass_id, local_digest, depth + 1)

        for key in _ENVELOPE_CONTAINERS:
            child = node.get(key)
            if isinstance(child, Mapping):
                if key == "content" and "bizResult" in node and "bizResult" not in child:
                    enriched = dict(child)
                    enriched["bizResult"] = node["bizResult"]
                    walk(enriched, key, local_pass_id, local_digest, depth + 1)
                else:
                    walk(child, key, local_pass_id, local_digest, depth + 1)
            elif isinstance(child, list):
                for item in child[:16]:
                    if isinstance(item, Mapping):
                        walk(item, key, local_pass_id, local_digest, depth + 1)

    try:
        walk(payload, "snapshot", None, None, 0)
    except ValueError:
        return []

    if not events and _has_tidy_context(payload):
        err = _extract_error_code(payload)
        if err is None and isinstance(payload.get("serverData"), Mapping):
            err = _extract_error_code(payload["serverData"])
        if err is not None and (dest == TIDY_MASTER_DESTINATION or cmd in (2, 101, 102, 103, 104, 105)):
            events.append(_TidyWireEvent(kind="rejected", error_code=err))

    return events


def extract_tidy_master_client_actions(payload: Any) -> list[TidyMasterClientAction]:
    """Extracts client click/booster actions while stripping holderId."""
    if not isinstance(payload, Mapping):
        return []
    actions: list[TidyMasterClientAction] = []
    dest = _optional_int(payload, "dest") or _optional_int(payload, "destination")
    cmd = _optional_int(payload, "cmd") or _optional_int(payload, "command")

    def inspect(node: Mapping[str, Any]) -> None:
        box_num = _optional_int(node, "boxNum")
        if box_num is not None and 1 <= box_num <= 64:
            kind = "magnet" if cmd == TIDY_CMD_MAGNET else "click"
            actions.append(TidyMasterClientAction(kind=kind, box_num=box_num))
            return
        if dest == TIDY_MASTER_DESTINATION:
            if cmd == TIDY_CMD_SKIP:
                actions.append(TidyMasterClientAction(kind="skip"))
            elif cmd == TIDY_CMD_RECYCLE:
                actions.append(TidyMasterClientAction(kind="recycle"))
            elif cmd == TIDY_CMD_MAGNET:
                actions.append(TidyMasterClientAction(kind="magnet"))

    inspect(payload)
    if not actions:
        for key in ("clientData", "data", "params", "body", "payload", "req"):
            sub = payload.get(key)
            if isinstance(sub, Mapping):
                inspect(sub)
                if actions:
                    break
    return actions


@dataclass
class _MutableShelfSection:
    color: int
    capacity: int
    locked: bool
    books: list[_WireBook]

    @property
    def free_slots(self) -> int:
        return max(0, self.capacity - len(self.books))

    def to_domain(self) -> TidyCartSection:
        return TidyCartSection(
            color=self.color,
            capacity=self.capacity,
            count=min(self.capacity, len(self.books)),
            locked=self.locked,
        )


class TidyMasterStateReducer:
    """Reconstructs live Tidy Master board state from passive TCP JSON events."""

    def __init__(self) -> None:
        self.reset()

    def reset(self) -> None:
        self._initialized = False
        self._revision = 0
        self._sn: int = 0
        self._pass_id: int | None = None
        self._sort_type: int | None = None
        self._layout_id: int | None = None
        self._layout_lookup_digest: str | None = None
        self._temp_capacity: int = DEFAULT_TEMP_CAPACITY
        self._boxes: dict[int, list[_WireBook]] = {}
        self._temp: list[_WireBook] = []
        self._shelf: list[_MutableShelfSection] = []
        self._next_shelf: list[_MutableShelfSection] = []
        self._is_win: bool = False
        self._sync_required: bool = False
        self._source: str = "snapshot"
        self._recent_client_actions: deque[TidyMasterClientAction] = deque(maxlen=8)
        self._current: TidyMasterBoardSnapshot | None = None

    @property
    def current(self) -> TidyMasterBoardSnapshot | None:
        return self._current

    def note_client_action(self, action: TidyMasterClientAction) -> bool:
        self._recent_client_actions.append(action)
        return True

    def feed_server_payload(self, payload: Any) -> list[TidyMasterReducerOutcome]:
        outcomes: list[TidyMasterReducerOutcome] = []
        for event in extract_tidy_master_server_events(payload):
            outcomes.append(self.apply(event))
        return outcomes

    def apply(self, event: _TidyWireEvent) -> TidyMasterReducerOutcome:
        if event.kind == "rejected":
            return TidyMasterReducerOutcome(
                status="rejected",
                snapshot=self._current,
                changed=False,
                error_code=event.error_code,
            )

        if event.kind == "full_snapshot":
            self._initialized = True
            self._sn = event.sn if event.sn is not None else 0
            self._pass_id = event.pass_id
            self._sort_type = event.sort_type
            self._layout_id = event.layout_id
            self._layout_lookup_digest = event.layout_lookup_digest
            self._temp_capacity = event.temp_capacity
            self._boxes = {
                box_num: list(books) for box_num, books in event.boxes
            }
            self._temp = list(event.temp_books)
            self._shelf = [
                _MutableShelfSection(s.color, s.capacity, s.locked, list(s.books))
                for s in event.shelf
            ]
            self._next_shelf = [
                _MutableShelfSection(s.color, s.capacity, s.locked, list(s.books))
                for s in event.next_shelf
            ]
            self._is_win = bool(event.pass_status == 1 or (not self._shelf and self._all_clear()))
            self._sync_required = False
            self._source = event.source
            snap = self._build_snapshot()
            return TidyMasterReducerOutcome(
                status="snapshot_applied",
                snapshot=snap,
                changed=True,
            )

        if event.kind == "round_actions":
            if not self._initialized:
                self._sync_required = True
                return TidyMasterReducerOutcome(
                    status="sync_required",
                    snapshot=None,
                    changed=False,
                )

            if event.sn is not None:
                if event.sn <= self._sn:
                    return TidyMasterReducerOutcome(
                        status="duplicate",
                        snapshot=self._current,
                        changed=False,
                    )
                if event.sn > self._sn + 1:
                    self._sync_required = True

            clicked_box: int | None = None
            moved_color: int | None = None
            moved_count = 0
            cart_advanced = False
            booster_kind: str | None = (
                event.source if event.source in ("magnet", "skip", "recycle") else None
            )

            pickup_by_id: dict[int, _WireBook] = {}
            desync = self._sync_required

            for act in event.actions:
                t = act.action_type
                if t == 1:
                    # Pop from selectionZone into pickUpCards
                    for box_num, id_list in act.box_to_card_ids:
                        clicked_box = box_num
                        stack = self._boxes.setdefault(box_num, [])
                        popped = self._remove_from_list(stack, id_list)
                        if len(popped) != len(id_list):
                            desync = True
                        for wb in popped:
                            pickup_by_id[wb.wire_id] = wb
                            moved_color = wb.color
                        moved_count += len(popped)

                elif t == 2:
                    # Insert pickUpCards into tempZone grouped after last matching color
                    cards = self._take_from_pickup(pickup_by_id, act.card_ids)
                    if len(cards) != len(act.card_ids):
                        desync = True
                    for wb in cards:
                        self._insert_temp_grouped(wb)

                elif t == 3:
                    # Move pickUpCards into matching color section of shelfZone
                    cards = self._take_from_pickup(pickup_by_id, act.card_ids)
                    if len(cards) != len(act.card_ids):
                        desync = True
                    for wb in cards:
                        if not self._place_in_shelf(wb):
                            desync = True

                elif t == 4:
                    # Advance / replace shelfZone and nextShelfZone
                    cart_advanced = True
                    self._shelf = [
                        _MutableShelfSection(s.color, s.capacity, s.locked, list(s.books))
                        for s in (act.new_shelf or ())
                    ]
                    self._next_shelf = [
                        _MutableShelfSection(s.color, s.capacity, s.locked, list(s.books))
                        for s in (act.new_next_shelf or ())
                    ]

                elif t == 5:
                    # Drain cardIdList from tempZone into matching section of shelfZone
                    drained = self._remove_from_list(self._temp, act.card_ids)
                    if len(drained) != len(act.card_ids):
                        desync = True
                    for wb in drained:
                        if not self._place_in_shelf(wb):
                            desync = True

                elif t == 6:
                    # Paid Recycle: move tempZone cards back onto top of selectionZone boxes
                    booster_kind = "recycle"
                    for box_num, id_list in act.box_to_card_ids:
                        recycled = self._remove_from_list(self._temp, id_list)
                        if len(recycled) != len(id_list):
                            desync = True
                        stack = self._boxes.setdefault(box_num, [])
                        stack[:0] = recycled
                        moved_count += len(recycled)

                elif t == 7:
                    # Unlock first locked section i >= 1 of shelfZone
                    for sec in self._shelf[1:]:
                        if sec.locked:
                            sec.locked = False
                            break

                elif t == 8:
                    # Paid Skip: swap shelfZone and nextShelfZone
                    booster_kind = "skip"
                    self._shelf, self._next_shelf = self._next_shelf, self._shelf

                elif t == 9:
                    # Paid Magnet: pop from selectionZone directly into shelfZone
                    booster_kind = "magnet"
                    for box_num, id_list in act.box_to_card_ids:
                        clicked_box = clicked_box or box_num
                        stack = self._boxes.setdefault(box_num, [])
                        pulled = self._remove_from_list(stack, id_list)
                        if len(pulled) != len(id_list):
                            desync = True
                        for wb in pulled:
                            moved_color = wb.color
                            if not self._place_in_shelf(wb):
                                desync = True
                        moved_count += len(pulled)

            if event.sn is not None:
                self._sn = event.sn
            else:
                self._sn += 1

            self._sync_required = desync
            self._source = booster_kind or event.source
            if event.pass_status == 1 or (not self._shelf and self._all_clear()):
                self._is_win = True

            snap = self._build_snapshot()
            status = (
                "move_desync"
                if desync
                else "booster_applied"
                if booster_kind is not None
                else "move_applied"
            )
            return TidyMasterReducerOutcome(
                status=status,
                snapshot=snap,
                changed=True,
                clicked_box_num=clicked_box,
                moved_color=moved_color,
                moved_count=moved_count,
                cart_advanced=cart_advanced,
                booster_kind=booster_kind,
            )

        return TidyMasterReducerOutcome(
            status="duplicate",
            snapshot=self._current,
            changed=False,
        )

    def _all_clear(self) -> bool:
        return not self._temp and all(len(books) == 0 for books in self._boxes.values())

    @staticmethod
    def _remove_from_list(items: list[_WireBook], wanted_ids: tuple[int, ...]) -> list[_WireBook]:
        if not wanted_ids:
            return []
        by_id: dict[int, int] = {}
        for idx, wb in enumerate(items):
            if wb.wire_id not in by_id:
                by_id[wb.wire_id] = idx
        picked: list[_WireBook] = []
        remove_indices: set[int] = set()
        for cid in wanted_ids:
            found_idx = None
            for idx, wb in enumerate(items):
                if idx not in remove_indices and wb.wire_id == cid:
                    found_idx = idx
                    break
            if found_idx is not None:
                remove_indices.add(found_idx)
                picked.append(items[found_idx])
        if remove_indices:
            items[:] = [wb for idx, wb in enumerate(items) if idx not in remove_indices]
        return picked

    @staticmethod
    def _take_from_pickup(
        pickup_by_id: dict[int, _WireBook],
        card_ids: tuple[int, ...],
    ) -> list[_WireBook]:
        out: list[_WireBook] = []
        for cid in card_ids:
            wb = pickup_by_id.pop(cid, None)
            if wb is not None:
                out.append(wb)
        return out

    def _insert_temp_grouped(self, book: _WireBook) -> None:
        last_idx = -1
        for idx, existing in enumerate(self._temp):
            if existing.color == book.color:
                last_idx = idx
        if last_idx >= 0:
            self._temp.insert(last_idx + 1, book)
        else:
            self._temp.append(book)

    def _place_in_shelf(self, book: _WireBook) -> bool:
        for sec in self._shelf:
            if not sec.locked and sec.color == book.color and sec.free_slots > 0:
                sec.books.append(book)
                return True
        for sec in self._shelf:
            if sec.color == book.color and sec.free_slots > 0:
                sec.books.append(book)
                return True
        return False

    def _build_snapshot(self) -> TidyMasterBoardSnapshot:
        if self._layout_id is None and self._layout_lookup_digest:
            self._layout_id = lookup_local_boxes_sort_layout_by_digest(self._layout_lookup_digest)
        self._revision += 1
        stacks = tuple(
            TidyStack(
                box_num=box_num,
                books=tuple(wb.color for wb in self._boxes[box_num]),
            )
            for box_num in sorted(self._boxes)
        )
        temp_colors = tuple(wb.color for wb in self._temp)
        eff_temp_cap = max(self._temp_capacity, len(temp_colors))

        carts: list[TidyCart] = []
        if self._shelf:
            carts.append(TidyCart(tuple(sec.to_domain() for sec in self._shelf)))
        if self._next_shelf:
            carts.append(TidyCart(tuple(sec.to_domain() for sec in self._next_shelf)))

        board = TidyBoardState(
            stacks=stacks,
            temp_shelf=temp_colors,
            temp_capacity=eff_temp_cap,
            carts=tuple(carts),
            active_cart_index=0 if carts else None,
            pass_id=self._pass_id,
            sort_type=self._sort_type,
            layout_id=self._layout_id,
        )
        snap = TidyMasterBoardSnapshot(
            board=board,
            revision=self._revision,
            sn=self._sn,
            pass_id=self._pass_id,
            sort_type=self._sort_type,
            layout_lookup_digest=self._layout_lookup_digest,
            source=self._source,
            is_win=self._is_win,
            sync_required=self._sync_required,
        )
        self._current = snap
        return snap


def _extract_client_json_bodies(payload: bytes) -> tuple[tuple[bytes, ...], int | None]:
    """Extracts complete JSON object bodies from outbound client TCP stream."""
    decoder = json.JSONDecoder()
    bodies: list[bytes] = []
    consumed_end: int | None = None
    text = payload.decode("latin-1")
    cursor = 0
    while cursor < len(text):
        obj_pos = text.find("{", cursor)
        if obj_pos < 0:
            break
        if obj_pos - cursor > 4096:
            cursor = obj_pos
        try:
            _val, end = decoder.raw_decode(text, obj_pos)
        except (json.JSONDecodeError, RecursionError):
            if len(text) - obj_pos > MAX_CLIENT_BODY_BYTES:
                cursor = obj_pos + 1
                continue
            break
        if end - obj_pos <= MAX_CLIENT_BODY_BYTES:
            bodies.append(payload[obj_pos:end])
        consumed_end = end
        cursor = max(end, obj_pos + 1)
    return tuple(bodies), consumed_end


class TidyMasterTcpAssembler:
    """Reassembles passive TCP :8013 payloads for Tidy Master without retaining secrets."""

    def __init__(
        self,
        *,
        server_transport: bool = True,
        max_stream_bytes: int = 2 * 1024 * 1024,
    ) -> None:
        if max_stream_bytes <= 0:
            raise ValueError("max_stream_bytes must be positive")
        self.server_transport = server_transport
        self.max_stream_bytes = max_stream_bytes
        self._segments: dict[TcpFlow, dict[int, bytes]] = {}
        self._consumed_until: dict[TcpFlow, int] = {}
        self.latest_json_shape: tuple[str, ...] = ()

    def reset(self) -> None:
        self._segments.clear()
        self._consumed_until.clear()
        self.latest_json_shape = ()

    def feed_record(self, record: TcpPayloadRecord) -> tuple[Any, ...]:
        if not record.payload:
            return ()
        consumed_until = self._consumed_until.get(record.flow)
        if consumed_until is not None:
            record_end = record.sequence + len(record.payload)
            if record_end <= consumed_until:
                return ()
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
        chunks = TcpJsonAssembler._assemble_chunks_with_offsets(segments)
        if sum(len(chunk) for _start, chunk in chunks) > self.max_stream_bytes:
            raise ValueError("Tidy Master TCP stream exceeds the configured memory limit")

        parsed_roots: list[Any] = []
        consumed_end: int | None = None
        for start_sequence, chunk in chunks:
            if self.server_transport:
                bodies, chunk_end = _server_transport_json_bodies(chunk)
            else:
                bodies, chunk_end = _extract_client_json_bodies(chunk)
            if chunk_end is not None:
                absolute_end = start_sequence + chunk_end
                consumed_end = max(consumed_end or absolute_end, absolute_end)
            for body in bodies:
                try:
                    root = json.loads(body.decode("utf-8", errors="replace"))
                except (json.JSONDecodeError, RecursionError, ValueError):
                    continue
                shape = summarize_tidy_master_json_shape(root)
                if shape:
                    self.latest_json_shape = shape
                parsed_roots.append(root)

        if consumed_end is not None:
            self._discard_before(record.flow, consumed_end)
        return tuple(parsed_roots)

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
                payload = payload[sequence - start :]
                start = sequence
            existing = trimmed.get(start)
            if existing is None or len(payload) > len(existing):
                trimmed[start] = payload
        self._segments[flow] = trimmed
        self._consumed_until[flow] = sequence

    def feed_segment(
        self,
        *,
        flow: TcpFlow,
        sequence: int,
        payload: bytes,
    ) -> tuple[Any, ...]:
        return self.feed_record(
            TcpPayloadRecord(
                frame_number=0,
                timestamp=0.0,
                flow=flow,
                sequence=sequence,
                payload=payload,
            )
        )
