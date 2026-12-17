import unittest

from pns_minigamer.core.tidy_master import (
    BOOK_COLORS_PNC,
    BOOK_COLORS_PNS,
    BOOK_COLORS_PNS_THEME2,
    IllegalTidyMoveError,
    TidyBoardState,
    TidyCart,
    TidyCartSection,
    TidyStack,
    color_hex,
    color_label,
    insert_temp_books_grouped,
    parse_tidy_master_payload,
    plan_tidy_master,
    solve_tidy_master,
)
from pns_minigamer.core.tidy_master_layouts import (
    CLIENT_LAYOUTS,
    DEFAULT_BOXES_SORT,
    PASS_TO_SORT_TYPE,
    PREFERRED_LAYOUT_IDS,
    battle_layout_digest,
    candidate_layouts_for_boxes,
    layout_by_id,
    lookup_local_boxes_sort_layout_by_digest,
    resolve_client_layout,
    sort_type_for_pass_id,
)


class TidyMasterCoreTests(unittest.TestCase):
    def test_apk_layouts_and_pass_tables_match_authoritative_counts_and_defaults(self) -> None:
        self.assertEqual(len(CLIENT_LAYOUTS), 75)
        self.assertEqual(len(PASS_TO_SORT_TYPE), 49)
        self.assertEqual(PREFERRED_LAYOUT_IDS, {5: 504})

        # Tutorial layout
        tut = layout_by_id(1)
        self.assertIsNotNone(tut)
        assert tut is not None
        self.assertEqual(tut.sort_type, 999)
        self.assertEqual(tut.boxes_sort, "1,2,3")
        self.assertEqual(tut.rows, (((1,), (2,), (3,)),))

        # Metatable defaults for 401..405 (sort_type=4) and 902/1301/1405 (DEFAULT_BOXES_SORT)
        for lid in (401, 402, 403, 404, 405):
            entry = layout_by_id(lid)
            self.assertIsNotNone(entry)
            assert entry is not None
            self.assertEqual(entry.sort_type, 4)

        for lid, expected_sort in ((902, 9), (1301, 13), (1405, 14)):
            entry = layout_by_id(lid)
            self.assertIsNotNone(entry)
            assert entry is not None
            self.assertEqual(entry.sort_type, expected_sort)
            self.assertEqual(entry.boxes_sort, DEFAULT_BOXES_SORT)

        # Non-linear passId -> boxexSortType mapping for passId 10..16 vs linear 2001..2016 / 9901..9915
        self.assertEqual(sort_type_for_pass_id(1), 1)
        self.assertEqual(sort_type_for_pass_id(10), 11)
        self.assertEqual(sort_type_for_pass_id(11), 13)
        self.assertEqual(sort_type_for_pass_id(12), 10)
        self.assertEqual(sort_type_for_pass_id(13), 12)
        self.assertEqual(sort_type_for_pass_id(15), 16)
        self.assertEqual(sort_type_for_pass_id(16), 15)
        self.assertEqual(sort_type_for_pass_id(999), 999)
        self.assertEqual(sort_type_for_pass_id(2001), 1)
        self.assertEqual(sort_type_for_pass_id(2012), 12)
        self.assertEqual(sort_type_for_pass_id(2999), 999)
        self.assertEqual(sort_type_for_pass_id(9901), 1)
        self.assertEqual(sort_type_for_pass_id(9915), 15)

        # Preferred layout resolution for sort_type=5 -> 504
        resolved = resolve_client_layout(range(1, 12), pass_id=5)
        self.assertEqual(resolved.layout_id, 504)

    def test_pns_and_pnc_palettes_and_local_boxes_sort_lookup(self) -> None:
        self.assertEqual(len(BOOK_COLORS_PNS), 13)
        self.assertEqual(len(BOOK_COLORS_PNC), 13)
        self.assertEqual(len(BOOK_COLORS_PNS_THEME2), 13)

        # Live-verified Puzzles & Survival v17 Books palette (MiniTidyMasterActMainWin / passId=9904)
        self.assertEqual(color_hex(1, "puzzles_survival"), "#ee574f")
        self.assertEqual(color_hex(2, "puzzles_survival"), "#ef8a2f")
        self.assertEqual(color_hex(3, "puzzles_survival"), "#efbd45")
        self.assertEqual(color_hex(4, "puzzles_survival"), "#36cf70")
        self.assertEqual(color_hex(5, "puzzles_survival"), "#25b8c8")
        self.assertEqual(color_hex(6, "puzzles_survival"), "#5578e8")
        self.assertEqual(color_hex(7, "puzzles_survival"), "#5e248b")
        self.assertEqual(color_hex(8, "puzzles_survival"), "#d94d88")
        self.assertEqual(color_hex(13, "puzzles_survival"), "#687984")
        self.assertEqual(color_label(5, "puzzles_survival"), "бирюзовый (#5)")

        # Seasonal Theme 2 palette remains available under pns_theme2
        self.assertEqual(color_hex(1, "pns_theme2"), "#ef8a2f")
        self.assertEqual(color_hex(7, "pns_theme2"), "#25b8c8")

        # Candidate layouts for passId=9904 (sort_type=4 -> 401..405) and secret-free PlayerPrefs lookup
        cands = candidate_layouts_for_boxes(range(1, 12), pass_id=9904)
        self.assertEqual([c.layout_id for c in cands], [401, 402, 403, 404, 405])

        digest = battle_layout_digest(1234567890123456)
        self.assertIsNotNone(digest)
        assert digest is not None
        self.assertNotIn("1234567890123456", digest)
        fake_reg = [
            ("7777777777777777MiniTidyMaster1234567890123456BoxesSort_h987654321", b"402\x00"),
        ]
        self.assertEqual(
            lookup_local_boxes_sort_layout_by_digest(digest, registry_entries=fake_reg),
            402,
        )

    def test_temp_shelf_grouped_insertion_and_section_auto_unlock_cascade(self) -> None:
        # Grouped insertion places new books right after last matching color
        grouped = insert_temp_books_grouped((3, 3, 6, 2), 3, 2)
        self.assertEqual(grouped, (3, 3, 3, 3, 6, 2))
        appended = insert_temp_books_grouped((3, 6), 5, 2)
        self.assertEqual(appended, (3, 6, 5, 5))

        # Section 2 is locked (color=2, cap=5), Section 1 is unlocked (color=1, cap=5, count=3).
        # Temp shelf already holds 5 books of color 2!
        # Clicking stack #1 with 2 books of color 1 fills Section 1 (5/5), unlocking Section 2,
        # which immediately drains all 5 books of color 2 from temp_shelf, completing the cart!
        state = TidyBoardState(
            stacks=(TidyStack(1, (1, 1, 4)),),
            temp_shelf=(2, 2, 2, 2, 2),
            temp_capacity=15,
            carts=(
                TidyCart(
                    (
                        TidyCartSection(color=1, capacity=5, count=3, locked=False),
                        TidyCartSection(color=2, capacity=5, count=0, locked=True),
                    )
                ),
                TidyCart((TidyCartSection(color=4, capacity=5, count=0, locked=False),)),
            ),
        )
        after = state.apply_move(1)
        self.assertEqual(after.active_cart_index, 1)
        self.assertEqual(after.temp_shelf, ())
        self.assertEqual(after.stack_by_num(1).books, (4,))

    def test_illegal_click_when_run_exceeds_cart_plus_temp_free(self) -> None:
        state = TidyBoardState(
            stacks=(TidyStack(1, (5, 5, 5, 5)),),
            temp_shelf=tuple([2] * 13),
            temp_capacity=15,  # only 2 free temp slots
            carts=(TidyCart((TidyCartSection(color=1, capacity=5, count=0, locked=False),)),),
        )
        self.assertIsNone(state.click_distribution(1))
        self.assertTrue(state.is_deadlocked())
        with self.assertRaises(IllegalTidyMoveError):
            state.apply_move(1)

        plan = plan_tidy_master(state)
        self.assertFalse(plan.solved)
        self.assertTrue(plan.no_moves_left)
        self.assertEqual(plan.termination, "deadlock")

    def test_tutorial_board_solves_completely_in_six_moves(self) -> None:
        payload = {
            "pass_id": 999,
            "temp_capacity": 15,
            "temp_shelf": [],
            "shelf_zone": [{"color": 1, "capacity": 10, "count": 0, "locked": False}],
            "next_shelf_zone": [
                {"color": 3, "capacity": 5, "count": 0, "locked": False},
                {"color": 6, "capacity": 5, "count": 0, "locked": False},
            ],
            "selection_zone": [
                {"num": 1, "books": [1, 1, 1, 1, 1, 6, 6]},
                {"num": 2, "books": [3, 3, 1, 1, 1, 1, 1]},
                {"num": 3, "books": [6, 6, 6, 3, 3, 3]},
            ],
        }
        result = solve_tidy_master(payload)
        self.assertTrue(result["solved"])
        self.assertTrue(result["phase_complete"])
        self.assertEqual(result["termination"], "solved")
        self.assertEqual(len(result["box_sequence"]), 6)

        # Replay the returned sequence to verify complete clear
        state, _ = parse_tidy_master_payload(payload)
        for box_num in result["box_sequence"]:
            state = state.apply_move(box_num)
        self.assertTrue(state.is_solved)
        self.assertEqual(state.remaining_stack_books, 0)
        self.assertEqual(state.temp_shelf, ())

    def test_partial_horizon_clears_visible_carts_when_more_books_remain(self) -> None:
        # 12 books on shelves, visible carts need only 5 + 5 = 10 books -> horizon_cleared
        state = TidyBoardState(
            stacks=(
                TidyStack(1, (2, 2, 1, 1, 1, 1, 1)),
                TidyStack(2, (3, 3, 3, 3, 3)),
            ),
            temp_capacity=15,
            carts=(
                TidyCart((TidyCartSection(color=1, capacity=5, count=0, locked=False),)),
                TidyCart((TidyCartSection(color=3, capacity=5, count=0, locked=False),)),
            ),
        )
        self.assertTrue(state.has_unknown_future_carts)
        plan = plan_tidy_master(state)
        self.assertFalse(plan.solved)
        self.assertTrue(plan.phase_complete)
        self.assertEqual(plan.termination, "horizon_cleared")
        self.assertEqual(plan.box_sequence, (1, 1, 2))
        self.assertIsNone(plan.final_state.active_cart)
        self.assertEqual(plan.final_state.temp_shelf, (2, 2))


if __name__ == "__main__":
    unittest.main()
