"""Compare a predicted checkpoint with a complete sanitized server snapshot.

Server DTO ordering can change across reentry. Ignore board/wait/active-cell
ordering but preserve every layer, duplicate and the order of future groups.
Extra future groups extend the known horizon; they are not a model prediction.
This check does not infer moves, a round ID, or whether a capture is current.
"""
from __future__ import annotations

from dataclasses import dataclass

from .block_stacker import BlockStackerSnapshot, StackCard


@dataclass(frozen=True, slots=True)
class CheckpointComparison:
    mismatched_fields: tuple[str, ...]
    reordered_fields: tuple[str, ...]
    new_preview_groups: int

    @property
    def matches_known_state(self) -> bool:
        return not self.mismatched_fields


def _cards(cards: tuple[StackCard, ...]) -> tuple:
    # Keep multiplicity: a dict keyed only by ID would hide duplicate cards.
    return tuple(sorted((card.card_id, card.cell_id,
                         tuple((layer.colour, layer.count) for layer in card.layers))
                        for card in cards))


def compare_checkpoint(
    expected: BlockStackerSnapshot, observed: BlockStackerSnapshot,
) -> CheckpointComparison:
    """Compare all known fields without modifying or combining the snapshots.

    Requires exact scores on both sides to declare a match. A shortened
    preview, a changed known group, or any material change is a mismatch.
    Report extended previews separately and compare their common prefix.
    A match is evidence for this endpoint, not certification of future moves.
    """
    mismatches, reorders = [], []

    def check(field: str, a, b, canonical) -> None:
        if canonical(a) != canonical(b):
            mismatches.append(field)
        elif a != b:
            reorders.append(field)

    check('cards', expected.cards, observed.cards, _cards)
    check('waits', expected.waits, observed.waits, _cards)
    check('cells', expected.cells, observed.cells, sorted)
    check('lockScoreCells', expected.lock_score_cells, observed.lock_score_cells, sorted)
    check('lockScoreCards', expected.lock_score_cards, observed.lock_score_cards, sorted)
    if expected.score != observed.score:
        mismatches.append('score')
    if not expected.score_exact or not observed.score_exact:
        mismatches.append('score_exact')
    for index, (a, b) in enumerate(zip(expected.refreshs, observed.refreshs)):
        check(f'refreshs[{index}]', a, b, _cards)
    if len(observed.refreshs) < len(expected.refreshs):
        mismatches.append('refreshs.length')
    return CheckpointComparison(tuple(mismatches), tuple(reorders),
                                max(0, len(observed.refreshs) - len(expected.refreshs)))


__all__ = ['CheckpointComparison', 'compare_checkpoint']
