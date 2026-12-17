import ast
import unittest
from pathlib import Path

from pns_minigamer.core.config import AppConfig
from pns_minigamer.core.registry import GameDescriptor, default_registry


class ConfigAndSourceTests(unittest.TestCase):
    def test_owner_defaults_disable_external_services(self) -> None:
        config = AppConfig()
        self.assertFalse(config.capture_enabled)
        self.assertFalse(config.sync_enabled)
        self.assertFalse(config.updates_enabled)

    def test_unknown_config_field_is_rejected(self) -> None:
        with self.assertRaises(ValueError):
            AppConfig.from_dict({"language": "ru", "token": "not-allowed"})

    def test_registry_reports_reconstructed_games_as_implemented(self) -> None:
        registry = default_registry()
        implemented = [game.game_id for game in registry if game.implemented]
        self.assertEqual(
            implemented,
            [
                "blockudoku",
                "hexa_sort",
                "slidris",
                "flask",
                "sniffer_3_image",
                "tidy_master",
                "match3",
                "solitaire",
            ],
        )
        self.assertEqual(
            {game.game_id: game.name for game in registry},
            {
                "blockudoku": "Тетромино Мастер",
                "hexa_sort": "Укладка Блоков",
                "slidris": "Мастер Самоцветов",
                "flask": "Сортировка Реагентов",
                "sniffer_3_image": "Мастер Подбора",
                "tidy_master": "Сортировка книг",
                "card_duel": "Дуэль Карт",
                "match3": "Главный Коллекционер",
                "solitaire": "Мастер Пасьянса",
            },
        )

    def test_block_stacker_solver_uses_traffic_monitor_and_puzzles_survival_only(self) -> None:
        """Проверяет параметры «Укладки Блоков» и совместимость launchable для monitor-only режима."""
        game = default_registry().get("hexa_sort")
        self.assertTrue(game.implemented)
        self.assertTrue(game.monitor_available)
        self.assertTrue(game.launchable)
        self.assertEqual(game.data_sources, ("traffic",))
        self.assertEqual(game.compatible_titles, ("puzzles_survival",))
        self.assertEqual(game.to_dict()["monitor_available"], True)
        self.assertTrue(game.to_dict()["implemented"])
        stage1_only = GameDescriptor("demo", "Демо", False, ("traffic",), ("puzzles_survival",), monitor_available=True)
        self.assertTrue(stage1_only.launchable)
        self.assertTrue(default_registry().get("slidris").launchable)
        self.assertTrue(default_registry().get("tidy_master").launchable)
        self.assertFalse(default_registry().get("card_duel").launchable)

    def test_all_project_sources_parse_without_importing_gui(self) -> None:
        source_root = Path(__file__).parents[1] / "pns_minigamer"
        for source in source_root.rglob("*.py"):
            with self.subTest(source=source):
                ast.parse(source.read_text(encoding="utf-8"), filename=str(source))


if __name__ == "__main__":
    unittest.main()
