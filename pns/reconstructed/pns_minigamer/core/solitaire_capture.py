from __future__ import annotations

from collections import deque
from dataclasses import dataclass, replace
import json
import re
from typing import Any, Mapping, Sequence

from .solitaire import (
    DEFAULT_TIME_LIMIT_SECONDS,
    SolitaireCard,
    SolitaireInput,
    can_play_card_on_active,
)
from .solitaire_config import get_streak_condition, get_streak_reward_card_id
from .traffic_json import (
    TcpFlow,
    TcpJsonAssembler,
    TcpPayloadRecord,
    _server_transport_json_bodies,
)


SOLITAIRE_MINIGAME_TYPE = 7
MAX_CARDS_ON_BOARD = 256
MAX_STOCK_CARDS = 128
MAX_CARD_ID = 1_000_000
MAX_CLIENT_BODY_BYTES = 64 * 1024

_SHAPE_KEY = re.compile(r"[A-Za-z][A-Za-z0-9_]{0,63}\Z")
_SENSITIVE_TERMS = (
    "holder",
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
    "instructions",
    "events",
    "list",
)
_SOLITAIRE_DIAGNOSTIC_KEYS = frozenset(
    {
        "waitCardList",
        "ownCardList",
        "solitaireCard",
        "refreshWaitCard",
        "clearWaitCard",
        "addRewardOwnCard",
        "addEffectOwnCard",
        "addOwnCard",
        "operaCardRewardId",
        "operaCardNum",
    }
)


@dataclass(frozen=True, slots=True)
class SolitaireClientAction:
    kind: str  # "play_card"
    card_id: int


@dataclass(frozen=True, slots=True)
class SolitaireServerEvent:
    kind: str
    # "full_snapshot" | "draw_stock" | "play_card" | "add_stock" | "use_wild" | "clear_wait" | "rejected"
    source: str = "snapshot"
    pyramid: tuple[SolitaireCard, ...] = ()
    active_card: SolitaireCard | None = None
    deck: tuple[SolitaireCard, ...] = ()
    refresh_cards: tuple[SolitaireCard, ...] = ()
    clear_cards: tuple[SolitaireCard, ...] = ()
    add_reward_cards: tuple[SolitaireCard, ...] = ()
    add_effect_cards: tuple[SolitaireCard, ...] = ()
    add_stock_cards: tuple[SolitaireCard, ...] = ()
    drawn_card: SolitaireCard | None = None
    wild_card: SolitaireCard | None = None
    clicked_card_id: int | None = None
    reward_id: int | None = None
    streak_num: int | None = None
    act_id: int | None = None
    game_id: int | None = None
    pass_id: int | None = None
    new_game: bool = False
    is_win: bool = False
    error_code: int | None = None


@dataclass(frozen=True, slots=True)
class SolitaireBoardSnapshot:
    pyramid: tuple[SolitaireCard, ...]
    active_card: SolitaireCard | None
    deck: tuple[SolitaireCard, ...]
    revision: int
    streak_current: int = 0
    reward_id: int = 0
    act_id: int | None = None
    game_id: int | None = None
    pass_id: int | None = None
    source: str = "snapshot"
    is_win: bool = False
    sync_required: bool = False

    @property
    def streak_target(self) -> int:
        return get_streak_condition(self.reward_id)

    @property
    def streak_reward_card_id(self) -> int:
        return get_streak_reward_card_id(self.reward_id)

    @property
    def pyramid_by_id(self) -> dict[int, SolitaireCard]:
        return {card.card_id: card for card in self.pyramid}

    @property
    def operable_count(self) -> int:
        return sum(1 for card in self.pyramid if card.show and card.operable)

    @property
    def hidden_count(self) -> int:
        return sum(1 for card in self.pyramid if not card.show)

    def to_solitaire_input(
        self,
        *,
        time_limit_seconds: float = DEFAULT_TIME_LIMIT_SECONDS,
    ) -> SolitaireInput:
        return SolitaireInput(
            pyramid=self.pyramid,
            active_card=self.active_card,
            deck=self.deck,
            streak_target=self.streak_target,
            time_limit_seconds=time_limit_seconds,
            streak_current=self.streak_current,
            reward_id=self.reward_id,
        )

    def to_solver_payload(
        self,
        *,
        time_limit_seconds: float = DEFAULT_TIME_LIMIT_SECONDS,
    ) -> dict[str, Any]:
        return {
            "active_card": None if self.active_card is None else self.active_card.to_dict(),
            "pyramid": [card.to_dict() for card in self.pyramid],
            "deck": [card.to_dict() for card in self.deck],
            "streak_current": self.streak_current,
            "streak_target": self.streak_target,
            "reward_id": self.reward_id,
            "time_limit_seconds": time_limit_seconds,
        }


@dataclass(frozen=True, slots=True)
class SolitaireReducerOutcome:
    status: str
    # "snapshot_applied" | "draw_applied" | "move_applied" | "booster_applied"
    # | "move_desync" | "duplicate" | "rejected" | "ignored_stale"
    snapshot: SolitaireBoardSnapshot | None
    changed: bool
    is_initial_or_new_round: bool = False
    applied_card: SolitaireCard | None = None
    drawn_card: SolitaireCard | None = None
    revealed_count: int = 0
    added_stock_count: int = 0
    error_code: int | None = None


def _optional_int(mapping: Mapping[str, Any], key: str) -> int | None:
    value = mapping.get(key)
    if type(value) is int and -(1 << 53) <= value <= (1 << 53):
        return value
    return None


def _optional_bool(mapping: Mapping[str, Any], key: str, default: bool = False) -> bool:
    value = mapping.get(key)
    if type(value) is bool:
        return value
    if type(value) is int:
        return value == 1
    return default


def summarize_solitaire_json_shape(value: Any, *, max_paths: int = 40) -> tuple[str, ...]:
    """Extracts value-free JSON key paths and types, stripping holderId and session/account fields."""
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
            for key, child in list(node.items())[:64]:
                if not isinstance(key, str) or not _SHAPE_KEY.fullmatch(key):
                    continue
                lower = key.lower()
                if any(term in lower for term in _SENSITIVE_TERMS):
                    continue
                path = f"{prefix}.{key}" if prefix else key
                entry = f"{path}:{kind_of(child)}"
                if entry not in paths:
                    paths.append(entry)
                if isinstance(child, Mapping):
                    visit(child, path, depth + 1)
                elif isinstance(child, list):
                    for elem in child[:3]:
                        arr_path = f"{path}[]"
                        arr_entry = f"{arr_path}:{kind_of(elem)}"
                        if arr_entry not in paths:
                            paths.append(arr_entry)
                        if isinstance(elem, (Mapping, list)):
                            visit(elem, arr_path, depth + 1)
                        if len(paths) >= max_paths:
                            break
                if len(paths) >= max_paths:
                    break
        elif isinstance(node, list):
            for elem in node[:4]:
                arr_path = f"{prefix}[]" if prefix else "[]"
                if isinstance(elem, (Mapping, list)):
                    visit(elem, arr_path, depth + 1)
                if len(paths) >= max_paths:
                    break

    visit(value, "", 0)
    return tuple(paths)


def _decode_json_container(value: Any) -> Any:
    if not isinstance(value, str) or len(value) > MAX_CLIENT_BODY_BYTES:
        return value
    stripped = value.lstrip()
    if not stripped.startswith(("{", "[")):
        return value
    try:
        decoded = json.loads(stripped)
    except (json.JSONDecodeError, UnicodeError, RecursionError, ValueError):
        return value
    return decoded if isinstance(decoded, (Mapping, list)) else value


def _is_solitaire_card_mapping(raw: Any) -> bool:
    if not isinstance(raw, Mapping):
        return False
    return (
        "id" in raw
        and "cardBaseId" in raw
        and "waitCardList" not in raw
        and "ownCardList" not in raw
    )


def sanitize_solitaire_card_dto(raw: Any) -> SolitaireCard:
    if not isinstance(raw, Mapping):
        raise ValueError("Solitaire card DTO must be an object")
    if "id" not in raw or "cardBaseId" not in raw:
        raise ValueError("Solitaire card DTO requires id and cardBaseId")
    card_id = raw.get("id")
    base_id = raw.get("cardBaseId")
    raw_x = raw.get("x", 0)
    raw_y = raw.get("y", 0)
    raw_floor = raw.get("floor", 0)
    raw_colour = raw.get("colour", 0)
    raw_type = raw.get("cardType", 1)

    if (
        type(card_id) is not int
        or not (0 <= card_id <= MAX_CARD_ID)
        or type(base_id) is not int
        or not (0 <= base_id <= 9999)
        or type(raw_x) is bool
        or not isinstance(raw_x, (int, float))
        or not (-64.0 <= float(raw_x) <= 64.0)
        or type(raw_y) is bool
        or not isinstance(raw_y, (int, float))
        or not (-64.0 <= float(raw_y) <= 64.0)
        or type(raw_floor) is not int
        or not (-8 <= raw_floor <= 64)
        or type(raw_colour) is not int
        or not (0 <= raw_colour <= 8)
        or type(raw_type) is not int
        or not (0 <= raw_type <= 8)
    ):
        raise ValueError("Solitaire card DTO fields out of bounds")

    show = _optional_bool(raw, "show", default=True)
    opera = _optional_bool(raw, "opera", default=False)
    return SolitaireCard(
        card_id=card_id,
        base_id=base_id,
        x=float(raw_x),
        y=float(raw_y),
        floor=raw_floor,
        show=show,
        operable=opera,
        colour=raw_colour,
        card_type=raw_type if raw_type > 0 else 1,
    )


def _sanitize_card_list(raw_list: Any, *, max_len: int = MAX_CARDS_ON_BOARD) -> tuple[SolitaireCard, ...]:
    if raw_list is None:
        return ()
    if not isinstance(raw_list, list) or len(raw_list) > max_len:
        raise ValueError("Solitaire card list must be a bounded array")
    cards = tuple(sanitize_solitaire_card_dto(item) for item in raw_list)
    ids = [c.card_id for c in cards]
    if len(set(ids)) != len(ids):
        raise ValueError("Duplicate card IDs in Solitaire card list")
    return cards


def _sort_pyramid_cards(cards: Sequence[SolitaireCard]) -> tuple[SolitaireCard, ...]:
    """Canonical order matching APK MiniSolitaireMasterData:TranslatePos (bottom floor first, top floor=1 last)."""
    return tuple(
        sorted(
            cards,
            key=lambda c: (-c.floor, 0 if not c.operable else 1, -c.y, c.x, c.card_id),
        )
    )


def _normalize_stock_cards(
    cards: Sequence[SolitaireCard],
    *,
    exclude_card_id: int | None = None,
) -> tuple[SolitaireCard, ...]:
    filtered = [c for c in cards if exclude_card_id is None or c.card_id != exclude_card_id]
    filtered.sort(key=lambda c: (c.floor if c.floor > 0 else 999, c.card_id))
    return tuple(
        replace(c, floor=idx)
        for idx, c in enumerate(filtered, start=1)
    )


def _insert_stock_cards(
    deck: Sequence[SolitaireCard],
    added_cards: Sequence[SolitaireCard],
) -> tuple[SolitaireCard, ...]:
    """Authoritative APK SolitaireMasterMainWin:InsertCard + MoveMyCard + ResetCardDepth."""
    current = list(deck)
    existing_ids = {c.card_id for c in current}
    for ac in added_cards:
        if ac.card_id in existing_ids:
            continue
        existing_ids.add(ac.card_id)
        pos = ac.floor if ac.floor >= 1 else len(current) + 1
        insert_at = min(max(pos - 1, 0), len(current))
        current.insert(insert_at, replace(ac, operable=False))
    return tuple(replace(c, floor=idx) for idx, c in enumerate(current, start=1))


def _iter_envelopes(root: Any) -> list[Mapping[str, Any]]:
    results: list[Mapping[str, Any]] = []
    queue: deque[tuple[Any, int]] = deque([(_decode_json_container(root), 0)])
    visited: set[int] = set()
    while queue and len(results) < 32:
        node, depth = queue.popleft()
        if depth > 6:
            continue
        node = _decode_json_container(node)
        if isinstance(node, Mapping):
            marker = id(node)
            if marker in visited:
                continue
            visited.add(marker)
            results.append(node)
            for key in _ENVELOPE_CONTAINERS:
                if key in node:
                    queue.append((node[key], depth + 1))
        elif isinstance(node, list):
            for elem in node[:16]:
                queue.append((elem, depth + 1))
    return results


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


class SolitaireTcpAssembler:
    """Reassembles TCP payloads for Solitaire Master without retaining holderId or raw JSON."""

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
            raise ValueError("Solitaire TCP stream exceeds the configured memory limit")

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
                shape = summarize_solitaire_json_shape(root)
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
            TcpPayloadRecord(frame_number=0, timestamp=0.0, flow=flow, sequence=sequence, payload=payload)
        )


def extract_solitaire_client_actions(root: Any) -> tuple[SolitaireClientAction, ...]:
    """Extracts client-to-server Solitaire card click requests (`{holderId, cardId}`)."""
    actions: list[SolitaireClientAction] = []
    seen_ids: set[int] = set()
    for env in _iter_envelopes(root):
        if "waitCardList" in env or "refreshWaitCard" in env or "blocks" in env:
            continue
        # Disambiguate from Block Stacker (`cellId`/`blockId`) and Matching Master (`ids`)
        if "cellId" in env or "blockId" in env or "ids" in env:
            continue
        card_id = _optional_int(env, "cardId")
        if card_id is not None and 0 <= card_id <= MAX_CARD_ID and card_id not in seen_ids:
            seen_ids.add(card_id)
            actions.append(SolitaireClientAction(kind="play_card", card_id=card_id))
    return tuple(actions)


def _parse_pass_dto_event(
    dto: Mapping[str, Any],
    *,
    source: str,
    new_game: bool,
    act_id: int | None = None,
) -> SolitaireServerEvent:
    pyramid = _sanitize_card_list(dto.get("waitCardList"), max_len=MAX_CARDS_ON_BOARD)
    raw_active = dto.get("solitaireCard")
    active_card = (
        replace(sanitize_solitaire_card_dto(raw_active), show=True, operable=False)
        if isinstance(raw_active, Mapping)
        else None
    )
    raw_own = dto.get("ownCardList", [])
    deck = _normalize_stock_cards(
        _sanitize_card_list(raw_own, max_len=MAX_STOCK_CARDS),
        exclude_card_id=None if active_card is None else active_card.card_id,
    )
    raw_opera_list = dto.get("operaCardList")
    streak_num = _optional_int(dto, "operaCardNum")
    if streak_num is None and isinstance(raw_opera_list, list):
        streak_num = min(len(raw_opera_list), 32)
    reward_id = _optional_int(dto, "operaCardRewardId")
    game_id = _optional_int(dto, "gameId")
    resolved_act_id = act_id or _optional_int(dto, "actId") or game_id
    pass_id = _optional_int(dto, "passId")
    is_win = _optional_bool(dto, "win", default=False)
    return SolitaireServerEvent(
        kind="full_snapshot",
        source=source,
        pyramid=_sort_pyramid_cards(pyramid),
        active_card=active_card,
        deck=deck,
        reward_id=reward_id,
        streak_num=streak_num,
        act_id=resolved_act_id,
        game_id=game_id,
        pass_id=pass_id,
        new_game=new_game,
        is_win=is_win,
    )


def extract_solitaire_server_events(root: Any) -> tuple[SolitaireServerEvent, ...]:
    """Extracts sanitized Solitaire Master server events without retaining holderId."""
    events: list[SolitaireServerEvent] = []
    consumed_dtos: set[int] = set()

    for env in _iter_envelopes(root):
        if id(env) in consumed_dtos:
            continue
        result_code = _optional_int(env, "result")

        # 1. MiniGameCenter START (`passDto.type == 7` -> `passDto.miniGameDto`)
        pass_dto = _decode_json_container(env.get("passDto"))
        if isinstance(pass_dto, Mapping):
            mg_type = _optional_int(pass_dto, "type")
            mg_dto = _decode_json_container(pass_dto.get("miniGameDto"))
            if mg_type is not None and mg_type != SOLITAIRE_MINIGAME_TYPE:
                consumed_dtos.add(id(pass_dto))
                if isinstance(mg_dto, Mapping):
                    consumed_dtos.add(id(mg_dto))
                continue
            if mg_type == SOLITAIRE_MINIGAME_TYPE and isinstance(mg_dto, Mapping) and "waitCardList" in mg_dto:
                consumed_dtos.add(id(pass_dto))
                consumed_dtos.add(id(mg_dto))
                if result_code not in (None, 0):
                    events.append(
                        SolitaireServerEvent(kind="rejected", source="minigame_start", error_code=result_code)
                    )
                    continue
                try:
                    events.append(
                        _parse_pass_dto_event(
                            mg_dto,
                            source="minigame_start",
                            new_game=True,
                            act_id=_optional_int(mg_dto, "gameId"),
                        )
                    )
                except ValueError:
                    continue
                continue

            # 2. Activity SolitaireMasterCmd.START = 2 (`serverData.passDto`)
            if "waitCardList" in pass_dto:
                consumed_dtos.add(id(pass_dto))
                if result_code not in (None, 0):
                    events.append(
                        SolitaireServerEvent(kind="rejected", source="start", error_code=result_code)
                    )
                    continue
                try:
                    events.append(
                        _parse_pass_dto_event(
                            pass_dto,
                            source="start",
                            new_game=True,
                            act_id=_optional_int(env, "actId"),
                        )
                    )
                except ValueError:
                    continue
                continue

        # 3. SolitaireMasterCmd.GAME_CONTINUE = 101 (`serverData.content` has `waitCardList`)
        content = _decode_json_container(env.get("content"))
        if isinstance(content, Mapping) and "waitCardList" in content:
            consumed_dtos.add(id(content))
            if result_code not in (None, 0):
                events.append(
                    SolitaireServerEvent(kind="rejected", source="continue", error_code=result_code)
                )
                continue
            try:
                events.append(
                    _parse_pass_dto_event(
                        content,
                        source="continue",
                        new_game=False,
                        act_id=_optional_int(env, "actId"),
                    )
                )
            except ValueError:
                continue
            continue

        # Direct bare passDto snapshot (e.g. synthetic test fixture)
        if "waitCardList" in env:
            consumed_dtos.add(id(env))
            if result_code not in (None, 0):
                events.append(SolitaireServerEvent(kind="rejected", source="snapshot", error_code=result_code))
                continue
            try:
                events.append(_parse_pass_dto_event(env, source="snapshot", new_game=False))
            except ValueError:
                continue
            continue

        # Check rejected Solitaire error codes (-10004 invalid click, -10003 stock sync) or rejected Solitaire payload
        has_solitaire_keys = bool(_SOLITAIRE_DIAGNOSTIC_KEYS.intersection(env.keys()))
        if result_code not in (None, 0):
            if result_code in (-10004, -10003) or has_solitaire_keys:
                events.append(
                    SolitaireServerEvent(kind="rejected", source="move", error_code=result_code)
                )
            continue

        # 4. SolitaireMasterCmd.OPERA_OWN_CARD = 103 (`serverData.content` is a single Solitaire card DTO)
        if _is_solitaire_card_mapping(content):
            consumed_dtos.add(id(content))
            try:
                drawn = sanitize_solitaire_card_dto(content)
            except ValueError:
                continue
            events.append(
                SolitaireServerEvent(
                    kind="draw_stock",
                    source="draw",
                    drawn_card=drawn,
                )
            )
            continue

        # 5. SolitaireMasterCmd.USE_CLEAR_WAIT_CARD = 107 (`clearWaitCard` + `refreshWaitCard`)
        if "clearWaitCard" in env:
            try:
                clear_cards = _sanitize_card_list(env.get("clearWaitCard"), max_len=MAX_CARDS_ON_BOARD)
                refresh_cards = _sanitize_card_list(env.get("refreshWaitCard"), max_len=MAX_CARDS_ON_BOARD)
            except ValueError:
                continue
            events.append(
                SolitaireServerEvent(
                    kind="clear_wait",
                    source="clear",
                    clear_cards=clear_cards,
                    refresh_cards=refresh_cards,
                    is_win=_optional_bool(env, "win", default=False),
                )
            )
            continue

        # 6. SolitaireMasterCmd.SOLITAIRE_CARD = 104 (`refreshWaitCard` / `operaCardRewardId` / `operaCardNum`)
        if (
            "refreshWaitCard" in env
            or "operaCardRewardId" in env
            or "operaCardNum" in env
            or "addRewardOwnCard" in env
            or "addEffectOwnCard" in env
        ):
            try:
                refresh_cards = _sanitize_card_list(env.get("refreshWaitCard"), max_len=MAX_CARDS_ON_BOARD)
                add_reward = _sanitize_card_list(env.get("addRewardOwnCard"), max_len=MAX_STOCK_CARDS)
                add_effect = _sanitize_card_list(env.get("addEffectOwnCard"), max_len=MAX_STOCK_CARDS)
            except ValueError:
                continue
            clicked_id = _optional_int(env, "cardId")
            if clicked_id is None and isinstance(env.get("clientData"), Mapping):
                clicked_id = _optional_int(env["clientData"], "cardId")
            events.append(
                SolitaireServerEvent(
                    kind="play_card",
                    source="move",
                    refresh_cards=refresh_cards,
                    add_reward_cards=add_reward,
                    add_effect_cards=add_effect,
                    clicked_card_id=clicked_id,
                    reward_id=_optional_int(env, "operaCardRewardId"),
                    streak_num=_optional_int(env, "operaCardNum"),
                    is_win=_optional_bool(env, "win", default=False),
                )
            )
            continue

        # 7. SolitaireMasterCmd.USE_ADD_OWN_CARD = 105 (`addOwnCard`)
        if "addOwnCard" in env:
            try:
                add_stock = _sanitize_card_list(env.get("addOwnCard"), max_len=MAX_STOCK_CARDS)
            except ValueError:
                continue
            if add_stock:
                events.append(
                    SolitaireServerEvent(
                        kind="add_stock",
                        source="add_card",
                        add_stock_cards=add_stock,
                    )
                )
            continue

        # 8. SolitaireMasterCmd.USE_ADD_UNIVERSAL_OWN_CARD = 106 (`solitaireCard` without `waitCardList`)
        if _is_solitaire_card_mapping(env.get("solitaireCard")):
            raw_wild = env["solitaireCard"]
            consumed_dtos.add(id(raw_wild))
            try:
                wild_card = sanitize_solitaire_card_dto(raw_wild)
            except ValueError:
                continue
            events.append(
                SolitaireServerEvent(
                    kind="use_wild",
                    source="wild",
                    wild_card=wild_card,
                )
            )
            continue

    return tuple(events)


def _infer_clicked_card(
    snapshot: SolitaireBoardSnapshot,
    event: SolitaireServerEvent,
) -> SolitaireCard | None:
    """Deterministic fallback when a client SOLITAIRE_CARD packet was missed on the wire."""
    if event.is_win and len(snapshot.pyramid) == 1:
        return snapshot.pyramid[0]

    active_base = 0 if snapshot.active_card is None else snapshot.active_card.effective_base_id
    candidates = [
        card
        for card in snapshot.pyramid
        if card.show and card.operable and (active_base <= 0 or can_play_card_on_active(card, active_base))
    ]
    if not candidates:
        return None

    if event.add_effect_cards:
        candidates = [c for c in candidates if c.is_bonus_add]
    elif event.streak_num is not None and event.streak_num != snapshot.streak_current:
        candidates = [c for c in candidates if not c.is_bonus_add]

    refresh_ids = {rc.card_id for rc in event.refresh_cards}
    hidden_cards = [c for c in snapshot.pyramid if not c.show]

    matched: list[SolitaireCard] = []
    for cand in candidates:
        expected_reveals: set[int] = set()
        for hidden in hidden_cards:
            blockers = [
                other.card_id
                for other in snapshot.pyramid
                if other.card_id != hidden.card_id
                and other.floor < hidden.floor
                and abs(other.x - hidden.x) <= 1.0 + 1e-6
                and abs(other.y - hidden.y) <= 1.0 + 1e-6
            ]
            if blockers == [cand.card_id]:
                expected_reveals.add(hidden.card_id)
        if expected_reveals == refresh_ids:
            matched.append(cand)

    if len(matched) == 1:
        return matched[0]
    return None


class SolitaireStateReducer:
    """Authoritative holderId-free state reducer for Solitaire Master."""

    MAX_PENDING_CLIENT_MOVES = 16

    def __init__(self) -> None:
        self._current: SolitaireBoardSnapshot | None = None
        self._revision = 0
        self._pending_client_card_ids: deque[int] = deque(maxlen=self.MAX_PENDING_CLIENT_MOVES)

    @property
    def current(self) -> SolitaireBoardSnapshot | None:
        return self._current

    def reset(self) -> None:
        self._current = None
        self._revision = 0
        self._pending_client_card_ids.clear()

    def note_client_action(self, action: SolitaireClientAction) -> bool:
        """Records a passive client card click candidate if it targets the current pyramid."""
        if self._current is None or action.kind != "play_card":
            return False
        by_id = self._current.pyramid_by_id
        card = by_id.get(action.card_id)
        if card is None or not card.operable:
            return False
        self._pending_client_card_ids.append(action.card_id)
        return True

    def apply(self, event: SolitaireServerEvent) -> SolitaireReducerOutcome:
        if event.kind == "rejected":
            if self._pending_client_card_ids:
                self._pending_client_card_ids.popleft()
            if event.error_code == -10003 and self._current is not None and not self._current.sync_required:
                self._revision += 1
                self._current = replace(self._current, revision=self._revision, sync_required=True)
                return SolitaireReducerOutcome(
                    status="rejected",
                    snapshot=self._current,
                    changed=True,
                    error_code=event.error_code,
                )
            return SolitaireReducerOutcome(
                status="rejected",
                snapshot=self._current,
                changed=False,
                error_code=event.error_code,
            )

        if event.kind == "full_snapshot":
            self._pending_client_card_ids.clear()
            reward_id = event.reward_id if event.reward_id is not None else 0
            streak_current = max(0, event.streak_num or 0)
            cond = get_streak_condition(reward_id)
            if cond > 0 and streak_current >= cond:
                streak_current = 0
            if (
                self._current is not None
                and self._current.pyramid == event.pyramid
                and self._current.active_card == event.active_card
                and self._current.deck == event.deck
                and self._current.streak_current == streak_current
                and self._current.reward_id == reward_id
                and self._current.pass_id == event.pass_id
                and not self._current.sync_required
            ):
                return SolitaireReducerOutcome(
                    status="duplicate",
                    snapshot=self._current,
                    changed=False,
                )
            self._revision += 1
            self._current = SolitaireBoardSnapshot(
                pyramid=event.pyramid,
                active_card=event.active_card,
                deck=event.deck,
                revision=self._revision,
                streak_current=streak_current,
                reward_id=reward_id,
                act_id=event.act_id,
                game_id=event.game_id,
                pass_id=event.pass_id,
                source=event.source,
                is_win=event.is_win or len(event.pyramid) == 0,
                sync_required=False,
            )
            return SolitaireReducerOutcome(
                status="snapshot_applied",
                snapshot=self._current,
                changed=True,
                is_initial_or_new_round=True,
            )

        if self._current is None:
            return SolitaireReducerOutcome(
                status="ignored_stale",
                snapshot=None,
                changed=False,
            )

        if event.kind == "draw_stock" and event.drawn_card is not None:
            self._pending_client_card_ids.clear()
            drawn = replace(event.drawn_card, show=True, operable=False)
            deck_ids = {c.card_id for c in self._current.deck}
            if drawn.card_id in deck_ids:
                next_deck = _normalize_stock_cards(self._current.deck, exclude_card_id=drawn.card_id)
            elif self._current.deck:
                # Remove top stock card (`floor == 1`) if IDs differed after booster insertion
                next_deck = _normalize_stock_cards(self._current.deck[1:])
            else:
                next_deck = ()
            next_streak = self._current.streak_current if drawn.is_wild else 0
            self._revision += 1
            self._current = replace(
                self._current,
                active_card=drawn,
                deck=next_deck,
                revision=self._revision,
                streak_current=next_streak,
                source="draw",
            )
            return SolitaireReducerOutcome(
                status="draw_applied",
                snapshot=self._current,
                changed=True,
                drawn_card=drawn,
            )

        if event.kind == "play_card":
            by_id = self._current.pyramid_by_id
            clicked_card: SolitaireCard | None = None

            if event.clicked_card_id is not None and event.clicked_card_id in by_id:
                clicked_card = by_id[event.clicked_card_id]
                try:
                    self._pending_client_card_ids.remove(event.clicked_card_id)
                except ValueError:
                    pass

            while clicked_card is None and self._pending_client_card_ids:
                cand_id = self._pending_client_card_ids.popleft()
                cand = by_id.get(cand_id)
                if cand is not None and cand.operable:
                    clicked_card = cand

            if clicked_card is None:
                clicked_card = _infer_clicked_card(self._current, event)

            next_map = dict(by_id)
            sync_required = self._current.sync_required
            if clicked_card is not None:
                next_map.pop(clicked_card.card_id, None)
            else:
                sync_required = True

            for rcard in event.refresh_cards:
                next_map[rcard.card_id] = replace(rcard, show=True, operable=True)

            next_active = self._current.active_card
            if clicked_card is not None and not clicked_card.is_bonus_add:
                next_active = replace(clicked_card, show=True, operable=False)

            prev_reward_id = self._current.reward_id
            next_reward_id = event.reward_id if event.reward_id is not None else prev_reward_id
            cond = get_streak_condition(prev_reward_id or next_reward_id)

            if clicked_card is not None and clicked_card.is_bonus_add:
                next_streak = self._current.streak_current
            elif event.add_reward_cards:
                next_streak = 0
            elif event.streak_num is not None:
                if event.streak_num <= 0 or (cond > 0 and event.streak_num >= cond):
                    next_streak = 0
                else:
                    next_streak = event.streak_num
            else:
                bumped = self._current.streak_current + 1
                next_streak = 0 if (cond > 0 and bumped >= cond) else bumped

            next_deck = self._current.deck
            added_count = 0
            if event.add_reward_cards:
                next_deck = _insert_stock_cards(next_deck, event.add_reward_cards)
                added_count += len(event.add_reward_cards)
            if event.add_effect_cards:
                next_deck = _insert_stock_cards(next_deck, event.add_effect_cards)
                added_count += len(event.add_effect_cards)

            next_pyramid = _sort_pyramid_cards(tuple(next_map.values()))
            is_win = event.is_win or (clicked_card is not None and len(next_pyramid) == 0)

            self._revision += 1
            self._current = replace(
                self._current,
                pyramid=next_pyramid,
                active_card=next_active,
                deck=next_deck,
                revision=self._revision,
                streak_current=next_streak,
                reward_id=next_reward_id,
                source="move",
                is_win=is_win,
                sync_required=sync_required,
            )
            return SolitaireReducerOutcome(
                status="move_desync" if clicked_card is None else "move_applied",
                snapshot=self._current,
                changed=True,
                applied_card=clicked_card,
                revealed_count=len(event.refresh_cards),
                added_stock_count=added_count,
            )

        if event.kind == "add_stock" and event.add_stock_cards:
            next_deck = _insert_stock_cards(self._current.deck, event.add_stock_cards)
            self._revision += 1
            self._current = replace(
                self._current,
                deck=next_deck,
                revision=self._revision,
                source="add_card",
            )
            return SolitaireReducerOutcome(
                status="booster_applied",
                snapshot=self._current,
                changed=True,
                added_stock_count=len(event.add_stock_cards),
            )

        if event.kind == "use_wild" and event.wild_card is not None:
            wild = replace(event.wild_card, show=True, operable=False)
            self._revision += 1
            self._current = replace(
                self._current,
                active_card=wild,
                revision=self._revision,
                source="wild",
            )
            return SolitaireReducerOutcome(
                status="booster_applied",
                snapshot=self._current,
                changed=True,
            )

        if event.kind == "clear_wait":
            next_map = self._current.pyramid_by_id
            for ccard in event.clear_cards:
                next_map.pop(ccard.card_id, None)
            for rcard in event.refresh_cards:
                next_map[rcard.card_id] = replace(rcard, show=True, operable=True)
            next_pyramid = _sort_pyramid_cards(tuple(next_map.values()))
            self._revision += 1
            self._current = replace(
                self._current,
                pyramid=next_pyramid,
                revision=self._revision,
                source="clear",
                is_win=event.is_win or len(next_pyramid) == 0,
            )
            return SolitaireReducerOutcome(
                status="booster_applied",
                snapshot=self._current,
                changed=True,
                revealed_count=len(event.refresh_cards),
            )

        return SolitaireReducerOutcome(
            status="ignored_stale",
            snapshot=self._current,
            changed=False,
        )
