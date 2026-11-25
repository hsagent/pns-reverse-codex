from __future__ import annotations

import json
from dataclasses import dataclass
from pathlib import Path
from time import monotonic
from typing import Any, Mapping, Sequence


JOKER_BASE_ID = 999


def _rank(base_id: int) -> int:
    if base_id <= 0 or base_id > 13:
        return -1
    return (base_id - 1) % 13


def is_adjacent(base_id_a: int, base_id_b: int) -> bool:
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

    @classmethod
    def from_value(cls, value: Mapping[str, Any] | object) -> "SolitaireCard":
        if isinstance(value, cls):
            return value
        if isinstance(value, Mapping):
            card_id = value.get("id")
            base_id = value.get("cardBaseId", value.get("base_id", 0))
            return cls(
                card_id=int(card_id),
                base_id=int(base_id),
                x=float(value.get("x", 0)),
                y=float(value.get("y", 0)),
                floor=int(value.get("floor", 0)),
                show=bool(value.get("show", True)),
                operable=bool(value.get("opera", value.get("operable", False))),
            )
        return cls(
            card_id=int(getattr(value, "id")),
            base_id=int(getattr(value, "base_id")),
            x=float(getattr(value, "x", 0)),
            y=float(getattr(value, "y", 0)),
            floor=int(getattr(value, "floor", 0)),
            show=bool(getattr(value, "show", True)),
            operable=bool(getattr(value, "opera", getattr(value, "operable", False))),
        )


@dataclass(frozen=True, slots=True)
class SolitaireInput:
    pyramid: tuple[SolitaireCard, ...]
    active_card: SolitaireCard | None
    deck: tuple[SolitaireCard, ...]
    streak_target: int = 0
    time_limit_seconds: float = 1.5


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
            if card.show and card.operable and card.base_id > 0
        }
        self.hidden_cards = {card.card_id for card in pyramid_cards if not card.show}
        self.active_base_id = int(active_base_id)
        self.deck_ids = [card.card_id for card in deck_cards if card.card_id >= 0 and card.base_id > 0]
        self.deck_base = {card.card_id: card.base_id for card in deck_cards if card.card_id >= 0 and card.base_id > 0}
        self.best_sequence: list[int] = []
        self.nodes_visited = 0
        self.termination = "exhausted"
        self._deadline = 0.0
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
                and abs(card.x - hidden.x) <= 1
                and abs(card.y - hidden.y) <= 1
            }
        return blockers

    def _get_moves(self, playable: frozenset[int], active_base_id: int) -> list[int]:
        return [
            card_id
            for card_id in playable
            if is_adjacent(self.cards[card_id].base_id, active_base_id)
        ]

    def _move_score(self, card_id: int, playable: frozenset[int]) -> float:
        card = self.cards[card_id]
        score = 0.0
        removed = self.operable - set(playable)
        affected_hidden = 0
        for blockers in self.hidden_blockers.values():
            if card_id not in blockers:
                continue
            affected_hidden += 1
            remaining = blockers - removed - {card_id}
            score += {0: 50, 1: 15, 2: 5}.get(len(remaining), 1)
        score += affected_hidden * 2.5

        same_rank = sum(
            1
            for other in self.cards.values()
            if other.show and other.card_id not in removed and other.base_id == card.base_id
        )
        score += same_rank * 3
        score += sum(
            3
            for other_id in playable - {card_id}
            if is_adjacent(self.cards[other_id].base_id, card.base_id)
        )
        score -= card.floor * 0.5
        score -= (abs(card.x - self._center_x) + abs(card.y - self._center_y)) * 0.1
        return score

    def solve(self, time_limit: float = 1.5) -> list[int]:
        if time_limit <= 0:
            raise ValueError("time_limit must be positive")
        self.best_sequence = []
        self.nodes_visited = 0
        self.termination = "exhausted"
        self._deadline = monotonic() + time_limit
        self._dfs(frozenset(self.operable), self.active_base_id, 0, [])
        return list(self.best_sequence)

    def _dfs(
        self,
        playable: frozenset[int],
        active_base_id: int,
        deck_index: int,
        path: list[int],
    ) -> None:
        self.nodes_visited += 1
        if monotonic() > self._deadline:
            self.termination = "timeout"
            return
        if len(path) > len(self.best_sequence):
            self.best_sequence = path.copy()
        if not playable:
            return

        moves = self._get_moves(playable, active_base_id)
        moves.sort(key=lambda card_id: (-self._move_score(card_id, playable), card_id))
        if moves:
            for card_id in moves:
                path.append(card_id)
                self._dfs(
                    playable - {card_id},
                    self.cards[card_id].base_id,
                    deck_index,
                    path,
                )
                path.pop()
                if monotonic() > self._deadline:
                    self.termination = "timeout"
                    return
            return

        if deck_index < len(self.deck_ids):
            deck_id = self.deck_ids[deck_index]
            self._dfs(playable, self.deck_base[deck_id], deck_index + 1, path)

    def get_best_move(self) -> int | None:
        return self.best_sequence[0] if self.best_sequence else None


def solve_solitaire(
    pyramid_data: Sequence[Mapping[str, Any] | object],
    active_card_data: Mapping[str, Any] | object | None,
    deck_data: Sequence[Mapping[str, Any] | object],
    streak_target: int = 0,
    time_limit: float = 1.5,
) -> dict[str, Any]:
    pyramid = tuple(SolitaireCard.from_value(card) for card in pyramid_data)
    deck = tuple(SolitaireCard.from_value(card) for card in deck_data)
    active_base_id = 0 if active_card_data is None else SolitaireCard.from_value(active_card_data).base_id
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
    allowed = {"pyramid", "active_card", "deck", "streak_target", "time_limit_seconds"}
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
    return SolitaireInput(
        pyramid=tuple(SolitaireCard.from_value(card) for card in pyramid_value),
        active_card=None if active_value is None else SolitaireCard.from_value(active_value),
        deck=tuple(SolitaireCard.from_value(card) for card in deck_value),
        streak_target=int(payload.get("streak_target", 0)),
        time_limit_seconds=float(payload.get("time_limit_seconds", 1.5)),
    )


def load_solitaire(path: Path) -> SolitaireInput:
    with path.open("r", encoding="utf-8") as stream:
        payload = json.load(stream)
    if not isinstance(payload, Mapping):
        raise ValueError("Solitaire root must be an object")
    return parse_solitaire_payload(payload)
