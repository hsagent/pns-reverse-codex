from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Any, Mapping, Sequence

from PySide6.QtCore import Qt
from PySide6.QtGui import QBrush, QColor, QFont, QPen, QPixmap
from PySide6.QtWidgets import (
    QGraphicsPixmapItem,
    QGraphicsRectItem,
    QGraphicsScene,
    QGraphicsSimpleTextItem,
    QGraphicsView,
)


TILE_WIDTH = 68
TILE_HEIGHT = 78
X_STEP = 52
Y_STEP = 42


@dataclass(slots=True)
class TileGraphics:
    rectangle: QGraphicsRectItem
    color_text: QGraphicsSimpleTextItem
    image: QGraphicsPixmapItem | None
    highlight: QGraphicsRectItem


class MatchingBoardView(QGraphicsView):
    def __init__(self, parent=None, assets_dir: Path | None = None) -> None:
        super().__init__(parent)
        self.setScene(QGraphicsScene(self))
        self.setMinimumSize(560, 420)
        self.setBackgroundBrush(QBrush(QColor("#20242b")))
        self.setDragMode(QGraphicsView.DragMode.ScrollHandDrag)
        self.assets_dir = assets_dir or Path(__file__).resolve().parents[2] / "assets" / "matching_master" / "tiles"
        self._tiles: dict[int, dict[str, Any]] = {}
        self._buffer: tuple[Any, ...] = ()
        self._items: dict[int, TileGraphics] = {}
        self._steps: list[Mapping[str, Any]] = []
        self._step_index = 0

    @property
    def current_tile_id(self) -> int | None:
        if not self._steps:
            return None
        return int(self._steps[self._step_index]["tile_id"])

    def set_snapshot(self, payload: Mapping[str, Any]) -> None:
        raw_tiles = payload.get("tiles", [])
        self._tiles = {int(tile["id"]): dict(tile) for tile in raw_tiles}
        self._buffer = tuple(payload.get("buffer", []))
        self._steps = []
        self._step_index = 0
        self._draw(self._buffer)

    def reload_icons(self) -> None:
        self._draw(self._buffer)

    def resizeEvent(self, event) -> None:
        super().resizeEvent(event)
        if not self.scene().sceneRect().isEmpty():
            self.fitInView(self.scene().sceneRect(), Qt.AspectRatioMode.KeepAspectRatio)

    def set_plan(self, steps: Sequence[Mapping[str, Any]], step_index: int = 0) -> None:
        self._steps = [dict(step) for step in steps]
        self._step_index = max(0, min(step_index, max(0, len(self._steps) - 1)))
        self._update_highlights()

    def set_step_index(self, step_index: int) -> None:
        if not self._steps:
            self._step_index = 0
        else:
            self._step_index = max(0, min(step_index, len(self._steps) - 1))
        self._update_highlights()

    def _draw(self, buffer: Sequence[Any]) -> None:
        scene = self.scene()
        scene.clear()
        self._items.clear()
        if not self._tiles:
            scene.addText("Нет загруженных плиток", QFont("Segoe UI", 12))
            return
        min_x = min(int(tile.get("x", 0)) for tile in self._tiles.values())
        min_y = min(int(tile.get("y", 0)) for tile in self._tiles.values())
        max_y = max(int(tile.get("y", 0)) for tile in self._tiles.values())

        for tile_id, tile in sorted(
            self._tiles.items(),
            key=lambda item: (-int(item[1].get("pos", 0)), item[0]),
        ):
            x = int(tile.get("x", 0))
            y = int(tile.get("y", 0))
            pos = int(tile.get("pos", 0))
            config_id = tile.get("configId", 0)
            pixel_x = (x - min_x) * X_STEP + max(0, pos - 1) * 2
            pixel_y = (y - min_y) * Y_STEP + max(0, pos - 1) * 2
            rectangle = scene.addRect(
                pixel_x,
                pixel_y,
                TILE_WIDTH,
                TILE_HEIGHT,
                self._normal_pen(config_id),
                QBrush(self._tile_color(config_id)),
            )
            rectangle.setZValue(1000 - pos)
            rectangle.setToolTip(
                f"tile={tile_id}; config={config_id}; x={x}; y={y}; pos={pos}; "
                f"blockers={tile.get('blockers', [])}"
            )
            color_text = scene.addSimpleText("?" if config_id in (0, None, "") else str(config_id))
            color_text.setFont(QFont("Segoe UI", 20, QFont.Weight.Bold))
            color_text.setBrush(QBrush(QColor("#11151a")))
            color_text.setPos(pixel_x + 25, pixel_y + 22)
            color_text.setZValue(1100 - pos)
            image_item: QGraphicsPixmapItem | None = None
            icon = self._icon_pixmap(config_id)
            if icon is not None:
                scaled = icon.scaled(
                    TILE_WIDTH - 6,
                    TILE_HEIGHT - 6,
                    Qt.AspectRatioMode.IgnoreAspectRatio,
                    Qt.TransformationMode.SmoothTransformation,
                )
                image_item = scene.addPixmap(scaled)
                image_item.setPos(pixel_x + 3, pixel_y + 3)
                image_item.setZValue(1050 - pos)
                color_text.setVisible(False)
            highlight = scene.addRect(
                pixel_x - 3,
                pixel_y - 3,
                TILE_WIDTH + 6,
                TILE_HEIGHT + 6,
                QPen(QColor("#39ff66"), 5),
                QBrush(Qt.BrushStyle.NoBrush),
            )
            highlight.setZValue(6000)
            highlight.setVisible(False)
            self._items[tile_id] = TileGraphics(rectangle, color_text, image_item, highlight)

        buffer_y = (max_y - min_y + 2) * Y_STEP + TILE_HEIGHT
        title = scene.addSimpleText(f"Буфер: {len(buffer)}/7")
        title.setFont(QFont("Segoe UI", 12))
        title.setBrush(QBrush(QColor("#e7e9ed")))
        title.setPos(0, buffer_y - 25)
        for index, config_id in enumerate(buffer):
            x = index * (TILE_WIDTH + 8)
            scene.addRect(
                x,
                buffer_y,
                TILE_WIDTH,
                TILE_HEIGHT,
                QPen(QColor("#b5bdc9"), 2),
                QBrush(self._tile_color(config_id)),
            )
            icon = self._icon_pixmap(config_id)
            if icon is not None:
                image = scene.addPixmap(
                    icon.scaled(
                        TILE_WIDTH - 6,
                        TILE_HEIGHT - 6,
                        Qt.AspectRatioMode.IgnoreAspectRatio,
                        Qt.TransformationMode.SmoothTransformation,
                    )
                )
                image.setPos(x + 3, buffer_y + 3)
            else:
                text = scene.addSimpleText(str(config_id))
                text.setFont(QFont("Segoe UI", 18, QFont.Weight.Bold))
                text.setPos(x + 27, buffer_y + 24)

        scene.setSceneRect(scene.itemsBoundingRect().adjusted(-20, -20, 20, 20))
        self.fitInView(scene.sceneRect(), Qt.AspectRatioMode.KeepAspectRatio)
        self._update_highlights()

    def _update_highlights(self) -> None:
        path_ids = [int(step["tile_id"]) for step in self._steps]
        done = set(path_ids[: self._step_index])
        current = self.current_tile_id
        remaining = set(self._tiles) - done
        for tile_id, item in self._items.items():
            tile = self._tiles[tile_id]
            config_id = tile.get("configId", 0)
            active_blockers = set(int(value) for value in tile.get("blockers", [])) & remaining
            accessible = not active_blockers
            item.rectangle.setOpacity(1.0)
            item.highlight.setVisible(False)
            item.color_text.setOpacity(1.0)
            if item.image is not None:
                item.image.setOpacity(1.0)
            item.color_text.setVisible((accessible or tile_id == current) and item.image is None)
            item.rectangle.setZValue(1000 - int(tile.get("pos", 0)))
            if tile_id in done:
                opacity = 0.22
                item.rectangle.setOpacity(opacity)
                item.color_text.setVisible(False)
                if item.image is not None:
                    item.image.setOpacity(opacity)
                item.rectangle.setPen(QPen(QColor("#68707d"), 1))
            elif tile_id == current:
                item.rectangle.setPen(self._normal_pen(config_id))
                item.highlight.setVisible(True)
            else:
                opacity = 1.0 if accessible else 0.48
                item.rectangle.setOpacity(opacity)
                if item.image is not None:
                    item.image.setOpacity(opacity)
                item.rectangle.setPen(self._normal_pen(config_id))

    def _icon_pixmap(self, config_id: Any) -> QPixmap | None:
        if config_id in (0, None, ""):
            return None
        try:
            path = self.assets_dir / f"{int(config_id):02d}.png"
        except (TypeError, ValueError):
            return None
        if not path.is_file():
            return None
        pixmap = QPixmap(str(path))
        return None if pixmap.isNull() else pixmap

    @staticmethod
    def _normal_pen(config_id: Any) -> QPen:
        if config_id in (0, None, ""):
            pen = QPen(QColor("#9299a5"), 2, Qt.PenStyle.DashLine)
        else:
            pen = QPen(QColor("#3a414d"), 1)
        return pen

    @staticmethod
    def _tile_color(config_id: Any) -> QColor:
        if config_id in (0, None, ""):
            return QColor("#737b87")
        try:
            hue = (int(config_id) * 47) % 360
        except (TypeError, ValueError):
            hue = sum(ord(character) for character in str(config_id)) % 360
        return QColor.fromHsv(hue, 125, 235)
