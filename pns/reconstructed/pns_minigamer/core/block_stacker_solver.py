"""Deterministic, source-only Block Stacker placement simulation.

The recovered CardMaster port establishes top-last transfers
(``card_master_merge_logic.pyc.1shot.das:473-793``), the exact single-neighbour
tie-break (lines 1107-1354), and its next-colour tie-break (lines 1397-1579).
The UI removes the whole matching top layer on burn
(``hexa_game.pyc.1shot.das:6698-6799``). Multi-neighbour selection follows
the recovered Windows BCC selector at original offset 0x8130 (E-058),
including its first/third maximum quirk. It is not the connected-component
heuristic from ``hexa_numba_core``. Queue and wave ordering follow native
_pick_perfect_cell at offset0x3ba0. Score-dependent unlocks fail closed by
default; the explicit inert-unlock option only accepts a terminal single
burn followed by one card unlock that cannot schedule any new action.
Recorded paths validate specific cases only; other selector/scheduler
branches remain source-derived rather than live-certified.
"""

from __future__ import annotations

from dataclasses import dataclass
from collections import deque
from typing import TypeAlias

from .block_stacker import BlockStackerSnapshot, StackCard, StackLayer, neighbors
from .block_stacker_score import ScoreConfig, ScoreState, calculate_burn_batch
from .block_stacker_unlocks import apply_score_unlocks


ELIMINATE_COUNT = 10  # card_master_merge_logic.pyc.1shot.das:2527-2532


class InvalidPlacementError(ValueError):
    """The requested waiting-card placement is not legal in this snapshot."""


class UnsupportedSimulationError(ValueError):
    """Recovered source is insufficient to simulate this state exactly."""


@dataclass(frozen=True, slots=True)
class MergeStep:
    from_cell: int
    to_cell: int
    colour: int
    count: int


@dataclass(frozen=True, slots=True)
class BurnStep:
    cell_id: int
    colour: int
    count: int
    group_id: int


StackStep: TypeAlias = MergeStep | BurnStep


@dataclass(frozen=True, slots=True)
class PlacementResult:
    """Immutable outcome; ``freed_*`` fields follow removal-event order."""

    card_id: int
    cell_id: int
    snapshot: BlockStackerSnapshot
    steps: tuple[StackStep, ...]
    score_delta: int | None
    freed_cells: tuple[int, ...]
    freed_cards: tuple[int, ...]

    @property
    def score_exact(self) -> bool:
        """Whether ``snapshot.score`` and ``score_delta`` are authoritative."""
        return self.snapshot.score_exact and self.score_delta is not None


@dataclass(slots=True)
class _CardState:
    card_id: int
    layers: list[StackLayer]


def _participates(
    board: dict[int, _CardState],
    cell_id: int,
    active_cells: set[int],
    locked_cells: set[int],
    locked_cards: set[int],
) -> bool:
    card = board.get(cell_id)
    return bool(
        card
        and card.layers
        and cell_id in active_cells
        and cell_id not in locked_cells
        and card.card_id not in locked_cards
    )


def _matching_neighbours(
    board: dict[int, _CardState],
    cell_id: int,
    colour: int,
    active_cells: set[int],
    locked_cells: set[int],
    locked_cards: set[int],
) -> tuple[int, ...]:
    return tuple(
        adjacent
        for adjacent in neighbors(cell_id)
        if _participates(board, adjacent, active_cells, locked_cells, locked_cards)
        and board[adjacent].layers[-1].colour == colour
    )


def _next_connections(
    board: dict[int, _CardState],
    cell_id: int,
    active_cells: set[int],
    locked_cells: set[int],
    locked_cards: set[int],
) -> tuple[int, ...]:
    card = board[cell_id]
    if len(card.layers) < 2:
        return ()
    return _matching_neighbours(
        board,
        cell_id,
        card.layers[-2].colour,
        active_cells,
        locked_cells,
        locked_cards,
    )


def _select_single_neighbour(
    board: dict[int, _CardState],
    current: int,
    adjacent: int,
    active_cells: set[int],
    locked_cells: set[int],
    locked_cards: set[int],
) -> tuple[int, int]:
    """Return ``(donor, target)`` using the recovered one-neighbour branch."""
    current_card = board[current]
    adjacent_card = board[adjacent]
    current_is_pure = len(current_card.layers) == 1
    adjacent_is_pure = len(adjacent_card.layers) == 1

    if current_is_pure:
        if adjacent_is_pure:
            colour = current_card.layers[-1].colour
            current_links = _matching_neighbours(
                board,
                current,
                colour,
                active_cells,
                locked_cells,
                locked_cards,
            )
            adjacent_links = _matching_neighbours(
                board,
                adjacent,
                colour,
                active_cells,
                locked_cells,
                locked_cards,
            )
            if len(adjacent_links) > len(current_links):
                return current, adjacent
        return adjacent, current

    if adjacent_is_pure:
        return current, adjacent

    current_next = _next_connections(
        board, current, active_cells, locked_cells, locked_cards
    )
    adjacent_next = _next_connections(
        board, adjacent, active_cells, locked_cells, locked_cards
    )
    if len(current_next) > len(adjacent_next):
        donor = current
    elif len(adjacent_next) > len(current_next):
        donor = adjacent
    elif not current_next:
        donor = adjacent
    else:
        current_count = sum(board[cell].layers[-1].count for cell in current_next)
        adjacent_count = sum(board[cell].layers[-1].count for cell in adjacent_next)
        donor = current if current_count > adjacent_count else adjacent
    return donor, adjacent if donor == current else current


def _select_many_neighbours(
    board: dict[int, _CardState],
    current: int,
    adjacent: tuple[int, ...],
    active_cells: set[int],
    locked_cells: set[int],
    locked_cards: set[int],
) -> tuple[int, int]:
    """Source BCC offset0x8130: return donor/target in native input order.

    Native filter negates is_pure (two truth tests and inverted boolean
    singleton selection). The >=3 branch inspects the first three mixed
    neighbours and overwrites max(n0,n1) with max(n0,n2).
    """
    mixed = tuple(cell for cell in adjacent if len(board[cell].layers) > 1)
    if not mixed:
        return adjacent[0], current
    if len(mixed) == 1:
        return mixed[0], current

    def next_cells(cell: int) -> tuple[int, ...]:
        return _next_connections(board, cell, active_cells, locked_cells, locked_cards)

    if len(mixed) == 2:
        first, second = mixed
        a, b = next_cells(first), next_cells(second)
        if len(a) != len(b):
            donor = first if len(a) > len(b) else second
        elif not a:
            donor = first
        else:
            count_a = sum(board[cell].layers[-1].count for cell in a)
            count_b = sum(board[cell].layers[-1].count for cell in b)
            donor = first if count_a > count_b else second
        return donor, current

    first, second, third = mixed[:3]
    counts = tuple(len(next_cells(cell)) for cell in (first, second, third))
    # Deliberately preserve native overwrite, rather than max(counts).
    maximum = max(counts[0], counts[2])
    donor = first if counts[0] == maximum else second if counts[1] == maximum else third
    return donor, current


def simulate_placement(
    snapshot: BlockStackerSnapshot,
    card_id: int,
    cell_id: int,
    *,
    score_config: ScoreConfig | None = None,
    allow_inert_score_unlocks: bool = False,
    recheck_exposed_donors: bool = False,
) -> PlacementResult:
    """Place one waiting card and resolve every source-supported cascade.

    ``score_delta`` is zero when no burn occurs.  It is ``None`` after a burn:
    the six-field snapshot has neither the within-move combo state nor an
    authoritative score configuration. Pass score_config explicitly to use
    the source-derived reference scorer; no live defaults are inferred.
    Without config the returned snapshot retains the input score after burn.
    Burns with score locks require exact starting score and every locked
    threshold strictly above the projected score by default. Explicitly
    allowing inert score unlocks accepts only a terminal single burn and
    at most one newly unlocked card with neither a matching neighbour nor
    a burnable top layer. Cell unlocks, overdue locks and all cases needing
    new merge scheduling remain unsupported.

    The default preserves the recovered native focus/FIFO behavior. The
    explicit live profile ``recheck_exposed_donors`` also queues a surviving
    donor whose exposed top already matches a neighbour when the next focus
    remains on the target. This matches the independent live107 endpoint and
    historical DTO regressions; its animation order is not video-confirmed.

    The waiting-card removal/refill order follows
    ``hexa_solver.pyc.1shot.das:6266-6377,6651-6750``.  Input objects are never
    mutated.
    """
    if isinstance(card_id, bool) or not isinstance(card_id, int):
        raise InvalidPlacementError("card_id must be an integer")
    if isinstance(cell_id, bool) or not isinstance(cell_id, int):
        raise InvalidPlacementError("cell_id must be an integer")
    if score_config is not None and not isinstance(score_config, ScoreConfig):
        raise TypeError("score_config must be ScoreConfig or None")
    if type(allow_inert_score_unlocks) is not bool:
        raise TypeError("allow_inert_score_unlocks must be bool")
    if type(recheck_exposed_donors) is not bool:
        raise TypeError("recheck_exposed_donors must be bool")
    if allow_inert_score_unlocks and any(
        threshold <= snapshot.score
        for _, threshold in snapshot.lock_score_cells + snapshot.lock_score_cards
    ):
        raise UnsupportedSimulationError("inert unlock requires no overdue score locks")

    wait_indexes = tuple(
        index for index, card in enumerate(snapshot.waits) if card.card_id == card_id
    )
    if not wait_indexes:
        raise InvalidPlacementError("card is not in waits")
    if len(wait_indexes) > 1:
        raise UnsupportedSimulationError("duplicate wait card id is ambiguous")
    wait_index = wait_indexes[0]

    active_cells = set(snapshot.cells)
    occupied_cells = {card.cell_id for card in snapshot.cards}
    locked_cells = {locked_cell for locked_cell, _ in snapshot.lock_score_cells}
    if cell_id not in active_cells:
        raise InvalidPlacementError("cell is not active")
    if cell_id in occupied_cells:
        raise InvalidPlacementError("cell is occupied")
    if cell_id in locked_cells:
        raise InvalidPlacementError("cell is locked")

    selected = snapshot.waits[wait_index]
    mechanical_cards = snapshot.cards + (selected,)
    if any(
        not card.layers or any(layer.count == 0 for layer in card.layers)
        for card in mechanical_cards
    ):
        raise UnsupportedSimulationError(
            "empty or zero-count layers cannot be simulated exactly"
        )
    board = {
        card.cell_id: _CardState(card.card_id, list(card.layers))
        for card in snapshot.cards
    }
    board[cell_id] = _CardState(selected.card_id, list(selected.layers))
    card_order = [card.cell_id for card in snapshot.cards]
    card_order.append(cell_id)
    locked_cards = {locked_card for locked_card, _ in snapshot.lock_score_cards}

    steps: list[StackStep] = []
    freed_cells: list[int] = []
    freed_cards: list[int] = []
    check_cells: deque[int] = deque()
    focus = cell_id
    burn_group_id = 0
    had_burn = False
    scoring_state = ScoreState()
    scored_delta = 0

    def remove_empty_card(empty_cell: int) -> None:
        removed = board.pop(empty_cell)
        freed_cells.append(empty_cell)
        freed_cards.append(removed.card_id)

    def matching(cell: int) -> tuple[int, ...]:
        if not _participates(board, cell, active_cells, locked_cells, locked_cards):
            return ()
        return _matching_neighbours(board, cell, board[cell].layers[-1].colour,
                                    active_cells, locked_cells, locked_cards)

    # Native _pick_perfect_cell, source offset0x3ba0: iterative equivalent
    # of its recursive next-focus calls plus FIFO pop(0) rechecks. Duplicate
    # queue entries are intentional; removed cells become inert rechecks.
    while True:
        same_colour = matching(focus)
        if same_colour:
            check_cells.append(focus)
            if len(same_colour) > 1:
                donor_cell, target_cell = _select_many_neighbours(
                    board, focus, same_colour, active_cells, locked_cells, locked_cards
                )
            else:
                donor_cell, target_cell = _select_single_neighbour(
                    board, focus, same_colour[0], active_cells, locked_cells, locked_cards
                )
            donor = board[donor_cell]
            target = board[target_cell]
            donor_layer = donor.layers.pop()
            target_layer = target.layers[-1]
            target.layers[-1] = StackLayer(
                target_layer.colour,
                target_layer.count + donor_layer.count,
            )
            steps.append(
                MergeStep(
                    donor_cell,
                    target_cell,
                    donor_layer.colour,
                    donor_layer.count,
                )
            )
            if not donor.layers:
                remove_empty_card(donor_cell)
            focus = target_cell if matching(target_cell) else donor_cell
            if recheck_exposed_donors and donor_cell != focus and matching(donor_cell):
                check_cells.append(donor_cell)
            check_cells.append(focus)
            continue

        # Source drains all pending rechecks before scanning for burns.
        if check_cells:
            focus = check_cells.popleft()
            continue

        burnable = tuple(
            candidate
            for candidate in sorted(board)
            if _participates(
                board, candidate, active_cells, locked_cells, locked_cards
            )
            and board[candidate].layers[-1].count >= ELIMINATE_COUNT
        )
        if not burnable:
            break
        wave_score = None
        if score_config is not None:
            wave_score = calculate_burn_batch(
                tuple(board[cell].layers[-1].count for cell in burnable),
                score_config, scoring_state,
            )
        thresholds = tuple(value for _, value in
                           snapshot.lock_score_cells + snapshot.lock_score_cards)
        if thresholds and (
            wave_score is None or not snapshot.score_exact
            or (not allow_inert_score_unlocks and any(
                threshold <= snapshot.score + scored_delta + wave_score.total_score
                for threshold in thresholds))
        ):
            raise UnsupportedSimulationError(
                "score-dependent unlock after burn needs omitted score state"
            )
        if wave_score is not None:
            scoring_state = wave_score.state
            scored_delta += wave_score.total_score

        had_burn = True
        burn_group_id += 1
        for burn_cell in burnable:
            card = board[burn_cell]
            layer = card.layers.pop()
            steps.append(
                BurnStep(
                    burn_cell,
                    layer.colour,
                    layer.count,
                    burn_group_id,
                )
            )
            if not card.layers:
                remove_empty_card(burn_cell)

        # The source pops every layer in this wave first, then rechecks
        # only burned cells whose revealed colour has matching neighbours.
        # A solitary deep count>=10 does not independently start a new wave.
        for burn_cell in burnable:
            if matching(burn_cell):
                check_cells.append(burn_cell)
        if not check_cells:
            break
        focus = check_cells.popleft()

    remaining_waits = snapshot.waits[:wait_index] + snapshot.waits[wait_index + 1 :]
    if not remaining_waits and snapshot.refreshs:
        next_waits = snapshot.refreshs[0]
        next_refreshs = snapshot.refreshs[1:]
    else:
        next_waits = remaining_waits
        next_refreshs = snapshot.refreshs

    final_cards = tuple(
        StackCard(board[cell].card_id, cell, tuple(board[cell].layers))
        for cell in card_order
        if cell in board
    )
    result_snapshot = BlockStackerSnapshot(
        cards=final_cards,
        cells=snapshot.cells,
        score=snapshot.score + scored_delta,
        waits=next_waits,
        refreshs=next_refreshs,
        lock_score_cells=snapshot.lock_score_cells,
        lock_score_cards=snapshot.lock_score_cards,
        score_exact=snapshot.score_exact and (not had_burn or score_config is not None),
    )
    if allow_inert_score_unlocks and had_burn and any(
        threshold <= result_snapshot.score
        for _, threshold in snapshot.lock_score_cells + snapshot.lock_score_cards
    ):
        unlocked = apply_score_unlocks(result_snapshot)
        if unlocked.unlocked_cells or len(unlocked.unlocked_cards) > 1:
            raise UnsupportedSimulationError("inert unlock supports one card and no cell unlocks")
        if unlocked.unlocked_cards:
            # update_pending_burns checks unlocks after scoring, then calls
            # process_merging for each newly unlocked layered card (E-075).
            # A terminal burn has no precomputed suffix to replace. A card
            # with no matching neighbour and count<10 schedules no steps.
            # Never generalise this to an unlock that starts a new chain.
            if sum(isinstance(step, BurnStep) for step in steps) != 1 or not isinstance(steps[-1], BurnStep):
                raise UnsupportedSimulationError("inert unlock requires a terminal single burn")
            remaining_locked = {card_id for card_id, _ in unlocked.snapshot.lock_score_cards}
            for recheck in unlocked.card_recheck_cells:
                card = board[recheck]
                if card.layers[-1].count >= ELIMINATE_COUNT or _matching_neighbours(
                    board, recheck, card.layers[-1].colour, active_cells,
                    locked_cells, remaining_locked,
                ):
                    raise UnsupportedSimulationError("score unlock starts a new merge or burn chain")
            result_snapshot = unlocked.snapshot
    return PlacementResult(
        card_id=card_id,
        cell_id=cell_id,
        snapshot=result_snapshot,
        steps=tuple(steps),
        score_delta=None if had_burn and score_config is None else scored_delta,
        freed_cells=tuple(freed_cells),
        freed_cards=tuple(freed_cards),
    )


__all__ = [
    "BurnStep",
    "InvalidPlacementError",
    "MergeStep",
    "PlacementResult",
    "StackStep",
    "UnsupportedSimulationError",
    "simulate_placement",
]
