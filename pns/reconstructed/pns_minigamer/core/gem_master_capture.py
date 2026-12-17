from __future__ import annotations

from collections import deque
from dataclasses import dataclass, replace
import json
import re
from typing import Any, Mapping

from .gem_master import (
    DEFAULT_NODE_LIMIT,
    DEFAULT_TIME_LIMIT_SECONDS,
    GemBlock,
    GemMasterMove,
    GemMasterState,
    _sort_blocks,
)
from .gem_master_data import (
    GEM_MASTER_REFRESH,
    GRID_HEIGHT,
    GRID_WIDTH,
    MAX_COLOR_ID,
    generate_gem_color_id,
    get_block_length,
    get_pass_target_score,
    is_known_refresh_id,
    is_special_config,
)
from .traffic_json import (
    TcpFlow,
    TcpJsonAssembler,
    TcpPayloadRecord,
    _server_transport_json_bodies,
)


MAX_BLOCKS_ON_BOARD = 128
MAX_REFRESH_QUEUE = 1024
MAX_BLOCK_ID = 1_000_000
MAX_CONFIG_ID = 64
MAX_CLIENT_BODY_BYTES = 64 * 1024
GEM_MASTER_MINIGAME_TYPE = 4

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
class GemMasterBlockDto:
    block_id: int
    x: int
    wire_floor: int
    config_id: int
    length: int
    keep_color_id: int | None = None


@dataclass(frozen=True, slots=True)
class GemMasterServerEvent:
    kind: str  # "full_snapshot" | "act_info" | "quit_pass" | "rejected"
    source: str = "snapshot"  # "start" | "move" | "bomb" | "cut" | "retract" | "continue" | "info" | "quit"
    blocks: tuple[GemMasterBlockDto, ...] = ()
    refresh: tuple[int, ...] | None = None
    increase_id: int | None = None
    retract_id: int | None = None
    pass_score: int | None = None
    random_seed: int | None = None
    sn: int | None = None
    exist: int | None = None
    act_id: int | None = None
    pass_id: int | None = None
    challenge_pass_id: int | None = None
    win_pass_id: int | None = None
    series_num: int | None = None
    is_win: bool = False
    error_code: int | None = None
    cut_parent_by_new_id: tuple[tuple[int, int], ...] = ()


@dataclass(frozen=True, slots=True)
class GemMasterBoardSnapshot:
    state: GemMasterState
    revision: int
    act_id: int | None = None
    pass_id: int | None = None
    challenge_pass_id: int | None = None
    sn: int | None = None
    retract_id: int | None = None
    source: str = "snapshot"
    is_win: bool = False
    sync_required: bool = False

    @property
    def blocks(self) -> tuple[GemBlock, ...]:
        return self.state.blocks

    @property
    def block_ids(self) -> tuple[int, ...]:
        return tuple(b.block_id for b in self.state.blocks if not b.is_gray)

    @property
    def known_queue_depth(self) -> int:
        depth = 0
        for rid in self.state.remaining_refresh[:10]:
            if not is_known_refresh_id(rid):
                break
            depth += 1
        return depth

    @property
    def unknown_refresh_ids(self) -> tuple[int, ...]:
        return tuple(rid for rid in self.state.remaining_refresh if not is_known_refresh_id(rid))

    def to_solver_payload(
        self,
        *,
        time_limit_seconds: float = DEFAULT_TIME_LIMIT_SECONDS,
        node_limit: int = DEFAULT_NODE_LIMIT,
        early_burn_bonus: bool = False,
        strict_height_penalty: bool = False,
    ) -> dict[str, Any]:
        payload: dict[str, Any] = {
            "floor_mode": "bottom_up",
            "blocks": [
                {
                    "id": b.block_id,
                    "x": b.x,
                    "floor": b.floor,
                    "configId": b.config_id,
                    "length": b.length,
                }
                for b in self.state.blocks
                if not b.is_gray
            ],
            "refresh": list(self.state.remaining_refresh),
            "increaseId": self.state.increase_id,
            "passScore": self.state.pass_score,
            "randomSeed": self.state.random_seed,
            "limits": {
                "time_limit_seconds": time_limit_seconds,
                "node_limit": node_limit,
                "early_burn_bonus": early_burn_bonus,
                "strict_height_penalty": strict_height_penalty,
            },
        }
        if self.pass_id is not None:
            payload["passId"] = self.pass_id
        if self.state.target_score is not None:
            payload["targetScore"] = self.state.target_score
        if self.sn is not None:
            payload["sn"] = self.sn
        return payload


@dataclass(frozen=True, slots=True)
class GemMasterReducerOutcome:
    status: str
    # "snapshot_applied" | "move_applied" | "act_info_applied" | "quit_applied"
    # | "duplicate" | "rejected" | "ignored_stale"
    snapshot: GemMasterBoardSnapshot | None
    changed: bool
    is_initial_or_new_round: bool = False
    applied_move: GemMasterMove | None = None
    newly_revealed_refresh: bool = False
    error_code: int | None = None


def _optional_int(mapping: Mapping[str, Any], key: str) -> int | None:
    value = mapping.get(key)
    if type(value) is int and -(1 << 53) <= value <= (1 << 53):
        return value
    return None


def _optional_bool(mapping: Mapping[str, Any], key: str) -> bool:
    value = mapping.get(key)
    if type(value) is bool:
        return value
    if type(value) is int:
        return value == 1
    return False


def summarize_gem_master_json_shape(value: Any, *, max_paths: int = 40) -> tuple[str, ...]:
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


def sanitize_gem_block_dto(raw: Any) -> GemMasterBlockDto:
    if not isinstance(raw, Mapping):
        raise ValueError("Gem Master block DTO must be an object")
    # Disambiguate from Matching Master tiles (`pos` / `layer` / `z` without `floor`)
    if "floor" not in raw or "x" not in raw or "id" not in raw:
        raise ValueError("Gem Master block DTO requires id, x, floor")
    block_id = raw.get("id")
    bx = raw.get("x")
    wfloor = raw.get("floor")
    cfg = raw.get("configId", 1)
    if (
        type(block_id) is not int
        or not (0 <= block_id <= MAX_BLOCK_ID)
        or type(bx) is not int
        or not (-4 <= bx <= 32)
        or type(wfloor) is not int
        or not (0 <= wfloor < GRID_HEIGHT + 4)
        or type(cfg) is not int
        or not (1 <= cfg <= MAX_CONFIG_ID)
    ):
        raise ValueError("Gem Master block DTO fields out of bounds")
    length = get_block_length(cfg)
    raw_keep = raw.get("keepColorId", raw.get("colorId"))
    keep_cid = int(raw_keep) if type(raw_keep) is int and 1 <= raw_keep <= MAX_COLOR_ID else None
    return GemMasterBlockDto(
        block_id=block_id,
        x=bx,
        wire_floor=wfloor,
        config_id=cfg,
        length=length,
        keep_color_id=keep_cid,
    )


def _sanitize_block_dtos(raw_blocks: Any) -> tuple[GemMasterBlockDto, ...]:
    if not isinstance(raw_blocks, list) or len(raw_blocks) > MAX_BLOCKS_ON_BOARD:
        raise ValueError("Gem Master blocks must be a bounded list")
    dtos = tuple(sanitize_gem_block_dto(item) for item in raw_blocks)
    ids = [d.block_id for d in dtos]
    if len(set(ids)) != len(ids):
        raise ValueError("Duplicate block IDs in Gem Master snapshot")
    return dtos


def _sanitize_refresh_list(raw_refresh: Any) -> tuple[int, ...] | None:
    if raw_refresh is None:
        return None
    if not isinstance(raw_refresh, list) or len(raw_refresh) > MAX_REFRESH_QUEUE:
        raise ValueError("Gem Master refresh queue must be a bounded list")
    result: list[int] = []
    for item in raw_refresh:
        if type(item) is not int or not (0 <= item <= 10_000_000):
            raise ValueError("Gem Master refresh row ID must be a non-negative integer")
        result.append(item)
    return tuple(result)


def _extract_snapshot_event(
    dto: Mapping[str, Any],
    parent: Mapping[str, Any] | None = None,
    *,
    default_source: str = "snapshot",
) -> GemMasterServerEvent | None:
    # Reject MiniGameCenter wrappers explicitly belonging to another minigame (type != 4)
    dto_type = _optional_int(dto, "type")
    if dto_type is not None and dto_type != GEM_MASTER_MINIGAME_TYPE and "passScore" not in dto:
        return None

    if "blocks" not in dto:
        return None
    raw_blocks = dto.get("blocks")
    if not isinstance(raw_blocks, list):
        return None

    # Empty `blocks == []` is only valid when accompanied by Gem Master level markers
    has_gm_markers = any(
        k in dto for k in ("refresh", "increaseId", "passScore", "retractId", "randomSeed")
    ) or (
        parent is not None
        and any(k in parent for k in ("isWin", "ids", "dtos", "seriesNum", "passScore"))
    )
    if not raw_blocks and not has_gm_markers:
        return None

    try:
        blocks = _sanitize_block_dtos(raw_blocks)
        refresh = _sanitize_refresh_list(dto.get("refresh"))
    except ValueError:
        return None

    act_id = _optional_int(dto, "actId")
    if act_id is None and parent is not None:
        act_id = _optional_int(parent, "actId")

    pass_id = _optional_int(dto, "passId")
    if pass_id is None and parent is not None:
        pass_id = _optional_int(parent, "passId")

    challenge_pass_id = _optional_int(dto, "challengePassId")
    if challenge_pass_id is None and parent is not None:
        challenge_pass_id = _optional_int(parent, "challengePassId")

    sn = _optional_int(dto, "sn")
    if sn is None and parent is not None:
        sn = _optional_int(parent, "sn")

    increase_id = _optional_int(dto, "increaseId")
    retract_id = _optional_int(dto, "retractId")
    if default_source == "retract" and retract_id is None:
        retract_id = 0

    pass_score = _optional_int(dto, "passScore")
    random_seed = _optional_int(dto, "randomSeed")
    exist = _optional_int(dto, "exist")
    series_num = _optional_int(dto, "seriesNum")
    if series_num is None and parent is not None:
        series_num = _optional_int(parent, "seriesNum")

    is_win = _optional_bool(dto, "isWin") or (
        parent is not None and _optional_bool(parent, "isWin")
    )

    source = default_source
    cut_pairs: list[tuple[int, int]] = []
    if parent is not None:
        if isinstance(parent.get("ids"), list):
            source = "bomb"
        elif isinstance(parent.get("dtos"), list):
            source = "cut"
            for cut_dto in parent["dtos"][:16]:
                if not isinstance(cut_dto, Mapping):
                    continue
                old_id = _optional_int(cut_dto, "id")
                new_blocks_raw = cut_dto.get("newBlocks")
                if old_id is not None and isinstance(new_blocks_raw, list):
                    for nb in new_blocks_raw[:4]:
                        if isinstance(nb, Mapping):
                            nb_id = _optional_int(nb, "id")
                            if nb_id is not None:
                                cut_pairs.append((nb_id, old_id))
        elif _optional_bool(dto, "isContinue") or _optional_bool(parent, "isContinue"):
            source = "continue"

    return GemMasterServerEvent(
        kind="full_snapshot",
        source=source,
        blocks=blocks,
        refresh=refresh,
        increase_id=increase_id,
        retract_id=retract_id,
        pass_score=pass_score,
        random_seed=random_seed,
        sn=sn,
        exist=exist,
        act_id=act_id,
        pass_id=pass_id,
        challenge_pass_id=challenge_pass_id,
        series_num=series_num,
        is_win=is_win,
        cut_parent_by_new_id=tuple(cut_pairs),
    )


def _extract_act_info_event(
    content: Mapping[str, Any],
    parent: Mapping[str, Any] | None = None,
) -> GemMasterServerEvent | None:
    if "blocks" in content or "bottles" in content or "chessboard" in content:
        return None
    # GEM_MASTER_INFO: actId, challengePassId, winPassId, challengeNum, freeResetTime
    if "challengePassId" not in content or not any(
        k in content for k in ("freeResetTime", "challengeNum", "winPassId")
    ):
        return None
    challenge_pass_id = _optional_int(content, "challengePassId")
    if challenge_pass_id is None:
        return None
    act_id = _optional_int(content, "actId")
    if act_id is None and parent is not None:
        act_id = _optional_int(parent, "actId")
    return GemMasterServerEvent(
        kind="act_info",
        source="info",
        act_id=act_id,
        challenge_pass_id=challenge_pass_id,
        win_pass_id=_optional_int(content, "winPassId"),
    )


def extract_gem_master_server_events(root: Any) -> tuple[GemMasterServerEvent, ...]:
    """Extracts ordered Gem Master server state events from one complete parsed JSON root."""
    events: list[GemMasterServerEvent] = []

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

        outer_result = _optional_int(node, "result")
        if outer_result is not None and outer_result != 0:
            has_gm_keys = any(
                key in node
                for key in (
                    "passDto",
                    "blocks",
                    "refresh",
                    "increaseId",
                    "retractId",
                    "seriesNum",
                    "passScore",
                    "miniGameDto",
                )
            )
            is_command_reply = has_gm_keys or set(node.keys()) <= {
                "result",
                "content",
                "msg",
                "errorCode",
                "sn",
                "bizResult",
            }
            if is_command_reply:
                events.append(GemMasterServerEvent(kind="rejected", error_code=outer_result))
            return

        matched_here = False

        # 1. passDto (START, MiniGameCenter type==4, BOMB, CUT)
        pass_dto = _decode_json_container(node.get("passDto"))
        if isinstance(pass_dto, Mapping):
            p_type = _optional_int(pass_dto, "type")
            if p_type in (None, GEM_MASTER_MINIGAME_TYPE):
                snap = _extract_snapshot_event(pass_dto, parent=node, default_source="start")
                if snap is not None:
                    events.append(snap)
                    matched_here = True
                else:
                    pass_mini = _decode_json_container(pass_dto.get("miniGameDto"))
                    if isinstance(pass_mini, Mapping):
                        snap = _extract_snapshot_event(
                            pass_mini, parent=pass_dto, default_source="start"
                        )
                        if snap is not None:
                            events.append(snap)
                            matched_here = True

        # 2. content (MOVE, CONTINUE_PASS, GEM_MASTER_INFO, QUIT_PASS)
        content = _decode_json_container(node.get("content"))
        if isinstance(content, Mapping):
            c_type = _optional_int(content, "type")
            if c_type in (None, GEM_MASTER_MINIGAME_TYPE):
                snap = _extract_snapshot_event(content, parent=node, default_source="move")
                if snap is not None:
                    events.append(snap)
                    matched_here = True
                else:
                    content_mini = _decode_json_container(content.get("miniGameDto"))
                    if isinstance(content_mini, Mapping):
                        snap = _extract_snapshot_event(
                            content_mini, parent=content, default_source="start"
                        )
                        if snap is not None:
                            events.append(snap)
                            matched_here = True
                    else:
                        info_evt = _extract_act_info_event(content, parent=node)
                        if info_evt is not None:
                            events.append(info_evt)
                            matched_here = True
        elif (isinstance(content, str) or type(content) is int) and isinstance(
            node.get("bizResult"), Mapping
        ):
            # QUIT_PASS = 106: content is holderId (str or int, never retained!), bizResult.actDto present
            biz = node["bizResult"]
            act_dto = biz.get("actDto") if isinstance(biz, Mapping) else None
            if isinstance(act_dto, Mapping) and "challengePassId" in act_dto:
                events.append(
                    GemMasterServerEvent(
                        kind="quit_pass",
                        source="quit",
                        act_id=_optional_int(act_dto, "actId"),
                        challenge_pass_id=_optional_int(act_dto, "challengePassId"),
                        win_pass_id=_optional_int(act_dto, "winPassId"),
                    )
                )
                matched_here = True

        # 3. Direct miniGameDto wrapper (when type == 4 or omitted)
        if not matched_here and _optional_int(node, "type") in (None, GEM_MASTER_MINIGAME_TYPE):
            mini_dto = _decode_json_container(node.get("miniGameDto"))
            if isinstance(mini_dto, Mapping):
                snap = _extract_snapshot_event(mini_dto, parent=node, default_source="start")
                if snap is not None:
                    events.append(snap)
                    matched_here = True

        # 4. Top-level serverData.blocks (RETRACT = 104 or direct board object)
        if not matched_here and "blocks" in node:
            src = "retract" if "content" in node and "retractId" not in node else "snapshot"
            snap = _extract_snapshot_event(node, default_source=src)
            if snap is not None:
                events.append(snap)
                matched_here = True

        if not matched_here:
            info_evt = _extract_act_info_event(node)
            if info_evt is not None:
                events.append(info_evt)
                matched_here = True

        if matched_here:
            return

        for container_key in _ENVELOPE_CONTAINERS:
            if container_key in node:
                visit(node[container_key], depth + 1)

    visit(root, 0)
    return tuple(events)


def extract_gem_master_client_moves(root: Any) -> tuple[tuple[int, int], ...]:
    """
    Extracts sanitized `(block_id, new_x)` pairs from outbound client MOVE requests (`{id, pos}`).
    Never extracts `holderId` or other session/account strings.
    """
    moves: list[tuple[int, int]] = []

    def visit(node: Any, depth: int) -> None:
        if depth > 6 or len(moves) >= 8:
            return
        node = _decode_json_container(node)
        if isinstance(node, list):
            for item in node[:8]:
                visit(item, depth + 1)
            return
        if not isinstance(node, Mapping):
            return
        # Disambiguate from Water Sort `{id, targetId}` and Matching Master `{id, pos}` where pos can be slot
        if "targetId" not in node:
            bid = _optional_int(node, "id")
            pos = _optional_int(node, "pos")
            if pos is None:
                pos = _optional_int(node, "new_x")
            if (
                bid is not None
                and pos is not None
                and 1 <= bid <= MAX_BLOCK_ID
                and 0 <= pos < GRID_WIDTH
            ):
                pair = (bid, pos)
                if pair not in moves:
                    moves.append(pair)
                return
        for value in list(node.values())[:16]:
            if isinstance(value, (Mapping, list, str)):
                visit(value, depth + 1)

    visit(root, 0)
    return tuple(moves)


def _dtos_to_blocks(
    dtos: tuple[GemMasterBlockDto, ...],
    random_seed: int,
    kept_colors: Mapping[int, int] | None = None,
) -> tuple[GemBlock, ...]:
    if not dtos:
        return ()
    max_wire_floor = max((d.wire_floor for d in dtos), default=0)
    blocks: list[GemBlock] = []
    for d in dtos:
        internal_floor = max_wire_floor - d.wire_floor
        if d.x < 0 or d.x + d.length > GRID_WIDTH or internal_floor < 0 or internal_floor >= GRID_HEIGHT:
            continue
        spec_flag = is_special_config(d.config_id)
        if spec_flag:
            color_id = MAX_COLOR_ID
        elif d.keep_color_id is not None:
            color_id = d.keep_color_id
        elif kept_colors and d.block_id in kept_colors:
            color_id = kept_colors[d.block_id]
        else:
            color_id = generate_gem_color_id(d.block_id, random_seed, special=False)
        blocks.append(
            GemBlock(
                block_id=d.block_id,
                x=d.x,
                floor=internal_floor,
                length=d.length,
                config_id=d.config_id,
                special=spec_flag,
                color_id=color_id,
            )
        )
    return _sort_blocks(blocks)


def _infer_single_move(
    prev_state: GemMasterState,
    new_blocks: tuple[GemBlock, ...],
    preferred_moves: tuple[tuple[int, int], ...] = (),
) -> GemMasterMove | None:
    """Checks whether `new_blocks` matches applying a single legal move on `prev_state`."""
    target_sig = tuple((b.block_id, b.x, b.floor) for b in new_blocks if not b.is_gray)
    possible = prev_state.get_possible_moves()
    if not possible:
        return None
    possible_set = set(possible)

    ordered_candidates: list[tuple[int, int]] = []
    for cand in preferred_moves:
        if cand in possible_set and cand not in ordered_candidates:
            ordered_candidates.append(cand)
    for cand in possible:
        if cand not in ordered_candidates:
            ordered_candidates.append(cand)

    for bid, nx in ordered_candidates:
        try:
            sim = prev_state.apply_move(bid, nx)
        except ValueError:
            continue
        sim_sig = tuple((b.block_id, b.x, b.floor) for b in sim.blocks if not b.is_gray)
        if sim_sig == target_sig:
            return GemMasterMove(block_id=bid, new_x=nx)
    return None


class GemMasterStateReducer:
    """Maintains confirmed Gem Master board & refresh queue from passive server DTOs."""

    def __init__(self) -> None:
        self.current: GemMasterBoardSnapshot | None = None
        self._revision = 0
        self._last_act_id: int | None = None
        self._last_challenge_pass_id: int | None = None
        self._recent_client_moves: deque[tuple[int, int]] = deque(maxlen=8)
        self._superseded_rounds: deque[tuple[int | None, int]] = deque(maxlen=16)
        self._kept_colors: dict[int, int] = {}

    def reset(self) -> None:
        self.current = None
        self._revision = 0
        self._last_act_id = None
        self._last_challenge_pass_id = None
        self._recent_client_moves.clear()
        self._superseded_rounds.clear()
        self._kept_colors.clear()

    def note_client_moves(self, candidates: tuple[tuple[int, int], ...]) -> None:
        for pair in candidates:
            self._recent_client_moves.appendleft(pair)

    def apply_event(self, event: GemMasterServerEvent) -> GemMasterReducerOutcome:
        if event.kind == "rejected":
            return GemMasterReducerOutcome(
                status="rejected",
                snapshot=self.current,
                changed=False,
                error_code=event.error_code,
            )

        if event.kind == "act_info":
            if event.act_id is not None:
                self._last_act_id = event.act_id
            if event.challenge_pass_id is not None:
                self._last_challenge_pass_id = event.challenge_pass_id
            if self.current is not None and (
                (event.act_id is not None and self.current.act_id is None)
                or (
                    event.challenge_pass_id is not None
                    and self.current.challenge_pass_id != event.challenge_pass_id
                )
            ):
                self._revision += 1
                self.current = replace(
                    self.current,
                    revision=self._revision,
                    act_id=event.act_id if event.act_id is not None else self.current.act_id,
                    challenge_pass_id=(
                        event.challenge_pass_id
                        if event.challenge_pass_id is not None
                        else self.current.challenge_pass_id
                    ),
                )
                return GemMasterReducerOutcome(
                    status="act_info_applied",
                    snapshot=self.current,
                    changed=True,
                )
            return GemMasterReducerOutcome(
                status="act_info_applied",
                snapshot=self.current,
                changed=False,
            )

        if event.kind == "quit_pass":
            if event.act_id is not None:
                self._last_act_id = event.act_id
            if event.challenge_pass_id is not None:
                self._last_challenge_pass_id = event.challenge_pass_id
            return GemMasterReducerOutcome(
                status="quit_applied",
                snapshot=self.current,
                changed=False,
            )

        if event.kind != "full_snapshot":
            return GemMasterReducerOutcome(
                status="duplicate",
                snapshot=self.current,
                changed=False,
            )

        prev = self.current
        same_level = (
            prev is not None
            and not prev.sync_required
            and (
                event.pass_id is None
                or prev.pass_id is None
                or event.pass_id == prev.pass_id
            )
            and event.source not in ("start",)
        )
        if (
            prev is not None
            and event.source == "start"
            and event.sn is not None
            and prev.sn is not None
            and event.sn == prev.sn
            and (event.pass_id is None or prev.pass_id == event.pass_id)
        ):
            same_level = True

        # Guard against out-of-order stale move packets within the same level
        if (
            same_level
            and prev is not None
            and event.source == "move"
            and event.sn is not None
            and prev.sn is not None
            and event.sn < prev.sn
        ):
            return GemMasterReducerOutcome(
                status="ignored_stale",
                snapshot=prev,
                changed=False,
            )

        random_seed = (
            event.random_seed
            if event.random_seed is not None
            else (prev.state.random_seed if same_level and prev is not None else 0)
        )
        pass_id = (
            event.pass_id
            if event.pass_id is not None
            else (
                prev.pass_id
                if same_level and prev is not None
                else self._last_challenge_pass_id
            )
        )
        act_id = (
            event.act_id
            if event.act_id is not None
            else (prev.act_id if prev is not None and prev.act_id is not None else self._last_act_id)
        )
        challenge_pass_id = (
            event.challenge_pass_id
            if event.challenge_pass_id is not None
            else (prev.challenge_pass_id if prev is not None else self._last_challenge_pass_id)
        )
        pass_score = (
            event.pass_score
            if event.pass_score is not None
            else (prev.state.pass_score if same_level and prev is not None else 0)
        )
        retract_id = (
            event.retract_id
            if event.retract_id is not None
            else (0 if event.source == "retract" else (prev.retract_id if same_level and prev is not None else 0))
        )

        is_new_round = not same_level or (event.source == "start" and (prev is None or prev.sn != event.sn))
        if is_new_round:
            self._kept_colors.clear()
        if event.cut_parent_by_new_id:
            prev_colors = {b.block_id: b.color_id for b in prev.blocks} if prev is not None else {}
            for new_bid, old_bid in event.cut_parent_by_new_id:
                parent_cid = prev_colors.get(old_bid) or self._kept_colors.get(old_bid)
                if parent_cid is None:
                    parent_cid = generate_gem_color_id(old_bid, random_seed, special=False)
                self._kept_colors[new_bid] = parent_cid

        new_blocks = _dtos_to_blocks(event.blocks, random_seed, self._kept_colors)
        refresh_tuple = (
            event.refresh
            if event.refresh is not None
            else (prev.state.remaining_refresh if same_level and prev is not None else ())
        )
        increase_id = (
            event.increase_id
            if event.increase_id is not None
            else max((b.block_id for b in new_blocks), default=(prev.state.increase_id if same_level and prev is not None else 0))
        )
        target_score = get_pass_target_score(pass_id)
        new_state = GemMasterState(
            blocks=new_blocks,
            refresh_list=refresh_tuple,
            queue_index=0,
            increase_id=increase_id,
            pass_score=pass_score,
            solver_score=0,
            random_seed=random_seed,
            pass_id=pass_id,
            target_score=target_score,
        )

        is_win = bool(event.is_win) or (new_state.is_target_reached() and not new_state.is_game_over())

        if (
            prev is not None
            and not prev.sync_required
            and prev.state.blocks == new_state.blocks
            and prev.state.refresh_list == new_state.refresh_list
            and prev.state.pass_score == new_state.pass_score
            and prev.sn == event.sn
            and prev.is_win == is_win
        ):
            return GemMasterReducerOutcome(
                status="duplicate",
                snapshot=prev,
                changed=False,
            )

        applied_move: GemMasterMove | None = None
        newly_revealed = False

        if (
            same_level
            and prev is not None
            and event.source == "move"
            and (event.sn is None or prev.sn is None or event.sn == prev.sn + 1)
        ):
            applied_move = _infer_single_move(
                prev.state,
                new_blocks,
                preferred_moves=tuple(self._recent_client_moves),
            )
            prev_rem = prev.state.remaining_refresh
            # Check if server appended new known refresh IDs beyond what prev knew after shifting 1
            if len(refresh_tuple) > max(0, len(prev_rem) - 1):
                newly_revealed = True

        if prev is not None and is_new_round and prev.sn is not None:
            self._superseded_rounds.append((prev.pass_id, prev.sn))

        self._revision += 1
        self.current = GemMasterBoardSnapshot(
            state=new_state,
            revision=self._revision,
            act_id=act_id,
            pass_id=pass_id,
            challenge_pass_id=challenge_pass_id,
            sn=event.sn,
            retract_id=retract_id,
            source=event.source,
            is_win=is_win,
            sync_required=False,
        )

        status = "move_applied" if applied_move is not None else "snapshot_applied"
        return GemMasterReducerOutcome(
            status=status,
            snapshot=self.current,
            changed=True,
            is_initial_or_new_round=is_new_round,
            applied_move=applied_move,
            newly_revealed_refresh=newly_revealed,
        )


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


class GemMasterTcpAssembler:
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
            raise ValueError("Gem Master TCP stream exceeds the configured memory limit")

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
                shape = summarize_gem_master_json_shape(root)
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
