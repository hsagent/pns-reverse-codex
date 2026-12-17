"""Infer only identifiable combo evidence from two supplied full endpoints.

Never guesses a bonus table, executes a move or treats supplied data as an
authenticated capture. A caller must retain the independent source evidence.
Lock crossings are excluded: an unmodelled unlock could change both the
mechanical trace and the number of burns being attributed to the score.
"""
from __future__ import annotations

from dataclasses import dataclass, replace

from .block_stacker import BlockStackerSnapshot
from .block_stacker_checkpoint import compare_checkpoint
from .block_stacker_score import ScoreConfig
from .block_stacker_solver import BurnStep, UnsupportedSimulationError, simulate_placement


@dataclass(frozen=True, slots=True)
class ComboEvidence:
    burns_count: int
    base_score: int
    observed_score_delta: int
    cumulative_bonus: int
    combo_id: int
    status: str
    additional_entry: tuple[int, int] | None
    new_preview_groups: int
    scope: str = 'one_supplied_transition_not_a_global_or_authenticated_profile'


def derive_combo_evidence(
    before: BlockStackerSnapshot, card_id: int, cell_id: int,
    observed: BlockStackerSnapshot, *, known_config: ScoreConfig,
    recheck_exposed_donors: bool = False,
) -> ComboEvidence:
    """Compare all known mechanics before isolating one new bonus entry.

    If several new combo IDs were skipped, only their aggregate contribution
    is identifiable. Return that fact without inventing individual entries.
    Prefix tables are not clamped when deciding whether a burn count is new.
    """
    if not isinstance(known_config, ScoreConfig):
        raise TypeError('An explicit known score prefix is required')
    keys=sorted(key for key,_ in known_config.combo_scores)
    if keys != list(range(1,len(keys)+1)):
        raise ValueError('Evidence inference requires a contiguous known bonus prefix')
    if not before.score_exact or not observed.score_exact or observed.score < before.score:
        raise UnsupportedSimulationError('Score evidence requires exact monotonic endpoints')
    if any(threshold <= observed.score for _,threshold in
           before.lock_score_cells + before.lock_score_cards):
        raise UnsupportedSimulationError('Unlock crossing confounds score-only inference')
    mechanical=simulate_placement(before,card_id,cell_id,
        score_config=ScoreConfig(known_config.per_card_score,known_config.start_combo,()),
        recheck_exposed_donors=recheck_exposed_donors)
    comparison=compare_checkpoint(replace(mechanical.snapshot,score=observed.score),observed)
    if not comparison.matches_known_state:
        raise UnsupportedSimulationError('Full mechanical endpoint does not match score evidence')
    burns=tuple(step for step in mechanical.steps if isinstance(step,BurnStep))
    base=sum(step.count for step in burns)*known_config.per_card_score
    delta=observed.score-before.score
    bonus=delta-base
    if bonus < 0:
        raise UnsupportedSimulationError('Observed score is below the explicit base score')
    combo_id=max(0,len(burns)-known_config.start_combo)
    previous=known_config.cumulative_bonus(len(keys))
    entry=None
    if combo_id <= len(keys):
        if bonus != known_config.cumulative_bonus(combo_id):
            raise UnsupportedSimulationError('Observation contradicts the supplied known score prefix')
        status='known_prefix_confirmed'
    elif bonus < previous:
        raise UnsupportedSimulationError('Observed cumulative bonus contradicts the known prefix')
    elif combo_id == len(keys)+1:
        status='one_additional_entry_identified'
        entry=(combo_id,bonus-previous)
    else:
        status='aggregate_only_missing_intermediate_entries'
    return ComboEvidence(len(burns),base,delta,bonus,combo_id,status,entry,comparison.new_preview_groups)


__all__=['ComboEvidence','derive_combo_evidence']
