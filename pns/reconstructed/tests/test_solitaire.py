import unittest

from pns_minigamer.core.solitaire import (
    SolitaireCard,
    SolitaireSolver,
    is_adjacent,
    parse_solitaire_payload,
    solve_solitaire,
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

    def test_solver_finds_deterministic_chain(self) -> None:
        solver = SolitaireSolver((card(1, 6), card(2, 7)), active_base_id=5, deck_cards=())
        self.assertEqual(solver.solve(), [1, 2])
        self.assertEqual(solver.get_best_move(), 1)
        self.assertEqual(solver.termination, "exhausted")

    def test_solver_uses_deck_when_no_table_move_exists(self) -> None:
        solver = SolitaireSolver(
            (card(1, 10),),
            active_base_id=5,
            deck_cards=(card(100, 9, operable=False),),
        )
        self.assertEqual(solver.solve(), [1])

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
