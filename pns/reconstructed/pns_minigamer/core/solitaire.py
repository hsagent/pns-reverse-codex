from __future__ import annotations

import json
from dataclasses import dataclass
from pathlib import Path
from time import monotonic
from typing import Any, Callable, Mapping, Sequence

from .solitaire_config import (
    CARD_RANK,
    SUIT_SYMBOL,
    get_bonus_card_add_count,
    get_card_rank_index,
    get_streak_condition,
    infer_card_colour,
    infer_card_type,
)


JOKER_BASE_ID = 999
DEFAULT_TIME_LIMIT_SECONDS = 1.5
MAX_VISITED_STATES = 200_000


def _rank(base_id: int) -> int:
    idx = get_card_rank_index(base_id)
    if idx <= 0:
        return -1
    return (idx - 1) % 13


def is_adjacent(base_id_a: int, base_id_b: int) -> bool:
    if base_id_a <= 0 or base_id_b <= 0:
        return False
    if base_id_a == JOKER_BASE_ID or base_id_b == JOKER_BASE_ID:
        return True
    rank_a = _rank(base_id_a)
    rank_b = _rank(base_id_b)
    if rank_a < 0 or rank_b < 0:
        return False
    distance = abs(rank_a - rank_b)
    return distance in (1, 12)


@dataclass(frozen=True, slots=True)
class SolitaireCard:
    card_id: int
    base_id: int
    x: float = 0
    y: float = 0
    floor: int = 0
    show: bool = True
    operable: bool = False
    colour: int = 0
    card_type: int = 1

    def __post_init__(self) -> None:
        object.__setattr__(self, "colour", infer_card_colour(self.base_id, self.colour))
        object.__setattr__(self, "card_type", infer_card_type(self.base_id, self.card_type))

    @property
    def rank_index(self) -> int:
        return get_card_rank_index(self.base_id)

    @property
    def is_wild(self) -> bool:
        return self.card_type == 2 or self.base_id == JOKER_BASE_ID

    @property
    def is_bonus_add(self) -> bool:
        return self.card_type == 3

    @property
    def bonus_add_count(self) -> int:
        return get_bonus_card_add_count(self.base_id) if self.is_bonus_add else 0

    @property
    def effective_base_id(self) -> int:
        if self.is_wild:
            return JOKER_BASE_ID
        return self.base_id

    @property
    def rank_label(self) -> str:
        if self.is_wild:
            return "JOK"
        if self.is_bonus_add:
            cnt = self.bonus_add_count
            return f"+{cnt}" if cnt > 0 else "БОН"
        idx = self.rank_index
        if idx > 0:
            return CARD_RANK.get(idx, str(idx))
        return "?"

    @property
    def suit_symbol(self) -> str:
        if self.is_wild:
            return "★"
        if self.is_bonus_add:
            return "🂠"
        if self.colour in (1, 2, 3, 4):
            return SUIT_SYMBOL[self.colour]
        return ""

    @property
    def short_label(self) -> str:
        if not self.show and self.base_id <= 0 and not self.is_wild and not self.is_bonus_add:
            return "?"
        if self.is_wild:
            return "JOK★"
        if self.is_bonus_add:
            return self.rank_label
        return f"{self.rank_label}{self.suit_symbol}"

    def to_dict(self) -> dict[str, Any]:
        return {
            "id": self.card_id,
            "cardBaseId": self.base_id,
            "x": int(self.x) if float(self.x).is_integer() else self.x,
            "y": int(self.y) if float(self.y).is_integer() else self.y,
            "floor": self.floor,
            "show": self.show,
            "opera": self.operable,
            "colour": self.colour,
            "cardType": self.card_type,
        }

    @classmethod
    def from_value(cls, value: Mapping[str, Any] | object) -> "SolitaireCard":
        if isinstance(value, cls):
            return value
        if isinstance(value, Mapping):
            card_id = value.get("id")
            if card_id is None:
                raise ValueError("Solitaire card requires id")
            base_id = value.get("cardBaseId", value.get("base_id", 0))
            raw_colour = value.get("colour", value.get("suit", 0))
            raw_type = value.get("cardType", value.get("card_type", 1))
            return cls(
                card_id=int(card_id),
                base_id=int(base_id),
                x=float(value.get("x", 0)),
                y=float(value.get("y", 0)),
                floor=int(value.get("floor", 0)),
                show=bool(value.get("show", True)),
                operable=bool(value.get("opera", value.get("operable", False))),
                colour=int(raw_colour or 0),
                card_type=int(raw_type or 1),
            )
        return cls(
            card_id=int(getattr(value, "id")),
            base_id=int(getattr(value, "base_id")),
            x=float(getattr(value, "x", 0)),
            y=float(getattr(value, "y", 0)),
            floor=int(getattr(value, "floor", 0)),
            show=bool(getattr(value, "show", True)),
            operable=bool(getattr(value, "opera", getattr(value, "operable", False))),
            colour=int(getattr(value, "colour", 0)),
            card_type=int(getattr(value, "card_type", getattr(value, "cardType", 1))),
        )


def can_play_card_on_active(card: SolitaireCard, active_base_id: int) -> bool:
    """Authoritative APK SolitaireMaster click rule (HaveOpreaWaitCard)."""
    if active_base_id <= 0 or not card.operable:
        return False
    if card.is_wild or card.is_bonus_add:
        return True
    return is_adjacent(card.effective_base_id, active_base_id)


def compute_blocker_ids(target: SolitaireCard, pyramid_cards: Sequence[SolitaireCard]) -> tuple[int, ...]:
    """Cards above `target` (`other.floor < target.floor`) overlapping within |dx|<=1 and |dy|<=1."""
    return tuple(
        other.card_id
        for other in pyramid_cards
        if other.card_id != target.card_id
        and other.floor < target.floor
        and abs(other.x - target.x) <= 1.0 + 1e-6
        and abs(other.y - target.y) <= 1.0 + 1e-6
    )


@dataclass(frozen=True, slots=True)
class SolitaireInput:
    pyramid: tuple[SolitaireCard, ...]
    active_card: SolitaireCard | None
    deck: tuple[SolitaireCard, ...]
    streak_target: int = 0
    time_limit_seconds: float = DEFAULT_TIME_LIMIT_SECONDS
    streak_current: int = 0
    reward_id: int = 0


@dataclass(frozen=True, slots=True)
class SolitaireStep:
    kind: str  # "play" | "draw"
    card_id: int


@dataclass(frozen=True, slots=True)
class SolitairePlanResult:
    sequence: tuple[int, ...]
    steps: tuple[SolitaireStep, ...]
    best_move: int | None
    immediate_sequence: tuple[int, ...]
    recommend_draw: bool
    no_moves_left: bool
    total_cards: int
    operable_cards: int
    hidden_cards: int
    stock_count: int
    known_stock_count: int
    nodes_visited: int
    termination: str
    optimal: bool
    streak_target: int = 0
    streak_current: int = 0


class SolitaireSolver:
    def __init__(
        self,
        pyramid_cards: Sequence[SolitaireCard],
        active_base_id: int,
        deck_cards: Sequence[SolitaireCard],
    ) -> None:
        self.cards = {card.card_id: card for card in pyramid_cards}
        if len(self.cards) != len(pyramid_cards):
            raise ValueError("Pyramid card identifiers must be unique")
        self.operable = {
            card.card_id
            for card in pyramid_cards
            if card.show and card.operable and (card.base_id > 0 or card.is_wild or card.is_bonus_add)
        }
        self.hidden_cards = {card.card_id for card in pyramid_cards if not card.show}
        self.active_base_id = int(active_base_id)
        self.deck_ids = [
            card.card_id
            for card in deck_cards
            if card.card_id >= 0 and (card.base_id > 0 or card.is_wild)
        ]
        self.deck_base = {
            card.card_id: card.effective_base_id
            for card in deck_cards
            if card.card_id >= 0 and (card.base_id > 0 or card.is_wild)
        }
        self.best_sequence: list[int] = []
        self.best_steps: list[SolitaireStep] = []
        self.nodes_visited = 0
        self.termination = "exhausted"
        self._deadline = 0.0
        self._stop_check: Callable[[], bool] | None = None
        self._visited: set[tuple[frozenset[int], int, int]] = set()
        self._center_x = sum(card.x for card in pyramid_cards) / len(pyramid_cards) if pyramid_cards else 0.0
        self._center_y = sum(card.y for card in pyramid_cards) / len(pyramid_cards) if pyramid_cards else 0.0
        self.hidden_blockers = self._build_hidden_blockers()

    def _build_hidden_blockers(self) -> dict[int, set[int]]:
        blockers: dict[int, set[int]] = {}
        for hidden_id in self.hidden_cards:
            hidden = self.cards[hidden_id]
            blockers[hidden_id] = {
                card.card_id
                for card in self.cards.values()
                if card.card_id != hidden_id
                and card.floor < hidden.floor
                and abs(card.x - hidden.x) <= 1.0 + 1e-6
                and abs(card.y - hidden.y) <= 1.0 + 1e-6
            }
        return blockers

    def _get_moves(self, playable: frozenset[int], active_base_id: int) -> list[int]:
        if active_base_id <= 0:
            return []
        return [
            card_id
            for card_id in playable
            if can_play_card_on_active(self.cards[card_id], active_base_id)
        ]

    def _move_score(self, card_id: int, playable: frozenset[int]) -> float:
        card = self.cards[card_id]
        score = 0.0
        if card.is_bonus_add:
            score += 25.0 + card.bonus_add_count * 5.0
        removed = self.operable - set(playable)
        affected_hidden = 0
        for blockers in self.hidden_blockers.values():
            if card_id not in blockers:
                continue
            affected_hidden += 1
            remaining = blockers - removed - {card_id}
            score += {0: 50, 1: 15, 2: 5}.get(len(remaining), 1)
        score += affected_hidden * 2.5

        card_rank = _rank(card.effective_base_id)
        if card_rank >= 0:
            same_rank = sum(
                1
                for other in self.cards.values()
                if other.show and other.card_id not in removed and _rank(other.effective_base_id) == card_rank
            )
            score += same_rank * 3
            score += sum(
                3
                for other_id in playable - {card_id}
                if can_play_card_on_active(self.cards[other_id], card.effective_base_id)
            )
        elif card.is_wild:
            # Save wild cards slightly behind direct rank matches unless needed to bridge chains
            score -= 4.0
        score -= card.floor * 0.5
        score -= (abs(card.x - self._center_x) + abs(card.y - self._center_y)) * 0.1
        return score

    @staticmethod
    def _active_state_key(active_base_id: int) -> int:
        if active_base_id <= 0:
            return -2
        if active_base_id == JOKER_BASE_ID:
            return JOKER_BASE_ID
        return _rank(active_base_id)

    def solve(
        self,
        time_limit: float = DEFAULT_TIME_LIMIT_SECONDS,
        *,
        stop_check: Callable[[], bool] | None = None,
    ) -> list[int]:
        if time_limit <= 0:
            raise ValueError("time_limit must be positive")
        self.best_sequence = []
        self.best_steps = []
        self.nodes_visited = 0
        self.termination = "exhausted"
        self._deadline = monotonic() + time_limit
        self._stop_check = stop_check
        self._visited.clear()
        self._dfs(frozenset(self.operable), self.active_base_id, 0, [], [])
        return list(self.best_sequence)

    def _should_abort(self) -> bool:
        if self._stop_check is not None and self._stop_check():
            self.termination = "interrupted"
            return True
        if monotonic() > self._deadline:
            self.termination = "timeout"
            return True
        return False

    def _dfs(
        self,
        playable: frozenset[int],
        active_base_id: int,
        deck_index: int,
        path: list[int],
        steps: list[SolitaireStep],
    ) -> None:
        self.nodes_visited += 1
        if self._should_abort():
            return
        if len(path) > len(self.best_sequence):
            self.best_sequence = path.copy()
            self.best_steps = steps.copy()
            if len(self.best_sequence) == len(self.operable):
                return
        if not playable:
            return

        state_key = (playable, self._active_state_key(active_base_id), deck_index)
        if state_key in self._visited:
            return

        moves = self._get_moves(playable, active_base_id)
        moves.sort(key=lambda card_id: (-self._move_score(card_id, playable), card_id))
        if moves:
            for card_id in moves:
                card = self.cards[card_id]
                next_active = active_base_id if card.is_bonus_add else card.effective_base_id
                path.append(card_id)
                steps.append(SolitaireStep("play", card_id))
                self._dfs(
                    playable - {card_id},
                    next_active,
                    deck_index,
                    path,
                    steps,
                )
                steps.pop()
                path.pop()
                if self.termination != "exhausted" or len(self.best_sequence) == len(self.operable):
                    return
        elif deck_index < len(self.deck_ids):
            deck_id = self.deck_ids[deck_index]
            steps.append(SolitaireStep("draw", deck_id))
            self._dfs(playable, self.deck_base[deck_id], deck_index + 1, path, steps)
            steps.pop()
            if self.termination != "exhausted" or len(self.best_sequence) == len(self.operable):
                return

        if self.termination == "exhausted" and len(self._visited) < MAX_VISITED_STATES:
            self._visited.add(state_key)

    def get_best_move(self) -> int | None:
        return self.best_sequence[0] if self.best_sequence else None


def plan_solitaire_moves(
    puzzle: SolitaireInput,
    *,
    stop_check: Callable[[], bool] | None = None,
) -> SolitairePlanResult:
    active_base = 0 if puzzle.active_card is None else puzzle.active_card.effective_base_id
    solver = SolitaireSolver(puzzle.pyramid, active_base, puzzle.deck)
    sequence = tuple(solver.solve(time_limit=puzzle.time_limit_seconds, stop_check=stop_check))
    steps = tuple(solver.best_steps)

    immediate: list[int] = []
    for step in steps:
        if step.kind != "play":
            break
        immediate.append(step.card_id)

    stock_count = len(puzzle.deck)
    known_stock_count = len(solver.deck_ids)
    first_step_is_draw = bool(steps and steps[0].kind == "draw")
    recommend_draw = first_step_is_draw or (not immediate and stock_count > 0 and len(puzzle.pyramid) > 0)
    no_moves_left = not immediate and stock_count == 0 and len(puzzle.pyramid) > 0
    streak_target = puzzle.streak_target or get_streak_condition(puzzle.reward_id)

    return SolitairePlanResult(
        sequence=sequence,
        steps=steps,
        best_move=solver.get_best_move(),
        immediate_sequence=tuple(immediate),
        recommend_draw=recommend_draw,
        no_moves_left=no_moves_left,
        total_cards=len(puzzle.pyramid),
        operable_cards=len(solver.operable),
        hidden_cards=len(solver.hidden_cards),
        stock_count=stock_count,
        known_stock_count=known_stock_count,
        nodes_visited=solver.nodes_visited,
        termination=solver.termination,
        optimal=solver.termination == "exhausted",
        streak_target=streak_target,
        streak_current=puzzle.streak_current,
    )


def solve_solitaire(
    pyramid_data: Sequence[Mapping[str, Any] | object],
    active_card_data: Mapping[str, Any] | object | None,
    deck_data: Sequence[Mapping[str, Any] | object],
    streak_target: int = 0,
    time_limit: float = DEFAULT_TIME_LIMIT_SECONDS,
) -> dict[str, Any]:
    pyramid = tuple(SolitaireCard.from_value(card) for card in pyramid_data)
    deck = tuple(SolitaireCard.from_value(card) for card in deck_data)
    active_base_id = (
        0
        if active_card_data is None
        else SolitaireCard.from_value(active_card_data).effective_base_id
    )
    solver = SolitaireSolver(pyramid, active_base_id, deck)
    sequence = solver.solve(time_limit=time_limit)
    return {
        "total_cards": len(pyramid),
        "sequence_length": len(sequence),
        "sequence": sequence,
        "best_move": solver.get_best_move(),
        "streak_target": int(streak_target),
        "nodes_visited": solver.nodes_visited,
        "termination": solver.termination,
        "optimal": solver.termination == "exhausted",
    }


def parse_solitaire_payload(payload: Mapping[str, Any]) -> SolitaireInput:
    allowed = {
        "pyramid",
        "active_card",
        "deck",
        "streak_target",
        "streak_current",
        "reward_id",
        "time_limit_seconds",
    }
    unknown = set(payload) - allowed
    if unknown:
        raise ValueError(f"Unknown solitaire fields: {sorted(unknown)}")
    pyramid_value = payload.get("pyramid")
    deck_value = payload.get("deck", [])
    if not isinstance(pyramid_value, list) or not isinstance(deck_value, list):
        raise ValueError("pyramid and deck must be lists")
    active_value = payload.get("active_card")
    if active_value is not None and not isinstance(active_value, Mapping):
        raise ValueError("active_card must be an object or null")
    reward_id = int(payload.get("reward_id", 0))
    raw_streak_target = int(payload.get("streak_target", 0))
    streak_target = raw_streak_target if raw_streak_target > 0 else get_streak_condition(reward_id)
    return SolitaireInput(
        pyramid=tuple(SolitaireCard.from_value(card) for card in pyramid_value),
        active_card=None if active_value is None else SolitaireCard.from_value(active_value),
        deck=tuple(SolitaireCard.from_value(card) for card in deck_value),
        streak_target=streak_target,
        time_limit_seconds=float(payload.get("time_limit_seconds", DEFAULT_TIME_LIMIT_SECONDS)),
        streak_current=int(payload.get("streak_current", 0)),
        reward_id=reward_id,
    )


def load_solitaire(path: Path) -> SolitaireInput:
    with path.open("r", encoding="utf-8") as stream:
        payload = json.load(stream)
    if not isinstance(payload, Mapping):
        raise ValueError("Solitaire root must be an object")
    return parse_solitaire_payload(payload)
