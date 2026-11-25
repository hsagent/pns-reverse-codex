import ast
import unittest
from pathlib import Path

from pns_minigamer.core.config import AppConfig
from pns_minigamer.core.registry import default_registry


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
        implemented = [game.game_id for game in default_registry() if game.implemented]
        self.assertEqual(
            implemented,
            ["blockudoku", "flask", "sniffer_3_image", "match3", "solitaire"],
        )

    def test_block_stacker_monitor_is_launchable_but_not_an_implemented_solver(self) -> None:
        """Разделяет настоящий stage-1 монитор, готовый solver и неподдержанные основные игры."""
        game = default_registry().get("hexa_sort")
        self.assertFalse(game.implemented)
        self.assertTrue(game.monitor_available)
        self.assertTrue(game.launchable)
        self.assertEqual(game.data_sources, ("traffic",))
        self.assertEqual(game.compatible_titles, ("puzzles_survival",))
        self.assertEqual(game.to_dict()["monitor_available"], True)
        self.assertFalse(game.to_dict()["implemented"])
        self.assertFalse(default_registry().get("slidris").launchable)

    def test_all_project_sources_parse_without_importing_gui(self) -> None:
        source_root = Path(__file__).parents[1] / "pns_minigamer"
        for source in source_root.rglob("*.py"):
            with self.subTest(source=source):
                ast.parse(source.read_text(encoding="utf-8"), filename=str(source))


if __name__ == "__main__":
    unittest.main()
