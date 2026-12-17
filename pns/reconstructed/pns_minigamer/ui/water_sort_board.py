from __future__ import annotations

import hashlib
from typing import Sequence

from PySide6.QtCore import QRectF, Qt
from PySide6.QtGui import QBrush, QColor, QFont, QPainter, QPainterPath, QPen
from PySide6.QtWidgets import QGraphicsScene, QGraphicsView

from ..core.water_sort import (
    Color,
    WATER_SORT_PALETTE,
    _is_complete_known_bottle,
    is_unknown_color,
)
from ..core.water_sort_capture import WaterSortBottle


COLUMNS_PER_ROW = 6
BOTTLE_WIDTH = 74.0
LAYER_HEIGHT = 28.0
NECK_HEIGHT = 14.0
BASE_PAD = 8.0
H_GAP = 26.0
V_GAP = 54.0


def color_rgb_and_label(color: Color) -> tuple[QColor, str]:
    """Возвращает цвет заливки и короткую метку слоя (для 0/'?' — знак '?')."""
    if is_unknown_color(color):
        _name, rgb = WATER_SORT_PALETTE[0]
        return QColor(*rgb), "?"
    if type(color) is int and color in WATER_SORT_PALETTE:
        _name, rgb = WATER_SORT_PALETTE[color]
        return QColor(*rgb), str(color)
    if type(color) is int:
        hue = (color * 47) % 360
        return QColor.fromHsv(hue, 175, 220), str(color)
    text = str(color)
    named = {
        "R": (229, 98, 125),
        "RED": (229, 98, 125),
        "B": (93, 166, 228),
        "BLUE": (71, 60, 198),
        "G": (63, 214, 120),
        "GREEN": (63, 214, 120),
        "Y": (255, 215, 0),
        "YELLOW": (255, 215, 0),
        "O": (234, 134, 36),
        "P": (135, 49, 206),
    }
    upper = text.upper()
    if upper in named:
        return QColor(*named[upper]), text[:3]
    digest = hashlib.sha256(text.encode("utf-8")).digest()
    hue = int.from_bytes(digest[:2], "big") % 360
    return QColor.fromHsv(hue, 165, 215), text[:3]


def _contrast_text_color(fill: QColor) -> QColor:
    luminance = 0.299 * fill.red() + 0.587 * fill.green() + 0.114 * fill.blue()
    return QColor("#101419") if luminance >= 145 else QColor("#f4f7fb")


class WaterSortBoardView(QGraphicsView):
    """Отрисовывает фактическое состояние колб в сетке игры (до 6 колб в ряду)."""

    def __init__(self, parent=None) -> None:
        super().__init__(parent)
        self.setScene(QGraphicsScene(self))
        self.setMinimumSize(520, 320)
        self.setBackgroundBrush(QBrush(QColor("#1c2026")))
        self.setRenderHints(
            QPainter.RenderHint.Antialiasing | QPainter.RenderHint.TextAntialiasing
        )
        self._bottles: tuple[WaterSortBottle, ...] = ()
        self._highlight: tuple[int, int] | None = None  # (source_idx, dest_idx)

    @property
    def bottles(self) -> tuple[WaterSortBottle, ...]:
        return self._bottles

    @property
    def highlighted_pour(self) -> tuple[int, int] | None:
        return self._highlight

    @property
    def highlighted_display_pour(self) -> tuple[int, int] | None:
        if self._highlight is None:
            return None
        src_idx, dst_idx = self._highlight
        if not (0 <= src_idx < len(self._bottles) and 0 <= dst_idx < len(self._bottles)):
            return None
        return (
            self._bottles[src_idx].display_number,
            self._bottles[dst_idx].display_number,
        )

    def set_bottles(
        self,
        bottles: Sequence[WaterSortBottle],
        *,
        highlight: tuple[int, int] | None = None,
    ) -> None:
        self._bottles = tuple(bottles)
        self._highlight = highlight
        self._redraw()

    def set_highlight(self, highlight: tuple[int, int] | None) -> None:
        if self._highlight != highlight:
            self._highlight = highlight
            self._redraw()

    def resizeEvent(self, event) -> None:
        super().resizeEvent(event)
        self._fit_scene()

    def _fit_scene(self) -> None:
        rect = self.scene().sceneRect()
        if not rect.isEmpty():
            self.fitInView(rect, Qt.AspectRatioMode.KeepAspectRatio)

    def _redraw(self) -> None:
        scene = self.scene()
        scene.clear()
        if not self._bottles:
            placeholder = scene.addText(
                "Нет загруженных колб",
                QFont("Segoe UI", 12),
            )
            placeholder.setDefaultTextColor(QColor("#8e98a8"))
            scene.setSceneRect(placeholder.boundingRect().adjusted(-24, -24, 24, 24))
            self._fit_scene()
            return

        max_capacity = max(max(4, bottle.capacity) for bottle in self._bottles)
        body_height = max_capacity * LAYER_HEIGHT + NECK_HEIGHT + BASE_PAD
        total_cols = min(COLUMNS_PER_ROW, len(self._bottles))
        full_row_width = total_cols * BOTTLE_WIDTH + max(0, total_cols - 1) * H_GAP

        src_idx = self._highlight[0] if self._highlight is not None else -1
        dst_idx = self._highlight[1] if self._highlight is not None else -1

        for index, bottle in enumerate(self._bottles):
            row = index // COLUMNS_PER_ROW
            col = index % COLUMNS_PER_ROW
            row_start = row * COLUMNS_PER_ROW
            row_count = min(COLUMNS_PER_ROW, len(self._bottles) - row_start)
            row_width = row_count * BOTTLE_WIDTH + max(0, row_count - 1) * H_GAP
            row_offset_x = (full_row_width - row_width) / 2.0

            x = row_offset_x + col * (BOTTLE_WIDTH + H_GAP)
            y = row * (body_height + V_GAP)
            bottle_capacity = max(1, bottle.capacity)
            slot_height = (body_height - NECK_HEIGHT - BASE_PAD) / bottle_capacity

            is_source = index == src_idx
            is_target = index == dst_idx
            is_complete = _is_complete_known_bottle(bottle.layers, bottle.capacity)

            # Badge above source / destination tubes
            if is_source or is_target:
                badge_text = "ИЗ" if is_source else "В"
                badge_color = QColor("#7ae0a8") if is_source else QColor("#ffd166")
                badge_rect = QRectF(x + BOTTLE_WIDTH / 2 - 20, y - 24, 40, 19)
                badge_path = QPainterPath()
                badge_path.addRoundedRect(badge_rect, 6, 6)
                scene.addPath(badge_path, QPen(Qt.PenStyle.NoPen), QBrush(badge_color))
                badge_label = scene.addSimpleText(
                    badge_text,
                    QFont("Segoe UI", 9, QFont.Weight.Bold),
                )
                badge_label.setBrush(QBrush(QColor("#12161c")))
                br = badge_label.boundingRect()
                badge_label.setPos(
                    badge_rect.center().x() - br.width() / 2,
                    badge_rect.center().y() - br.height() / 2,
                )

            # Outer highlight halo
            if is_source or is_target:
                halo_color = QColor("#7ae0a8") if is_source else QColor("#ffd166")
                halo_path = QPainterPath()
                halo_path.addRoundedRect(
                    QRectF(x - 5, y - 4, BOTTLE_WIDTH + 10, body_height + 8),
                    16,
                    16,
                )
                halo_pen = QPen(halo_color, 3.0)
                scene.addPath(halo_path, halo_pen, QBrush(Qt.BrushStyle.NoBrush))

            # Bottle glass background
            glass_path = QPainterPath()
            glass_path.addRoundedRect(QRectF(x, y, BOTTLE_WIDTH, body_height), 13, 13)
            border_color = (
                QColor("#7ae0a8")
                if is_source
                else QColor("#ffd166")
                if is_target
                else QColor("#5ec28f")
                if is_complete
                else QColor("#596579")
            )
            border_width = 2.6 if (is_source or is_target) else 1.8
            glass_item = scene.addPath(
                glass_path,
                QPen(border_color, border_width),
                QBrush(QColor("#252b34")),
            )
            layer_desc = ", ".join(
                "?" if is_unknown_color(layer) else str(layer) for layer in bottle.layers
            ) or "пусто"
            glass_item.setToolTip(
                f"Колба #{bottle.display_number} (id={bottle.bottle_id})\n"
                f"Слои снизу вверх [{len(bottle.layers)}/{bottle.capacity}]: {layer_desc}"
            )

            # Rim line at top of flask
            scene.addRect(
                QRectF(x - 3, y, BOTTLE_WIDTH + 6, 4),
                QPen(border_color, 1.2),
                QBrush(border_color),
            )

            # Draw slots bottom-to-top (slot 0 at bottom)
            inner_margin = 5.0
            inner_width = BOTTLE_WIDTH - 2 * inner_margin
            bottom_y = y + body_height - BASE_PAD / 2
            for slot_idx in range(bottle.capacity):
                slot_top = bottom_y - (slot_idx + 1) * slot_height
                slot_rect = QRectF(
                    x + inner_margin,
                    slot_top + 1.5,
                    inner_width,
                    max(6.0, slot_height - 3.0),
                )
                if slot_idx < len(bottle.layers):
                    layer_val = bottle.layers[slot_idx]
                    fill_color, label_text = color_rgb_and_label(layer_val)
                    layer_path = QPainterPath()
                    radius = 8.0 if slot_idx == 0 else 4.0
                    layer_path.addRoundedRect(slot_rect, radius, radius)
                    layer_pen = (
                        QPen(QColor("#6d8299"), 1.2, Qt.PenStyle.DashLine)
                        if is_unknown_color(layer_val)
                        else QPen(fill_color.darker(125), 1.0)
                    )
                    scene.addPath(layer_path, layer_pen, QBrush(fill_color))

                    text_item = scene.addSimpleText(
                        label_text,
                        QFont(
                            "Segoe UI",
                            11 if is_unknown_color(layer_val) else 9,
                            QFont.Weight.Bold,
                        ),
                    )
                    text_item.setBrush(
                        QBrush(
                            QColor("#e5edf5")
                            if is_unknown_color(layer_val)
                            else _contrast_text_color(fill_color)
                        )
                    )
                    tr = text_item.boundingRect()
                    text_item.setPos(
                        slot_rect.center().x() - tr.width() / 2,
                        slot_rect.center().y() - tr.height() / 2,
                    )
                else:
                    empty_pen = QPen(QColor("#343c49"), 1.0, Qt.PenStyle.DotLine)
                    scene.addRect(slot_rect, empty_pen, QBrush(Qt.BrushStyle.NoBrush))

            # Visible 1-based bottle number beneath the bottle
            num_text = f"#{bottle.display_number}"
            num_item = scene.addSimpleText(
                num_text,
                QFont("Segoe UI", 11, QFont.Weight.Bold),
            )
            num_color = (
                QColor("#7ae0a8")
                if is_source
                else QColor("#ffd166")
                if is_target
                else QColor("#d5dde8")
            )
            num_item.setBrush(QBrush(num_color))
            nr = num_item.boundingRect()
            num_item.setPos(
                x + BOTTLE_WIDTH / 2 - nr.width() / 2,
                y + body_height + 6,
            )

        bounds = scene.itemsBoundingRect().adjusted(-20, -24, 20, 18)
        scene.setSceneRect(bounds)
        self._fit_scene()
