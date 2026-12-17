from __future__ import annotations

import math

from PySide6.QtCore import QPointF, QRectF, Qt
from PySide6.QtGui import QColor, QFont, QLinearGradient, QPainter, QPen, QPolygonF
from PySide6.QtWidgets import QGraphicsItem

from ..core.block_stacker import StackCard


GAME_COLOURS = {
    1: "#d71920",
    2: "#f05a1f",
    3: "#f1d318",
    4: "#20bc22",
    5: "#20bfd0",
    6: "#187bd1",
    7: "#7924d4",
    8: "#d52acb",
}

COLOUR_NAMES = {
    1: "красный",
    2: "оранжевый",
    3: "жёлтый",
    4: "зелёный",
    5: "голубой",
    6: "синий",
    7: "фиолетовый",
    8: "розовый",
}


def card_description(card: StackCard) -> str:
    layers = ", ".join(
        f"{COLOUR_NAMES.get(layer.colour, f'цвет {layer.colour}')} ×{layer.count}"
        for layer in reversed(card.layers)
    )
    return f"Стопка #{card.card_id}. Сверху вниз: {layers or 'нет слоёв'}."


def _hexagon(center: QPointF, radius: float) -> QPolygonF:
    return QPolygonF([
        QPointF(center.x() + radius * math.cos(angle),
                center.y() + radius * math.sin(angle))
        for angle in (-1.5707963267948966, -0.5235987755982988, 0.5235987755982988,
                      1.5707963267948966, 2.6179938779914944, 3.6651914291880923)
    ])


def draw_stack_card(
    painter: QPainter,
    rect: QRectF,
    card: StackCard,
    *,
    highlighted: bool = False,
    show_card_id: bool = False,
    max_visible_layers: int = 4,
) -> None:
    """Draws a small raised hex pile; layer order follows the game's bottom-to-top DTO."""
    painter.save()
    painter.setRenderHint(QPainter.RenderHint.Antialiasing)
    painter.setClipRect(rect)

    body = rect.adjusted(2, 1, -2, -1)
    header_height = 12.0 if show_card_id else 1.0
    footer_height = 11.0 if show_card_id else 1.0
    visible = card.layers[-max_visible_layers:]
    depth = 3.5
    if not visible:
        visible_count = 1
    else:
        visible_count = len(visible)
    available_height = max(18.0, body.height() - header_height - footer_height)
    radius = min(body.width() * 0.43,
                 max(8.0, (available_height - (visible_count - 1) * depth - 5.0) / 2.0))
    visual_top = body.top() + header_height
    top_center_y = visual_top + radius + 2.0
    side_depth = max(2.0, min(3.5, radius * 0.14))
    center_x = body.center().x()

    if show_card_id:
        font = painter.font()
        font.setPixelSize(9)
        font.setBold(True)
        painter.setFont(font)
        painter.setPen(QColor("#d8e0ea"))
        label = painter.fontMetrics().elidedText(
            f"#{card.card_id}", Qt.TextElideMode.ElideMiddle, max(12, round(body.width() - 4)),
        )
        painter.drawText(QRectF(body.left(), body.top(), body.width(), header_height),
                         Qt.AlignmentFlag.AlignHCenter | Qt.AlignmentFlag.AlignVCenter,
                         label)

    if not visible:
        center = QPointF(center_x, top_center_y)
        painter.setBrush(QColor("#68717d"))
        painter.setPen(QPen(QColor("#171d25"), 1.2))
        painter.drawPolygon(_hexagon(center, radius))
        painter.setPen(QColor("#ffffff"))
        painter.drawText(QRectF(center_x - radius * 0.6, top_center_y - 8,
                                radius * 1.2, 16), Qt.AlignmentFlag.AlignCenter, "—")
        painter.restore()
        return

    for index, layer in enumerate(visible):
        center = QPointF(center_x, top_center_y + (len(visible) - index - 1) * depth)
        color = QColor(GAME_COLOURS.get(layer.colour, "#aab1bc"))
        points = _hexagon(center, radius)
        lower = QPointF(0, side_depth)

        # Two shaded facets make each colored layer read as a raised game block.
        left_side = QPolygonF([points[3], points[4], points[4] + lower, points[3] + lower])
        right_side = QPolygonF([points[2], points[3], points[3] + lower, points[2] + lower])
        painter.setPen(Qt.PenStyle.NoPen)
        painter.setBrush(color.darker(175))
        painter.drawPolygon(left_side)
        painter.drawPolygon(right_side)

        gradient = QLinearGradient(center.x() - radius, center.y() - radius,
                                   center.x() + radius, center.y() + radius)
        gradient.setColorAt(0, color.lighter(128))
        gradient.setColorAt(1, color.darker(112))
        painter.setBrush(gradient)
        painter.setPen(QPen(QColor("#19202a"), 1.1))
        painter.drawPolygon(points)

        if index == len(visible) - 1:
            painter.setBrush(Qt.BrushStyle.NoBrush)
            painter.setPen(QPen(QColor("#8be7ff" if highlighted else "#fff0bd"),
                                2.2 if highlighted else 1.0))
            painter.drawPolygon(points)
            font = painter.font()
            font.setPixelSize(max(9, min(13, round(radius * 0.58))))
            font.setBold(True)
            painter.setFont(font)
            painter.setPen(QColor("#15191f") if color.lightness() > 145 else QColor("#ffffff"))
            painter.drawText(QRectF(center.x() - radius * 0.58, center.y() - radius * 0.35,
                                    radius * 1.16, radius * 0.7),
                             Qt.AlignmentFlag.AlignCenter, str(layer.count))

    hidden = len(card.layers) - len(visible)
    if hidden:
        font = painter.font()
        font.setPixelSize(8)
        font.setBold(True)
        painter.setFont(font)
        badge = QRectF(body.left() + 1, body.bottom() - footer_height,
                       min(30.0, body.width() * 0.48), footer_height)
        painter.setPen(Qt.PenStyle.NoPen)
        painter.setBrush(QColor("#111820"))
        painter.drawRoundedRect(badge, 4, 4)
        painter.setPen(QColor("#e3e8ef"))
        painter.drawText(badge, Qt.AlignmentFlag.AlignCenter, f"+{hidden} сл.")

    if show_card_id:
        font = painter.font()
        font.setPixelSize(8)
        painter.setFont(font)
        painter.setPen(QColor("#aeb9c7"))
        footer_left = body.left() + min(31.0, body.width() * 0.5) if hidden else body.left()
        footer_width = body.right() - footer_left
        painter.drawText(QRectF(footer_left, body.bottom() - footer_height,
                                footer_width, footer_height),
                         Qt.AlignmentFlag.AlignHCenter | Qt.AlignmentFlag.AlignVCenter,
                         f"{len(card.layers)} слоёв")
    painter.restore()


class StackCardGraphicsItem(QGraphicsItem):
    """Vector-drawn game-like stack placed over one board hex."""

    def __init__(self, card: StackCard, x: float, y: float, cell_radius: float, *, preview: bool = False) -> None:
        super().__init__()
        self.card = card
        self.preview = preview
        self._cell_radius = cell_radius
        self._bounds = QRectF(-cell_radius * 0.86, -cell_radius * 0.96,
                              cell_radius * 1.72, cell_radius * 1.92)
        self.setPos(x, y)
        self.setZValue(2)
        if preview:
            self.setOpacity(0.74)
        self.setToolTip(card_description(card))

    def boundingRect(self) -> QRectF:
        return self._bounds

    def paint(self, painter: QPainter, _option, _widget=None) -> None:
        draw_stack_card(painter, self._bounds, self.card, max_visible_layers=5)
