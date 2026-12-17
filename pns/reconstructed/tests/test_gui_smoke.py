import os
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch


os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

try:
    from PySide6.QtWidgets import QApplication, QPushButton
except ImportError:
    QApplication = None


@unittest.skipUnless(QApplication is not None, "PySide6-Essentials is not installed")
class GuiSmokeTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.app = QApplication.instance() or QApplication([])

    def test_main_window_exposes_reconstructed_solvers_and_the_stacker_monitor(self) -> None:
        from pns_minigamer.core.access import OwnerAccessPolicy
        from pns_minigamer.core.registry import default_registry
        from pns_minigamer.ui.main_window import MainWindow

        registry = default_registry()
        window = MainWindow(registry, OwnerAccessPolicy(registry.ids()))
        try:
            self.assertIn("Owner", window.windowTitle())
            self.assertEqual(window.current_game_id(), "blockudoku")
            self.assertTrue(window.open_button.isEnabled())
            combo_labels = [window.game_combo.itemText(i) for i in range(window.game_combo.count())]
            self.assertEqual(
                combo_labels,
                [
                    "Тетромино Мастер",
                    "Укладка Блоков",
                    "Мастер Самоцветов",
                    "Сортировка Реагентов",
                    "Мастер Подбора",
                    "Сортировка книг",
                    "Дуэль Карт — в разработке",
                    "Главный Коллекционер",
                    "Мастер Пасьянса",
                ],
            )

            solitaire_index = window.game_combo.findData("solitaire")
            window.game_combo.setCurrentIndex(solitaire_index)
            self.assertTrue(window.open_button.isEnabled())

            match3_index = window.game_combo.findData("match3")
            window.game_combo.setCurrentIndex(match3_index)
            self.assertTrue(window.open_button.isEnabled())

            water_sort_index = window.game_combo.findData("flask")
            window.game_combo.setCurrentIndex(water_sort_index)
            self.assertTrue(window.open_button.isEnabled())

            slidris_index = window.game_combo.findData("slidris")
            window.game_combo.setCurrentIndex(slidris_index)
            self.assertTrue(window.open_button.isEnabled())
            self.assertEqual(window.open_button.text(), "Открыть решатель")

            matching_index = window.game_combo.findData("sniffer_3_image")
            window.game_combo.setCurrentIndex(matching_index)
            self.assertTrue(window.open_button.isEnabled())

            tidy_index = window.game_combo.findData("tidy_master")
            window.game_combo.setCurrentIndex(tidy_index)
            self.assertTrue(window.open_button.isEnabled())
            window.title_combo.setCurrentIndex(window.title_combo.findData("puzzles_conquest"))
            self.assertTrue(window.open_button.isEnabled())
            window.title_combo.setCurrentIndex(window.title_combo.findData("ant_legion"))
            self.assertFalse(window.open_button.isEnabled())
            window.title_combo.setCurrentIndex(window.title_combo.findData("puzzles_survival"))
            self.assertTrue(window.open_button.isEnabled())

            hexa_index = window.game_combo.findData("hexa_sort")
            window.game_combo.setCurrentIndex(hexa_index)
            self.assertTrue(window.open_button.isEnabled())
            self.assertEqual(window.open_button.text(), "Открыть решатель")
            self.assertFalse(window.source_combo.isEnabled())
            self.assertEqual(window.source_combo.currentData(), "traffic")
            self.assertEqual(window.status.text(), "Готово к локальному запуску без сети.")
            window.title_combo.setCurrentIndex(window.title_combo.findData("puzzles_conquest"))
            self.assertFalse(window.open_button.isEnabled())
            self.assertIn("Укладка Блоков", window.status.text())
            window.title_combo.setCurrentIndex(window.title_combo.findData("ant_legion"))
            self.assertFalse(window.open_button.isEnabled())
            window.title_combo.setCurrentIndex(window.title_combo.findData("puzzles_survival"))
            self.assertTrue(window.open_button.isEnabled())
            window.game_combo.setCurrentIndex(matching_index)
            self.assertTrue(window.source_combo.isEnabled())
            self.assertEqual(window.source_combo.currentData(), "manual")
        finally:
            window.close()

    def test_main_window_opens_real_stacker_window_without_capture(self) -> None:
        """Нажатие активной кнопки открывает настоящий монитор, а не placeholder solver."""
        from pns_minigamer.core.access import OwnerAccessPolicy
        from pns_minigamer.core.registry import default_registry
        from pns_minigamer.ui.block_stacker_window import BlockStackerWindow
        from pns_minigamer.ui.main_window import MainWindow

        registry = default_registry()
        window = MainWindow(registry, OwnerAccessPolicy(registry.ids()))
        try:
            window.game_combo.setCurrentIndex(window.game_combo.findData("hexa_sort"))
            with patch("pns_minigamer.ui.block_stacker_window.list_capture_adapters", return_value=()), \
                    patch("pns_minigamer.ui.block_stacker_capture_controller.QProcess.start") as start:
                window.open_button.click()
            self.assertEqual(len(window._solver_windows), 1)
            monitor = window._solver_windows[0]
            self.assertIsInstance(monitor, BlockStackerWindow)
            self.assertFalse(monitor.capture_controller.running)
            self.assertIsNone(monitor.snapshot)
            start.assert_not_called()
        finally:
            for monitor in window._solver_windows:
                monitor.close()
            window.close()

    def test_stacker_direct_open_respects_policy_and_supported_title(self) -> None:
        """Прямой вызов slot не обходит ограничения disabled кнопки."""
        from pns_minigamer.core.access import OwnerAccessPolicy
        from pns_minigamer.core.registry import default_registry
        from pns_minigamer.ui.main_window import MainWindow

        registry = default_registry()
        for allowed, title in ((False, "puzzles_survival"), (True, "puzzles_conquest"), (True, "ant_legion")):
            with self.subTest(allowed=allowed, title=title):
                access = OwnerAccessPolicy(registry.ids() if allowed else ())
                window = MainWindow(registry, access)
                try:
                    window.game_combo.setCurrentIndex(window.game_combo.findData("hexa_sort"))
                    window.title_combo.setCurrentIndex(window.title_combo.findData(title))
                    with patch("pns_minigamer.ui.main_window.BlockStackerWindow") as create:
                        window.open_solver()
                    create.assert_not_called()
                    self.assertFalse(window.open_button.isEnabled())
                    self.assertEqual(window._solver_windows, [])
                finally:
                    window.close()

    def test_matching_master_assistant_navigation_is_manual_only(self) -> None:
        from pns_minigamer.ui.matching_master_window import MatchingMasterWindow

        with tempfile.TemporaryDirectory() as folder, patch.object(
            MatchingMasterWindow, "_capture_root", return_value=Path(folder),
        ):
            window = MatchingMasterWindow()
            try:
                self.assertFalse(window.capture_controller.running)
                self.assertGreaterEqual(window.source_combo.findData("ldplayer"), 0)
                self.assertEqual(window.interface_combo.itemData(0), "auto")
                window._manual_steps = [
                    {"tile_id": 1, "config_id": "A", "x": 2, "y": 3, "pos": 1},
                    {"tile_id": 2, "config_id": "B", "x": 4, "y": 5, "pos": 2},
                ]
                window._step_index = 0
                window._show_step()
                self.assertIn("tile=1", window.current_step.text())
                self.assertEqual(window.board_view.current_tile_id, 1)
                window.next_step()
                self.assertIn("tile=2", window.current_step.text())
                self.assertEqual(window.board_view.current_tile_id, 2)
                window.previous_step()
                self.assertIn("tile=1", window.current_step.text())
                window._set_solution_status("no_solution", "Решение не найдено")
                self.assertIn("Решение не найдено", window.solution_status.text())
            finally:
                window.close()

    def test_tetromino_updates_field_without_step_confirmation(self) -> None:
        from pns_minigamer.ui.blockudoku_window import BlockudokuWindow

        with tempfile.TemporaryDirectory() as folder, patch.object(
            BlockudokuWindow, "_capture_path", return_value=Path(folder) / "state.json",
        ), patch.object(
            BlockudokuWindow, "_diagnostics_path", return_value=Path(folder) / "diagnostics.json",
        ):
            window = BlockudokuWindow()
            try:
                self.assertFalse(window.capture_controller.running)
                self.assertTrue(window.auto_solve.isChecked())
                self.assertFalse(window.state.track_recommendations)
                self.assertGreaterEqual(window.source_combo.findData("ldplayer"), 0)
                self.assertGreaterEqual(window.interface_combo.count(), 1)
                self.assertEqual(window.interface_combo.itemData(0), "auto")
                self.assertNotIn("Шаг выполнен", [button.text() for button in window.findChildren(QPushButton)])
                window.auto_solve.setChecked(False)
                window._capture_state_ready({
                    "kind": "full_state", "board_current": True,
                    "board": {"size": 9, "occupied_pairs": [[2, 3]]},
                    "pieces_current": True,
                    "pieces": [{"slot": 3, "shape_id": 1, "cells_xy_unconfirmed": [[0, 0]]}],
                    "passScore": 0,
                })
                self.assertEqual(window.board_view.current_board.rows[2][3], 1)
                self.assertEqual(window.board_view._slots, (3,))
                window.solve_puzzle()
                self.assertTrue(window.search_worker.wait(12000))
                self.app.processEvents()
                self.assertIsNotNone(window.result)
                self.assertIn("слот 3", window.current_step.text())
            finally:
                window.close()

    def test_water_sort_window_opens_from_main_window_without_capture(self) -> None:
        from pns_minigamer.core.access import OwnerAccessPolicy
        from pns_minigamer.core.registry import default_registry
        from pns_minigamer.ui.main_window import MainWindow
        from pns_minigamer.ui.water_sort_window import WaterSortWindow

        registry = default_registry()
        window = MainWindow(registry, OwnerAccessPolicy(registry.ids()))
        try:
            window.game_combo.setCurrentIndex(window.game_combo.findData("flask"))
            with patch("pns_minigamer.ui.water_sort_window.list_capture_adapters", return_value=()), patch(
                "pns_minigamer.ui.water_sort_capture_controller.QProcess.start"
            ) as start:
                window.open_button.click()
            self.assertEqual(len(window._solver_windows), 1)
            solver = window._solver_windows[0]
            self.assertIsInstance(solver, WaterSortWindow)
            self.assertFalse(solver.capture_controller.running)
            self.assertGreaterEqual(solver.source_combo.findData("ldplayer"), 0)
            self.assertEqual(solver.interface_combo.itemData(0), "auto")
            start.assert_not_called()
            solver.load_json_to_board()
            if solver.search_worker is not None:
                self.assertTrue(solver.search_worker.wait(10000))
            self.app.processEvents()
            self.assertEqual(len(solver.board_view.bottles), 3)
            self.assertIn("Колба", solver.play_hint.text())
        finally:
            for solver in window._solver_windows:
                solver.close()
            window.close()

    def test_gem_master_window_opens_from_main_window_without_capture(self) -> None:
        from pns_minigamer.core.access import OwnerAccessPolicy
        from pns_minigamer.core.registry import default_registry
        from pns_minigamer.ui.gem_master_window import GemMasterWindow
        from pns_minigamer.ui.main_window import MainWindow

        registry = default_registry()
        window = MainWindow(registry, OwnerAccessPolicy(registry.ids()))
        try:
            window.game_combo.setCurrentIndex(window.game_combo.findData("slidris"))
            with patch("pns_minigamer.ui.gem_master_window.list_capture_adapters", return_value=()), patch(
                "pns_minigamer.ui.gem_master_capture_controller.QProcess.start"
            ) as start:
                window.open_button.click()
            self.assertEqual(len(window._solver_windows), 1)
            solver = window._solver_windows[0]
            self.assertIsInstance(solver, GemMasterWindow)
            self.assertFalse(solver.capture_controller.running)
            self.assertGreaterEqual(solver.source_combo.findData("ldplayer"), 0)
            self.assertEqual(solver.interface_combo.itemData(0), "auto")
            start.assert_not_called()

            solver.load_json_to_board()
            if solver.search_worker is not None:
                self.assertTrue(solver.search_worker.wait(10000))
            self.app.processEvents()
            self.assertEqual(len(solver.board_view.blocks), 3)
            self.assertEqual(solver.board_view.refresh_queue, (1002, 2321))
            self.assertIn("Блок #", solver.play_hint.text())

            # Verify expanded 10-row live refresh buffer + overflow rendering
            ten_rows = [1002, 2321, 1439, 3507, 1416, 2344, 1002, 2321, 1439, 3507]
            solver.board_view.set_board(
                solver.board_view.blocks,
                refresh_queue=ten_rows,
                increase_id=60,
                random_seed=13,
            )
            decoded = solver.board_view._decode_buffer_rows()
            self.assertEqual(len(decoded), 10)
            self.assertEqual(decoded[0][1][0][0], 61)
            scene_texts = [
                item.toPlainText()
                for item in solver.board_view.scene.items()
                if hasattr(item, "toPlainText")
            ]
            self.assertIn("Буфер очереди (10 строк)", scene_texts)
            self.assertIn("+10", scene_texts)

            # Verify >12 rows caps visual height and displays overflow summary
            solver.board_view.set_board(
                solver.board_view.blocks,
                refresh_queue=ten_rows + [1416, 2344, 1002, 2321],
                increase_id=60,
                random_seed=13,
            )
            overflow_texts = [
                item.toPlainText()
                for item in solver.board_view.scene.items()
                if hasattr(item, "toPlainText")
            ]
            self.assertTrue(any("ещё 2 строк" in t for t in overflow_texts))
        finally:
            for solver in window._solver_windows:
                solver.close()
            window.close()

    def test_solitaire_window_opens_from_main_window_without_capture(self) -> None:
        from pns_minigamer.core.access import OwnerAccessPolicy
        from pns_minigamer.core.registry import default_registry
        from pns_minigamer.ui.main_window import MainWindow
        from pns_minigamer.ui.solitaire_window import SolitaireWindow

        registry = default_registry()
        window = MainWindow(registry, OwnerAccessPolicy(registry.ids()))
        try:
            window.game_combo.setCurrentIndex(window.game_combo.findData("solitaire"))
            with patch("pns_minigamer.ui.solitaire_window.list_capture_adapters", return_value=()), patch(
                "pns_minigamer.ui.solitaire_capture_controller.QProcess.start"
            ) as start:
                window.open_button.click()
            self.assertEqual(len(window._solver_windows), 1)
            solver = window._solver_windows[0]
            self.assertIsInstance(solver, SolitaireWindow)
            self.assertFalse(solver.capture_controller.running)
            self.assertGreaterEqual(solver.source_combo.findData("ldplayer"), 0)
            self.assertEqual(solver.interface_combo.itemData(0), "auto")
            start.assert_not_called()

            solver.load_json_to_board()
            if solver.search_worker is not None:
                self.assertTrue(solver.search_worker.wait(10000))
            self.app.processEvents()
            self.assertEqual(len(solver.board_view.pyramid), 3)
            self.assertEqual(len(solver.board_view.deck), 2)
            self.assertIsNotNone(solver.board_view.active_card)
            self.assertIn("Шаг 1/2", solver.play_hint.text())
            self.assertIn("6♣ (#1)", solver.play_hint.text())

            scene_texts = [
                item.toPlainText()
                for item in solver.board_view.scene.items()
                if hasattr(item, "toPlainText")
            ]
            self.assertTrue(any("Колода запаса: 2" in t for t in scene_texts))
            self.assertTrue(any("Серия комбо: 1 / 5" in t for t in scene_texts))
        finally:
            for solver in window._solver_windows:
                solver.close()
            window.close()

    def test_tidy_master_window_opens_from_main_window_without_capture(self) -> None:
        from pns_minigamer.core.access import OwnerAccessPolicy
        from pns_minigamer.core.registry import default_registry
        from pns_minigamer.ui.main_window import MainWindow
        from pns_minigamer.ui.tidy_master_window import TidyMasterWindow

        registry = default_registry()
        window = MainWindow(registry, OwnerAccessPolicy(registry.ids()))
        try:
            window.game_combo.setCurrentIndex(window.game_combo.findData("tidy_master"))
            window.title_combo.setCurrentIndex(window.title_combo.findData("puzzles_conquest"))
            with patch("pns_minigamer.ui.tidy_master_window.list_capture_adapters", return_value=()), patch(
                "pns_minigamer.ui.tidy_master_capture_controller.QProcess.start"
            ) as start:
                window.open_button.click()
            self.assertEqual(len(window._solver_windows), 1)
            solver = window._solver_windows[0]
            self.assertIsInstance(solver, TidyMasterWindow)
            self.assertFalse(solver.capture_controller.running)
            self.assertEqual(solver.board_view.title_id, "puzzles_conquest")
            self.assertGreaterEqual(solver.source_combo.findData("auto"), 0)
            self.assertGreaterEqual(solver.source_combo.findData("pc"), 0)
            self.assertGreaterEqual(solver.source_combo.findData("ldplayer"), 0)
            self.assertEqual(solver.interface_combo.itemData(0), "auto")
            start.assert_not_called()

            solver.load_json_to_board()
            if solver.search_worker is not None:
                self.assertTrue(solver.search_worker.wait(10000))
            self.app.processEvents()
            self.assertEqual(len(solver.board_view.stacks), 3)
            self.assertIn("стопку #", solver.play_hint.text())

            # Ant Legion must block direct open_solver() for tidy_master
            window.title_combo.setCurrentIndex(window.title_combo.findData("ant_legion"))
            window.open_solver()
            self.assertEqual(len(window._solver_windows), 1)
        finally:
            for solver in window._solver_windows:
                solver.close()
            window.close()


if __name__ == "__main__":
    unittest.main()
