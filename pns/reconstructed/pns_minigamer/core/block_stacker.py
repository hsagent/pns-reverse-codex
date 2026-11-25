"""Диагностическая модель восстановленного hexa_sort, без решателя и слияния слоёв."""

from __future__ import annotations

import json
from collections.abc import Mapping
from dataclasses import dataclass
from typing import Any


_REQUIRED_FIELDS = frozenset({"cards", "cells", "score", "waits", "refreshs", "lockScoreCells"})
_MIN_INTEGER = -(1 << 63)
_MAX_INTEGER = (1 << 63) - 1
_MAX_CONTAINER_BYTES = 64 * 1024
_MAX_CONTAINER_NODES = 64
_MAX_CONTAINER_DEPTH = 4
_MAX_EVENT_ITEMS = 32
_MAX_OBJECT_FIELDS = 128
_SNAPSHOT_ERROR = "Invalid Block Stacker snapshot"
_ENVELOPE_ERROR = "Invalid Block Stacker envelope"


class SnapshotValidationError(ValueError):
    """Fixed field identifier only; never retains the invalid field value."""

    def __init__(self, field: str) -> None:
        super().__init__(_SNAPSHOT_ERROR)
        self.field = field


@dataclass(frozen=True, slots=True)
class StackLayer:
    """Один слой; положение в кортеже повторяет JSON, а не обозначает верх стопки."""

    colour: int
    count: int

    def to_dict(self) -> dict[str, int]:
        """Возвращает только два подтверждённых числовых поля слоя."""
        return {"colour": self.colour, "count": self.count}


@dataclass(frozen=True, slots=True)
class StackCard:
    """Неизменяемая карточка с исходным порядком слоёв."""

    card_id: int
    cell_id: int
    layers: tuple[StackLayer, ...]

    def to_dict(self) -> dict[str, Any]:
        """Выдаёт независимый JSON-совместимый DTO без посторонних полей."""
        return {
            "id": self.card_id,
            "cellId": self.cell_id,
            "layers": [layer.to_dict() for layer in self.layers],
        }


@dataclass(frozen=True, slots=True)
class BlockStackerSnapshot:
    """Полный снимок; ни очереди, ни поле не дополняются предыдущим состоянием."""

    cards: tuple[StackCard, ...]
    cells: tuple[int, ...]
    score: int
    waits: tuple[StackCard, ...]
    refreshs: tuple[tuple[StackCard, ...], ...]
    lock_score_cells: tuple[tuple[int, int], ...]
    lock_score_cards: tuple[tuple[int, int], ...] = ()
    score_exact: bool = True

    @property
    def layer_order(self) -> str:
        """Фиксирует подтверждённый порядок DTO: первый слой снизу, последний сверху."""
        return "bottom_to_top"

    @property
    def solver_ready(self) -> bool:
        """Запрещает трактовать диагностический снимок как готовый вход решателя."""
        return False

    def to_dict(self) -> dict[str, Any]:
        """Выдаёт очищенные исходные имена полей и явные диагностические ограничения."""
        return {
            "cards": [card.to_dict() for card in self.cards],
            "cells": list(self.cells),
            "score": self.score,
            "waits": [card.to_dict() for card in self.waits],
            "refreshs": [[card.to_dict() for card in batch] for batch in self.refreshs],
            "lockScoreCells": {str(key): score for key, score in self.lock_score_cells},
            "lockScoreCards": {str(key): score for key, score in self.lock_score_cards},
            "layer_order": self.layer_order,
            "solver_ready": self.solver_ready,
        }


def _integer(value: Any, minimum: int = _MIN_INTEGER, maximum: int = _MAX_INTEGER) -> int:
    """Проверяет строгое целое signed64, не принимая bool и числовые строки."""
    if type(value) is not int or not minimum <= value <= maximum:
        raise ValueError(_SNAPSHOT_ERROR)
    return value


def _cards(value: Any, limit: int, *, on_board: bool = False) -> tuple[StackCard, ...]:
    """Проверяет ограниченный список DTO; уникальность клеток нужна только полю."""
    if not isinstance(value, list) or len(value) > limit:
        raise ValueError(_SNAPSHOT_ERROR)
    result: list[StackCard] = []
    occupied: set[int] = set()
    for raw_card in value:
        if not isinstance(raw_card, Mapping) or not {"id", "cellId", "layers"} <= raw_card.keys():
            raise ValueError(_SNAPSHOT_ERROR)
        card_id = _integer(raw_card["id"])
        cell_id = _integer(raw_card["cellId"], 1 if on_board else 0, 35)
        raw_layers = raw_card["layers"]
        if not isinstance(raw_layers, list) or len(raw_layers) > 64:
            raise ValueError(_SNAPSHOT_ERROR)
        layers: list[StackLayer] = []
        for raw_layer in raw_layers:
            if not isinstance(raw_layer, Mapping) or not {"colour", "count"} <= raw_layer.keys():
                raise ValueError(_SNAPSHOT_ERROR)
            layers.append(StackLayer(_integer(raw_layer["colour"], 0), _integer(raw_layer["count"], 0)))
        if on_board:
            if cell_id in occupied:
                raise ValueError(_SNAPSHOT_ERROR)
            occupied.add(cell_id)
        result.append(StackCard(card_id, cell_id, tuple(layers)))
    return tuple(result)


def _score_map(value: Any, *, cell_keys: bool) -> tuple[tuple[int, int], ...]:
    """Нормализует числовые ключи; cardId не ограничивается диапазоном клеток."""
    if not isinstance(value, Mapping) or len(value) > (35 if cell_keys else _MAX_OBJECT_FIELDS):
        raise ValueError(_SNAPSHOT_ERROR)
    result: dict[int, int] = {}
    for raw_key, raw_score in value.items():
        key = raw_key
        if isinstance(key, str):
            digits = key[1:] if key.startswith("-") else key
            if len(key) > 20 or not digits or not digits.isascii() or not digits.isdecimal():
                raise ValueError(_SNAPSHOT_ERROR)
            key = int(key)
        key = _integer(key, 1 if cell_keys else _MIN_INTEGER, 35 if cell_keys else _MAX_INTEGER)
        if key in result:
            raise ValueError(_SNAPSHOT_ERROR)
        result[key] = _integer(raw_score)
    return tuple(sorted(result.items()))


def normalize_snapshot(value: Mapping[str, Any]) -> BlockStackerSnapshot:
    """Проверяет полный шестипольный контракт и копирует только безопасные поля."""
    if not isinstance(value, Mapping) or not _REQUIRED_FIELDS <= value.keys():
        raise SnapshotValidationError("fields")

    def checked(field: str, action: Any) -> Any:
        try:
            return action()
        except (ValueError, TypeError, UnicodeError, RecursionError):
            raise SnapshotValidationError(field) from None

    cards = checked("cards", lambda: _cards(value["cards"], 35, on_board=True))
    raw_cells = value["cells"]
    if not isinstance(raw_cells, list) or len(raw_cells) > 35:
        raise SnapshotValidationError("cells")
    cells = checked("cells", lambda: tuple(_integer(cell, 1, 35) for cell in raw_cells))
    if len(set(cells)) != len(cells):
        raise SnapshotValidationError("cells")
    raw_refreshs = value["refreshs"]
    if not isinstance(raw_refreshs, list) or len(raw_refreshs) > 32:
        raise SnapshotValidationError("refreshs")
    # Семантика cells не доказана: cards не обязаны быть подмножеством cells.
    return BlockStackerSnapshot(
        cards=cards,
        cells=cells,
        score=checked("score", lambda: _integer(value["score"])),
        waits=checked("waits", lambda: _cards(value["waits"], 16)),
        refreshs=checked("refreshs", lambda: tuple(_cards(batch, 64) for batch in raw_refreshs)),
        lock_score_cells=checked("lock_cells", lambda: _score_map(value["lockScoreCells"], cell_keys=True)),
        lock_score_cards=checked("lock_cards", lambda: _score_map(value.get("lockScoreCards", {}), cell_keys=False)),
    )


def _json_mapping(pairs: list[tuple[str, Any]]) -> dict[str, Any]:
    """Не допускает повторные ключи и чрезмерные объекты внутри JSON-строк."""
    if len(pairs) > _MAX_OBJECT_FIELDS:
        raise ValueError(_ENVELOPE_ERROR)
    result: dict[str, Any] = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(_ENVELOPE_ERROR)
        result[key] = value
    return result


def _snapshot_candidates(envelope: Mapping[str, Any]) -> tuple[Mapping[str, Any], ...]:
    """Обходит только content/result и passDto.miniGameDto, с лимитами 4/64/64 КиБ."""
    if not isinstance(envelope, Mapping):
        raise ValueError(_ENVELOPE_ERROR)
    stack: list[tuple[Any, int, bool]] = [(envelope, 0, False)]
    candidates: list[Mapping[str, Any]] = []
    nodes = 0
    decoded_bytes = 0
    while stack:
        if nodes >= _MAX_CONTAINER_NODES:
            raise ValueError(_ENVELOPE_ERROR)
        current, depth, legacy_wrapper = stack.pop()
        nodes += 1
        if isinstance(current, str):
            if len(current) > _MAX_CONTAINER_BYTES or not current.lstrip().startswith(("{", "[")):
                continue
            try:
                encoded_size = len(current.encode("utf-8"))
            except UnicodeError:
                raise ValueError(_ENVELOPE_ERROR) from None
            if encoded_size > _MAX_CONTAINER_BYTES:
                continue
            decoded_bytes += encoded_size
            if decoded_bytes > _MAX_CONTAINER_BYTES:
                raise ValueError(_ENVELOPE_ERROR)
            try:
                current = json.loads(current, object_pairs_hook=_json_mapping)
            except (ValueError, RecursionError):
                continue
        if isinstance(current, Mapping):
            if not legacy_wrapper and _REQUIRED_FIELDS <= current.keys():
                candidates.append(current)
                # Полный кандидат атомарен: повторно искать его вложенные состояния нельзя.
                continue
            if depth >= _MAX_CONTAINER_DEPTH:
                continue
            allowed = {"miniGameDto"} if legacy_wrapper else {"content", "result", "passDto"}
            children = [(current[key], depth + 1, key == "passDto") for key in current if key in allowed]
            stack.extend(reversed(children))
        elif isinstance(current, list) and not legacy_wrapper and depth < _MAX_CONTAINER_DEPTH:
            if len(current) > _MAX_EVENT_ITEMS:
                raise ValueError(_ENVELOPE_ERROR)
            stack.extend((item, depth + 1, False) for item in reversed(current))
    return tuple(candidates)


def find_snapshot(envelope: Mapping[str, Any]) -> BlockStackerSnapshot | None:
    """Возвращает первый полный снимок; отсутствие ключей не создаёт частичный."""
    candidates = _snapshot_candidates(envelope)
    return normalize_snapshot(candidates[0]) if candidates else None


def cell_position(cell_id: int) -> tuple[int, int]:
    """Переводит подтверждённый cellId 1..35 в координаты пяти семиклеточных колонок."""
    cell_id = _integer(cell_id, 1, 35)
    q = (cell_id - 1) // 7
    return q, (cell_id - 1) % 7 - (q % 2)


def neighbors(cell_id: int) -> tuple[int, ...]:
    """Возвращает отсортированные соседние cellId только внутри подтверждённых 35 клеток."""
    q, r = cell_position(cell_id)
    offsets = (
        ((1, 0), (1, -1), (0, -1), (-1, -1), (-1, 0), (0, 1))
        if q % 2 == 0 else
        ((1, 1), (1, 0), (0, -1), (-1, 0), (-1, 1), (0, 1))
    )
    result: list[int] = []
    for dq, dr in offsets:
        next_q, next_r = q + dq, r + dr
        row = next_r + (next_q % 2)
        if 0 <= next_q < 5 and 0 <= row < 7:
            result.append(next_q * 7 + row + 1)
    return tuple(sorted(result))


def valid_placements(snapshot: BlockStackerSnapshot) -> tuple[int, ...]:
    """Вычитает занятые и заблокированные клетки, не моделируя слияние или счёт."""
    occupied = {card.cell_id for card in snapshot.cards}
    locked = {cell for cell, _ in snapshot.lock_score_cells}
    return tuple(sorted(set(snapshot.cells) - occupied - locked))
