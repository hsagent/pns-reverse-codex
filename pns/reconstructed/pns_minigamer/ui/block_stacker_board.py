from __future__ import annotations

import math

from PySide6.QtCore import QPointF, Qt
from PySide6.QtGui import QBrush, QColor, QFont, QPen, QPolygonF, QResizeEvent
from PySide6.QtWidgets import QGraphicsScene, QGraphicsView, QWidget

from ..core.block_stacker import BlockStackerSnapshot, StackCard, cell_position
from .block_stacker_card_art import GAME_COLOURS, StackCardGraphicsItem


class BlockStackerBoardView(QGraphicsView):
    """Показывает поле снимка и подсвечивает рекомендуемую постановку."""

    _GAME_COLOURS = GAME_COLOURS

    def __init__(self, parent: QWidget | None = None) -> None:
        """Создаёт пустой viewport без чтения экрана или захвата трафика."""
        super().__init__(parent)
        self.setScene(QGraphicsScene(self))
        self.setMinimumSize(300, 280)
        self.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        self.setVerticalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        self.setBackgroundBrush(QBrush(QColor("#20242b")))
        self.snapshot: BlockStackerSnapshot | None = None
        self.draw_snapshot(None)

    def draw_snapshot(
        self, snapshot: BlockStackerSnapshot | None, *, highlight_cell: int | None = None,
        preview_card: StackCard | None = None,
    ) -> None:
        self.snapshot = snapshot
        self.highlighted_cell = highlight_cell
        scene = self.scene()
        scene.clear()
        if snapshot is None or not (snapshot.cells or snapshot.cards or snapshot.lock_score_cells):
            label = scene.addText(
                "Ожидание снимка Block Stacker" if snapshot is None else "В снимке нет клеток поля"
            )
            label.setDefaultTextColor(QColor("#e7e9ed"))
            scene.setSceneRect(scene.itemsBoundingRect().adjusted(-20, -20, 20, 20))
            return
        cards = {card.cell_id: card for card in snapshot.cards}
        active = set(snapshot.cells)
        locked = {cell for cell, score in snapshot.lock_score_cells}
        card_locks = dict(snapshot.lock_score_cards)
        radius = 34
        for cell_id in sorted(active | cards.keys() | locked):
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
            preview = cell_id == highlight_cell and card is None
            if preview:
                pen = QPen(QColor("#65d7ff"), 4)
                background = "#254858"
            tile = scene.addPolygon(polygon, pen, QBrush(QColor(background)))
            tile.setZValue(0)
            tile.setToolTip(
                f"Подсказка: стопка #{preview_card.card_id} → клетка {cell_id}"
                if preview and preview_card is not None
                else f"cellId={cell_id}; cell_lock={cell_id in locked}; card_lock={card_lock}"
            )
            title = scene.addSimpleText(str(cell_id))
            title.setBrush(QBrush(QColor("#e7e9ed")))
            font = QFont(title.font())
            font.setPixelSize(9)
            font.setBold(True)
            title.setFont(font)
            title.setPos(cx - radius * 0.78, cy - radius * 0.56)
            title.setZValue(3)
            shown_card = preview_card if preview else card
            if shown_card is None:
                continue
            stack = StackCardGraphicsItem(shown_card, cx, cy, radius, preview=preview)
            if preview and preview_card is not None:
                stack.setToolTip(f"Подсказка: стопка #{preview_card.card_id} → клетка {cell_id}.\n"
                                 f"{stack.toolTip()}")
            scene.addItem(stack)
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
