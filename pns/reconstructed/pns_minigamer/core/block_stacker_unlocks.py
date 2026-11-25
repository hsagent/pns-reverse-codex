"""Source-derived score-lock transition, separate from merge scheduling.

HexaSortGame._check_and_unlock_by_score, BCC source offset 0x6a050
(static analysis address 0x18006b050). The caller supplies a snapshot whose
score has already been updated. This function neither scores nor merges.
simulate_placement only opts in for a terminal single burn whose one newly
unlocked card cannot schedule another action. The UI can enqueue new merge
chains while an earlier precomputed chain is still pending; that interleaving
still needs separate recovery and validation.
"""
from __future__ import annotations

from dataclasses import dataclass, replace

from .block_stacker import BlockStackerSnapshot


@dataclass(frozen=True, slots=True)
class UnlockResult:
    snapshot: BlockStackerSnapshot
    unlocked_cells: tuple[int, ...]
    unlocked_cards: tuple[int, ...]
    card_recheck_cells: tuple[int, ...]


def apply_score_unlocks(snapshot: BlockStackerSnapshot) -> UnlockResult:
    """Remove satisfied locks and return the source's card recheck order.

    Threshold comparison is inclusive. Cell locks use cell IDs; card locks
    use card IDs and are removed even when the card is absent. Only existing
    cards produce rechecks. Preserve lock-map iteration order, and do not
    invent active cells, alter layers, or perform automatic merges.
    """
    if not snapshot.score_exact:
        raise ValueError("Score unlocks require an exact starting score")
    unlocked_cells = tuple(cell for cell, threshold in snapshot.lock_score_cells
                           if snapshot.score >= threshold)
    unlocked_cards = tuple(card for card, threshold in snapshot.lock_score_cards
                           if snapshot.score >= threshold)
    rechecks = tuple(next(card.cell_id for card in snapshot.cards if card.card_id == card_id)
                     for card_id in unlocked_cards
                     if any(card.card_id == card_id for card in snapshot.cards))
    result = replace(
        snapshot,
        lock_score_cells=tuple(pair for pair in snapshot.lock_score_cells
                               if pair[0] not in unlocked_cells),
        lock_score_cards=tuple(pair for pair in snapshot.lock_score_cards
                               if pair[0] not in unlocked_cards),
    )
    return UnlockResult(result, unlocked_cells, unlocked_cards, rechecks)


__all__ = ["UnlockResult", "apply_score_unlocks"]
