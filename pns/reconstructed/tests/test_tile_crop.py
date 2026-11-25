import os
import tempfile
import unittest
from pathlib import Path


os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

from PySide6.QtCore import QRectF
from PySide6.QtGui import QColor, QImage
from PySide6.QtWidgets import QApplication

from pns_minigamer.ui.matching_board import MatchingBoardView
from pns_minigamer.ui.tile_crop_dialog import CropGraphicsView, TileCropDialog


class TileCropTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.app = QApplication.instance() or QApplication([])

    def test_crop_view_returns_exact_selection(self) -> None:
        image = QImage(120, 100, QImage.Format.Format_ARGB32)
        image.fill(QColor("#ff0000"))
        view = CropGraphicsView()
        try:
            view.set_image(image)
            view.set_selection(QRectF(10, 20, 30, 40))
            cropped = view.cropped_image()
            self.assertEqual((cropped.width(), cropped.height()), (30, 40))
            self.assertEqual(cropped.pixelColor(0, 0), QColor("#ff0000"))
        finally:
            view.close()

    def test_dialog_saves_numbered_png_and_board_loads_it(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            assets = Path(temporary) / "tiles"
            image = QImage(100, 100, QImage.Format.Format_ARGB32)
            image.fill(QColor("#3366ff"))
            dialog = TileCropDialog(assets)
            board = MatchingBoardView(assets_dir=assets)
            try:
                dialog.view.set_image(image)
                dialog.view.set_selection(QRectF(5, 6, 60, 70))
                dialog.config_spin.setValue(1)
                path = dialog.save_selected()
                self.assertEqual(path.name, "01.png")
                self.assertTrue(path.is_file())

                board.set_snapshot(
                    {
                        "tiles": [
                            {"id": 1, "configId": 1, "x": 1, "y": 1, "pos": 1, "blockers": []}
                        ],
                        "buffer": [1],
                    }
                )
                self.assertIsNotNone(board._items[1].image)
                self.assertFalse(board._items[1].color_text.isVisible())
                board.set_plan([{"tile_id": 1}], 0)
                self.assertTrue(board._items[1].highlight.isVisible())
                self.assertEqual(board._items[1].image.opacity(), 1.0)
            finally:
                dialog.close()
                board.close()


if __name__ == "__main__":
    unittest.main()
