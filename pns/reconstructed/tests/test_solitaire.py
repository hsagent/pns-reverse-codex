import unittest

from pns_minigamer.core.solitaire import (
    SolitaireCard,
    SolitaireInput,
    SolitaireSolver,
    is_adjacent,
    parse_solitaire_payload,
    plan_solitaire_moves,
    solve_solitaire,
)
from pns_minigamer.core.solitaire_config import (
    SUIT_INFO,
    get_bonus_card_add_count,
    get_streak_condition,
    get_streak_reward_card_id,
)


def card(card_id: int, base_id: int, *, operable: bool = True) -> SolitaireCard:
    return SolitaireCard(card_id, base_id, show=True, operable=operable)


class SolitaireTests(unittest.TestCase):
    def test_rank_adjacency_wrap_and_joker(self) -> None:
        self.assertTrue(is_adjacent(1, 13))
        self.assertTrue(is_adjacent(5, 6))
        self.assertTrue(is_adjacent(999, 8))
        self.assertFalse(is_adjacent(5, 8))
        self.assertFalse(is_adjacent(0, 1))

    def test_apk_suited_card_ids_and_suit_mapping(self) -> None:
        # APK SolitaireMasterCard_table.lua: 101..113=♦, 201..213=♣, 301..313=♥, 401..413=♠
        self.assertEqual(SUIT_INFO[1][0], "diamonds")
        self.assertEqual(SUIT_INFO[2][0], "clubs")
        self.assertEqual(SUIT_INFO[3][0], "hearts")
        self.assertEqual(SUIT_INFO[4][0], "spades")

        self.assertTrue(is_adjacent(101, 413))  # A♦ and K♠ wrap
        self.assertTrue(is_adjacent(205, 306))  # 5♣ and 6♥
        self.assertFalse(is_adjacent(205, 408))

        suited = SolitaireCard.from_value({"id": 7, "cardBaseId": 312, "opera": True})
        self.assertEqual(suited.colour, 3)
        self.assertEqual(suited.rank_label, "Q")
        self.assertEqual(suited.suit_symbol, "♥")

    def test_solver_finds_deterministic_chain(self) -> None:
        solver = SolitaireSolver((card(1, 6), card(2, 7)), active_base_id=5, deck_cards=())
        self.assertEqual(solver.solve(), [1, 2])
        self.assertEqual(solver.get_best_move(), 1)
        self.assertEqual(solver.termination, "exhausted")

    def test_solver_handles_apk_bonus_add_cards_without_changing_active_rank(self) -> None:
        # cardType 3 (e.g. 931 = +3 stock cards) fades out without replacing active solitaireCard
        bonus = SolitaireCard(10, 931, x=0, y=0, floor=1, show=True, operable=True, card_type=3)
        six = SolitaireCard(11, 206, x=2, y=0, floor=1, show=True, operable=True)
        seven = SolitaireCard(12, 307, x=4, y=0, floor=1, show=True, operable=True)
        solver = SolitaireSolver((bonus, six, seven), active_base_id=105, deck_cards=())
        seq = solver.solve()
        self.assertEqual(set(seq), {10, 11, 12})
        self.assertEqual(len(seq), 3)
        self.assertEqual(get_bonus_card_add_count(931), 3)
        self.assertEqual(get_bonus_card_add_count(920), 2)
        self.assertEqual(get_bonus_card_add_count(991), 1)

    def test_solver_uses_deck_when_no_table_move_exists(self) -> None:
        solver = SolitaireSolver(
            (card(1, 10),),
            active_base_id=5,
            deck_cards=(card(100, 9, operable=False),),
        )
        self.assertEqual(solver.solve(), [1])

    def test_plan_recommends_draw_when_unrevealed_stock_available_and_no_table_move(self) -> None:
        puzzle = SolitaireInput(
            pyramid=(SolitaireCard(1, 310, x=0, y=0, floor=1, show=True, operable=True),),
            active_card=SolitaireCard(900, 105, show=True, operable=False),
            deck=(SolitaireCard(50, 0, floor=1, show=False, operable=False),),
            reward_id=1,
        )
        plan = plan_solitaire_moves(puzzle)
        self.assertEqual(plan.immediate_sequence, ())
        self.assertTrue(plan.recommend_draw)
        self.assertFalse(plan.no_moves_left)
        self.assertEqual(plan.streak_target, 6)
        self.assertEqual(get_streak_condition(1), 6)
        self.assertEqual(get_streak_reward_card_id(1), 999)

    def test_wrapper_accepts_original_mapping_names(self) -> None:
        result = solve_solitaire(
            [{"id": 1, "cardBaseId": 6, "opera": True, "show": True}],
            {"id": 900, "cardBaseId": 5},
            [],
            streak_target=1,
        )
        self.assertEqual(result["sequence"], [1])
        self.assertTrue(result["optimal"])

    def test_payload_rejects_auth_fields(self) -> None:
        with self.assertRaises(ValueError):
            parse_solitaire_payload({"pyramid": [], "deck": [], "subscription": "owner"})

    def test_parsed_cards_are_accepted_by_wrapper(self) -> None:
        puzzle = parse_solitaire_payload(
            {
                "active_card": {"id": 900, "cardBaseId": 5},
                "pyramid": [{"id": 1, "cardBaseId": 6, "opera": True}],
                "deck": [],
            }
        )
        result = solve_solitaire(puzzle.pyramid, puzzle.active_card, puzzle.deck)
        self.assertEqual(result["sequence"], [1])


if __name__ == "__main__":
    unittest.main()
