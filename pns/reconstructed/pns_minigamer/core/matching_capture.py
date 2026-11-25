from __future__ import annotations

from collections import Counter
from typing import Any, Mapping, Sequence


def prepare_matching_snapshot(cards: Sequence[Mapping[str, Any]]) -> dict[str, Any]:
    normalized: list[dict[str, int]] = []
    for raw in cards:
        required = {"id", "configId", "type", "x", "y", "pos"}
        if not required <= raw.keys():
            raise ValueError(f"Captured card is missing fields: {sorted(required - raw.keys())}")
        card = {field: int(raw[field]) for field in required}
        normalized.append(card)
    ids = [card["id"] for card in normalized]
    if len(set(ids)) != len(ids):
        raise ValueError("Captured card identifiers must be unique")

    field_cards = [card for card in normalized if card["type"] in (1, 2)]
    buffer_cards = [card for card in normalized if card["type"] == 3]
    unsupported = [card for card in normalized if card["type"] not in (1, 2, 3)]
    if unsupported:
        raise ValueError("Captured snapshot contains unsupported tile types")

    tiles: list[dict[str, Any]] = []
    for card in sorted(field_cards, key=lambda value: value["id"]):
        blockers = sorted(
            other["id"]
            for other in field_cards
            if other["id"] != card["id"]
            and other["pos"] < card["pos"]
            and abs(other["x"] - card["x"]) <= 1
            and abs(other["y"] - card["y"]) <= 1
        )
        tiles.append({**card, "blockers": blockers})

    buffer = [card["configId"] for card in sorted(buffer_cards, key=lambda value: value["id"])]
    unknown_tiles = sum(tile["configId"] == 0 for tile in tiles)
    known_counts = Counter(tile["configId"] for tile in tiles if tile["configId"] > 0)
    known_counts.update(value for value in buffer if value > 0)
    color_balance_complete = all(count % 3 == 0 for count in known_counts.values())
    return {
        "tiles": tiles,
        "buffer": buffer,
        "limits": {"time_limit_seconds": 20.0, "node_limit": 1_000_000},
        "capture_summary": {
            "total_cards": len(normalized),
            "field_tiles": len(field_cards),
            "buffer_tiles": len(buffer_cards),
            "known_tiles": len(field_cards) - unknown_tiles,
            "unknown_tiles": unknown_tiles,
            "solver_ready": unknown_tiles == 0 and color_balance_complete,
            "requires_recapture": unknown_tiles > 0,
        },
    }
