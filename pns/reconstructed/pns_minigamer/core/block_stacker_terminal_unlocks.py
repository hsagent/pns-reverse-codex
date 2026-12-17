"""Source-derived terminal unlock chains, isolated from ordinary simulation.

HexaSortGame._check_and_unlock_by_score (BCC offset0x6a050), MergingLogic
update_pending_burns (bytecode offsets3294..4048), and the sequence starter
(BCC offset0x17f30) establish score -> unlock -> process_merging. The starter
replaces the previous pending sequence. This module therefore accepts a
crossing only at the final, sole burn of its current mechanical sequence.
It never splices an unlock into a pending suffix or infers missing bonuses.

Composing an existing-card recheck by lifting and replacing that same card
is mechanical only: real waits/refreshs and continuous within-turn combo
state are preserved separately. No game input, capture or GUI activation.
Active-chain endpoints still require independent live validation.
"""
from __future__ import annotations

from dataclasses import dataclass, replace
from itertools import groupby

from .block_stacker import BlockStackerSnapshot
from .block_stacker_score import ScoreConfig, ScoreState, calculate_burn_batch
from .block_stacker_solver import (
    BurnStep, PlacementResult, StackStep, UnsupportedSimulationError, simulate_placement,
)
from .block_stacker_unlocks import apply_score_unlocks


@dataclass(frozen=True, slots=True)
class ScoreUnlockEvent:
    after_step_index: int
    score: int
    unlocked_cards: tuple[int, ...]
    card_recheck_cells: tuple[int, ...]


@dataclass(frozen=True, slots=True)
class TerminalUnlockResult(PlacementResult):
    unlock_events: tuple[ScoreUnlockEvent, ...]
    mechanical_sequences: int
    combo_state: ScoreState
    model_scope: str = 'source_terminal_single_burn_unlock_chains_not_live_certified'


def _frozen_thresholds(snapshot: BlockStackerSnapshot, config: ScoreConfig) -> BlockStackerSnapshot:
    # Preserve participation locks while planning steps. The temporary bound
    # exceeds every possible tile/bonus contribution in this sequence. These
    # artificial thresholds are never exposed as a predicted game endpoint.
    tiles = sum(layer.count for card in snapshot.cards + snapshot.waits for layer in card.layers)
    bound = snapshot.score + tiles * config.per_card_score + sum(v for _, v in config.combo_scores) + 1
    return replace(snapshot,
        lock_score_cells=tuple((key, bound) for key, _ in snapshot.lock_score_cells),
        lock_score_cards=tuple((key, bound) for key, _ in snapshot.lock_score_cards))


def _recheck_existing(snapshot: BlockStackerSnapshot, cell: int, config: ScoreConfig,
                      recheck_exposed_donors: bool) -> PlacementResult:
    focus = next((card for card in snapshot.cards if card.cell_id == cell), None)
    if focus is None or not focus.layers or cell not in snapshot.cells:
        raise UnsupportedSimulationError('Unlocked-card recheck has no supported active layered focus')
    lifted = replace(snapshot,
        cards=tuple(card for card in snapshot.cards if card.cell_id != cell),
        waits=(replace(focus, cell_id=0),), refreshs=())
    result = simulate_placement(_frozen_thresholds(lifted, config), focus.card_id, cell,
        score_config=config, recheck_exposed_donors=recheck_exposed_donors)
    # update_pending_burns starts the sequence (queuing its first step) and
    # then advances it once more. Merge completion also advances the index.
    # Without a frame/animation model this is endpoint-safe only when no
    # merge follows the first burn of the newly started sequence (M* B*).
    saw_burn = False
    for step in result.steps:
        if isinstance(step, BurnStep):
            saw_burn = True
        elif saw_burn:
            raise UnsupportedSimulationError('Merge after burn in a restarted sequence needs animation interleaving')
    return replace(result, snapshot=replace(result.snapshot,
        waits=snapshot.waits, refreshs=snapshot.refreshs,
        lock_score_cells=snapshot.lock_score_cells, lock_score_cards=snapshot.lock_score_cards))


def simulate_terminal_unlock_placement(
    snapshot: BlockStackerSnapshot, card_id: int, cell_id: int, *,
    score_config: ScoreConfig, max_verified_burns: int,
    recheck_exposed_donors: bool = False,
) -> TerminalUnlockResult:
    """Resolve terminal single-burn unlocks with continuous placement scoring.

    A profile's burn limit applies across all newly started sequences, not
    separately to each sequence. Restarted sequences must have all merges
    before all burns. Multiple simultaneous card unlocks, cell unlocks,
    overdue locks and nonterminal crossings remain explicit errors.
    All intermediate mechanical results are private and input stays immutable.
    """
    if not isinstance(score_config, ScoreConfig):
        raise TypeError('Explicit ScoreConfig is required')
    if type(max_verified_burns) is not int or not 1 <= max_verified_burns <= 64:
        raise ValueError('An explicit verified burn limit from1through64 is required')
    if type(recheck_exposed_donors) is not bool:
        raise TypeError('recheck_exposed_donors must be bool')
    if not snapshot.score_exact:
        raise UnsupportedSimulationError('Terminal unlock chains require an exact starting score')
    if any(threshold <= snapshot.score for _, threshold in
           snapshot.lock_score_cells + snapshot.lock_score_cards):
        raise UnsupportedSimulationError('Terminal unlock chains reject overdue locks')

    mechanical = simulate_placement(_frozen_thresholds(snapshot, score_config), card_id, cell_id,
        score_config=score_config, recheck_exposed_donors=recheck_exposed_donors)
    current = snapshot
    combo = ScoreState()
    total_score = snapshot.score
    total_burns = group_offset = sequences = 0
    steps: list[StackStep] = []
    freed_cells: list[int] = []
    freed_cards: list[int] = []
    unlock_events: list[ScoreUnlockEvent] = []

    while True:
        sequences += 1
        if sequences > len(snapshot.lock_score_cards) + 1:
            raise UnsupportedSimulationError('Terminal unlock chain exceeded its finite lock budget')
        burns = tuple(step for step in mechanical.steps if isinstance(step, BurnStep))
        total_burns += len(burns)
        if total_burns > max_verified_burns:
            raise UnsupportedSimulationError('Turn exceeds the explicitly verified burn score profile')
        crossed = False
        for is_burn, batch in groupby(mechanical.steps, key=lambda step: isinstance(step, BurnStep)):
            if not is_burn:
                continue
            # Different source waves can be adjacent when a solitary newly
            # exposed top is not rechecked. Keep their group IDs distinct.
            for _, group in groupby(batch, key=lambda step: step.group_id):
                scored = calculate_burn_batch(tuple(step.count for step in group), score_config, combo)
                combo = scored.state
                total_score += scored.total_score
                crossed |= any(threshold <= total_score for _, threshold in
                               current.lock_score_cells + current.lock_score_cards)
        if crossed and (len(burns) != 1 or not isinstance(mechanical.steps[-1], BurnStep)):
            raise UnsupportedSimulationError('Unlock crossing is not the final sole burn of its sequence')

        for step in mechanical.steps:
            steps.append(replace(step, group_id=step.group_id + group_offset)
                         if isinstance(step, BurnStep) else step)
        group_offset += max((step.group_id for step in burns), default=0)
        freed_cells.extend(mechanical.freed_cells)
        freed_cards.extend(mechanical.freed_cards)
        current = replace(mechanical.snapshot, score=total_score,
            lock_score_cells=current.lock_score_cells, lock_score_cards=current.lock_score_cards,
            score_exact=True)
        if not crossed:
            break
        unlocked = apply_score_unlocks(current)
        if unlocked.unlocked_cells:
            raise UnsupportedSimulationError('Terminal unlock chains do not infer cell activation')
        if len(unlocked.unlocked_cards) > 1:
            raise UnsupportedSimulationError('Simultaneous card unlock sequence replacement remains unsupported')
        current = unlocked.snapshot
        unlock_events.append(ScoreUnlockEvent(len(steps)-1, total_score,
            unlocked.unlocked_cards, unlocked.card_recheck_cells))
        if not unlocked.card_recheck_cells:
            break
        mechanical = _recheck_existing(current, unlocked.card_recheck_cells[0],
                                       score_config, recheck_exposed_donors)

    return TerminalUnlockResult(card_id, cell_id, current, tuple(steps),
        total_score-snapshot.score, tuple(freed_cells), tuple(freed_cards),
        tuple(unlock_events), sequences, combo)


__all__ = ['ScoreUnlockEvent', 'TerminalUnlockResult', 'simulate_terminal_unlock_placement']
