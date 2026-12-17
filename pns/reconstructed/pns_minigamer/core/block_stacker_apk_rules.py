"""Independent rules profile from the authorized Huawei APK, decoded as data.

APK SHA256 f115ca5b609e13b34121c3b1b7771cca35ae6c2837a5d281b70d6fc1116b7bd0.
MiniCardMasterActData:425-915 precomputes merges, burn waves and unlocks;
it does not use the reconstructed Windows UI's pending-animation scheduler.
The original native profile and its defaults are deliberately unchanged.
This profile is opt-in, source-derived, and does not certify a live version
or a winning route. It supports the snapshot contract's existing 35 cells.
"""
from __future__ import annotations

from collections import deque
from dataclasses import dataclass, replace

from .block_stacker import BlockStackerSnapshot, StackCard, StackLayer
from .block_stacker_score import BurnScore, ScoreConfig, ScoreState, calculate_burn_batch
from .block_stacker_solver import (
    BurnStep, InvalidPlacementError, MergeStep, PlacementResult,
    UnsupportedSimulationError,
)


APK_RULES_ID = 'huawei-apk-f115ca5b609e13b3'
# CardMasterGame defaults and CardMasterSeriesDispel, with Lua __index defaults
# expanded. These are installed-package facts, not the old EXE's fallbacks.
APK_SCORE_CONFIG = ScoreConfig(1, 1, tuple((i, 6 * i) for i in range(1, 7)))

# CardMasterPass (asset-04.lua.txt, 204 rows, __default_values.score = 600).
_RAMP_SCORES = (80, 180, 300, 350, 400, 400, 450, 500, 550)
APK_PASS_SCORES: dict[int, int] = {
    **{
        start + offset: _RAMP_SCORES[offset] if offset < 9 else 600
        for start, count in (
            (1, 16), (21, 15), (36, 15), (51, 15), (66, 15),
            (81, 15), (96, 15), (111, 16), (127, 16), (143, 16), (9601, 20),
        )
        for offset in range(count)
    },
    8601: 30, 8602: 520, 8603: 30, 8604: 520, 8605: 30, 8606: 600,
    8607: 30, 8608: 570, 8609: 30, 8610: 550, 8611: 30, 8612: 620,
    8613: 30, 8614: 500, 8615: 30, 8616: 600, 8617: 30, 8618: 570,
    8619: 30, 8620: 600,
    9621: 620, 9622: 590, 9623: 570, 9624: 550, 9625: 530,
    9626: 600, 9627: 530, 9628: 550, 9629: 500, 9630: 550,
}


def apk_level_goal(pass_id: object) -> int | None:
    """Return the exact CardMasterPass target score for a known integer passId."""
    if type(pass_id) is not int:
        return None
    return APK_PASS_SCORES.get(pass_id)


def calculate_apk_burn_batch(counts: tuple[int, ...], state: ScoreState) -> BurnScore:
    """Preserve APK overflow behavior, including repeated capped bonus waves.

    PickPerfectCell:568-584 and HandleCardEliminateEnd:1029-1049 pay the
    *whole* capped cumulative bonus on every wave above MaxComboTimes.
    The Windows reference scorer instead saturates at zero new bonus.
    """
    if type(counts) is not tuple or any(type(n) is not int or n < 0 for n in counts):
        raise ValueError('Burn counts must be nonnegative integer tuples')
    if not isinstance(state, ScoreState):
        raise TypeError('Expected ScoreState')
    if state.played_combo_times != min(max(0, state.combo_times - 1), 6):
        raise ValueError('Inconsistent APK combo state')
    if not counts:
        return BurnScore(0, 0, 0, 0, state)
    total = state.combo_times + len(counts)
    raw_combo = max(0, total - APK_SCORE_CONFIG.start_combo)
    combo = min(raw_combo, 6)
    bonus = APK_SCORE_CONFIG.cumulative_bonus(combo)
    if raw_combo <= 6:
        bonus -= APK_SCORE_CONFIG.cumulative_bonus(state.played_combo_times)
    return BurnScore(sum(counts), bonus, combo, len(counts), ScoreState(total, combo))


@dataclass(frozen=True, slots=True)
class ApkUnlockEvent:
    after_step_index: int
    score: int
    planning_score: int
    cells: tuple[int, ...]
    card_ids: tuple[int, ...]


@dataclass(frozen=True, slots=True)
class ApkPlacementResult(PlacementResult):
    unlock_events: tuple[ApkUnlockEvent, ...]
    source_steps: tuple[str, ...]
    combo_state: ScoreState
    rules_id: str = APK_RULES_ID


def require_validated_apk_placement(result: ApkPlacementResult) -> None:
    """Keep source-only overflow outside selectable routes and live replay.

    The raw simulator deliberately retains the APK's overflow arithmetic for
    offline analysis. Neither its displayed score nor its separate unlock
    accumulator has independent game validation above the six combo bonuses.
    Check every placement, including future cards, before selecting a route.
    """
    if (result.combo_state.combo_times > APK_SCORE_CONFIG.start_combo + len(APK_SCORE_CONFIG.combo_scores)
            or any(event.score != event.planning_score for event in result.unlock_events)):
        raise UnsupportedSimulationError('APK combo overflow needs independent live validation')


@dataclass(slots=True)
class _Cell:
    cell_id: int
    card_id: int
    layers: list[StackLayer]
    cell_lock: int = 0
    card_lock: int = 0


def _adjacent_ids(cell_id: int) -> tuple[int, ...]:
    # The APK uses arithmetic neighbours (MaxRow=7), then sorts matches.
    # Preserve its arithmetic instead of imposing a different edge geometry.
    left = cell_id - 7 - (1 if (cell_id - 1) // 7 % 2 else 0)
    right = cell_id + 7 - (1 if (cell_id - 1) // 7 % 2 else 0)
    return tuple(sorted((left, left + 1, cell_id + 1, right, right + 1, cell_id - 1)))


def simulate_apk_placement(
    snapshot: BlockStackerSnapshot, card_id: int, cell_id: int,
    *, max_iterations: int = 100_000, saturate_combo: bool = False,
) -> ApkPlacementResult:
    """Place one known wait card using the APK's complete precomputed chain.

    Unlocks are evaluated after an entire burn wave, before processing its
    surviving FIFO rechecks. Several cards/cells can unlock together. A cell
    unlock clears both its cell and card lock, as UnlockTempCellCards does.
    Queued references survive a deep-copy unlock, matching Lua object identity.
    Unhandled >=4 mixed-neighbour branches fail closed, rather than borrowing
    a selector from a different implementation. No game input is performed.
    """
    if type(card_id) is not int or type(cell_id) is not int:
        raise InvalidPlacementError('Card and cell IDs must be integers')
    if type(max_iterations) is not int or not 1 <= max_iterations <= 1_000_000:
        raise ValueError('Invalid iteration bound')
    if not snapshot.score_exact or snapshot.score < 0:
        raise UnsupportedSimulationError('APK rules require exact nonnegative starting score')
    selected = [i for i, card in enumerate(snapshot.waits) if card.card_id == card_id]
    if len(selected) != 1:
        raise InvalidPlacementError('Expected one matching wait card')
    index = selected[0]
    active = set(snapshot.cells)
    occupied = {card.cell_id for card in snapshot.cards}
    cell_locks = dict(snapshot.lock_score_cells)
    card_locks = dict(snapshot.lock_score_cards)
    if cell_id not in active or cell_id in occupied or cell_locks.get(cell_id, 0) > 0:
        raise InvalidPlacementError('Target cell is not available')
    cards = snapshot.cards + (snapshot.waits[index],)
    if (len({card.card_id for card in cards}) != len(cards)
            or any(type(card.card_id) is not int or card.card_id <= 0 or not card.layers
                   or any(type(layer.colour) is not int or type(layer.count) is not int
                          or not 1 <= layer.colour <= 8 or layer.count <= 0
                          for layer in card.layers) for card in cards)
            or any(card.cell_id not in active for card in snapshot.cards)
            or any(threshold <= snapshot.score for threshold in
                   tuple(cell_locks.values()) + tuple(card_locks.values()))):
        raise UnsupportedSimulationError('Unsupported IDs, layers, cells or overdue locks')
    cells = {pos: _Cell(pos, 0, [], cell_locks.get(pos, 0)) for pos in active}
    for card in snapshot.cards:
        cells[card.cell_id] = _Cell(card.cell_id, card.card_id, list(card.layers),
                                   cell_locks.get(card.cell_id, 0), card_locks.get(card.card_id, 0))
    wait = snapshot.waits[index]
    cells[cell_id] = _Cell(cell_id, wait.card_id, list(wait.layers))
    order = [card.cell_id for card in snapshot.cards] + [cell_id]
    checks: deque[_Cell] = deque()
    focus = cells[cell_id]
    steps, source_steps, unlocks = [], [], []
    freed_cells, freed_cards = [], []
    score, planning_score, score_state, wave = snapshot.score, snapshot.score, ScoreState(), 0

    def adjacent(cell: _Cell, *, next_colour: bool = False) -> tuple[_Cell, ...]:
        offset = 2 if next_colour else 1
        if len(cell.layers) < offset:
            return ()
        colour = cell.layers[-offset].colour
        return tuple(cells[pos] for pos in _adjacent_ids(cell.cell_id)
                     if pos in cells and cells[pos].layers and cells[pos].card_id > 0
                     and not cells[pos].cell_lock and not cells[pos].card_lock
                     and cells[pos].layers[-1].colour == colour)

    def preferred_mixed(a: _Cell, b: _Cell) -> _Cell:
        a_links, b_links = adjacent(a, next_colour=True), adjacent(b, next_colour=True)
        if len(a_links) != len(b_links):
            return a if len(a_links) > len(b_links) else b
        if not a_links:
            return a
        a_count = sum(v.layers[-1].count for v in a_links)
        b_count = sum(v.layers[-1].count for v in b_links)
        return a if a_count > b_count else b

    def choose(current: _Cell, links: tuple[_Cell, ...]) -> tuple[_Cell, _Cell]:
        if len(links) == 1:
            other = links[0]
            if len(current.layers) == 1:
                if len(other.layers) == 1 and len(adjacent(other)) > len(adjacent(current)):
                    return current, other
                return other, current
            if len(other.layers) == 1:
                return current, other
            # The single-neighbour zero/zero tie chooses the neighbour.
            a_links, b_links = adjacent(current, next_colour=True), adjacent(other, next_colour=True)
            donor = other if not a_links and not b_links else preferred_mixed(current, other)
            return donor, other if donor is current else current
        mixed = tuple(v for v in links if len(v.layers) > 1)
        if not mixed:
            return links[0], current
        if len(mixed) == 1:
            return mixed[0], current
        if len(mixed) == 2:
            return preferred_mixed(*mixed), current
        if len(mixed) == 3:
            # Lua's chained equality is boolean == number, always false here.
            # The following max assignment compares the first and third only.
            sizes = tuple(len(adjacent(v, next_colour=True)) for v in mixed)
            largest = max(sizes[0], sizes[2])
            return mixed[sizes.index(largest)], current
        raise UnsupportedSimulationError('APK has no selector for >=4 mixed neighbours')

    def record_empty(cell: _Cell) -> None:
        if not cell.layers and cell.cell_id not in freed_cells:
            freed_cells.append(cell.cell_id)
            freed_cards.append(cell.card_id)

    for _ in range(max_iterations):
        links = adjacent(focus)
        if links:
            checks.append(focus)
            donor, target = choose(focus, links)
            # Selection can retain an old reference across an unlock; writes
            # still resolve through the current cells dictionary in the APK.
            donor, target = cells[donor.cell_id], cells[target.cell_id]
            if not donor.layers or not target.layers:
                raise UnsupportedSimulationError('Stale empty reference selected by APK branch')
            layer = donor.layers.pop()
            top = target.layers[-1]
            if layer.colour != top.colour:
                raise UnsupportedSimulationError('Stale reference selected incompatible colours')
            target.layers[-1] = StackLayer(top.colour, top.count + layer.count)
            steps.append(MergeStep(donor.cell_id, target.cell_id, layer.colour, layer.count))
            source_steps.append(f'{donor.cell_id}_{target.cell_id}')
            record_empty(donor)
            focus = target if adjacent(target) else donor
            other = donor if focus is target else target
            if adjacent(other):
                checks.append(other)
            checks.append(focus)
            continue
        if checks:
            focus = checks.popleft()
            continue

        burning = tuple(cells[pos] for pos in sorted(cells)
                        if cells[pos].layers and cells[pos].layers[-1].count >= 10)
        if burning:
            wave += 1
            counts = tuple(v.layers[-1].count for v in burning)
            payment = (
                calculate_burn_batch(counts, APK_SCORE_CONFIG, score_state)
                if saturate_combo else calculate_apk_burn_batch(counts, score_state)
            )
            score += payment.total_score
            planning_score += payment.total_score
            score_state = payment.state
            source_steps.append('#' + '_'.join(str(v.cell_id) for v in burning))
            for cell in burning:
                layer = cell.layers.pop()
                steps.append(BurnStep(cell.cell_id, layer.colour, layer.count, wave))
                record_empty(cell)
            for cell in burning:
                if adjacent(cell):
                    checks.append(cell)

        elif not saturate_combo and score_state.combo_times - APK_SCORE_CONFIG.start_combo > 6:
            # PickPerfectCell computes its overflow bonus even on an empty
            # elimination scan after a recheck. UI scoring only runs for real
            # burn waves. Keep the two accumulators distinct for unlocks.
            planning_score += APK_SCORE_CONFIG.cumulative_bonus(6)

        opening = tuple(cells[pos] for pos in sorted(cells)
                        if (0 < cells[pos].cell_lock <= planning_score
                            or 0 < cells[pos].card_lock <= planning_score))
        if opening:
            unlocked_cards = []
            for old in opening:
                new = replace(old, layers=list(old.layers), cell_lock=0, card_lock=0)
                cells[old.cell_id] = new
                if old.card_lock:
                    unlocked_cards.append(old.card_id)
                cell_locks.pop(old.cell_id, None)
                card_locks.pop(old.card_id, None)
                if new.layers and adjacent(new):
                    checks.append(new)
            ids = tuple(v.cell_id for v in opening)
            source_steps.append('u' + '_'.join(map(str, ids)))
            unlocks.append(ApkUnlockEvent(len(steps) - 1, score, planning_score, ids, tuple(unlocked_cards)))
        if checks:
            focus = checks.popleft()
            continue
        break
    else:
        raise UnsupportedSimulationError('APK placement exceeded iteration bound')

    waits = snapshot.waits[:index] + snapshot.waits[index + 1:]
    previews = snapshot.refreshs
    if not waits and previews:
        waits, previews = previews[0], previews[1:]
    result = replace(snapshot, score=score,
                     cards=tuple(StackCard(cells[pos].card_id, pos, tuple(cells[pos].layers))
                                 for pos in order if cells[pos].layers),
                     waits=waits, refreshs=previews,
                     lock_score_cells=tuple(sorted(cell_locks.items())),
                     lock_score_cards=tuple(sorted(card_locks.items())))
    return ApkPlacementResult(card_id, cell_id, result, tuple(steps), score - snapshot.score,
                              tuple(freed_cells), tuple(freed_cards), tuple(unlocks),
                              tuple(source_steps), score_state)


def simulate_apk_merge_waves(
    snapshot: BlockStackerSnapshot,
    card_id: int,
    cell_id: int,
    merge_waves: tuple[tuple[tuple[int, int], ...], ...],
    *,
    saturate_combo: bool = False,
    burn_at_wave_end: bool = True,
) -> ApkPlacementResult:
    """Replay explicit client ``merges`` waves for live score-checked ACK verification."""
    if type(card_id) is not int or type(cell_id) is not int:
        raise InvalidPlacementError('Card and cell IDs must be integers')
    if not isinstance(merge_waves, tuple) or len(merge_waves) > 64:
        raise ValueError('Invalid merge_waves')
    if not snapshot.score_exact or snapshot.score < 0:
        raise UnsupportedSimulationError('APK rules require exact nonnegative starting score')
    selected = [i for i, card in enumerate(snapshot.waits) if card.card_id == card_id]
    if len(selected) != 1:
        raise InvalidPlacementError('Expected one matching wait card')
    index = selected[0]
    active = set(snapshot.cells)
    occupied = {card.cell_id for card in snapshot.cards}
    cell_locks = dict(snapshot.lock_score_cells)
    card_locks = dict(snapshot.lock_score_cards)
    if cell_id not in active or cell_id in occupied or cell_locks.get(cell_id, 0) > 0:
        raise InvalidPlacementError('Target cell is not available')
    cards = snapshot.cards + (snapshot.waits[index],)
    if (len({card.card_id for card in cards}) != len(cards)
            or any(type(card.card_id) is not int or card.card_id <= 0 or not card.layers
                   or any(type(layer.colour) is not int or type(layer.count) is not int
                          or not 1 <= layer.colour <= 8 or layer.count <= 0
                          for layer in card.layers) for card in cards)
            or any(card.cell_id not in active for card in snapshot.cards)
            or any(threshold <= snapshot.score for threshold in
                   tuple(cell_locks.values()) + tuple(card_locks.values()))):
        raise UnsupportedSimulationError('Unsupported IDs, layers, cells or overdue locks')
    cells = {pos: _Cell(pos, 0, [], cell_locks.get(pos, 0)) for pos in active}
    for card in snapshot.cards:
        cells[card.cell_id] = _Cell(card.cell_id, card.card_id, list(card.layers),
                                   cell_locks.get(card.cell_id, 0), card_locks.get(card.card_id, 0))
    wait = snapshot.waits[index]
    cells[cell_id] = _Cell(cell_id, wait.card_id, list(wait.layers))
    order = [card.cell_id for card in snapshot.cards] + [cell_id]
    steps, source_steps, unlocks = [], [], []
    freed_cells, freed_cards = [], []
    score, planning_score, score_state, wave = snapshot.score, snapshot.score, ScoreState(), 0

    def record_empty(cell: _Cell) -> None:
        if not cell.layers and cell.cell_id not in freed_cells:
            freed_cells.append(cell.cell_id)
            freed_cards.append(cell.card_id)

    effective_waves = merge_waves if merge_waves else ((),)
    total_pairs = 0
    for wave_index, pairs in enumerate(effective_waves):
        if not isinstance(pairs, tuple):
            raise ValueError('Invalid merge wave tuple')
        total_pairs += len(pairs)
        if total_pairs > 256:
            raise ValueError('Too many merge steps')
        for pair in pairs:
            if not isinstance(pair, tuple) or len(pair) != 2:
                raise ValueError('Invalid merge pair')
            donor_id, target_id = pair
            if (type(donor_id) is not int or type(target_id) is not int
                    or donor_id == target_id
                    or donor_id not in cells or target_id not in cells
                    or target_id not in _adjacent_ids(donor_id)):
                raise InvalidPlacementError('Invalid merge cell pair')
            donor, target = cells[donor_id], cells[target_id]
            if (donor.cell_lock or donor.card_lock or target.cell_lock or target.card_lock
                    or not donor.layers or not target.layers or donor.card_id <= 0 or target.card_id <= 0):
                raise InvalidPlacementError('Merge references locked or empty cell')
            layer = donor.layers.pop()
            top = target.layers[-1]
            if layer.colour != top.colour:
                raise InvalidPlacementError('Merge colours do not match')
            target.layers[-1] = StackLayer(top.colour, top.count + layer.count)
            steps.append(MergeStep(donor_id, target_id, layer.colour, layer.count))
            source_steps.append(f'{donor_id}_{target_id}')
            record_empty(donor)

        is_last_wave = wave_index == len(effective_waves) - 1
        if is_last_wave and not burn_at_wave_end:
            continue
        burning = tuple(cells[pos] for pos in sorted(cells)
                        if cells[pos].layers and cells[pos].layers[-1].count >= 10)
        if burning:
            wave += 1
            counts = tuple(v.layers[-1].count for v in burning)
            payment = (
                calculate_burn_batch(counts, APK_SCORE_CONFIG, score_state)
                if saturate_combo else calculate_apk_burn_batch(counts, score_state)
            )
            score += payment.total_score
            planning_score += payment.total_score
            score_state = payment.state
            source_steps.append('#' + '_'.join(str(v.cell_id) for v in burning))
            for cell in burning:
                layer = cell.layers.pop()
                steps.append(BurnStep(cell.cell_id, layer.colour, layer.count, wave))
                record_empty(cell)
        elif not saturate_combo and score_state.combo_times - APK_SCORE_CONFIG.start_combo > 6:
            planning_score += APK_SCORE_CONFIG.cumulative_bonus(6)
        opening = tuple(cells[pos] for pos in sorted(cells)
                        if (0 < cells[pos].cell_lock <= planning_score
                            or 0 < cells[pos].card_lock <= planning_score))
        if opening:
            unlocked_cards = []
            for old in opening:
                new = replace(old, layers=list(old.layers), cell_lock=0, card_lock=0)
                cells[old.cell_id] = new
                if old.card_lock:
                    unlocked_cards.append(old.card_id)
                cell_locks.pop(old.cell_id, None)
                card_locks.pop(old.card_id, None)
            ids = tuple(v.cell_id for v in opening)
            source_steps.append('u' + '_'.join(map(str, ids)))
            unlocks.append(ApkUnlockEvent(len(steps) - 1, score, planning_score, ids, tuple(unlocked_cards)))

    waits = snapshot.waits[:index] + snapshot.waits[index + 1:]
    previews = snapshot.refreshs
    if not waits and previews:
        waits, previews = previews[0], previews[1:]
    result = replace(snapshot, score=score,
                     cards=tuple(StackCard(cells[pos].card_id, pos, tuple(cells[pos].layers))
                                 for pos in order if cells[pos].layers),
                     waits=waits, refreshs=previews,
                     lock_score_cells=tuple(sorted(cell_locks.items())),
                     lock_score_cards=tuple(sorted(card_locks.items())))
    return ApkPlacementResult(card_id, cell_id, result, tuple(steps), score - snapshot.score,
                              tuple(freed_cells), tuple(freed_cards), tuple(unlocks),
                              tuple(source_steps), score_state)
