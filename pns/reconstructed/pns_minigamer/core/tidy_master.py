from __future__ import annotations

from dataclasses import dataclass, replace
import heapq
import json
from pathlib import Path
import time
from typing import Any, Callable, Mapping, Sequence

from .tidy_master_layouts import (
    ClientLayout,
    infer_sort_type_from_raw,
    resolve_client_layout,
)


DEFAULT_TEMP_CAPACITY = 15
DEFAULT_TIME_LIMIT_SECONDS = 2.0
DEFAULT_MAX_EXPANSIONS = 25_000
DEFAULT_BEAM_WIDTH = 250
DEFAULT_MAX_DEPTH = 250

# Authoritative palettes for Puzzles & Survival (MiniTidyMasterActMainWin / themeId=1,
# used by MiniGameCenter passId 9901..9915 and standard passId 1..999),
# Puzzles & Conquest, and seasonal PNS Theme 2 (MiniTidyMasterActMainWin2 / actId=2, passId 2001..2999).
BOOK_COLORS_PNS: dict[int, str] = {
    1: "#ee574f",
    2: "#ef8a2f",
    3: "#efbd45",
    4: "#36cf70",
    5: "#25b8c8",
    6: "#5578e8",
    7: "#5e248b",
    8: "#d94d88",
    9: "#334cbd",
    10: "#8fbd43",
    11: "#a23bd0",
    12: "#975b35",
    13: "#687984",
}

BOOK_COLORS_PNC: dict[int, str] = {
    1: "#ee574f",
    2: "#ef8a2f",
    3: "#efbd45",
    4: "#36cf70",
    5: "#25b8c8",
    6: "#5578e8",
    7: "#5e248b",
    8: "#d94d88",
    9: "#334cbd",
    10: "#8fbd43",
    11: "#a23bd0",
    12: "#975b35",
    13: "#687984",
}

BOOK_COLORS_PNS_THEME2: dict[int, str] = {
    1: "#ef8a2f",
    2: "#ee574f",
    3: "#efbd45",
    4: "#5578e8",
    5: "#36cf70",
    6: "#a54cdb",
    7: "#25b8c8",
    8: "#d94d88",
    9: "#334cbd",
    10: "#8fbd43",
    11: "#a23bd0",
    12: "#975b35",
    13: "#687984",
}

BOOK_COLOR_NAMES_PNS: dict[int, str] = {
    1: "красный",
    2: "оранжевый",
    3: "жёлтый",
    4: "зелёный",
    5: "бирюзовый",
    6: "синий",
    7: "фиолетовый",
    8: "розовый",
    9: "индиго",
    10: "лаймовый",
    11: "пурпурный",
    12: "коричневый",
    13: "серый",
}

BOOK_COLOR_NAMES_PNC: dict[int, str] = dict(BOOK_COLOR_NAMES_PNS)

BOOK_COLOR_NAMES_PNS_THEME2: dict[int, str] = {
    1: "оранжевый",
    2: "красный",
    3: "жёлтый",
    4: "синий",
    5: "зелёный",
    6: "фиолетовый",
    7: "бирюзовый",
    8: "розовый",
    9: "индиго",
    10: "лаймовый",
    11: "пурпурный",
    12: "коричневый",
    13: "серый",
}


def palette_for_title(title_id: str | None = "puzzles_survival") -> dict[int, str]:
    if title_id == "pns_theme2":
        return BOOK_COLORS_PNS_THEME2
    if title_id == "puzzles_conquest":
        return BOOK_COLORS_PNC
    return BOOK_COLORS_PNS


def color_hex(color: int, title_id: str | None = "puzzles_survival") -> str:
    palette = palette_for_title(title_id)
    return palette.get(int(color), "#687984")


def color_label(color: int, title_id: str | None = "puzzles_survival") -> str:
    if title_id == "pns_theme2":
        names = BOOK_COLOR_NAMES_PNS_THEME2
    elif title_id == "puzzles_conquest":
        names = BOOK_COLOR_NAMES_PNC
    else:
        names = BOOK_COLOR_NAMES_PNS
    name = names.get(int(color))
    if name:
        return f"{name} (#{color})"
    return f"цвет #{color}"


class IllegalTidyMoveError(ValueError):
    """Raised when a click or booster move violates APK Tidy Master rules."""


@dataclass(frozen=True, slots=True)
class TidyStack:
    """Book stack in selectionZone.

    `books[0]` is the TOP clickable book (matching wire `cardDtoList[0]`).
    """

    box_num: int
    books: tuple[int, ...]

    def __post_init__(self) -> None:
        if type(self.box_num) is not int or self.box_num <= 0:
            raise ValueError(f"box_num must be a positive int, got {self.box_num!r}")
        for color in self.books:
            if type(color) is not int or color <= 0:
                raise ValueError(f"book color must be a positive int, got {color!r}")

    @property
    def is_empty(self) -> bool:
        return not self.books

    @property
    def top_color(self) -> int | None:
        return self.books[0] if self.books else None

    @property
    def top_run_length(self) -> int:
        if not self.books:
            return 0
        first = self.books[0]
        count = 1
        for color in self.books[1:]:
            if color != first:
                break
            count += 1
        return count

    def to_dict(self) -> dict[str, Any]:
        return {
            "num": self.box_num,
            "books": list(self.books),
        }


@dataclass(frozen=True, slots=True)
class TidyCartSection:
    """Single color compartment inside shelfZone / nextShelfZone."""

    color: int
    capacity: int
    count: int = 0
    locked: bool = False

    def __post_init__(self) -> None:
        if type(self.color) is not int or self.color < 0:
            raise ValueError(f"section color must be >= 0, got {self.color!r}")
        if type(self.capacity) is not int or self.capacity <= 0:
            raise ValueError(f"section capacity must be > 0, got {self.capacity!r}")
        if type(self.count) is not int or not (0 <= self.count <= self.capacity):
            raise ValueError(
                f"section count {self.count!r} out of range 0..{self.capacity}"
            )

    @property
    def free_slots(self) -> int:
        return self.capacity - self.count

    @property
    def unlocked_free_slots(self) -> int:
        return 0 if self.locked else self.free_slots

    @property
    def is_full(self) -> bool:
        return self.count >= self.capacity

    def to_dict(self) -> dict[str, Any]:
        return {
            "color": self.color,
            "capacity": self.capacity,
            "count": self.count,
            "locked": self.locked,
        }


@dataclass(frozen=True, slots=True)
class TidyCart:
    """Book trolley with 1..3 color sections."""

    sections: tuple[TidyCartSection, ...]

    @property
    def is_empty_spec(self) -> bool:
        return not self.sections

    @property
    def is_complete(self) -> bool:
        return bool(self.sections) and all(sec.is_full for sec in self.sections)

    @property
    def total_capacity(self) -> int:
        return sum(sec.capacity for sec in self.sections)

    @property
    def total_count(self) -> int:
        return sum(sec.count for sec in self.sections)

    @property
    def remaining_slots(self) -> int:
        return sum(sec.free_slots for sec in self.sections)

    def unlocked_free_for_color(self, color: int) -> int:
        return sum(
            sec.unlocked_free_slots
            for sec in self.sections
            if not sec.locked and sec.color == color
        )

    def with_auto_unlocks(self) -> TidyCart:
        if len(self.sections) <= 1:
            return self
        updated = list(self.sections)
        changed = False
        for idx in range(1, len(updated)):
            sec = updated[idx]
            if sec.locked and all(prev.is_full for prev in updated[:idx]):
                updated[idx] = replace(sec, locked=False)
                changed = True
        return TidyCart(tuple(updated)) if changed else self

    def add_books(self, color: int, amount: int) -> tuple[TidyCart, int]:
        """Adds up to `amount` books of `color` into unlocked sections left-to-right."""
        if amount <= 0:
            return self, 0
        remaining = amount
        updated: list[TidyCartSection] = []
        for sec in self.sections:
            if remaining > 0 and not sec.locked and sec.color == color and sec.free_slots > 0:
                take = min(remaining, sec.free_slots)
                updated.append(replace(sec, count=sec.count + take))
                remaining -= take
            else:
                updated.append(sec)
        placed = amount - remaining
        if placed == 0:
            return self, 0
        return TidyCart(tuple(updated)), placed

    def to_dict(self) -> list[dict[str, Any]]:
        return [sec.to_dict() for sec in self.sections]


@dataclass(frozen=True, slots=True)
class TidyClickDistribution:
    box_num: int
    color: int
    run_length: int
    direct_to_cart: int
    to_temp_shelf: int


@dataclass(frozen=True, slots=True)
class TidyMove:
    kind: str  # "click" | "skip" | "magnet"
    box_num: int | None = None
    color: int | None = None
    count: int = 0
    direct_to_cart: int = 0
    to_temp_shelf: int = 0

    def to_dict(self) -> dict[str, Any]:
        return {
            "kind": self.kind,
            "box_num": self.box_num,
            "color": self.color,
            "count": self.count,
            "direct_to_cart": self.direct_to_cart,
            "to_temp_shelf": self.to_temp_shelf,
        }


def insert_temp_books_grouped(temp_shelf: Sequence[int], color: int, count: int) -> tuple[int, ...]:
    """Inserts `count` books of `color` right after the last matching color in `temp_shelf`."""
    if count <= 0:
        return tuple(temp_shelf)
    items = list(temp_shelf)
    last_idx = -1
    for idx, existing in enumerate(items):
        if existing == color:
            last_idx = idx
    addition = [color] * count
    if last_idx >= 0:
        items[last_idx + 1 : last_idx + 1] = addition
    else:
        items.extend(addition)
    return tuple(items)


@dataclass(frozen=True, slots=True)
class TidyBoardState:
    stacks: tuple[TidyStack, ...]
    temp_shelf: tuple[int, ...] = ()
    temp_capacity: int = DEFAULT_TEMP_CAPACITY
    carts: tuple[TidyCart, ...] = ()
    active_cart_index: int | None = 0
    pass_id: int | None = None
    sort_type: int | None = None
    layout_id: int | None = None

    def __post_init__(self) -> None:
        if self.temp_capacity <= 0:
            raise ValueError(f"temp_capacity must be > 0, got {self.temp_capacity!r}")
        if len(self.temp_shelf) > self.temp_capacity:
            raise ValueError(
                f"temp_shelf size {len(self.temp_shelf)} exceeds capacity {self.temp_capacity}"
            )
        if not self.carts:
            object.__setattr__(self, "active_cart_index", None)
        elif self.active_cart_index is not None and not (0 <= self.active_cart_index < len(self.carts)):
            object.__setattr__(self, "active_cart_index", None)

    @property
    def active_cart(self) -> TidyCart | None:
        if self.active_cart_index is None or not (0 <= self.active_cart_index < len(self.carts)):
            return None
        return self.carts[self.active_cart_index]

    @property
    def next_cart(self) -> TidyCart | None:
        if self.active_cart_index is None:
            return None
        nxt = self.active_cart_index + 1
        if 0 <= nxt < len(self.carts):
            return self.carts[nxt]
        return None

    @property
    def temp_free_slots(self) -> int:
        return max(0, self.temp_capacity - len(self.temp_shelf))

    @property
    def remaining_stack_books(self) -> int:
        return sum(len(s.books) for s in self.stacks)

    @property
    def total_remaining_books(self) -> int:
        return self.remaining_stack_books + len(self.temp_shelf)

    @property
    def remaining_known_cart_slots(self) -> int:
        if self.active_cart_index is None:
            return 0
        return sum(cart.remaining_slots for cart in self.carts[self.active_cart_index :])

    @property
    def has_unknown_future_carts(self) -> bool:
        return self.total_remaining_books > self.remaining_known_cart_slots

    @property
    def empty_stack_count(self) -> int:
        return sum(1 for s in self.stacks if s.is_empty)

    @property
    def is_solved(self) -> bool:
        return self.remaining_stack_books == 0 and not self.temp_shelf and self.active_cart is None

    @property
    def is_phase_complete(self) -> bool:
        return self.is_solved or self.active_cart is None

    def stack_by_num(self, box_num: int) -> TidyStack | None:
        for stack in self.stacks:
            if stack.box_num == box_num:
                return stack
        return None

    def resolve_layout(self) -> ClientLayout:
        return resolve_client_layout(
            [s.box_num for s in self.stacks],
            pass_id=self.pass_id,
            sort_type=self.sort_type,
            layout_id=self.layout_id,
        )

    def canonical_key(self) -> tuple[Any, ...]:
        rem_carts = (
            ()
            if self.active_cart_index is None
            else tuple(
                tuple((sec.color, sec.capacity, sec.count, sec.locked) for sec in cart.sections)
                for cart in self.carts[self.active_cart_index :]
            )
        )
        return (
            tuple((s.box_num, s.books) for s in self.stacks),
            self.temp_shelf,
            rem_carts,
        )

    def click_distribution(self, box_num: int) -> TidyClickDistribution | None:
        stack = self.stack_by_num(box_num)
        if stack is None or stack.is_empty:
            return None
        color = stack.top_color
        assert color is not None
        run_len = stack.top_run_length
        cart = self.active_cart
        cart_free = cart.unlocked_free_for_color(color) if cart is not None else 0
        if cart_free + self.temp_free_slots < run_len:
            return None
        direct = min(run_len, cart_free)
        overflow = run_len - direct
        return TidyClickDistribution(
            box_num=box_num,
            color=color,
            run_length=run_len,
            direct_to_cart=direct,
            to_temp_shelf=overflow,
        )

    def legal_moves(self, *, include_boosters: bool = False) -> tuple[TidyMove, ...]:
        if self.active_cart is None:
            return ()
        moves: list[TidyMove] = []
        for stack in self.stacks:
            if stack.is_empty:
                continue
            dist = self.click_distribution(stack.box_num)
            if dist is not None:
                moves.append(
                    TidyMove(
                        kind="click",
                        box_num=dist.box_num,
                        color=dist.color,
                        count=dist.run_length,
                        direct_to_cart=dist.direct_to_cart,
                        to_temp_shelf=dist.to_temp_shelf,
                    )
                )
        if include_boosters and self.next_cart is not None:
            moves.append(TidyMove(kind="skip"))
        return tuple(moves)

    def is_deadlocked(self) -> bool:
        return not self.is_phase_complete and len(self.legal_moves(include_boosters=False)) == 0

    def settle(self) -> TidyBoardState:
        """Applies automatic section unlocks, temp_shelf drains, and cart advances."""
        if self.active_cart_index is None or not self.carts:
            return self
        carts_list = list(self.carts)
        idx: int | None = self.active_cart_index
        temp = list(self.temp_shelf)

        while idx is not None and idx < len(carts_list):
            cart = carts_list[idx].with_auto_unlocks()
            # Drain matching books from temp shelf into unlocked sections
            while True:
                drained_any = False
                new_temp: list[int] = []
                for book_color in temp:
                    if cart.unlocked_free_for_color(book_color) > 0:
                        cart, _ = cart.add_books(book_color, 1)
                        drained_any = True
                    else:
                        new_temp.append(book_color)
                temp = new_temp
                unlocked_cart = cart.with_auto_unlocks()
                if not drained_any and unlocked_cart == cart:
                    cart = unlocked_cart
                    break
                cart = unlocked_cart

            carts_list[idx] = cart
            if cart.is_complete:
                nxt = idx + 1
                idx = nxt if nxt < len(carts_list) else None
            else:
                break

        return replace(
            self,
            temp_shelf=tuple(temp),
            carts=tuple(carts_list),
            active_cart_index=idx,
        )

    def apply_move(self, move: TidyMove | int) -> TidyBoardState:
        if type(move) is int:
            dist = self.click_distribution(move)
            if dist is None:
                raise IllegalTidyMoveError(f"Box #{move} cannot be clicked in current state")
            actual_move = TidyMove(
                kind="click",
                box_num=dist.box_num,
                color=dist.color,
                count=dist.run_length,
                direct_to_cart=dist.direct_to_cart,
                to_temp_shelf=dist.to_temp_shelf,
            )
        else:
            actual_move = move

        if actual_move.kind == "click":
            if actual_move.box_num is None:
                raise IllegalTidyMoveError("click move requires box_num")
            dist = self.click_distribution(actual_move.box_num)
            if dist is None:
                raise IllegalTidyMoveError(
                    f"Illegal click on box #{actual_move.box_num}: insufficient space"
                )
            if self.active_cart_index is None:
                raise IllegalTidyMoveError("No active cart available")

            new_stacks: list[TidyStack] = []
            for stack in self.stacks:
                if stack.box_num == dist.box_num:
                    new_stacks.append(TidyStack(stack.box_num, stack.books[dist.run_length :]))
                else:
                    new_stacks.append(stack)

            carts_list = list(self.carts)
            active = carts_list[self.active_cart_index]
            if dist.direct_to_cart > 0:
                active, placed = active.add_books(dist.color, dist.direct_to_cart)
                if placed != dist.direct_to_cart:
                    raise IllegalTidyMoveError("Cart placement mismatch")
                carts_list[self.active_cart_index] = active

            new_temp = insert_temp_books_grouped(self.temp_shelf, dist.color, dist.to_temp_shelf)
            intermediate = replace(
                self,
                stacks=tuple(new_stacks),
                temp_shelf=new_temp,
                carts=tuple(carts_list),
            )
            return intermediate.settle()

        if actual_move.kind == "skip":
            if self.active_cart_index is None or self.next_cart is None:
                raise IllegalTidyMoveError("Cannot skip: next cart is unavailable")
            carts_list = list(self.carts)
            i = self.active_cart_index
            carts_list[i], carts_list[i + 1] = carts_list[i + 1], carts_list[i]
            return replace(self, carts=tuple(carts_list)).settle()

        raise IllegalTidyMoveError(f"Unsupported move kind: {actual_move.kind!r}")

    def to_solver_payload(self, *, time_limit_seconds: float = DEFAULT_TIME_LIMIT_SECONDS) -> dict[str, Any]:
        payload: dict[str, Any] = {
            "temp_capacity": self.temp_capacity,
            "temp_shelf": list(self.temp_shelf),
            "shelf_zone": [] if self.active_cart is None else self.active_cart.to_dict(),
            "next_shelf_zone": [] if self.next_cart is None else self.next_cart.to_dict(),
            "selection_zone": [s.to_dict() for s in self.stacks],
            "time_limit_seconds": time_limit_seconds,
        }
        if self.pass_id is not None:
            payload["pass_id"] = self.pass_id
        if self.sort_type is not None:
            payload["sort_type"] = self.sort_type
        if self.layout_id is not None:
            payload["layout_id"] = self.layout_id
        return payload


@dataclass(frozen=True, slots=True)
class TidySearchLimits:
    max_expansions: int = DEFAULT_MAX_EXPANSIONS
    max_seconds: float = DEFAULT_TIME_LIMIT_SECONDS
    beam_width: int = DEFAULT_BEAM_WIDTH
    max_depth: int = DEFAULT_MAX_DEPTH


@dataclass(frozen=True, slots=True)
class TidyMasterPlanResult:
    solved: bool
    phase_complete: bool
    moves: tuple[TidyMove, ...]
    final_state: TidyBoardState
    expansions: int
    elapsed_seconds: float
    termination: str  # "solved" | "horizon_cleared" | "partial_progress" | "deadlock" | "cancelled"
    optimal: bool
    peak_temporary: int = 0
    delivered_to_carts: int = 0
    removed_source_books: int = 0
    remaining_source_books: int = 0
    empty_stacks: int = 0
    no_moves_left: bool = False

    @property
    def first_move(self) -> TidyMove | None:
        return self.moves[0] if self.moves else None

    @property
    def box_sequence(self) -> tuple[int, ...]:
        return tuple(m.box_num for m in self.moves if m.box_num is not None)


def _heuristic(state: TidyBoardState, *, full_queue: bool = True) -> int:
    stack_books = state.remaining_stack_books
    active = state.active_cart
    if active is None:
        return stack_books + len(state.temp_shelf)
    if full_queue and state.active_cart_index is not None:
        cart_slots = sum(
            sec.free_slots
            for cart in state.carts[state.active_cart_index :]
            for sec in cart.sections
        )
    else:
        cart_slots = sum(sec.free_slots for sec in active.sections)
    return cart_slots * 100 + len(state.temp_shelf) * 3 + stack_books


def _move_priority_key(state: TidyBoardState, move: TidyMove, next_state: TidyBoardState) -> tuple[int, ...]:
    """Lower tuple is explored first when expanding children."""
    completed_carts = (
        len(next_state.carts)
        if next_state.active_cart_index is None
        else next_state.active_cart_index
    )
    prev_completed = (
        len(state.carts) if state.active_cart_index is None else state.active_cart_index
    )
    cart_advanced = 1 if completed_carts > prev_completed else 0
    next_cart_colors: set[int] = set()
    if state.next_cart is not None:
        next_cart_colors = {sec.color for sec in state.next_cart.sections if sec.color > 0}
    matches_next_cart = 1 if (move.color in next_cart_colors) else 0
    emptied_stack = 1 if next_state.empty_stack_count > state.empty_stack_count else 0
    return (
        -cart_advanced,
        -move.direct_to_cart,
        move.to_temp_shelf,
        len(next_state.temp_shelf),
        -matches_next_cart,
        -emptied_stack,
        move.box_num or 999,
    )


def _progress_score(start: TidyBoardState, state: TidyBoardState, depth: int) -> tuple[int, ...]:
    """Higher tuple means strictly better partial progress when full horizon isn't cleared."""
    completed_carts = (
        len(state.carts) if state.active_cart_index is None else state.active_cart_index
    )
    delivered = (start.remaining_known_cart_slots - state.remaining_known_cart_slots)
    return (
        1 if state.is_solved else 0,
        1 if state.is_phase_complete else 0,
        completed_carts,
        delivered,
        state.empty_stack_count,
        -len(state.temp_shelf),
        -state.remaining_stack_books,
        -depth,
    )


def plan_tidy_master(
    initial_state: TidyBoardState,
    *,
    limits: TidySearchLimits | None = None,
    full_queue: bool = True,
    cancel_check: Callable[[], bool] | None = None,
) -> TidyMasterPlanResult:
    """Finds an optimal or best-progress sequence of legal clicks for Tidy Master."""
    t0 = time.perf_counter()
    cfg = limits or TidySearchLimits()
    start = initial_state
    initial_delivered_slots = start.remaining_known_cart_slots
    initial_stack_books = start.remaining_stack_books

    if start.is_phase_complete:
        elapsed = time.perf_counter() - t0
        return TidyMasterPlanResult(
            solved=start.is_solved,
            phase_complete=True,
            moves=(),
            final_state=start,
            expansions=0,
            elapsed_seconds=elapsed,
            termination="solved" if start.is_solved else "horizon_cleared",
            optimal=True,
            peak_temporary=len(start.temp_shelf),
            delivered_to_carts=0,
            removed_source_books=0,
            remaining_source_books=start.remaining_stack_books,
            empty_stacks=start.empty_stack_count,
            no_moves_left=False,
        )

    first_legal = start.legal_moves(include_boosters=False)
    if not first_legal:
        elapsed = time.perf_counter() - t0
        return TidyMasterPlanResult(
            solved=False,
            phase_complete=False,
            moves=(),
            final_state=start,
            expansions=0,
            elapsed_seconds=elapsed,
            termination="deadlock",
            optimal=True,
            peak_temporary=len(start.temp_shelf),
            delivered_to_carts=0,
            removed_source_books=0,
            remaining_source_books=start.remaining_stack_books,
            empty_stacks=start.empty_stack_count,
            no_moves_left=True,
        )

    deadline = t0 + max(0.05, float(cfg.max_seconds))
    counter = 0
    start_h = _heuristic(start, full_queue=full_queue)

    # Priority queue entries: (f_score, h_score, tie_counter, state, path, peak_temp)
    open_heap: list[tuple[int, int, int, TidyBoardState, tuple[TidyMove, ...], int]] = [
        (start_h, start_h, counter, start, (), len(start.temp_shelf))
    ]
    best_g_by_key: dict[tuple[Any, ...], int] = {start.canonical_key(): 0}

    best_state = start
    best_path: tuple[TidyMove, ...] = ()
    best_peak_temp = len(start.temp_shelf)
    best_score = _progress_score(start, start, 0)

    expansions = 0
    cancelled = False
    budget_hit = False

    while open_heap:
        if expansions >= cfg.max_expansions or time.perf_counter() >= deadline:
            budget_hit = True
            break
        if (expansions & 63) == 0 and cancel_check is not None and cancel_check():
            cancelled = True
            break

        _f, _h, _tie, cur_state, cur_path, cur_peak = heapq.heappop(open_heap)
        depth = len(cur_path)
        cur_key = cur_state.canonical_key()
        if best_g_by_key.get(cur_key, depth) < depth:
            continue

        # Goal check
        goal_reached = (
            cur_state.is_phase_complete
            if full_queue
            else (
                cur_state.is_phase_complete
                or (
                    start.active_cart_index is not None
                    and cur_state.active_cart_index != start.active_cart_index
                )
            )
        )
        if goal_reached:
            elapsed = time.perf_counter() - t0
            solved = cur_state.is_solved
            return TidyMasterPlanResult(
                solved=solved,
                phase_complete=cur_state.is_phase_complete,
                moves=cur_path,
                final_state=cur_state,
                expansions=expansions,
                elapsed_seconds=elapsed,
                termination="solved" if solved else "horizon_cleared",
                optimal=True,
                peak_temporary=cur_peak,
                delivered_to_carts=max(
                    0, initial_delivered_slots - cur_state.remaining_known_cart_slots
                ),
                removed_source_books=max(0, initial_stack_books - cur_state.remaining_stack_books),
                remaining_source_books=cur_state.remaining_stack_books,
                empty_stacks=cur_state.empty_stack_count,
                no_moves_left=False,
            )

        if depth >= cfg.max_depth:
            continue

        expansions += 1
        candidates: list[tuple[tuple[int, ...], TidyMove, TidyBoardState]] = []
        for mv in cur_state.legal_moves(include_boosters=False):
            nxt = cur_state.apply_move(mv)
            candidates.append((_move_priority_key(cur_state, mv, nxt), mv, nxt))
        candidates.sort(key=lambda item: item[0])

        new_depth = depth + 1
        for _prio, mv, nxt in candidates:
            nxt_key = nxt.canonical_key()
            prev_g = best_g_by_key.get(nxt_key)
            if prev_g is not None and prev_g <= new_depth:
                continue
            best_g_by_key[nxt_key] = new_depth
            nxt_path = cur_path + (mv,)
            nxt_peak = max(cur_peak, len(nxt.temp_shelf))

            cand_score = _progress_score(start, nxt, new_depth)
            if cand_score > best_score:
                best_score = cand_score
                best_state = nxt
                best_path = nxt_path
                best_peak_temp = nxt_peak

            h_val = _heuristic(nxt, full_queue=full_queue)
            # Weighted A* (g*12 + h) keeps step count concise while prioritizing cart clearance
            f_val = new_depth * 12 + h_val
            counter += 1
            heapq.heappush(open_heap, (f_val, h_val, counter, nxt, nxt_path, nxt_peak))

    # Guarantee at least a 1-step greedy choice if search aborted before improving best_path
    if not best_path and first_legal:
        ranked = sorted(
            (
                (_move_priority_key(start, mv, start.apply_move(mv)), mv, start.apply_move(mv))
                for mv in first_legal
            ),
            key=lambda item: item[0],
        )
        _prio, mv, nxt = ranked[0]
        best_path = (mv,)
        best_state = nxt
        best_peak_temp = max(len(start.temp_shelf), len(nxt.temp_shelf))

    elapsed = time.perf_counter() - t0
    termination = (
        "cancelled"
        if cancelled
        else "partial_progress"
        if best_path
        else "deadlock"
    )
    return TidyMasterPlanResult(
        solved=best_state.is_solved,
        phase_complete=best_state.is_phase_complete,
        moves=best_path,
        final_state=best_state,
        expansions=expansions,
        elapsed_seconds=elapsed,
        termination=termination,
        optimal=not budget_hit and not cancelled,
        peak_temporary=best_peak_temp,
        delivered_to_carts=max(
            0, initial_delivered_slots - best_state.remaining_known_cart_slots
        ),
        removed_source_books=max(0, initial_stack_books - best_state.remaining_stack_books),
        remaining_source_books=best_state.remaining_stack_books,
        empty_stacks=best_state.empty_stack_count,
        no_moves_left=not bool(best_path),
    )


def _parse_book_color(item: Any) -> int:
    if type(item) is int and item > 0:
        return item
    if isinstance(item, Mapping):
        color = item.get("color")
        if type(color) is int and color > 0:
            return color
    raise ValueError(f"Invalid book item: {item!r}")


def _parse_cart_section(item: Any) -> TidyCartSection:
    if not isinstance(item, Mapping):
        raise ValueError(f"Cart section must be an object, got {item!r}")
    color = item.get("color", 0)
    capacity = item.get("capacity", item.get("num"))
    if type(color) is not int or color < 0:
        raise ValueError(f"Invalid section color: {color!r}")
    if type(capacity) is not int or capacity <= 0:
        raise ValueError(f"Invalid section capacity: {capacity!r}")
    if "count" in item:
        count = item["count"]
        if type(count) is not int:
            raise ValueError(f"Invalid section count: {count!r}")
    elif isinstance(item.get("cardDtoList"), list):
        count = len(item["cardDtoList"])
    elif isinstance(item.get("books"), list):
        count = len(item["books"])
    else:
        count = 0
    lock_raw = item.get("locked", item.get("lockStatus", 0))
    locked = bool(lock_raw == 1 if type(lock_raw) is int else lock_raw)
    return TidyCartSection(
        color=color,
        capacity=capacity,
        count=min(capacity, max(0, count)),
        locked=locked,
    )


def _parse_cart(raw_sections: Any) -> TidyCart | None:
    if raw_sections is None:
        return None
    if isinstance(raw_sections, Mapping) and "sections" in raw_sections:
        raw_sections = raw_sections["sections"]
    if not isinstance(raw_sections, list):
        raise ValueError("Cart specification must be a list of sections")
    if not raw_sections:
        return None
    return TidyCart(tuple(_parse_cart_section(sec) for sec in raw_sections))


def parse_tidy_master_payload(payload: Mapping[str, Any]) -> tuple[TidyBoardState, float]:
    """Parses either clean solver JSON or a sanitized/raw TidyMaster passDto/content dict."""
    if not isinstance(payload, Mapping):
        raise ValueError("Tidy Master payload must be a JSON object")

    # Unwrap outer serverData / passDto / content if pasted directly
    node: Mapping[str, Any] = payload
    for key in ("serverData", "data", "payload"):
        sub = node.get(key)
        if isinstance(sub, Mapping):
            node = sub
    if isinstance(node.get("passDto"), Mapping):
        pass_dto = node["passDto"]
        if isinstance(pass_dto.get("miniGameDto"), Mapping):
            node = pass_dto["miniGameDto"]
        else:
            node = pass_dto
    elif isinstance(node.get("content"), Mapping) and "selectionZone" in node["content"]:
        node = node["content"]

    raw_stacks = node.get("selection_zone", node.get("selectionZone", node.get("stacks")))
    if not isinstance(raw_stacks, list) or not raw_stacks:
        raise ValueError("Tidy Master payload requires non-empty 'selection_zone' / 'selectionZone'")

    stacks: list[TidyStack] = []
    seen_nums: set[int] = set()
    for idx, entry in enumerate(raw_stacks, start=1):
        if isinstance(entry, Mapping):
            box_num = entry.get("num", entry.get("box_num", idx))
            raw_books = entry.get("books", entry.get("cardDtoList", []))
        elif isinstance(entry, list):
            box_num = idx
            raw_books = entry
        else:
            raise ValueError(f"Invalid stack entry at index {idx}: {entry!r}")
        if type(box_num) is not int or box_num <= 0 or box_num in seen_nums:
            raise ValueError(f"Invalid or duplicate box number: {box_num!r}")
        if not isinstance(raw_books, list):
            raise ValueError(f"Stack #{box_num} books must be a list")
        seen_nums.add(box_num)
        stacks.append(TidyStack(box_num=box_num, books=tuple(_parse_book_color(b) for b in raw_books)))
    stacks.sort(key=lambda s: s.box_num)

    temp_capacity = node.get("temp_capacity", node.get("tempZoneNum", DEFAULT_TEMP_CAPACITY))
    if type(temp_capacity) is not int or not (1 <= temp_capacity <= 64):
        raise ValueError(f"Invalid temp_capacity: {temp_capacity!r}")

    raw_temp = node.get("temp_shelf", node.get("tempZone", []))
    if not isinstance(raw_temp, list):
        raise ValueError("temp_shelf / tempZone must be a list")
    temp_shelf = tuple(_parse_book_color(b) for b in raw_temp)

    carts: list[TidyCart] = []
    if isinstance(node.get("carts"), list):
        for raw_c in node["carts"]:
            parsed = _parse_cart(raw_c)
            if parsed is not None:
                carts.append(parsed)
    else:
        active_cart = _parse_cart(node.get("shelf_zone", node.get("shelfZone")))
        next_cart = _parse_cart(node.get("next_shelf_zone", node.get("nextShelfZone")))
        if active_cart is not None:
            carts.append(active_cart)
        if next_cart is not None:
            carts.append(next_cart)

    pass_id_raw = node.get("pass_id", node.get("passId"))
    pass_id = pass_id_raw if type(pass_id_raw) is int and pass_id_raw > 0 else None
    sort_type = infer_sort_type_from_raw(node)
    layout_id_raw = node.get("layout_id", node.get("layoutId"))
    layout_id = layout_id_raw if type(layout_id_raw) is int and layout_id_raw > 0 else None

    raw_limit = node.get("time_limit_seconds", DEFAULT_TIME_LIMIT_SECONDS)
    if not isinstance(raw_limit, (int, float)) or raw_limit <= 0:
        time_limit = DEFAULT_TIME_LIMIT_SECONDS
    else:
        time_limit = min(30.0, float(raw_limit))

    state = TidyBoardState(
        stacks=tuple(stacks),
        temp_shelf=temp_shelf,
        temp_capacity=temp_capacity,
        carts=tuple(carts),
        active_cart_index=0 if carts else None,
        pass_id=pass_id,
        sort_type=sort_type,
        layout_id=layout_id,
    )
    return state, time_limit


def load_tidy_master(path: Path) -> tuple[TidyBoardState, float]:
    raw = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(raw, Mapping):
        raise ValueError("Tidy Master JSON root must be an object")
    return parse_tidy_master_payload(raw)


def solve_tidy_master(
    payload_or_state: Mapping[str, Any] | TidyBoardState,
    *,
    time_limit_seconds: float | None = None,
) -> dict[str, Any]:
    if isinstance(payload_or_state, TidyBoardState):
        state = payload_or_state
        limit = time_limit_seconds if time_limit_seconds is not None else DEFAULT_TIME_LIMIT_SECONDS
    else:
        state, parsed_limit = parse_tidy_master_payload(payload_or_state)
        limit = time_limit_seconds if time_limit_seconds is not None else parsed_limit

    plan = plan_tidy_master(
        state,
        limits=TidySearchLimits(max_seconds=limit),
        full_queue=True,
    )
    return {
        "solved": plan.solved,
        "phase_complete": plan.phase_complete,
        "termination": plan.termination,
        "optimal": plan.optimal,
        "no_moves_left": plan.no_moves_left,
        "best_box_num": None if plan.first_move is None else plan.first_move.box_num,
        "box_sequence": list(plan.box_sequence),
        "moves": [m.to_dict() for m in plan.moves],
        "expansions": plan.expansions,
        "elapsed_seconds": round(plan.elapsed_seconds, 4),
        "peak_temporary": plan.peak_temporary,
        "delivered_to_carts": plan.delivered_to_carts,
        "removed_source_books": plan.removed_source_books,
        "remaining_source_books": plan.remaining_source_books,
        "empty_stacks": plan.empty_stacks,
    }
