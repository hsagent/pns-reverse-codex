"""Синтетические проверки шестипольного DTO и геометрии Block Stacker."""

from __future__ import annotations

import json
import unittest
from collections.abc import Mapping
from dataclasses import FrozenInstanceError
from typing import Any

from pns_minigamer.core.block_stacker import (
    BlockStackerSnapshot,
    StackCard,
    StackLayer,
    cell_position,
    find_snapshot,
    neighbors,
    normalize_snapshot,
    valid_placements,
)


def card(card_id: int = 7_310_000_000_001, cell_id: int = 1) -> dict[str, Any]:
    """Создаёт синтетический DTO с подтверждёнными именами id/cellId/layers."""
    return {
        "id": card_id,
        "cellId": cell_id,
        "layers": [{"colour": 3, "count": 2}, {"colour": 8, "count": 0}],
    }


def state(score: int = 27) -> dict[str, Any]:
    """Создаёт независимый полный снимок с очередью и списком refresh-пакетов."""
    return {
        "cards": [card(), card(7_310_000_000_002, 35)],
        "cells": [1, 2, 3, 8, 9, 15, 35],
        "score": score,
        "waits": [card(7_310_000_000_003, 0), card(7_310_000_000_004, 0)],
        "refreshs": [[card(7_310_000_000_005, 0)], []],
        "lockScoreCells": {"2": 75, 8: 90},
        "lockScoreCards": {"7310000000001": 12},
    }


class BlockStackerTests(unittest.TestCase):
    """Проверяет только нормализацию, безопасность DTO и заданную геометрию."""

    def assert_rejected(self, value: Mapping[str, Any]) -> None:
        """Проверяет постоянное сообщение ошибки без отражения входных значений."""
        with self.assertRaises(ValueError) as raised:
            normalize_snapshot(value)
        self.assertEqual(str(raised.exception), "Invalid Block Stacker snapshot")

    def test_observed_dto_names_and_nested_refresh_batches(self) -> None:
        """Сохраняет подтверждённую структуру DTO без переименования colour в color."""
        snapshot = normalize_snapshot(state())
        self.assertIsInstance(snapshot, BlockStackerSnapshot)
        self.assertIsInstance(snapshot.cards[0], StackCard)
        self.assertEqual(snapshot.cards[0].layers, (StackLayer(3, 2), StackLayer(8, 0)))
        self.assertEqual(snapshot.cards[0].card_id, 7_310_000_000_001)
        self.assertEqual(snapshot.cells, (1, 2, 3, 8, 9, 15, 35))
        self.assertEqual(snapshot.score, 27)
        self.assertEqual([item.cell_id for item in snapshot.waits], [0, 0])
        self.assertEqual(snapshot.refreshs[0][0].cell_id, 0)
        self.assertEqual(snapshot.refreshs[1], ())
        self.assertEqual(snapshot.lock_score_cells, ((2, 75), (8, 90)))
        self.assertEqual(snapshot.lock_score_cards, ((7_310_000_000_001, 12),))

    def test_bottom_to_top_layer_order_zero_counts_and_empty_layers_are_preserved(self) -> None:
        """Сохраняет подтверждённый bottom-to-top порядок и не удаляет count=0."""
        raw = state()
        raw["cards"][0]["layers"] = [{"colour": 9, "count": 0}, {"colour": 1, "count": 5}]
        raw["cards"][1]["layers"] = []
        snapshot = normalize_snapshot(raw)
        self.assertEqual(snapshot.cards[0].layers, (StackLayer(9, 0), StackLayer(1, 5)))
        self.assertEqual(snapshot.cards[1].layers, ())
        self.assertEqual(snapshot.layer_order, "bottom_to_top")
        self.assertTrue(snapshot.score_exact)
        self.assertNotIn("score_exact", snapshot.to_dict())
        self.assertEqual(snapshot.cards[0].layers[-1], StackLayer(1, 5))
        self.assertIs(snapshot.solver_ready, False)
        self.assertEqual(snapshot.to_dict()["cards"][0]["layers"], raw["cards"][0]["layers"])

    def test_snapshots_are_frozen_hashable_and_detached_from_mutable_dtos(self) -> None:
        """Проверяет неизменяемые результаты и независимость входа и сериализованной копии."""
        raw = state()
        snapshot = normalize_snapshot(raw)
        for item, name in ((snapshot, "score"), (snapshot.cards[0], "cell_id"),
                           (snapshot.cards[0].layers[0], "count")):
            with self.subTest(name=name), self.assertRaises(FrozenInstanceError):
                setattr(item, name, 99)
        raw["cards"][0]["layers"][0]["count"] = 99
        raw["cells"].clear()
        exported = snapshot.to_dict()
        exported["waits"][0]["layers"].clear()
        exported["refreshs"][0].clear()
        exported["lockScoreCells"].clear()
        self.assertEqual(snapshot.cards[0].layers[0].count, 2)
        self.assertEqual(len(snapshot.cells), 7)
        self.assertEqual(len(snapshot.waits[0].layers), 2)
        self.assertEqual(len(snapshot.refreshs[0]), 1)
        self.assertEqual(hash(snapshot), hash(normalize_snapshot(snapshot.to_dict())))

    def test_safe_export_discards_secrets_at_each_dto_level(self) -> None:
        """Разрешает только игровые поля и не переносит holder/session/auth extras."""
        raw = state()
        secret = "synthetic-private-value"
        raw.update({"holderId": secret, "session": secret, "authorization": secret})
        raw["cards"][0]["token"] = secret
        raw["cards"][0]["layers"][0]["password"] = secret
        raw["waits"][0]["credentials"] = secret
        raw["refreshs"][0][0]["sessionId"] = secret
        exported = normalize_snapshot(raw).to_dict()
        self.assertNotIn(secret, json.dumps(exported))
        self.assertEqual(set(exported), {
            "cards", "cells", "score", "waits", "refreshs", "lockScoreCells", "lockScoreCards",
            "layer_order", "solver_ready",
        })
        self.assertEqual(set(exported["cards"][0]), {"id", "cellId", "layers"})
        self.assertEqual(set(exported["cards"][0]["layers"][0]), {"colour", "count"})
        self.assertEqual(normalize_snapshot(exported), normalize_snapshot(raw))

    def test_empty_required_collections_are_true_empty_snapshots(self) -> None:
        """Не превращает явно пустые поле, очереди и карты блокировок в отсутствие данных."""
        raw = {"cards": [], "cells": [], "score": 0, "waits": [], "refreshs": [], "lockScoreCells": {}}
        snapshot = find_snapshot(raw)
        self.assertEqual(snapshot, BlockStackerSnapshot((), (), 0, (), (), ()))
        self.assertEqual(snapshot.to_dict()["lockScoreCards"], {})
        self.assertEqual(valid_placements(snapshot), ())

    def test_all_six_fields_are_mandatory_and_missing_fields_are_not_deltas(self) -> None:
        """Finder игнорирует неполные объекты, а строгий normalizer отклоняет их."""
        for field in ("cards", "cells", "score", "waits", "refreshs", "lockScoreCells"):
            raw = state()
            del raw[field]
            with self.subTest(field=field):
                self.assert_rejected(raw)
                self.assertIsNone(find_snapshot({"content": raw}))
        self.assertIsNone(find_snapshot({"cards": [], "score": 0}))

    def test_known_containers_and_legacy_pass_dto_json_strings(self) -> None:
        """Принимает root/content/result, прямой passDto (START=2) и passDto.miniGameDto."""
        expected = normalize_snapshot(state())
        encoded = json.dumps(state())
        envelopes = (
            state(), {"content": state()}, {"result": state()}, {"content": encoded},
            {"result": [{"content": state()}]}, {"result": json.dumps([state()])},
            {"passDto": state()}, {"passDto": encoded},
            {"passDto": {"miniGameDto": state()}},
            {"content": {"passDto": {"miniGameDto": encoded}}},
            {"passDto": json.dumps({"miniGameDto": state()})},
        )
        for index, envelope in enumerate(envelopes):
            with self.subTest(index=index):
                self.assertEqual(find_snapshot(envelope), expected)

    def test_unknown_and_sensitive_containers_are_not_searched(self) -> None:
        """Не ищет случайные карточки в auth/payload и не угадывает generic hexa-схему."""
        for envelope in (
            {"authorization": {"content": state()}}, {"payload": state()},
            {"miniGameDto": state()}, {"passDto": {"content": state()}},
            {"passDto": {"result": state()}},
            {"hexa_sort": {"board": [[1, 2]], "topColour": 3}},
        ):
            self.assertIsNone(find_snapshot(envelope))

    def test_first_candidate_order_and_atomic_nested_state(self) -> None:
        """Сохраняет порядок известных ключей и не обходит детей полного кандидата."""
        self.assertEqual(find_snapshot({"result": state(1), "content": state(2)}).score, 1)
        raw = state(3)
        raw["content"] = state(4)
        self.assertEqual(find_snapshot(raw).score, 3)
        raw["score"] = True
        with self.assertRaisesRegex(ValueError, "^Invalid Block Stacker snapshot$"):
            find_snapshot(raw)

    def test_malformed_recognized_candidate_has_constant_safe_finder_error(self) -> None:
        """Не маскирует ошибочный полный DTO последующим верным снимком и не отражает секрет."""
        raw = state()
        raw["score"] = "synthetic-private-value"
        with self.assertRaises(ValueError) as raised:
            find_snapshot({"result": [raw, state(2)]})
        self.assertEqual(str(raised.exception), "Invalid Block Stacker snapshot")

    def test_signed64_ids_scores_and_large_card_lock_keys(self) -> None:
        """Не ограничивает игровые cardId диапазоном 35 клеток либо signed32."""
        raw = state((1 << 63) - 1)
        raw["cards"][0]["id"] = -(1 << 63)
        raw["cards"][0]["layers"] = [{"colour": (1 << 63) - 1, "count": (1 << 63) - 1}]
        raw["lockScoreCards"] = {str((1 << 63) - 1): -(1 << 63), -(1 << 63): 1}
        snapshot = normalize_snapshot(raw)
        self.assertEqual(snapshot.cards[0].card_id, -(1 << 63))
        self.assertEqual(snapshot.score, (1 << 63) - 1)
        self.assertEqual(snapshot.lock_score_cards, ((-(1 << 63), 1), ((1 << 63) - 1, -(1 << 63))))
        raw["lockScoreCards"] = {str(1_000_000_000_000 + index): index for index in range(36)}
        self.assertEqual(len(normalize_snapshot(raw).lock_score_cards), 36)

    def test_integer_overflow_boolean_and_scalar_coercion_are_rejected(self) -> None:
        """Отвергает bool, float, строковые значения и выход за signed64."""
        for invalid in (True, False, 1.0, "1", None, 1 << 63, -(1 << 63) - 1):
            for field in ("score", "id"):
                raw = state()
                if field == "id":
                    raw["cards"][0]["id"] = invalid
                else:
                    raw[field] = invalid
                with self.subTest(field=field, invalid_type=type(invalid).__name__):
                    self.assert_rejected(raw)

    def test_layer_scalars_are_nonnegative_bounded_integers(self) -> None:
        """Проверяет colour/count без выдуманного ограничения цветов или размера стопки 8."""
        for field in ("colour", "count"):
            for invalid in (-1, True, 1.5, "3", 1 << 63):
                raw = state()
                raw["cards"][0]["layers"][0][field] = invalid
                with self.subTest(field=field, invalid_type=type(invalid).__name__):
                    self.assert_rejected(raw)

    def test_cell_ranges_and_booleans_are_checked_in_all_card_collections(self) -> None:
        """Разрешает cellId=0 в очередях, но не на поле, и не принимает bool."""
        for invalid in (0, 36, -1, True, "1"):
            raw = state()
            raw["cards"][0]["cellId"] = invalid
            self.assert_rejected(raw)
        for field in ("waits", "refreshs"):
            for invalid in (36, -1, True):
                raw = state()
                target = raw[field][0][0] if field == "refreshs" else raw[field][0]
                target["cellId"] = invalid
                self.assert_rejected(raw)
        for invalid in (0, 36, True, "1"):
            raw = state()
            raw["cells"] = [invalid]
            self.assert_rejected(raw)
        raw = state()
        raw["waits"][0]["cellId"] = 35
        self.assertEqual(normalize_snapshot(raw).waits[0].cell_id, 35)

    def test_duplicate_board_cells_active_cells_and_normalized_map_keys_are_rejected(self) -> None:
        """Не допускает неоднозначность клетки и алиасы str/int ключей одной блокировки."""
        raw = state()
        raw["cards"][1]["cellId"] = 1
        self.assert_rejected(raw)
        raw = state()
        raw["cells"] = [1, 1]
        self.assert_rejected(raw)
        for field, mapping in (("lockScoreCells", {"1": 0, 1: 1}),
                               ("lockScoreCards", {"123": 0, 123: 1})):
            raw = state()
            raw[field] = mapping
            self.assert_rejected(raw)

    def test_score_maps_validate_key_types_ranges_values_and_aliases(self) -> None:
        """Карты счёта не принимают произвольные строки, bool или ключи вне своего диапазона."""
        bad_maps = (
            ("lockScoreCells", {"36": 0}), ("lockScoreCells", {"0": 0}),
            ("lockScoreCells", {True: 0}), ("lockScoreCells", {"1": True}),
            ("lockScoreCells", {"1": "synthetic-private-value"}),
            ("lockScoreCards", {"9223372036854775808": 0}),
            ("lockScoreCards", {"-9223372036854775809": 0}),
            ("lockScoreCards", {1.0: 0}), ("lockScoreCards", {True: 0}),
            ("lockScoreCards", {"+1": 0}), ("lockScoreCards", {"": 0}),
            ("lockScoreCards", {"\u0661": 0}), ("lockScoreCards", {"1": 1 << 63}),
        )
        for field, mapping in bad_maps:
            raw = state()
            raw[field] = mapping
            with self.subTest(field=field):
                self.assert_rejected(raw)
        raw = state()
        raw["lockScoreCells"] = {"01": 3}
        self.assertEqual(normalize_snapshot(raw).lock_score_cells, ((1, 3),))

    def test_non_list_collections_and_non_mapping_dtos_are_rejected(self) -> None:
        """Не принимает плоские refreshs, tuple вместо JSON-массива и scalar DTO."""
        for field in ("cards", "cells", "waits", "refreshs"):
            raw = state()
            raw[field] = ()
            self.assert_rejected(raw)
        for field in ("lockScoreCells", "lockScoreCards"):
            raw = state()
            raw[field] = []
            self.assert_rejected(raw)
        for field, replacement in (("cards", [1]), ("waits", [False]),
                                   ("refreshs", [card(1, 0)])):
            raw = state()
            raw[field] = replacement
            self.assert_rejected(raw)
        for replacement in (None, {}, [False], [{"color": 1, "count": 2}]):
            raw = state()
            raw["cards"][0]["layers"] = replacement
            self.assert_rejected(raw)

    def test_card_and_layer_required_fields_are_not_inferred(self) -> None:
        """Не подставляет отсутствующие id/cellId/layers/colour/count из других полей."""
        for field in ("id", "cellId", "layers"):
            raw = state()
            del raw["cards"][0][field]
            self.assert_rejected(raw)
        for field in ("colour", "count"):
            raw = state()
            del raw["cards"][0]["layers"][0][field]
            self.assert_rejected(raw)

    def test_collection_safety_limits_accept_boundaries_and_reject_excess(self) -> None:
        """Проверяет технические лимиты 35/16/32/64, не называя их игровыми правилами."""
        for field, accepted, rejected in (
            ("cards", [card(index, index) for index in range(1, 36)], [card(index, index) for index in range(1, 37)]),
            ("cells", list(range(1, 36)), list(range(1, 37))),
            ("waits", [card(index, 0) for index in range(16)], [card(index, 0) for index in range(17)]),
            ("refreshs", [[] for _ in range(32)], [[] for _ in range(33)]),
        ):
            raw = state()
            raw[field] = accepted
            with self.subTest(field=field):
                normalize_snapshot(raw)
                raw[field] = rejected
                self.assert_rejected(raw)
        raw = state()
        raw["refreshs"] = [[card(index, 0) for index in range(64)]]
        self.assertEqual(len(normalize_snapshot(raw).refreshs[0]), 64)
        raw["refreshs"][0].append(card(65, 0))
        self.assert_rejected(raw)
        raw = state()
        raw["cards"][0]["layers"] = [{"colour": index, "count": 0} for index in range(64)]
        self.assertEqual(len(normalize_snapshot(raw).cards[0].layers), 64)
        raw["cards"][0]["layers"].append({"colour": 64, "count": 0})
        self.assert_rejected(raw)

    def test_cards_need_not_be_a_subset_of_cells(self) -> None:
        """Не выдумывает непроверенную связь списка cells с уже занятыми клетками."""
        raw = state()
        raw["cells"] = [3, 9]
        snapshot = normalize_snapshot(raw)
        self.assertEqual([item.cell_id for item in snapshot.cards], [1, 35])
        self.assertEqual(valid_placements(snapshot), (3, 9))

    def test_valid_placements_subtract_cards_and_cell_locks_without_score_inference(self) -> None:
        """Вычитает именно lockScoreCells.keys даже при достигнутом счёте; card locks не клетки."""
        raw = state(10_000)
        raw["cells"] = [9, 8, 3, 2, 1, 15, 35]
        raw["lockScoreCards"] = {"3": 1, "9": 2}
        self.assertEqual(valid_placements(normalize_snapshot(raw)), (3, 9, 15))

    def test_exact_35_cell_geometry_matches_recovered_column_formula(self) -> None:
        """Проверяет каждую из 35 координат без расширения до Matrix35/42."""
        positions = tuple(cell_position(index) for index in range(1, 36))
        self.assertEqual(len(set(positions)), 35)
        for index, position in enumerate(positions, 1):
            q = (index - 1) // 7
            self.assertEqual(position, (q, (index - 1) % 7 - (q % 2)))
        self.assertEqual(cell_position(1), (0, 0))
        self.assertEqual(cell_position(8), (1, -1))
        self.assertEqual(cell_position(22), (3, -1))
        self.assertEqual(cell_position(35), (4, 6))

    def test_neighbors_are_reciprocal_sorted_unique_and_have_exact_boundary_edges(self) -> None:
        """Проверяет обе чётности колонок, взаимность и 82 неориентированных ребра."""
        self.assertEqual(neighbors(1), (2, 8, 9))
        self.assertEqual(neighbors(7), (6, 14))
        self.assertEqual(neighbors(8), (1, 9, 15))
        self.assertEqual(neighbors(9), (1, 2, 8, 10, 15, 16))
        self.assertEqual(neighbors(29), (22, 23, 30))
        self.assertEqual(neighbors(35), (28, 34))
        edges: set[tuple[int, int]] = set()
        for index in range(1, 36):
            adjacent = neighbors(index)
            self.assertEqual(adjacent, tuple(sorted(set(adjacent))))
            self.assertNotIn(index, adjacent)
            self.assertLessEqual(len(adjacent), 6)
            for other in adjacent:
                self.assertIn(index, neighbors(other))
                self.assertTrue(1 <= other <= 35)
                edges.add(tuple(sorted((index, other))))
        self.assertEqual(len(edges), 82)

    def test_geometry_rejects_out_of_range_or_boolean_ids(self) -> None:
        """Геометрия принимает только подтверждённые целые cellId 1..35."""
        for invalid in (0, 36, -1, True, "1", 1.0):
            for helper in (cell_position, neighbors):
                with self.subTest(helper=helper.__name__), self.assertRaises(ValueError):
                    helper(invalid)

    def test_container_depth_four_is_supported_without_searching_deeper(self) -> None:
        """Ограничивает обход известного дерева четырьмя рёбрами контейнеров."""
        nested = state()
        for _ in range(4):
            nested = {"content": nested}
        self.assertEqual(find_snapshot(nested), normalize_snapshot(state()))
        self.assertIsNone(find_snapshot({"content": nested}))

    def test_container_node_budget_never_selects_a_truncated_batch_suffix(self) -> None:
        """Разрешает 64 узла целиком и безопасно отклоняет превышение, не теряя начало списка."""
        supported = {"result": [{"content": state(index)} for index in range(31)]}
        self.assertEqual(find_snapshot(supported).score, 0)
        excessive = {"result": [{"content": state(index)} for index in range(32)]}
        with self.assertRaisesRegex(ValueError, "^Invalid Block Stacker envelope$"):
            find_snapshot(excessive)

    def test_nested_json_string_byte_limits_and_aggregate_budget(self) -> None:
        """Проверяет лимит 64 КиБ на строку и суммарное декодирование известных контейнеров."""
        encoded = json.dumps(state())
        padded = encoded + " " * (64 * 1024 - len(encoded))
        self.assertEqual(find_snapshot({"content": padded}), normalize_snapshot(state()))
        self.assertIsNone(find_snapshot({"content": padded + " "}))
        large_unicode = json.dumps({**state(), "extra": "\u044f" * 32768}, ensure_ascii=False)
        self.assertIsNone(find_snapshot({"content": large_unicode}))
        forty_kib = encoded + " " * (40 * 1024 - len(encoded))
        with self.assertRaisesRegex(ValueError, "^Invalid Block Stacker envelope$"):
            find_snapshot({"content": forty_kib, "result": forty_kib})

    def test_invalid_json_strings_are_not_fake_complete_snapshots(self) -> None:
        """Не извлекает внутренний DTO из повреждённой либо неоднозначной JSON-строки."""
        for encoded in ("not json", '{"cards":[}', json.dumps(state()) + " trailing",
                        '{"cards":[],"cards":[],"cells":[],"score":0,"waits":[],"refreshs":[],"lockScoreCells":{}}'):
            self.assertIsNone(find_snapshot({"content": encoded}))


if __name__ == "__main__":
    unittest.main()
