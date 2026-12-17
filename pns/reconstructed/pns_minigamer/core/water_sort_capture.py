from __future__ import annotations

from collections import deque
from dataclasses import dataclass, replace
import json
import re
from typing import Any, Mapping

from .traffic_json import (
    TcpFlow,
    TcpJsonAssembler,
    TcpPayloadRecord,
    _server_transport_json_bodies,
)
from .water_sort import (
    PuzzleState,
    UNKNOWN_COLOR,
    WaterSortMove,
    _is_solved,
    count_unknown_layers,
    is_unknown_color,
)


MAX_BOTTLES = 24
MAX_BOTTLE_CAPACITY = 16
MAX_BOTTLE_ID = 10_000
MAX_COLOR_ID = 64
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
    "miniGameDto",
)


@dataclass(frozen=True, slots=True)
class WaterSortBottleDto:
    bottle_id: int
    capacity: int
    layers: tuple[int, ...]  # bottom-to-top; 0 = hidden '?', >=1 = known color


@dataclass(frozen=True, slots=True)
class WaterSortBottle:
    bottle_id: int
    display_number: int  # 1-based position in game grid
    capacity: int
    layers: tuple[int, ...]  # bottom-to-top


@dataclass(frozen=True, slots=True)
class WaterSortServerEvent:
    kind: str  # "full_snapshot" | "pour_ack" | "bottle_info" | "rejected"
    bottles: tuple[WaterSortBottleDto, ...] = ()
    org_bottle: WaterSortBottleDto | None = None
    target_bottle: WaterSortBottleDto | None = None
    challenge_pass_id: int | None = None
    sn: int | None = None
    act_id: int | None = None
    win_pass_id: int | None = None
    retract: int | None = None
    is_win: bool = False
    error_code: int | None = None


@dataclass(frozen=True, slots=True)
class WaterSortBoardSnapshot:
    bottles: tuple[WaterSortBottle, ...]
    revision: int
    challenge_pass_id: int | None = None
    sn: int | None = None
    act_id: int | None = None
    retract: int | None = None
    is_win: bool = False
    sync_required: bool = False

    @property
    def puzzle_state(self) -> PuzzleState:
        return tuple(bottle.layers for bottle in self.bottles)

    @property
    def capacities(self) -> tuple[int, ...]:
        return tuple(bottle.capacity for bottle in self.bottles)

    @property
    def bottle_ids(self) -> tuple[int, ...]:
        return tuple(bottle.bottle_id for bottle in self.bottles)

    @property
    def display_numbers(self) -> tuple[int, ...]:
        return tuple(bottle.display_number for bottle in self.bottles)

    @property
    def unknown_layers_count(self) -> int:
        return count_unknown_layers(self.puzzle_state)

    @property
    def empty_bottles_count(self) -> int:
        return sum(1 for bottle in self.bottles if not bottle.layers)

    def to_solver_payload(
        self,
        *,
        time_limit_seconds: float = 5.0,
        node_limit: int = 200_000,
    ) -> dict[str, Any]:
        return {
            "bottles": [
                ["?" if is_unknown_color(layer) else layer for layer in bottle.layers]
                for bottle in self.bottles
            ],
            "capacities": list(self.capacities),
            "bottle_ids": list(self.bottle_ids),
            "limits": {
                "time_limit_seconds": time_limit_seconds,
                "node_limit": node_limit,
            },
        }


@dataclass(frozen=True, slots=True)
class WaterSortRevealedLayer:
    bottle_id: int
    display_number: int
    layer_index: int  # 0-based from bottom
    color: int


@dataclass(frozen=True, slots=True)
class WaterSortReducerOutcome:
    status: str
    # "snapshot_applied" | "pour_applied" | "bottle_info_applied"
    # | "duplicate" | "rejected" | "ignored_stale" | "sync_required"
    snapshot: WaterSortBoardSnapshot | None
    changed: bool
    is_initial_or_new_round: bool = False
    applied_move: WaterSortMove | None = None
    revealed_layers: tuple[WaterSortRevealedLayer, ...] = ()
    error_code: int | None = None


def _optional_int(mapping: Mapping[str, Any], key: str) -> int | None:
    value = mapping.get(key)
    if type(value) is int and -(1 << 53) <= value <= (1 << 53):
        return value
    return None


def sanitize_water_bottle_dto(raw: Any) -> WaterSortBottleDto:
    """Validates one wire bottle DTO and reverses top-to-bottom wire colors into bottom-to-top."""
    if not isinstance(raw, Mapping):
        raise ValueError("Water Sort bottle DTO must be an object")
    bottle_id = raw.get("id")
    if type(bottle_id) is not int or not (0 <= bottle_id <= MAX_BOTTLE_ID):
        raise ValueError("Water Sort bottle needs a bounded integer id")
    raw_colors = raw.get("colors")
    if raw_colors is None:
        raw_colors = []
    if not isinstance(raw_colors, list) or len(raw_colors) > MAX_BOTTLE_CAPACITY:
        raise ValueError("Water Sort bottle colors must be a bounded list")
    wire_colors: list[int] = []
    for item in raw_colors:
        if type(item) is not int or not (0 <= item <= MAX_COLOR_ID):
            raise ValueError("Water Sort layer color must be a bounded non-negative integer")
        wire_colors.append(item)
    raw_num = raw.get("num")
    if raw_num is None:
        capacity = max(4, len(wire_colors))
    elif type(raw_num) is int and 1 <= raw_num <= MAX_BOTTLE_CAPACITY:
        capacity = raw_num
    else:
        raise ValueError("Water Sort bottle capacity num must be a bounded positive integer")
    if len(wire_colors) > capacity:
        raise ValueError("Water Sort bottle colors exceed capacity num")
    # Lua CreateBot reverses top-to-bottom wire colors into bottom-to-top internal order.
    layers = tuple(reversed(wire_colors))
    return WaterSortBottleDto(
        bottle_id=bottle_id,
        capacity=capacity,
        layers=layers,
    )


def _sanitize_bottle_list(raw: Any, *, allow_empty: bool = False) -> tuple[WaterSortBottleDto, ...]:
    if not isinstance(raw, list) or len(raw) > MAX_BOTTLES:
        raise ValueError("Water Sort bottles must be a bounded list")
    if not allow_empty and not raw:
        raise ValueError("Water Sort snapshot bottles cannot be empty")
    bottles = tuple(sanitize_water_bottle_dto(item) for item in raw)
    ids = [bottle.bottle_id for bottle in bottles]
    if len(set(ids)) != len(ids):
        raise ValueError("Duplicate bottle IDs in Water Sort snapshot")
    return bottles


def summarize_water_sort_json_shape(value: Any, *, max_paths: int = 40) -> tuple[str, ...]:
    """Extracts value-free JSON key paths and types, filtering out session/account fields."""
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
    """Decodes bounded JSON-encoded object/array string containers when present."""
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


def _extract_snapshot_event(dto: Mapping[str, Any], parent: Mapping[str, Any] | None = None) -> WaterSortServerEvent | None:
    raw_bottles = dto.get("bottles")
    if not isinstance(raw_bottles, list) or not raw_bottles:
        return None
    if not all(isinstance(item, Mapping) and "id" in item for item in raw_bottles):
        return None
    try:
        bottles = _sanitize_bottle_list(raw_bottles, allow_empty=False)
    except ValueError:
        return None
    act_id = _optional_int(dto, "actId")
    if act_id is None:
        act_id = _optional_int(dto, "modeId")
    if act_id is None and parent is not None:
        act_id = _optional_int(parent, "actId")
        if act_id is None:
            act_id = _optional_int(parent, "modeId")
    challenge_pass_id = _optional_int(dto, "challengePassId")
    if challenge_pass_id is None and parent is not None:
        challenge_pass_id = _optional_int(parent, "challengePassId")
    sn = _optional_int(dto, "sn")
    if sn is None and parent is not None:
        sn = _optional_int(parent, "sn")
    retract = _optional_int(dto, "retract")
    if retract is None and parent is not None:
        retract = _optional_int(parent, "retract")
    return WaterSortServerEvent(
        kind="full_snapshot",
        bottles=bottles,
        challenge_pass_id=challenge_pass_id,
        sn=sn,
        act_id=act_id,
        retract=retract,
    )


def _extract_pour_event(dto: Mapping[str, Any], parent: Mapping[str, Any] | None = None) -> WaterSortServerEvent | None:
    raw_org = _decode_json_container(dto.get("orgDto"))
    raw_target = _decode_json_container(dto.get("targetDto"))
    if not isinstance(raw_org, Mapping) or not isinstance(raw_target, Mapping):
        return None
    inner_result = _optional_int(dto, "result")
    if inner_result is not None and inner_result not in (0, 1):
        return WaterSortServerEvent(kind="rejected", error_code=inner_result)
    try:
        org_bottle = sanitize_water_bottle_dto(raw_org)
        target_bottle = sanitize_water_bottle_dto(raw_target)
    except ValueError:
        return None
    if org_bottle.bottle_id == target_bottle.bottle_id:
        return None
    sn = _optional_int(dto, "sn")
    if sn is None and parent is not None:
        sn = _optional_int(parent, "sn")
    challenge_pass_id = _optional_int(dto, "challengePassId")
    if challenge_pass_id is None and parent is not None:
        challenge_pass_id = _optional_int(parent, "challengePassId")
    retract = _optional_int(dto, "retract")
    if retract is None and parent is not None:
        retract = _optional_int(parent, "retract")
    return WaterSortServerEvent(
        kind="pour_ack",
        org_bottle=org_bottle,
        target_bottle=target_bottle,
        challenge_pass_id=challenge_pass_id,
        sn=sn,
        win_pass_id=_optional_int(dto, "winPassId"),
        retract=retract,
        is_win=(inner_result == 1),
    )


def _extract_bottle_info_event(server_data: Mapping[str, Any]) -> WaterSortServerEvent | None:
    raw_info = _decode_json_container(server_data.get("bottleInfo"))
    if raw_info is None:
        return None
    try:
        if isinstance(raw_info, Mapping):
            bottles = (sanitize_water_bottle_dto(raw_info),)
        elif isinstance(raw_info, list) and raw_info:
            bottles = _sanitize_bottle_list(raw_info, allow_empty=False)
        else:
            return None
    except ValueError:
        return None
    return WaterSortServerEvent(
        kind="bottle_info",
        bottles=bottles,
        challenge_pass_id=_optional_int(server_data, "challengePassId"),
        sn=_optional_int(server_data, "sn"),
        retract=_optional_int(server_data, "retract"),
    )


def extract_water_sort_server_events(root: Any) -> tuple[WaterSortServerEvent, ...]:
    """Extracts ordered Water Sort state events from one complete parsed server JSON root."""
    events: list[WaterSortServerEvent] = []

    def visit(node: Any, depth: int) -> None:
        if depth > 6 or len(events) >= 16:
            return
        node = _decode_json_container(node)
        if isinstance(node, list):
            for item in node[:16]:
                visit(item, depth + 1)
            return
        if not isinstance(node, Mapping):
            return

        # Direct standalone PourWaterResult (contains orgDto & targetDto at its own level).
        if "orgDto" in node and "targetDto" in node:
            pour_event = _extract_pour_event(node)
            if pour_event is not None:
                events.append(pour_event)
            return

        # Outer serverData business result check: FlyErrorCode(serverData.result) rejects non-zero.
        outer_result = _optional_int(node, "result")
        if outer_result is not None and outer_result != 0:
            has_ws_keys = any(
                key in node
                for key in (
                    "pourWaterResult",
                    "passDto",
                    "bottleInfo",
                    "bottles",
                    "retract",
                    "challengePassId",
                    "miniGameDto",
                )
            )
            is_command_reply = has_ws_keys or set(node.keys()) <= {
                "result",
                "content",
                "msg",
                "errorCode",
                "sn",
                "retract",
                "bizResult",
            }
            if is_command_reply:
                events.append(WaterSortServerEvent(kind="rejected", error_code=outer_result))
            return

        matched_here = False
        pass_dto = _decode_json_container(node.get("passDto"))
        if isinstance(pass_dto, Mapping):
            snap = _extract_snapshot_event(pass_dto, parent=node)
            if snap is not None:
                events.append(snap)
                matched_here = True
            elif _optional_int(pass_dto, "type") in (None, 2):
                pass_mini = _decode_json_container(pass_dto.get("miniGameDto"))
                if isinstance(pass_mini, Mapping):
                    snap = _extract_snapshot_event(pass_mini, parent=pass_dto)
                    if snap is not None:
                        events.append(snap)
                        matched_here = True

        pour_dto = _decode_json_container(node.get("pourWaterResult"))
        if isinstance(pour_dto, Mapping):
            pour = _extract_pour_event(pour_dto, parent=node)
            if pour is not None:
                events.append(pour)
                matched_here = True

        if "bottleInfo" in node:
            info_event = _extract_bottle_info_event(node)
            if info_event is not None:
                events.append(info_event)
                matched_here = True

        content = _decode_json_container(node.get("content"))
        if isinstance(content, Mapping):
            snap = _extract_snapshot_event(content, parent=node)
            if snap is not None:
                events.append(snap)
                matched_here = True
            else:
                pour = _extract_pour_event(content, parent=node)
                if pour is not None:
                    events.append(pour)
                    matched_here = True
                elif _optional_int(content, "type") in (None, 2):
                    content_mini = _decode_json_container(content.get("miniGameDto"))
                    if isinstance(content_mini, Mapping):
                        snap = _extract_snapshot_event(content_mini, parent=content)
                        if snap is not None:
                            events.append(snap)
                            matched_here = True

        if not matched_here and _optional_int(node, "type") in (None, 2):
            mini_game_dto = _decode_json_container(node.get("miniGameDto"))
            if isinstance(mini_game_dto, Mapping):
                snap = _extract_snapshot_event(mini_game_dto, parent=node)
                if snap is not None:
                    events.append(snap)
                    matched_here = True

        if not matched_here and "bottles" in node:
            snap = _extract_snapshot_event(node)
            if snap is not None:
                events.append(snap)
                matched_here = True

        if matched_here:
            return

        for container_key in _ENVELOPE_CONTAINERS:
            if container_key in node:
                visit(node[container_key], depth + 1)

    visit(root, 0)
    return tuple(events)


def extract_water_sort_client_pours(root: Any) -> tuple[tuple[int, int], ...]:
    """Extracts sanitized (source_bottle_id, target_bottle_id) pairs from outbound JSON; never secrets."""
    pairs: list[tuple[int, int]] = []

    def visit(node: Any, depth: int) -> None:
        if depth > 6 or len(pairs) >= 8:
            return
        if isinstance(node, list):
            for item in node[:8]:
                visit(item, depth + 1)
            return
        if not isinstance(node, Mapping):
            return
        src_id = _optional_int(node, "id")
        dst_id = _optional_int(node, "targetId")
        if (
            src_id is not None
            and dst_id is not None
            and 0 <= src_id <= MAX_BOTTLE_ID
            and 0 <= dst_id <= MAX_BOTTLE_ID
            and src_id != dst_id
        ):
            pair = (src_id, dst_id)
            if pair not in pairs:
                pairs.append(pair)
            return
        for value in list(node.values())[:16]:
            if isinstance(value, (Mapping, list)):
                visit(value, depth + 1)

    visit(root, 0)
    return tuple(pairs)


def _validate_single_pour_transition(
    old_org: WaterSortBottle,
    old_dst: WaterSortBottle,
    new_org: WaterSortBottleDto,
    new_dst: WaterSortBottleDto,
) -> tuple[WaterSortMove, tuple[WaterSortRevealedLayer, ...]] | None:
    """Verifies that (new_org, new_dst) is a single legal pour from (old_org, old_dst), allowing reveals."""
    if old_org.capacity != new_org.capacity or old_dst.capacity != new_dst.capacity:
        return None
    removed = len(old_org.layers) - len(new_org.layers)
    added = len(new_dst.layers) - len(old_dst.layers)
    if removed <= 0 or removed != added:
        return None
    if len(new_dst.layers) > new_dst.capacity:
        return None
    if new_dst.layers[: len(old_dst.layers)] != old_dst.layers:
        return None
    transferred = new_dst.layers[len(old_dst.layers) :]
    if len(set(transferred)) != 1:
        return None
    poured_color = transferred[0]
    if is_unknown_color(poured_color):
        return None
    if old_dst.layers and old_dst.layers[-1] != poured_color:
        return None
    if old_org.layers[-removed:] != (poured_color,) * removed:
        return None
    remaining_old = old_org.layers[:-removed]
    if len(remaining_old) != len(new_org.layers):
        return None
    revealed: list[WaterSortRevealedLayer] = []
    for idx, (before_color, after_color) in enumerate(zip(remaining_old, new_org.layers)):
        if before_color == after_color:
            continue
        if is_unknown_color(before_color) and not is_unknown_color(after_color):
            revealed.append(
                WaterSortRevealedLayer(
                    bottle_id=old_org.bottle_id,
                    display_number=old_org.display_number,
                    layer_index=idx,
                    color=after_color,
                )
            )
            continue
        return None
    move = WaterSortMove(
        source=old_org.display_number - 1,
        destination=old_dst.display_number - 1,
        count=removed,
        color=poured_color,
    )
    return move, tuple(revealed)


class WaterSortStateReducer:
    """Maintains confirmed Water Sort bottles in memory without guessing unconfirmed colors."""

    def __init__(self) -> None:
        self.current: WaterSortBoardSnapshot | None = None
        self._revision = 0
        self._superseded_sns: deque[int] = deque(maxlen=16)
        self._superseded_pass_ids: deque[int] = deque(maxlen=16)
        self._superseded_rounds: deque[tuple[int | None, int | None]] = deque(maxlen=16)

    def reset(self) -> None:
        self.current = None
        self._revision = 0
        self._superseded_sns.clear()
        self._superseded_pass_ids.clear()
        self._superseded_rounds.clear()

    def _is_stale_previous_round(self, event: WaterSortServerEvent) -> bool:
        cur = self.current
        if cur is None:
            return False
        if (event.challenge_pass_id, event.sn) in self._superseded_rounds and (
            event.challenge_pass_id is not None or event.sn is not None
        ):
            return True
        if (
            event.challenge_pass_id is not None
            and cur.challenge_pass_id is not None
            and event.challenge_pass_id != cur.challenge_pass_id
        ):
            if event.challenge_pass_id in self._superseded_pass_ids:
                return True
            return False
        if (
            event.challenge_pass_id is None
            and event.sn is not None
            and cur.sn is not None
            and event.sn != cur.sn
            and event.sn in self._superseded_sns
            and event.sn < cur.sn
        ):
            return True
        return False

    def _is_unseen_different_round(self, event: WaterSortServerEvent) -> bool:
        cur = self.current
        if cur is None:
            return True
        # Lua PourWater and UpdateBottles do not reject advancing sn values;
        # Show/Retract/Add omit challengePassId, and winning PourWater (result==1)
        # can report challengePassId == 0.
        if event.kind == "pour_ack" and event.is_win:
            return False
        if (
            event.challenge_pass_id is not None
            and cur.challenge_pass_id is not None
            and event.challenge_pass_id != cur.challenge_pass_id
        ):
            return True
        return False

    def _mark_sync_required(self) -> WaterSortReducerOutcome:
        self._revision += 1
        if self.current is None:
            self.current = WaterSortBoardSnapshot(
                bottles=(),
                revision=self._revision,
                sync_required=True,
            )
        else:
            self.current = replace(
                self.current,
                revision=self._revision,
                sync_required=True,
            )
        return WaterSortReducerOutcome(
            status="sync_required",
            snapshot=self.current,
            changed=True,
        )

    def apply_event(self, event: WaterSortServerEvent) -> WaterSortReducerOutcome:
        if event.kind == "rejected":
            return WaterSortReducerOutcome(
                status="rejected",
                snapshot=self.current,
                changed=False,
                error_code=event.error_code,
            )

        if event.kind == "full_snapshot":
            sorted_dtos = sorted(event.bottles, key=lambda item: item.bottle_id)
            new_bottles = tuple(
                WaterSortBottle(
                    bottle_id=dto.bottle_id,
                    display_number=index + 1,
                    capacity=dto.capacity,
                    layers=dto.layers,
                )
                for index, dto in enumerate(sorted_dtos)
            )
            prev = self.current
            if prev is not None and not prev.sync_required:
                same_round = (
                    (event.challenge_pass_id is None or prev.challenge_pass_id is None or event.challenge_pass_id == prev.challenge_pass_id)
                    and (event.sn is None or prev.sn is None or event.sn == prev.sn)
                    and tuple(b.bottle_id for b in new_bottles) == prev.bottle_ids
                )
                if not same_round:
                    if prev.sn is not None and prev.sn != event.sn:
                        self._superseded_sns.append(prev.sn)
                    if prev.challenge_pass_id is not None and prev.challenge_pass_id != event.challenge_pass_id:
                        self._superseded_pass_ids.append(prev.challenge_pass_id)
                    if prev.challenge_pass_id is not None or prev.sn is not None:
                        self._superseded_rounds.append((prev.challenge_pass_id, prev.sn))
                elif prev.bottles == new_bottles:
                    return WaterSortReducerOutcome(
                        status="duplicate",
                        snapshot=prev,
                        changed=False,
                    )
            else:
                same_round = False

            if event.challenge_pass_id is not None and event.challenge_pass_id in self._superseded_pass_ids:
                self._superseded_pass_ids = deque(
                    (pid for pid in self._superseded_pass_ids if pid != event.challenge_pass_id),
                    maxlen=16,
                )

            revealed: list[WaterSortRevealedLayer] = []
            if prev is not None and same_round:
                by_id = {b.bottle_id: b for b in prev.bottles}
                for nb in new_bottles:
                    ob = by_id.get(nb.bottle_id)
                    if ob is not None and len(ob.layers) == len(nb.layers):
                        for idx, (bc, ac) in enumerate(zip(ob.layers, nb.layers)):
                            if is_unknown_color(bc) and not is_unknown_color(ac):
                                revealed.append(
                                    WaterSortRevealedLayer(
                                        bottle_id=nb.bottle_id,
                                        display_number=nb.display_number,
                                        layer_index=idx,
                                        color=ac,
                                    )
                                )

            self._revision += 1
            puzzle_state = tuple(b.layers for b in new_bottles)
            capacities = tuple(b.capacity for b in new_bottles)
            is_win = _is_solved(puzzle_state, capacities) and count_unknown_layers(puzzle_state) == 0
            self.current = WaterSortBoardSnapshot(
                bottles=new_bottles,
                revision=self._revision,
                challenge_pass_id=event.challenge_pass_id,
                sn=event.sn,
                act_id=event.act_id,
                retract=event.retract,
                is_win=is_win,
                sync_required=False,
            )
            return WaterSortReducerOutcome(
                status="snapshot_applied",
                snapshot=self.current,
                changed=True,
                is_initial_or_new_round=(not same_round),
                revealed_layers=tuple(revealed),
            )

        if event.kind == "pour_ack":
            if event.org_bottle is None or event.target_bottle is None:
                return self._mark_sync_required()
            if self.current is None or not self.current.bottles:
                return self._mark_sync_required()
            if self._is_stale_previous_round(event):
                return WaterSortReducerOutcome(
                    status="ignored_stale",
                    snapshot=self.current,
                    changed=False,
                )
            if self.current.sync_required or self._is_unseen_different_round(event):
                return self._mark_sync_required()

            index_by_id = {b.bottle_id: idx for idx, b in enumerate(self.current.bottles)}
            org_idx = index_by_id.get(event.org_bottle.bottle_id)
            dst_idx = index_by_id.get(event.target_bottle.bottle_id)
            if org_idx is None or dst_idx is None or org_idx == dst_idx:
                return self._mark_sync_required()

            old_org = self.current.bottles[org_idx]
            old_dst = self.current.bottles[dst_idx]
            if (
                old_org.layers == event.org_bottle.layers
                and old_org.capacity == event.org_bottle.capacity
                and old_dst.layers == event.target_bottle.layers
                and old_dst.capacity == event.target_bottle.capacity
            ):
                return WaterSortReducerOutcome(
                    status="duplicate",
                    snapshot=self.current,
                    changed=False,
                )

            validated = _validate_single_pour_transition(
                old_org,
                old_dst,
                event.org_bottle,
                event.target_bottle,
            )
            if validated is None:
                return self._mark_sync_required()
            move, revealed = validated
            # Ensure move indices match actual array indices in current.bottles
            actual_move = WaterSortMove(
                source=org_idx,
                destination=dst_idx,
                count=move.count,
                color=move.color,
            )
            mutable = list(self.current.bottles)
            mutable[org_idx] = WaterSortBottle(
                bottle_id=old_org.bottle_id,
                display_number=old_org.display_number,
                capacity=event.org_bottle.capacity,
                layers=event.org_bottle.layers,
            )
            mutable[dst_idx] = WaterSortBottle(
                bottle_id=old_dst.bottle_id,
                display_number=old_dst.display_number,
                capacity=event.target_bottle.capacity,
                layers=event.target_bottle.layers,
            )
            updated_bottles = tuple(mutable)
            puzzle_state = tuple(b.layers for b in updated_bottles)
            capacities = tuple(b.capacity for b in updated_bottles)
            is_win = event.is_win or (
                _is_solved(puzzle_state, capacities) and count_unknown_layers(puzzle_state) == 0
            )
            next_pass_id = (
                self.current.challenge_pass_id
                if event.challenge_pass_id is None or (event.is_win and event.challenge_pass_id == 0)
                else event.challenge_pass_id
            )
            self._revision += 1
            self.current = WaterSortBoardSnapshot(
                bottles=updated_bottles,
                revision=self._revision,
                challenge_pass_id=next_pass_id,
                sn=event.sn if event.sn is not None else self.current.sn,
                act_id=self.current.act_id,
                retract=event.retract if event.retract is not None else self.current.retract,
                is_win=is_win,
                sync_required=False,
            )
            return WaterSortReducerOutcome(
                status="pour_applied",
                snapshot=self.current,
                changed=True,
                applied_move=actual_move,
                revealed_layers=revealed,
            )

        if event.kind == "bottle_info":
            if self.current is None or not self.current.bottles:
                return self._mark_sync_required()
            if self._is_stale_previous_round(event):
                return WaterSortReducerOutcome(
                    status="ignored_stale",
                    snapshot=self.current,
                    changed=False,
                )
            if self.current.sync_required or self._is_unseen_different_round(event):
                return self._mark_sync_required()

            mutable = list(self.current.bottles)
            index_by_id = {b.bottle_id: idx for idx, b in enumerate(mutable)}
            revealed: list[WaterSortRevealedLayer] = []
            for dto in event.bottles:
                existing_idx = index_by_id.get(dto.bottle_id)
                if existing_idx is not None:
                    old_bottle = mutable[existing_idx]
                    if len(old_bottle.layers) == len(dto.layers):
                        for idx, (bc, ac) in enumerate(zip(old_bottle.layers, dto.layers)):
                            if is_unknown_color(bc) and not is_unknown_color(ac):
                                revealed.append(
                                    WaterSortRevealedLayer(
                                        bottle_id=old_bottle.bottle_id,
                                        display_number=old_bottle.display_number,
                                        layer_index=idx,
                                        color=ac,
                                    )
                                )
                    mutable[existing_idx] = WaterSortBottle(
                        bottle_id=dto.bottle_id,
                        display_number=old_bottle.display_number,
                        capacity=dto.capacity,
                        layers=dto.layers,
                    )
                else:
                    new_display = len(mutable) + 1
                    index_by_id[dto.bottle_id] = len(mutable)
                    mutable.append(
                        WaterSortBottle(
                            bottle_id=dto.bottle_id,
                            display_number=new_display,
                            capacity=dto.capacity,
                            layers=dto.layers,
                        )
                    )
            updated_bottles = tuple(mutable)
            if updated_bottles == self.current.bottles:
                return WaterSortReducerOutcome(
                    status="duplicate",
                    snapshot=self.current,
                    changed=False,
                )
            puzzle_state = tuple(b.layers for b in updated_bottles)
            capacities = tuple(b.capacity for b in updated_bottles)
            is_win = _is_solved(puzzle_state, capacities) and count_unknown_layers(puzzle_state) == 0
            self._revision += 1
            self.current = WaterSortBoardSnapshot(
                bottles=updated_bottles,
                revision=self._revision,
                challenge_pass_id=(
                    event.challenge_pass_id
                    if event.challenge_pass_id is not None
                    else self.current.challenge_pass_id
                ),
                sn=event.sn if event.sn is not None else self.current.sn,
                act_id=self.current.act_id,
                retract=event.retract if event.retract is not None else self.current.retract,
                is_win=is_win,
                sync_required=False,
            )
            return WaterSortReducerOutcome(
                status="bottle_info_applied",
                snapshot=self.current,
                changed=True,
                revealed_layers=tuple(revealed),
            )

        raise ValueError(f"Unsupported Water Sort event kind: {event.kind!r}")


def _extract_client_json_bodies(payload: bytes) -> tuple[tuple[bytes, ...], int | None]:
    """Extracts complete JSON object/array bodies from outbound client TCP stream."""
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


class WaterSortTcpAssembler:
    """Reassembles ordered TCP chunks and parses complete server or client JSON messages."""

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
            raise ValueError("Water Sort TCP stream exceeds the configured memory limit")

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
                root = json.loads(body.decode("utf-8", errors="replace"))
                shape = summarize_water_sort_json_shape(root)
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
