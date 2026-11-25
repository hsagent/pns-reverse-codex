"""Explicit-config reference scoring recovered from CardMaster BCC.

Source: card_master_score, calculate_burn_batch at source offset 0x12f0
(static PE analysis address 0x1800022f0), plus get_real_combo_score bytecode.
Simulation can opt in explicitly: no live config is inferred. Merge and burn
wave scheduling lives in block_stacker_solver; score-lock interleaving there
remains unsupported. State belongs to one placement's waves, not a whole game.
Unlike the recovered coercing parser, this boundary accepts strict integers.
"""
from __future__ import annotations

from dataclasses import dataclass


def _nonnegative(value: int) -> None:
    if type(value) is not int or value < 0:
        raise ValueError("Expected nonnegative integer")


@dataclass(frozen=True, slots=True)
class ScoreConfig:
    per_card_score: int
    start_combo: int
    combo_scores: tuple[tuple[int, int], ...]

    def __post_init__(self) -> None:
        _nonnegative(self.per_card_score)
        _nonnegative(self.start_combo)
        if type(self.combo_scores) is not tuple:
            raise ValueError("Combo scores must be immutable pairs")
        seen = set()
        for pair in self.combo_scores:
            if type(pair) is not tuple or len(pair) != 2:
                raise ValueError("Invalid combo entry")
            key, score = pair
            _nonnegative(key)
            _nonnegative(score)
            if key == 0 or key in seen:
                raise ValueError("Combo IDs must be positive and unique")
            seen.add(key)

    def cumulative_bonus(self, combo_id: int) -> int:
        return sum(score for key, score in self.combo_scores if key <= combo_id)


@dataclass(frozen=True, slots=True)
class ScoreState:
    combo_times: int = 0
    played_combo_times: int = 0

    def __post_init__(self) -> None:
        _nonnegative(self.combo_times)
        _nonnegative(self.played_combo_times)


@dataclass(frozen=True, slots=True)
class BurnScore:
    base_score: int
    combo_score: int
    real_combo: int
    burns_count: int
    state: ScoreState

    @property
    def total_score(self) -> int:
        return self.base_score + self.combo_score


def calculate_burn_batch(
    counts: tuple[int, ...], config: ScoreConfig, state: ScoreState
) -> BurnScore:
    """Score one scheduled wave; caller resets ScoreState before each move.

    No live configuration is inferred, and zero-length waves do not reset
    accumulated combo. Inputs/state are immutable, including on errors.
    """
    if type(counts) is not tuple:
        raise ValueError("Burn counts must be an immutable tuple")
    for count in counts:
        _nonnegative(count)
    base = sum(counts) * config.per_card_score
    if not counts:
        return BurnScore(base, 0, 0, 0, state)
    times = state.combo_times + len(counts)
    real_combo = min(max(0, times - config.start_combo),
                     max((key for key, _ in config.combo_scores), default=0))
    bonus = 0
    played = state.played_combo_times
    if real_combo > played:
        bonus = max(0, config.cumulative_bonus(real_combo)
                    - config.cumulative_bonus(played))
        played = real_combo
    return BurnScore(base, bonus, real_combo, len(counts), ScoreState(times, played))
