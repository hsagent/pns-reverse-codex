from __future__ import annotations

import math

from PySide6.QtCore import QPointF, Qt
from PySide6.QtGui import QBrush, QColor, QPen, QPolygonF, QResizeEvent
from PySide6.QtWidgets import QGraphicsScene, QGraphicsView, QWidget

from ..core.block_stacker import BlockStackerSnapshot, cell_position


class BlockStackerBoardView(QGraphicsView):
    """Диагностическая визуализация 35 клеток с подтверждённым верхом layers[-1]."""

    _GAME_COLOURS = {
        1: "#d71920",  # red
        2: "#f05a1f",  # orange
        3: "#f1d318",  # yellow
        4: "#20bc22",  # green
        5: "#20bfd0",  # cyan
        6: "#187bd1",  # blue
        7: "#7924d4",  # purple
        8: "#d52acb",  # magenta
    }

    def __init__(self, parent: QWidget | None = None) -> None:
        """Создаёт пустой viewport без чтения экрана или захвата трафика."""
        super().__init__(parent)
        self.setScene(QGraphicsScene(self))
        self.setMinimumSize(440, 470)
        self.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        self.setVerticalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        self.setBackgroundBrush(QBrush(QColor("#20242b")))
        self.snapshot: BlockStackerSnapshot | None = None
        self.draw_snapshot(None)

    def draw_snapshot(self, snapshot: BlockStackerSnapshot | None) -> None:
        """Вход: проверенный снимок; выход: поле со слоями в исходном JSON-порядке."""
        self.snapshot = snapshot
        scene = self.scene()
        scene.clear()
        if snapshot is None:
            label = scene.addText("Ожидание данных Block Stacker")
            label.setDefaultTextColor(QColor("#e7e9ed"))
            scene.setSceneRect(scene.itemsBoundingRect().adjusted(-20, -20, 20, 20))
            return
        cards = {card.cell_id: card for card in snapshot.cards}
        active = set(snapshot.cells)
        locked = {cell for cell, score in snapshot.lock_score_cells}
        card_locks = dict(snapshot.lock_score_cards)
        radius = 40
        for cell_id in range(1, 36):
            q, r = cell_position(cell_id)
            cx = radius * 1.5 * q
            cy = math.sqrt(3) * radius * (r + (q % 2) * 0.5)
            polygon = QPolygonF([
                QPointF(cx + radius * math.cos(index * math.pi / 3),
                        cy + radius * math.sin(index * math.pi / 3))
                for index in range(6)
            ])
            background = "#333943" if cell_id in active or cell_id in cards else "#171a20"
            card = cards.get(cell_id)
            card_lock = card_locks.get(card.card_id) if card is not None else None
            pen = QPen(QColor("#ffb454") if cell_id in locked or card_lock is not None
                       else QColor("#66717f"), 2)
            tile = scene.addPolygon(polygon, pen, QBrush(QColor(background)))
            tile.setToolTip(f"cellId={cell_id}; cell_lock={cell_id in locked}; card_lock={card_lock}")
            title = scene.addSimpleText(str(cell_id))
            title.setBrush(QBrush(QColor("#e7e9ed")))
            title.setPos(cx - 8, cy - 30)
            if card is None:
                continue
            visible_layers = card.layers[-6:]
            height = min(8, 40 / max(1, len(visible_layers)))
            for index, layer in enumerate(visible_layers):
                color = QColor(self._GAME_COLOURS.get(layer.colour, "#d6d9df"))
                y = cy - 9 + (len(visible_layers) - 1 - index) * height
                stripe = scene.addRect(cx - 25, y, 50, height - 1,
                                       QPen(Qt.PenStyle.NoPen), QBrush(color))
                stripe.setToolTip(
                    f"Слой снизу {len(card.layers) - len(visible_layers) + index + 1}: "
                    f"colour={layer.colour}; count={layer.count}; top={index == len(visible_layers) - 1}"
                )
            count = scene.addSimpleText(f"Σ {sum(layer.count for layer in card.layers)}")
            count.setBrush(QBrush(QColor("#e7e9ed")))
            count.setPos(cx - 15, cy + 25)
            if card_lock is not None:
                lock = scene.addSimpleText(f"LOCK {card_lock}")
                lock.setBrush(QBrush(QColor("#ffb454")))
                lock.setPos(cx - 29, cy + 39)
        scene.setSceneRect(scene.itemsBoundingRect().adjusted(-20, -20, 20, 20))
        self.fitInView(scene.sceneRect(), Qt.AspectRatioMode.KeepAspectRatio)

    def resizeEvent(self, event: QResizeEvent) -> None:
        """Сохраняет всё поле видимым при изменении размеров окна, без захвата экрана."""
        super().resizeEvent(event)
        if self.snapshot is not None:
            self.fitInView(self.scene().sceneRect(), Qt.AspectRatioMode.KeepAspectRatio)
