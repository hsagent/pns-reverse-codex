"""Synthetic specifications for the source-only Block Stacker simulator."""

from __future__ import annotations

import unittest
import json
from pathlib import Path
from dataclasses import replace
from unittest.mock import patch
from collections import Counter
import random

from pns_minigamer.core.block_stacker import BlockStackerSnapshot, StackCard, StackLayer, normalize_snapshot
from pns_minigamer.core.block_stacker_score import ScoreConfig
from pns_minigamer.core.block_stacker_solver import (
    BurnStep,
    InvalidPlacementError,
    MergeStep,
    UnsupportedSimulationError,
    simulate_placement,
    _CardState,
    _select_many_neighbours,
)


def stack(card_id: int, cell_id: int, *layers: tuple[int, int]) -> StackCard:
    return StackCard(
        card_id,
        cell_id,
        tuple(StackLayer(colour, count) for colour, count in layers),
    )


def state(
    *,
    cards: tuple[StackCard, ...] = (),
    cells: tuple[int, ...] = (1, 2, 3),
    score: int = 0,
    waits: tuple[StackCard, ...] = (stack(100, 0, (1, 1)),),
    refreshs: tuple[tuple[StackCard, ...], ...] = (),
    lock_cells: tuple[tuple[int, int], ...] = (),
    lock_cards: tuple[tuple[int, int], ...] = (),
) -> BlockStackerSnapshot:
    return BlockStackerSnapshot(
        cards=cards,
        cells=cells,
        score=score,
        waits=waits,
        refreshs=refreshs,
        lock_score_cells=lock_cells,
        lock_score_cards=lock_cards,
    )


class BlockStackerSolverTests(unittest.TestCase):
    def test_live_double_burn35_confirms_first_combo_bonus_six(self):
        before = state(
            cards=(
                stack(17, 2, (8, 7)),
                stack(20, 1, (8, 3), (1, 2)),
                stack(22, 15, (1, 6)),
            ),
            cells=(1, 2, 8, 15),
            score=35,
            waits=(stack(21, 0, (3, 1), (8, 1), (1, 4)),),
            refreshs=((stack(25, 0, (7, 2), (4, 2)), stack(26, 0, (4, 3)),
                       stack(24, 0, (8, 4))),),
        )
        result = simulate_placement(
            before, 21, 8, score_config=ScoreConfig(1, 1, ((1, 6),))
        )
        self.assertEqual(result.steps, (
            MergeStep(1, 8, 1, 2),
            MergeStep(8, 15, 1, 6),
            MergeStep(8, 1, 8, 1),
            MergeStep(2, 1, 8, 7),
            BurnStep(1, 8, 11, 1),
            BurnStep(15, 1, 12, 1),
        ))
        self.assertEqual(result.snapshot.cards, (stack(21, 8, (3, 1)),))
        self.assertEqual(result.snapshot.waits, before.refreshs[0])
        self.assertEqual(result.snapshot.score, 64)
        self.assertEqual(result.score_delta, 29)
        self.assertTrue(result.score_exact)

    def test_new_round_red11_matches_independent_server35_and_known_queue(self):
        raw = json.loads((Path(__file__).parent / 'fixtures/block_stacker_confirmed35_red11.json').read_text())
        before, after = normalize_snapshot(raw['before']), normalize_snapshot(raw['after'])
        original = before.to_dict()
        result = simulate_placement(before, *raw['action'], score_config=ScoreConfig(1, 1, ((1, 5),)))
        by_id = lambda cards: {c.card_id: c for c in cards}
        self.assertEqual(result.steps, (MergeStep(27, 19, 1, 8), BurnStep(19, 1, 11, 1)))
        self.assertEqual(by_id(result.snapshot.cards), by_id(after.cards))
        self.assertEqual(by_id(result.snapshot.waits), by_id(after.waits))
        self.assertEqual(set(result.snapshot.cells), set(after.cells))
        self.assertEqual(result.snapshot.lock_score_cards, after.lock_score_cards)
        self.assertEqual(result.snapshot.lock_score_cells, after.lock_score_cells)
        self.assertEqual(result.snapshot.score, after.score)
        self.assertEqual(result.score_delta, 11)
        self.assertTrue(result.score_exact)
        self.assertEqual(tuple(map(by_id, result.snapshot.refreshs)), tuple(map(by_id, after.refreshs[:2])))
        self.assertEqual(len(after.refreshs), 7)
        self.assertEqual(before.to_dict(), original)

    def test_recorded_active_blue_recheck_precedes_pink12_burn(self):
        raw = json.loads((Path(__file__).parent / 'fixtures/block_stacker_pink12_active_blue_video.json').read_text())
        before, expected = normalize_snapshot(raw['before']), normalize_snapshot(raw['after'])
        original = before.to_dict()
        result = simulate_placement(before, *raw['action'], score_config=ScoreConfig(1, 1, ((1, 5),)))
        self.assertEqual(result.steps, (MergeStep(4, 3, 8, 8), MergeStep(3, 10, 8, 11),
                                        MergeStep(2, 3, 6, 2), BurnStep(10, 8, 12, 1)))
        self.assertEqual({c.card_id: c for c in result.snapshot.cards}, {c.card_id: c for c in expected.cards})
        self.assertEqual({c.card_id: c for c in result.snapshot.waits}, {c.card_id: c for c in expected.waits})
        self.assertEqual(result.snapshot.score, 140)
        self.assertEqual(result.score_delta, 12)
        self.assertEqual(result.freed_cells, (4, 2, 10))
        self.assertEqual(result.snapshot.lock_score_cards, before.lock_score_cards)
        self.assertEqual(result.snapshot.lock_score_cells, expected.lock_score_cells)
        self.assertEqual(result.snapshot.refreshs, expected.refreshs)
        self.assertEqual(set(result.snapshot.cells), set(expected.cells))
        self.assertTrue(result.score_exact)
        self.assertEqual(before.to_dict(), original)

    def test_recorded_revised_yellow_red_preparations_match128(self):
        raw = json.loads((Path(__file__).parent / 'fixtures/block_stacker_pink12_prep_video.json').read_text())
        current, expected = normalize_snapshot(raw['before']), normalize_snapshot(raw['after'])
        steps = []
        for action in raw['actions']:
            result = simulate_placement(current, *action)
            self.assertEqual(result.score_delta, 0)
            steps.extend(result.steps)
            current = result.snapshot
        self.assertEqual(steps, [MergeStep(32, 25, 1, 4), MergeStep(31, 32, 4, 5)])
        self.assertEqual({c.card_id: c for c in current.cards}, {c.card_id: c for c in expected.cards})
        self.assertEqual(current.waits, expected.waits)
        self.assertEqual(current.refreshs, expected.refreshs)
        self.assertEqual(current.score, 128)

    def test_actual_green50_instead_of_red_matches_independent128_server(self):
        raw = json.loads((Path(__file__).parent / 'fixtures/block_stacker_actual_green31_128.json').read_text())
        before, expected = normalize_snapshot(raw['before']), normalize_snapshot(raw['after'])
        result = simulate_placement(before, *raw['action'])
        self.assertEqual(result.steps, (MergeStep(32, 31, 4, 2),))
        self.assertEqual(result.score_delta, 0)
        self.assertEqual(result.snapshot.score, 128)
        self.assertEqual({c.card_id: c for c in result.snapshot.cards}, {c.card_id: c for c in expected.cards})
        self.assertEqual({c.card_id: c for c in result.snapshot.waits}, {c.card_id: c for c in expected.waits})
        self.assertEqual(result.snapshot.lock_score_cards, expected.lock_score_cards)
        self.assertEqual(result.snapshot.lock_score_cells, expected.lock_score_cells)
        self.assertEqual(set(result.snapshot.cells), set(expected.cells))
        # The reentry snapshot exposes five new groups beyond the old horizon;
        # do not pretend the simulator predicted previously unknown cards.
        self.assertEqual(len(expected.refreshs), 5)
        self.assertEqual(result.snapshot.refreshs, ())

    def test_recorded_second_red30_preparations_preserve128_and_expose_green(self):
        raw = json.loads((Path(__file__).parent / 'fixtures/block_stacker_red30_second128_video.json').read_text())
        current, expected = normalize_snapshot(raw['before']), normalize_snapshot(raw['after'])
        steps = []
        for action in raw['actions']:
            result = simulate_placement(current, *action)
            self.assertEqual(result.score_delta, 0)
            steps.extend(result.steps)
            current = result.snapshot
        self.assertEqual(steps, [MergeStep(32, 33, 6, 2), MergeStep(15, 16, 5, 1),
                                 MergeStep(9, 15, 4, 2)])
        self.assertEqual({c.card_id: c for c in current.cards}, {c.card_id: c for c in expected.cards})
        self.assertEqual(current.waits, expected.waits)
        self.assertEqual(current.refreshs, expected.refreshs)
        self.assertEqual(current.score, 128)

    def test_recorded_red30_preparations_reach128_with_correct_remnants(self):
        raw = json.loads((Path(__file__).parent / 'fixtures/block_stacker_red30_prep128_video.json').read_text())
        current, expected = normalize_snapshot(raw['before']), normalize_snapshot(raw['after'])
        observed_steps = []
        for action in raw['actions']:
            result = simulate_placement(current, *action, score_config=ScoreConfig(1, 1, ((1, 5),)))
            current = result.snapshot
            observed_steps.append(result.steps)
        self.assertEqual(observed_steps, [(MergeStep(19, 26, 7, 5),), (),
                                         (MergeStep(25, 18, 2, 3), BurnStep(18, 2, 11, 1))])
        self.assertEqual({c.card_id: c for c in current.cards}, {c.card_id: c for c in expected.cards})
        self.assertEqual(current.waits, expected.waits)
        self.assertEqual(current.refreshs, expected.refreshs)
        self.assertEqual(current.score, 128)
        self.assertTrue(current.score_exact)

    def test_actual_preparatory_positions_match_refreshed117_server_dto(self):
        raw = json.loads((Path(__file__).parent / 'fixtures/block_stacker_confirmed117_red30.json').read_text())
        current, confirmed = normalize_snapshot(raw['before']), normalize_snapshot(raw['after'])
        for action in raw['actions']:
            result = simulate_placement(current, *action)
            self.assertEqual(result.steps, ())
            self.assertEqual(result.score_delta, 0)
            current = result.snapshot
        by_id = lambda cards: {card.card_id: card for card in cards}
        self.assertEqual(by_id(current.cards), by_id(confirmed.cards))
        self.assertEqual(by_id(current.waits), by_id(confirmed.waits))
        self.assertEqual(tuple(map(by_id, current.refreshs)), tuple(map(by_id, confirmed.refreshs)))
        self.assertEqual(set(current.cells), set(confirmed.cells))
        self.assertEqual(current.score, confirmed.score)
        self.assertEqual(current.lock_score_cards, confirmed.lock_score_cards)
        self.assertEqual(current.lock_score_cells, confirmed.lock_score_cells)

    def test_source_schedule_conserves_each_colour_across_seeded_layered_states(self):
        rng = random.Random(20261121)
        config = ScoreConfig(1, 1, ((1, 5), (2, 10), (3, 15)))
        def material(snapshot):
            totals = Counter()
            cards = snapshot.cards + snapshot.waits + tuple(c for group in snapshot.refreshs for c in group)
            for card in cards:
                for layer in card.layers:
                    totals[layer.colour] += layer.count
            return totals
        for case in range(200):
            cells = (1, 2, 3, 8, 9, 10)
            cards = tuple(stack(cell * 10, cell, *((rng.randint(1, 3), rng.randint(1, 12))
                                                 for _ in range(rng.randint(1, 3))))
                          for cell in cells[1:] if rng.random() < .8)
            selected = stack(1000, 0, *((rng.randint(1, 3), rng.randint(1, 12))
                                       for _ in range(rng.randint(1, 3))))
            before = state(cards=cards, cells=cells, waits=(selected, stack(1001, 0, (2, 3))),
                           refreshs=((stack(2000, 0, (3, 4)),),))
            original = before.to_dict()
            with self.subTest(case=case):
                result = simulate_placement(before, 1000, 1, score_config=config)
                after = material(result.snapshot)
                for step in result.steps:
                    if isinstance(step, BurnStep):
                        after[step.colour] += step.count
                self.assertEqual(material(before), after)
                self.assertEqual(before.to_dict(), original)
                self.assertLessEqual(len(result.steps), sum(len(c.layers) for c in cards + (selected,)))

    def test_recorded_exposed_orange_donor_rechecks_after_purple_transfer_without_burn(self):
        raw = json.loads((Path(__file__).parent / 'fixtures/block_stacker_purple5_orange8_video.json').read_text())
        before, after = normalize_snapshot(raw['before']), normalize_snapshot(raw['after'])
        result = simulate_placement(before, *raw['action'])
        self.assertEqual(result.steps, (MergeStep(18, 19, 7, 2), MergeStep(12, 18, 2, 6)))
        self.assertEqual({c.card_id: c for c in result.snapshot.cards}, {c.card_id: c for c in after.cards})
        self.assertEqual(result.snapshot.waits, after.waits)
        self.assertEqual(result.snapshot.refreshs, after.refreshs)
        self.assertEqual(result.freed_cells, (12,))
        self.assertEqual(result.freed_cards, (35,))
        self.assertEqual(result.score_delta, 0)
        self.assertTrue(result.score_exact)
        self.assertEqual(result.snapshot.score, 117)

    def verify_followup117(self, name, expected_steps):
        raw = json.loads((Path(__file__).parent / 'fixtures/block_stacker_followup117.json').read_text())[name]
        before, after = normalize_snapshot(raw['before']), normalize_snapshot(raw['after'])
        original = before.to_dict()
        result = simulate_placement(before, *raw['action'], score_config=ScoreConfig(1, 1, ((1, 5),)))
        self.assertEqual(result.steps, expected_steps)
        self.assertEqual({c.card_id: c for c in result.snapshot.cards}, {c.card_id: c for c in after.cards})
        self.assertEqual(result.snapshot.waits, after.waits)
        self.assertEqual(result.snapshot.refreshs, after.refreshs)
        self.assertEqual(result.snapshot.score, 117)
        self.assertEqual(result.snapshot.lock_score_cards, before.lock_score_cards)
        self.assertEqual(before.to_dict(), original)
        return result

    def test_followup_yellow12_burn_matches_operator_video(self):
        result = self.verify_followup117('yellow', (MergeStep(2, 1, 3, 3), BurnStep(1, 3, 12, 1)))
        self.assertEqual(result.score_delta, 12)

    def test_followup_cyan6_no_burn_matches_operator_screenshot(self):
        result = self.verify_followup117('cyan', (MergeStep(15, 16, 5, 4),))
        self.assertEqual(result.score_delta, 0)

    def test_green15_video_three_pure_stacks_burn_at19_and_add_fifteen(self):
        raw = json.loads((Path(__file__).parent / 'fixtures/block_stacker_green15_video.json').read_text())
        before, after = normalize_snapshot(raw['before']), normalize_snapshot(raw['after'])
        saved = before.to_dict()
        result = simulate_placement(before, 34, 19, score_config=ScoreConfig(1, 1, ((1, 5), (2, 10))))
        self.assertEqual(result.steps, (MergeStep(12, 19, 4, 2), MergeStep(26, 19, 4, 9), BurnStep(19, 4, 15, 1)))
        self.assertEqual({c.card_id: c for c in result.snapshot.cards}, {c.card_id: c for c in after.cards})
        self.assertEqual(result.snapshot.waits, after.waits)
        self.assertEqual(result.snapshot.refreshs, after.refreshs)
        self.assertEqual(result.snapshot.lock_score_cards, before.lock_score_cards)
        self.assertEqual(result.freed_cells, (12, 26, 19))
        self.assertEqual(result.freed_cards, (15, 4, 34))
        self.assertEqual(result.snapshot.score, 105)
        self.assertEqual(result.score_delta, 15)
        self.assertTrue(result.score_exact)
        self.assertEqual(before.to_dict(), saved)

    def test_yellow_video_actual_cell8_exposes_both_lower_layers_without_burn(self):
        raw = json.loads((Path(__file__).parent / 'fixtures/block_stacker_yellow9_video.json').read_text())
        before, after = normalize_snapshot(raw['before']), normalize_snapshot(raw['after'])
        original = before.to_dict()
        result = simulate_placement(before, 30, 8)
        self.assertEqual(result.steps, (MergeStep(15, 8, 3, 2), MergeStep(8, 1, 3, 3)))
        self.assertEqual({c.card_id: c for c in result.snapshot.cards}, {c.card_id: c for c in after.cards})
        self.assertEqual(result.snapshot.waits, after.waits)
        self.assertEqual(result.snapshot.refreshs, after.refreshs)
        self.assertEqual(result.snapshot.score, 90)
        self.assertEqual(result.score_delta, 0)
        self.assertTrue(result.score_exact)
        self.assertEqual(before.to_dict(), original)
        # The originally proposed cell2 is a different, unobserved move.
        alternate = simulate_placement(before, 30, 2)
        self.assertNotEqual(alternate.snapshot.cards, result.snapshot.cards)
        self.assertEqual(next(c for c in alternate.snapshot.cards if c.cell_id == 15).layers,
                         (StackLayer(5, 4), StackLayer(3, 2)))

    def red12_fixture(self):
        raw = json.loads((Path(__file__).parent / 'fixtures/block_stacker_red12_video.json').read_text())
        return normalize_snapshot(raw['before']), normalize_snapshot(raw['after'])

    def test_red12_video_matches_full_refreshed_server_snapshot(self):
        before, after = self.red12_fixture()
        result = simulate_placement(before, 31, 10, score_config=ScoreConfig(1, 1, ((1, 5), (2, 10))))
        self.assertEqual(result.steps, (MergeStep(3, 10, 1, 4), MergeStep(10, 9, 1, 7), BurnStep(9, 1, 12, 1)))
        self.assertEqual(result.snapshot.score, 90)
        self.assertEqual(result.score_delta, 12)
        self.assertTrue(result.score_exact)
        self.assertEqual({c.card_id: c for c in result.snapshot.cards}, {c.card_id: c for c in after.cards})
        self.assertEqual(result.snapshot.waits, after.waits)
        self.assertEqual(result.snapshot.refreshs, after.refreshs)
        # Server DTO permutes active-cell order on refresh; membership is
        # authoritative while simulation preserves its input wire order.
        self.assertEqual(set(result.snapshot.cells), set(after.cells))
        self.assertEqual(result.snapshot.cells, before.cells)
        self.assertEqual(result.snapshot.lock_score_cells, after.lock_score_cells)
        self.assertEqual(result.snapshot.lock_score_cards, after.lock_score_cards)
        self.assertEqual(result.freed_cells, (3, 9))

    def test_red12_requires_explicit_config_with_score_locks(self):
        before, _ = self.red12_fixture()
        with self.assertRaisesRegex(UnsupportedSimulationError, 'score-dependent unlock'):
            simulate_placement(before, 31, 10)

    def test_red12_rejects_threshold_reached_crossed_or_already_inconsistent(self):
        before, _ = self.red12_fixture()
        for threshold in (78, 89, 90):
            with self.subTest(threshold=threshold), self.assertRaisesRegex(UnsupportedSimulationError, 'score-dependent unlock'):
                simulate_placement(replace(before, lock_score_cells=((35, threshold),)), 31, 10,
                                   score_config=ScoreConfig(1, 1, ()))

    def test_red12_accepts_threshold_strictly_above_score(self):
        before, _ = self.red12_fixture()
        result = simulate_placement(replace(before, lock_score_cells=((35, 91),)), 31, 10,
                                    score_config=ScoreConfig(1, 1, ()))
        self.assertEqual(result.snapshot.score, 90)
        self.assertEqual(result.snapshot.lock_score_cells, ((35, 91),))

    def test_red12_unknown_start_score_cannot_certify_lock_safety(self):
        before, _ = self.red12_fixture()
        with self.assertRaisesRegex(UnsupportedSimulationError, 'score-dependent unlock'):
            simulate_placement(replace(before, score_exact=False), 31, 10,
                               score_config=ScoreConfig(1, 1, ()))

    def test_observed_orange_three_plus_eight_removes_all_eleven(self) -> None:
        """E-056 mechanical projection; live score 67->78 is not a combo formula."""
        before = state(
            cards=(stack(19, 9, (2, 8)),),
            cells=(8, 9),
            score=67,
            waits=(stack(27, 0, (2, 3)), stack(28, 0, (1, 5))),
        )
        result = simulate_placement(before, 27, 8)
        burns = [step for step in result.steps if isinstance(step, BurnStep)]
        self.assertEqual(len(burns), 1)
        self.assertEqual((burns[0].colour, burns[0].count), (2, 11))
        self.assertEqual(result.snapshot.cards, ())
        self.assertEqual(set(result.freed_cells), {8, 9})
        self.assertEqual(set(result.freed_cards), {19, 27})
        self.assertEqual(result.snapshot.waits, (stack(28, 0, (1, 5)),))
        self.assertEqual(result.snapshot.score, 67)
        self.assertIsNone(result.score_delta)
        self.assertFalse(result.score_exact)
        self.assertEqual(before.cards, (stack(19, 9, (2, 8)),))

    def test_observed_burn_does_not_bypass_unrecovered_score_locks(self) -> None:
        """Live locks at 300/450 do not supply missing combo/unlock semantics."""
        before = state(
            cards=(stack(19, 9, (2, 8)),),
            cells=(8, 9),
            score=67,
            waits=(stack(27, 0, (2, 3)),),
            lock_cards=((1, 300), (2, 450)),
        )
        with self.assertRaisesRegex(
            UnsupportedSimulationError,
            "score-dependent unlock after burn needs omitted score state",
        ):
            simulate_placement(before, 27, 8)

    def test_rejects_unknown_card_and_inactive_occupied_or_locked_cell(self) -> None:
        snapshot = state(
            cards=(stack(10, 2, (2, 2)),),
            cells=(1, 2, 3),
            lock_cells=((3, 50),),
        )
        cases = (
            (999, 1, "card is not in waits"),
            (100, 4, "cell is not active"),
            (100, 2, "cell is occupied"),
            (100, 3, "cell is locked"),
        )
        for card_id, cell_id, message in cases:
            with self.subTest(message=message), self.assertRaises(
                InvalidPlacementError
            ) as raised:
                simulate_placement(snapshot, card_id, cell_id)
            self.assertIsInstance(raised.exception, ValueError)
            self.assertEqual(str(raised.exception), message)

        for invalid_card, invalid_cell in ((True, 1), (100, False)):
            with self.subTest(invalid=(invalid_card, invalid_cell)), self.assertRaises(
                InvalidPlacementError
            ):
                simulate_placement(snapshot, invalid_card, invalid_cell)

    def test_no_merge_placement_preserves_wire_order_and_exact_zero_score(self) -> None:
        snapshot = state(
            cards=(stack(10, 9, (8, 2)),),
            cells=(9, 1, 2),
            score=17,
            waits=(stack(100, 0, (3, 4)), stack(101, 0, (6, 1))),
            refreshs=((stack(200, 0, (9, 1)),),),
        )
        result = simulate_placement(snapshot, 100, 1)
        self.assertEqual(result.steps, ())
        self.assertEqual(result.score_delta, 0)
        self.assertTrue(result.score_exact)
        self.assertEqual(result.snapshot.score, 17)
        self.assertEqual(result.snapshot.cells, (9, 1, 2))
        self.assertEqual([card.cell_id for card in result.snapshot.cards], [9, 1])
        self.assertEqual(result.snapshot.cards[-1], stack(100, 1, (3, 4)))
        self.assertEqual(result.snapshot.waits, (stack(101, 0, (6, 1)),))
        self.assertEqual(result.snapshot.refreshs, snapshot.refreshs)
        self.assertEqual(result.freed_cells, ())
        self.assertEqual(result.freed_cards, ())
        self.assertEqual(result.snapshot.layer_order, "bottom_to_top")
        self.assertIs(result.snapshot.solver_ready, False)

    def test_duplicate_wait_id_is_unsupported_and_unique_last_wait_refills(self) -> None:
        duplicate_waits = state(
            cells=(1,),
            waits=(stack(100, 0, (3, 1)), stack(100, 0, (4, 2))),
            refreshs=((stack(200, 0, (5, 3)),),),
        )
        with self.assertRaisesRegex(
            UnsupportedSimulationError,
            "^duplicate wait card id is ambiguous$",
        ):
            simulate_placement(duplicate_waits, 100, 1)

        refill = state(
            cells=(1,),
            waits=(stack(100, 0, (3, 1)),),
            refreshs=(
                (stack(200, 0, (5, 3)), stack(201, 0, (6, 4))),
                (stack(300, 0, (7, 5)),),
            ),
        )
        refill_result = simulate_placement(refill, 100, 1)
        self.assertEqual(refill_result.snapshot.waits, refill.refreshs[0])
        self.assertEqual(refill_result.snapshot.refreshs, refill.refreshs[1:])

    def test_five_plus_four_becomes_nine_without_consuming_two_waits(self) -> None:
        snapshot = state(
            cards=(stack(10, 1, (3, 5)),),
            cells=(1, 2, 20),
            waits=(stack(100, 0, (3, 4)), stack(101, 0, (8, 2))),
        )
        result = simulate_placement(snapshot, 100, 2)
        self.assertEqual(result.steps, (MergeStep(1, 2, 3, 5),))
        self.assertEqual(result.snapshot.cards, (stack(100, 2, (3, 9)),))
        self.assertEqual(5 + 4, result.snapshot.cards[0].layers[-1].count)
        self.assertEqual(result.snapshot.waits, (stack(101, 0, (8, 2)),))
        self.assertEqual(result.freed_cells, (1,))
        self.assertEqual(result.freed_cards, (10,))

    def test_last_layer_is_top_and_only_that_layer_transfers(self) -> None:
        snapshot = state(
            cards=(stack(10, 2, (3, 5)),),
            cells=(1, 2),
            waits=(stack(100, 0, (7, 2), (3, 4)),),
        )
        result = simulate_placement(snapshot, 100, 1)
        self.assertEqual(result.steps, (MergeStep(1, 2, 3, 4),))
        self.assertEqual(result.snapshot.cards[0], stack(10, 2, (3, 9)))
        self.assertEqual(result.snapshot.cards[1], stack(100, 1, (7, 2)))
        self.assertEqual(result.freed_cells, ())

    def test_single_neighbour_tie_break_uses_recovered_adjacency_order(self) -> None:
        snapshot = state(
            cards=(stack(14, 14, (2, 2)), stack(13, 13, (2, 3))),
            cells=(7, 13, 14),
            waits=(stack(70, 0, (2, 1)),),
        )
        result = simulate_placement(snapshot, 70, 7)
        self.assertEqual(
            result.steps,
            (MergeStep(7, 14, 2, 1), MergeStep(13, 14, 2, 3)),
        )
        self.assertEqual(result.snapshot.cards, (stack(14, 14, (2, 6)),))
        self.assertEqual(result.freed_cells, (7, 13))
        self.assertEqual(result.freed_cards, (70, 13))

    def test_source_queue_rechecks_active_donor_before_shared_burn_wave(self) -> None:
        snapshot = state(
            cards=(
                stack(20, 2, (7, 5), (3, 5)),
                stack(30, 3, (7, 5)),
            ),
            cells=(1, 2, 3),
            score=40,
            waits=(stack(10, 0, (3, 5)),),
        )
        result = simulate_placement(snapshot, 10, 1, score_config=ScoreConfig(1, 1, ((1, 5),)))
        self.assertEqual(result.steps, (MergeStep(2, 1, 3, 5), MergeStep(3, 2, 7, 5),
                                        BurnStep(1, 3, 10, 1), BurnStep(2, 7, 10, 1)))
        self.assertEqual(result.snapshot.cards, ())
        self.assertEqual(result.score_delta, 25)
        self.assertEqual(result.snapshot.score, 65)

    def test_single_overshoot_burns_whole_top_layer(self) -> None:
        snapshot = state(
            cards=(stack(20, 2, (8, 12)),),
            cells=(35, 2),
            waits=(stack(350, 0, (1, 1)),),
        )
        result = simulate_placement(snapshot, 350, 35)
        self.assertEqual(
            result.steps,
            (BurnStep(2, 8, 12, 1),),
        )
        self.assertEqual(result.snapshot.cards, (stack(350, 35, (1, 1)),))
        self.assertEqual(result.freed_cells, (2,))
        self.assertFalse(result.score_exact)
        self.assertFalse(result.snapshot.score_exact)

    def test_isolated_burn_wave_preserves_unmatched_lower_layer(self) -> None:
        multiple = state(
            cards=(stack(90, 9, (9, 10)), stack(20, 2, (8, 12))),
            cells=(35, 9, 2),
            waits=(stack(350, 0, (1, 1)),),
        )
        result = simulate_placement(multiple, 350, 35, score_config=ScoreConfig(1, 1, ((1, 5),)))
        self.assertEqual(result.steps, (BurnStep(2, 8, 12, 1), BurnStep(9, 9, 10, 1)))
        self.assertEqual(result.score_delta, 27)
        self.assertEqual(result.snapshot.cards, (stack(350, 35, (1, 1)),))

        layered = state(
            cards=(stack(20, 2, (7, 2), (8, 12)),),
            cells=(35, 2),
            waits=(stack(350, 0, (1, 1)),),
        )
        result = simulate_placement(layered, 350, 35)
        self.assertEqual(result.steps, (BurnStep(2, 8, 12, 1),))
        self.assertEqual(result.snapshot.cards, (stack(20, 2, (7, 2)), stack(350, 35, (1, 1))))

    def test_source_post_burn_matching_lower_layer_starts_second_wave(self):
        before = state(cards=(stack(20, 2, (7, 5), (8, 10)), stack(30, 3, (7, 5))),
                       cells=(2, 3, 35), waits=(stack(350, 0, (1, 1)),))
        result = simulate_placement(before, 350, 35, score_config=ScoreConfig(1, 1, ((1, 5),)))
        self.assertEqual(result.steps, (BurnStep(2, 8, 10, 1), MergeStep(3, 2, 7, 5), BurnStep(2, 7, 10, 2)))
        self.assertEqual(result.snapshot.cards, (stack(350, 35, (1, 1)),))
        self.assertEqual(result.score_delta, 25)

    def test_source_wave_pops_all_tops_before_processing_revealed_matches(self):
        before = state(cards=(stack(20, 2, (7, 5), (8, 10)), stack(30, 3, (7, 5), (6, 10))),
                       cells=(2, 3, 35), waits=(stack(350, 0, (1, 1)),))
        result = simulate_placement(before, 350, 35, score_config=ScoreConfig(1, 1, ((1, 5), (2, 10))))
        self.assertEqual(result.steps, (BurnStep(2, 8, 10, 1), BurnStep(3, 6, 10, 1),
                                       MergeStep(3, 2, 7, 5), BurnStep(2, 7, 10, 2)))
        # Base30 plus cumulative combo bonus5+10 across three burns.
        self.assertEqual(result.score_delta, 45)

    def test_source_does_not_auto_burn_deep_ten_without_matching_recheck(self):
        before = state(cards=(stack(20, 2, (7, 10), (8, 10)),), cells=(2, 35),
                       waits=(stack(350, 0, (1, 1)),))
        result = simulate_placement(before, 350, 35)
        self.assertEqual(result.steps, (BurnStep(2, 8, 10, 1),))
        self.assertIn(stack(20, 2, (7, 10)), result.snapshot.cards)

    def test_source_target_priority_does_not_schedule_every_exposed_neighbour(self):
        # Source queues the old focus, not every donor. Do not silently
        # replace its scheduling with a generic connected-component flood.
        before = state(cards=(stack(20, 2, (7, 5), (3, 5)), stack(30, 3, (7, 5)),
                              stack(90, 9, (3, 1))), cells=(1, 2, 3, 9),
                       waits=(stack(10, 0, (3, 5)),))
        result = simulate_placement(before, 10, 1)
        self.assertEqual(result.steps, (MergeStep(2, 1, 3, 5), MergeStep(9, 1, 3, 1), BurnStep(1, 3, 11, 1)))
        self.assertEqual(result.snapshot.cards, (stack(20, 2, (7, 5)), stack(30, 3, (7, 5))))

    def test_score_uncertainty_survives_a_following_no_burn_placement(self) -> None:
        first = simulate_placement(
            state(
                cells=(1, 35),
                score=40,
                waits=(stack(100, 0, (3, 10)), stack(101, 0, (4, 1))),
            ),
            100,
            1,
        )
        self.assertFalse(first.score_exact)
        self.assertFalse(first.snapshot.score_exact)
        second = simulate_placement(first.snapshot, 101, 35)
        self.assertEqual(second.score_delta, 0)
        self.assertFalse(second.score_exact)
        self.assertFalse(second.snapshot.score_exact)

    def test_empty_or_zero_count_mechanical_layers_are_unsupported(self) -> None:
        for snapshot, card_id, cell_id in (
            (state(cells=(1,), waits=(stack(100, 0),)), 100, 1),
            (state(cards=(stack(10, 2, (3, 0)),), cells=(1, 2)), 100, 1),
            (state(cells=(1,), waits=(stack(100, 0, (3, 0)),)), 100, 1),
        ):
            with self.subTest(snapshot=snapshot), self.assertRaisesRegex(
                UnsupportedSimulationError,
                "^empty or zero-count layers cannot be simulated exactly$",
            ):
                simulate_placement(snapshot, card_id, cell_id)

    def test_card_score_lock_blocks_participation_by_card_id_not_cell_id(self) -> None:
        snapshot = state(
            cards=(stack(500, 2, (3, 6)),),
            cells=(1, 2),
            score=10_000,
            waits=(stack(100, 0, (3, 4)),),
            lock_cards=((500, 1),),
        )
        result = simulate_placement(snapshot, 100, 1)
        self.assertEqual(result.steps, ())
        self.assertEqual(
            result.snapshot.cards,
            (stack(500, 2, (3, 6)), stack(100, 1, (3, 4))),
        )
        self.assertEqual(result.snapshot.lock_score_cards, ((500, 1),))

    def test_score_unlock_after_burn_is_an_explicit_unsupported_boundary(self) -> None:
        snapshot = state(
            cells=(1, 2),
            score=4,
            waits=(stack(100, 0, (3, 10)),),
            lock_cells=((2, 5),),
        )
        with self.assertRaises(UnsupportedSimulationError) as raised:
            simulate_placement(snapshot, 100, 1)
        self.assertIsInstance(raised.exception, ValueError)
        self.assertEqual(
            str(raised.exception),
            "score-dependent unlock after burn needs omitted score state",
        )

    def test_multi_neighbour_pure_stacks_merge_in_native_order(self) -> None:
        snapshot = state(
            cards=(stack(20, 2, (3, 2)), stack(90, 9, (3, 3))),
            cells=(1, 2, 9),
            waits=(stack(100, 0, (3, 1)),),
        )
        result = simulate_placement(snapshot, 100, 1)
        self.assertEqual(result.steps, (MergeStep(2, 1, 3, 2), MergeStep(9, 1, 3, 3)))
        self.assertEqual(result.snapshot.cards, (stack(100, 1, (3, 6)),))
        self.assertEqual(result.score_delta, 0)

    def test_many_neighbour_selector_prefers_the_only_mixed_donor(self) -> None:
        board = {1: _CardState(1, [StackLayer(3, 1)]),
                 2: _CardState(2, [StackLayer(3, 2)]),
                 9: _CardState(9, [StackLayer(7, 1), StackLayer(3, 3)])}
        self.assertEqual(_select_many_neighbours(board, 1, (2, 9), set(board), set(), set()), (9, 1))

    def test_mixed_donor_exposes_lower_layer_and_is_rechecked(self) -> None:
        before = state(
            cards=(stack(20, 2, (7, 1), (3, 2)), stack(90, 9, (3, 3))),
            cells=(1, 2, 9), waits=(stack(100, 0, (3, 1)),),
        )
        original = before.to_dict()
        result = simulate_placement(before, 100, 1)
        self.assertEqual(result.steps, (MergeStep(2, 1, 3, 2), MergeStep(9, 1, 3, 3)))
        self.assertEqual(result.snapshot.cards, (stack(20, 2, (7, 1)), stack(100, 1, (3, 6))))
        self.assertEqual(result.freed_cards, (90,))
        self.assertEqual(before.to_dict(), original)

    def test_small_multi_neighbour_states_conserve_material_and_input(self) -> None:
        # All eight pure/mixed layouts at the three actual neighbours of1.
        for mask in range(8):
            cards = tuple(stack(cell * 10, cell, *((7, 1),) if mask & (1 << index) else (), (3, 1))
                          for index, cell in enumerate((2, 8, 9)))
            before = state(cards=cards, cells=(1, 2, 8, 9), waits=(stack(100, 0, (3, 1)),))
            saved = before.to_dict()
            with self.subTest(mask=mask):
                result = simulate_placement(before, 100, 1)
                initial = sum(layer.count for card in before.cards + before.waits for layer in card.layers)
                final = sum(layer.count for card in result.snapshot.cards for layer in card.layers)
                self.assertEqual(initial, final)
                self.assertEqual(before.to_dict(), saved)
                self.assertEqual(result.score_delta, 0)

    def test_two_mixed_donors_use_next_links_then_count_and_stable_ties(self) -> None:
        board = {cell: _CardState(cell, [StackLayer(7, 1), StackLayer(3, 1)])
                 for cell in (1, 2, 9)}
        board[20] = _CardState(20, [StackLayer(7, 2)])
        board[21] = _CardState(21, [StackLayer(7, 5)])
        cases = (((20,), (), 2), ((), (20,), 9), ((), (), 2),
                 ((20,), (21,), 9), ((21,), (20,), 2), ((20,), (20,), 9))
        for first, second, expected in cases:
            with self.subTest(first=first, second=second), patch(
                'pns_minigamer.core.block_stacker_solver._next_connections',
                side_effect=lambda b, cell, *rest: first if cell == 2 else second,
            ):
                self.assertEqual(_select_many_neighbours(board, 1, (2, 9), set(board), set(), set()), (expected, 1))

    def test_three_mixed_candidates_preserve_native_maximum_overwrite(self) -> None:
        board = {cell: _CardState(cell, [StackLayer(7, 1), StackLayer(3, 1)])
                 for cell in (1, 2, 8, 9, 15)}
        # Even when candidate2 has most connections, source's second max
        # uses only candidate1 and candidate3. Also ignores fourth candidate.
        for counts, expected in (((1, 5, 2), 9), ((2, 5, 1), 2),
                                 ((2, 2, 2), 2), ((1, 2, 2), 8)):
            lengths = dict(zip((2, 8, 9), counts))
            with self.subTest(counts=counts), patch(
                'pns_minigamer.core.block_stacker_solver._next_connections',
                side_effect=lambda b, cell, *rest: tuple(range(lengths[cell])),
            ):
                self.assertEqual(_select_many_neighbours(board, 1, (2, 8, 9, 15), set(board), set(), set()), (expected, 1))

    def test_input_snapshot_is_unchanged_after_success_and_failure(self) -> None:
        successful = state(
            cards=(stack(10, 1, (3, 5)),),
            cells=(1, 2),
            waits=(stack(100, 0, (3, 4)),),
        )
        successful_before = successful.to_dict()
        successful_hash = hash(successful)
        result = simulate_placement(successful, 100, 2)
        self.assertEqual(successful.to_dict(), successful_before)
        self.assertEqual(hash(successful), successful_hash)
        self.assertIsNot(result.snapshot, successful)

        unsupported = state(
            cards=(stack(20, 2, (3, 2)), stack(90, 9, (3, 3))),
            cells=(1, 2, 9),
            waits=(stack(100, 0, (3, 1)),),
            lock_cells=((1, 300),),
        )
        unsupported_before = unsupported.to_dict()
        unsupported_hash = hash(unsupported)
        with self.assertRaises(InvalidPlacementError):
            simulate_placement(unsupported, 100, 1)
        self.assertEqual(unsupported.to_dict(), unsupported_before)
        self.assertEqual(hash(unsupported), unsupported_hash)


if __name__ == "__main__":
    unittest.main()
