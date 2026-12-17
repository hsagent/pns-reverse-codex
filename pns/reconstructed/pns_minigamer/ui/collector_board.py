"""Scalable Collector tiles and goals, drawn locally without game assets."""
from __future__ import annotations

import math

from PySide6.QtCore import QPointF, QRectF, Qt
from PySide6.QtGui import QColor, QFont, QLinearGradient, QPainter, QPainterPath, QPen, QPolygonF, QRadialGradient
from PySide6.QtWidgets import QGridLayout, QHBoxLayout, QLabel, QVBoxLayout, QWidget

from ..core.chief_collector import COLS, ROWS, SPECIAL_TYPES, CollectorElement, CollectorState


COLORS = {1: "#83bd88", 2: "#6aaae0", 3: "#b494d6", 4: "#e3c76b", 5: "#e77671"}
NAMES = {1: "Зелёная", 2: "Синяя", 3: "Фиолетовая", 4: "Жёлтая", 5: "Красная"}
TOKENS = {1: "⚔", 2: "⚒", 3: "☣", 4: "☠", 5: "✠"}
SPECIAL_NAMES = {1: "Взрывная граната · зона 3×3", 10: "Взрывная граната · зона 3×3",
                 2: "Светошумовая граната · весь цвет", 3: "Защитная граната · 4 соседние клетки",
                 30: "Защитная граната · 4 соседние клетки"}


def _polygon(points) -> QPolygonF:
    return QPolygonF([QPointF(x, y) for x, y in points])


class CollectorTile(QLabel):
    def __init__(self, parent=None) -> None:
        super().__init__(parent)
        self.item: CollectorElement | None = None
        self.selected = False
        self.alternate = False
        self.show_strength = True
        self.setMinimumSize(42, 42)

    def set_item(self, item: CollectorElement | None, *, selected: bool = False, alternate: bool = False) -> None:
        self.item, self.selected, self.alternate = item, selected, alternate
        self.update()

    def paintEvent(self, event) -> None:
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        side = min(self.width(), self.height())
        painter.translate((self.width() - side) / 2, (self.height() - side) / 2)
        painter.scale(side / 100, side / 100)
        painter.setPen(Qt.PenStyle.NoPen)
        painter.setBrush(QColor("#20392d" if self.alternate else "#1a3026"))
        painter.drawRoundedRect(QRectF(1, 1, 98, 98), 8, 8)
        if self.item is not None:
            if self.item.kind >= 20 and self.item.kind not in SPECIAL_TYPES:
                self._obstacle(painter)
            elif self.item.kind in SPECIAL_TYPES:
                self._grenade(painter)
            else:
                self._token(painter)
        if self.selected:
            painter.setBrush(Qt.BrushStyle.NoBrush)
            painter.setPen(QPen(QColor("#19e536"), 5))
            painter.drawRoundedRect(QRectF(3, 3, 94, 94), 9, 9)
        painter.end()

    def _token(self, painter: QPainter) -> None:
        color = self.item.color
        base = {1: "#238b5b", 2: "#247eac", 3: "#8e46b6", 4: "#ae842a", 5: "#b33e51"}.get(color, "#69727c")
        path = QPainterPath()
        if color == 1:
            path.moveTo(20, 12)
            path.lineTo(80, 12)
            path.lineTo(91, 27)
            path.cubicTo(84, 69, 77, 80, 50, 94)
            path.cubicTo(23, 80, 16, 69, 9, 27)
            path.closeSubpath()
        elif color == 2:
            path.addEllipse(QRectF(9, 9, 82, 82))
        else:
            count = 8 if color == 4 else 6
            offset = math.pi / 8 if color == 4 else -math.pi / 2
            path.addPolygon(_polygon([(50 + 44 * math.cos(offset + i * 2 * math.pi / count),
                                       50 + 44 * math.sin(offset + i * 2 * math.pi / count)) for i in range(count)]))
            path.closeSubpath()
        painter.save()
        painter.translate(0, 3)
        painter.fillPath(path, QColor("#0c1712"))
        painter.restore()
        gradient = QLinearGradient(15, 10, 75, 95)
        gradient.setColorAt(0, QColor(base).lighter(180))
        gradient.setColorAt(.45, QColor(base))
        gradient.setColorAt(1, QColor(base).darker(185))
        painter.setBrush(gradient)
        painter.setPen(QPen(QColor(base).lighter(210), 2))
        painter.drawPath(path)
        painter.save()
        painter.translate(50, 50)
        painter.scale(.84, .84)
        painter.translate(-50, -50)
        painter.setBrush(Qt.BrushStyle.NoBrush)
        painter.setPen(QPen(QColor(base).lighter(150), 1.5))
        painter.drawPath(path)
        painter.restore()
        self._symbol(painter, color)

    def _symbol(self, painter: QPainter, color: int) -> None:
        # Geometry, not emoji fonts: identical glyphs on Windows and offscreen Qt.
        ink = QColor("#f3fff8")
        painter.save()
        painter.setPen(Qt.PenStyle.NoPen)
        painter.setBrush(ink)
        if color in (1, 2):
            for angle in (-40, 40):
                painter.save()
                painter.translate(50, 51)
                painter.rotate(angle)
                painter.drawRoundedRect(QRectF(-2.5, -16, 5, 41), 1, 1)
                if color == 1:
                    painter.drawPolygon(_polygon([(-4, -15), (0, -28), (4, -15), (3, 9), (-3, 9)]))
                    painter.drawRoundedRect(QRectF(-9, 10, 18, 4), 1, 1)
                    painter.drawEllipse(QRectF(-4, 23, 8, 6))
                else:
                    painter.drawPolygon(_polygon([(-15, -18), (-9, -25), (-3, -20), (3, -20),
                                                   (10, -25), (16, -18), (10, -10), (4, -14),
                                                   (-4, -14), (-10, -10)]))
                painter.restore()
        elif color == 3:
            painter.setPen(QPen(ink, 5))
            painter.setBrush(Qt.BrushStyle.NoBrush)
            for angle in (0, 120, 240):
                painter.save()
                painter.translate(50, 51)
                painter.rotate(angle)
                painter.drawArc(QRectF(-11, -25, 22, 25), 25 * 16, 310 * 16)
                painter.drawLine(QPointF(0, -2), QPointF(0, -8))
                painter.restore()
            painter.setBrush(ink)
            painter.setPen(Qt.PenStyle.NoPen)
            painter.drawEllipse(QRectF(46, 47, 8, 8))
        elif color == 4:
            painter.setPen(QPen(ink, 5, Qt.PenStyle.SolidLine, Qt.PenCapStyle.RoundCap))
            painter.drawLine(QPointF(29, 65), QPointF(72, 48))
            painter.drawLine(QPointF(29, 48), QPointF(72, 65))
            painter.setPen(Qt.PenStyle.NoPen)
            painter.drawEllipse(QRectF(33, 30, 35, 32))
            painter.drawRoundedRect(QRectF(39, 51, 23, 18), 4, 4)
            painter.setBrush(QColor("#665022"))
            painter.drawEllipse(QRectF(38, 42, 9, 8))
            painter.drawEllipse(QRectF(54, 42, 9, 8))
            painter.drawPolygon(_polygon([(50, 49), (46, 56), (54, 56)]))
            painter.setPen(QPen(QColor("#665022"), 1.8))
            for x in (45, 51, 57):
                painter.drawLine(QPointF(x, 61), QPointF(x, 68))
        elif color == 5:
            painter.drawPolygon(_polygon([(31, 29), (49, 36), (69, 29), (64, 48), (71, 69),
                                           (50, 62), (29, 69), (36, 49)]))
            painter.setBrush(QColor("#8e3040"))
            painter.drawPolygon(_polygon([(50, 34), (56, 49), (50, 65), (44, 49)]))
            painter.setBrush(ink)
            painter.drawRect(QRectF(48, 30, 4, 40))
        else:
            painter.drawEllipse(QRectF(44, 44, 12, 12))
        painter.restore()

    def _obstacle(self, painter: QPainter) -> None:
        item = self.item
        if item.kind == 20:
            base = QColor({1: "#537d29", 2: "#3e7895", 3: "#815091", 4: "#a18631", 5: "#a3513b"}.get(item.color, "#986335"))
            painter.setPen(QPen(QColor("#382719"), 3))
            painter.setBrush(base)
            painter.drawRoundedRect(QRectF(8, 7, 84, 85), 3, 3)
            painter.setPen(QPen(base.lighter(165), 1.8))
            for y in (13, 32, 52, 72, 86):
                painter.drawLine(QPointF(12, y), QPointF(88, y))
                painter.setPen(QPen(base.darker(150), 1.6))
                painter.drawLine(QPointF(12, y + 3), QPointF(88, y + 3))
                painter.setPen(QPen(base.lighter(165), 1.8))
            painter.setPen(QPen(QColor("#382719"), 12))
            painter.drawLine(QPointF(16, 81), QPointF(84, 17))
            painter.setPen(QPen(base.lighter(145), 8))
            painter.drawLine(QPointF(16, 81), QPointF(84, 17))
            painter.setPen(Qt.PenStyle.NoPen)
            painter.setBrush(QColor("#2a251b"))
            for x, y in ((14, 13), (86, 13), (14, 86), (86, 86)):
                painter.drawEllipse(QPointF(x, y), 2, 2)
        elif item.kind == 22:
            gradient = QLinearGradient(28, 0, 73, 0)
            for pos, color in ((0, "#555d5c"), (.4, "#c0c7bd"), (1, "#4b5350")):
                gradient.setColorAt(pos, QColor(color))
            painter.setBrush(gradient)
            painter.setPen(QPen(QColor("#242d27"), 2))
            painter.drawRect(QRectF(29, 13, 42, 75))
            for y in (10, 84):
                painter.drawRoundedRect(QRectF(24, y, 52, 7), 2, 2)
            painter.setPen(QPen(QColor("#414c44"), 1))
            for y in range(25, 80, 14):
                painter.drawLine(QPointF(30, y), QPointF(70, y))
        elif item.kind == 21:
            painter.setBrush(QColor("#35423e"))
            painter.setPen(QPen(QColor("#9baba5"), 4))
            painter.drawRoundedRect(QRectF(12, 9, 76, 82), 3, 3)
            painter.setPen(QPen(QColor("#66766d"), 1))
            for offset in range(-60, 81, 10):
                painter.drawLine(QPointF(max(17, 17 + offset), max(14, 14 - offset)),
                                 QPointF(min(83, 83 + offset), min(85, 85 - offset)))
            painter.setPen(QPen(QColor("#d7ac42"), 5))
            painter.drawLine(QPointF(16, 15), QPointF(31, 15))
            painter.drawLine(QPointF(69, 85), QPointF(84, 85))
        else:
            painter.setBrush(QColor("#68736e"))
            painter.setPen(QPen(QColor("#acbbb2"), 2))
            painter.drawRoundedRect(QRectF(10, 10, 80, 80), 6, 6)
            painter.setPen(QColor("#ffffff"))
            painter.drawText(QRectF(10, 10, 80, 50), Qt.AlignmentFlag.AlignCenter, "?")
        if not self.show_strength:
            return
        painter.setPen(QPen(QColor("#d7c599"), 1))
        painter.setBrush(QColor("#15221b"))
        painter.drawRoundedRect(QRectF(36, 65, 29, 29), 4, 4)
        font = QFont("Segoe UI")
        font.setPixelSize(23)
        painter.setFont(font)
        painter.setPen(QColor("#ffffff"))
        painter.drawText(QRectF(32, 63, 37, 31), Qt.AlignmentFlag.AlignCenter, str(item.state))

    def _grenade(self, painter: QPainter) -> None:
        base = QColor({1: "#53bb81", 2: "#5aa7e5", 3: "#c06aef", 4: "#e7be51", 5: "#e35c71"}.get(self.item.color, "#a779d9"))
        if self.item.kind in (1, 10):
            self._blast_bomb(painter, base)
            return
        painter.save()
        painter.translate(50, 50)
        painter.rotate(38)
        gradient = QLinearGradient(-18, 0, 18, 0)
        gradient.setColorAt(0, base.darker(150))
        gradient.setColorAt(.45, base.lighter(190))
        gradient.setColorAt(1, base)
        painter.setBrush(gradient)
        painter.setPen(QPen(base.lighter(190), 2))
        painter.drawRoundedRect(QRectF(-17, -25, 34, 60), 5, 5)
        painter.setBrush(base.darker(150))
        painter.drawRect(QRectF(-11, -35, 22, 10))
        painter.setBrush(Qt.BrushStyle.NoBrush)
        painter.drawEllipse(QRectF(-4, -47, 13, 15))
        painter.setPen(QPen(base.darker(170), 2))
        for y in (-10, 7, 23):
            painter.drawLine(QPointF(-16, y), QPointF(16, y))
        painter.restore()
        font = QFont("Segoe UI Symbol")
        font.setPixelSize(18)
        font.setBold(True)
        painter.setFont(font)
        painter.setPen(QColor("#ffffff"))
        badge = "◆" if self.item.kind == 2 else "+" if self.item.kind in (3, 30) else "✹"
        painter.drawText(QRectF(65, 62, 28, 30), Qt.AlignmentFlag.AlignCenter, badge)

    def _blast_bomb(self, painter: QPainter, base: QColor) -> None:
        painter.save()
        halo = QRadialGradient(QPointF(50, 53), 46)
        glow = QColor(base)
        glow.setAlpha(58)
        halo.setColorAt(0, glow)
        halo.setColorAt(.7, glow)
        halo.setColorAt(1, QColor(0, 0, 0, 0))
        painter.setPen(Qt.PenStyle.NoPen)
        painter.setBrush(halo)
        painter.drawEllipse(QRectF(4, 7, 92, 92))

        fuse = QPainterPath(QPointF(62, 28))
        fuse.cubicTo(65, 17, 71, 25, 75, 11)
        painter.setPen(QPen(QColor("#c1a46b"), 3, Qt.PenStyle.SolidLine, Qt.PenCapStyle.RoundCap))
        painter.setBrush(Qt.BrushStyle.NoBrush)
        painter.drawPath(fuse)
        painter.setPen(Qt.PenStyle.NoPen)
        painter.setBrush(base.darker(180))
        painter.drawRoundedRect(QRectF(57, 24, 13, 12), 3, 3)

        body = QRadialGradient(QPointF(39, 43), 48)
        body.setColorAt(0, base.darker(145))
        body.setColorAt(1, base.darker(240))
        painter.setBrush(body)
        painter.setPen(QPen(base.darker(115), 2.5))
        painter.drawEllipse(QRectF(20, 25, 61, 63))
        painter.setPen(Qt.PenStyle.NoPen)
        painter.setBrush(base.lighter(115))
        painter.drawPolygon(_polygon([(39, 38), (46, 45), (39, 52), (32, 45)]))

        painter.setPen(QPen(QColor("#e3b84d"), 1.5))
        for angle in range(0, 360, 60):
            dx, dy = math.cos(math.radians(angle)), math.sin(math.radians(angle))
            painter.drawLine(QPointF(75 + 3 * dx, 11 + 3 * dy), QPointF(75 + 6 * dx, 11 + 6 * dy))
        painter.setPen(Qt.PenStyle.NoPen)
        painter.setBrush(QColor("#ffe596"))
        painter.drawEllipse(QPointF(75, 11), 2.5, 2.5)
        painter.restore()


class CollectorBoard(QWidget):
    COLORS, TOKENS, NAMES = COLORS, TOKENS, NAMES

    def __init__(self, parent=None) -> None:
        super().__init__(parent)
        self.current_board: CollectorState | None = None
        self._labels = {}
        self.setMinimumSize(COLS * 42 + 24, ROWS * 42 + 20)
        self._surface = QWidget(self)
        layout = QGridLayout(self._surface)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(4)
        for r in range(ROWS):
            for c in range(COLS):
                label = CollectorTile()
                self._labels[r, c] = label
                layout.addWidget(label, r, c)
        self.set_board(None)

    def resizeEvent(self, event) -> None:
        super().resizeEvent(event)
        tile = min((self.width() - (COLS - 1) * 4) // COLS,
                   (self.height() - (ROWS - 1) * 4) // ROWS)
        width, height = COLS * tile + 24, ROWS * tile + 20
        self._surface.setGeometry((self.width() - width) // 2, (self.height() - height) // 2, width, height)

    def set_board(self, board: CollectorState | None, move=None) -> None:
        self.current_board = board
        grid = {} if board is None else board.grid()
        for cell, label in self._labels.items():
            item = grid.get(cell)
            coordinate = f"Строка {cell[0] + 1} сверху, столбец {cell[1] + 1} слева"
            color, text = "#343b43", "·"
            description = "Нет данных" if board is None else "Пустая клетка"
            if item is not None:
                color = COLORS.get(item.color, "#69727c")
                if item.kind >= 20 and item.kind not in SPECIAL_TYPES:
                    color = COLORS.get(item.color, "#ac9a80")
                    name = {20: "Цветной сундук" if item.color else "Ящик — обычный сундук",
                            21: "Ограждение", 22: "Железная труба"}.get(item.kind, "Неизвестное препятствие")
                    description = f"{name}, прочность {item.state}"
                    if item.color:
                        description += f", {NAMES.get(item.color, 'Неизвестная').lower()}"
                    text = str(item.state)
                else:
                    description = SPECIAL_NAMES.get(item.kind, f"{NAMES.get(item.color, 'Неизвестная')} фишка")
                    text = TOKENS.get(item.color, "?")
            label.setToolTip(f"{coordinate}\n{description}")
            label.setAccessibleName(label.toolTip())
            label.setText(text)
            selected = move is not None and cell in move
            label.setProperty("tileColor", color)
            label.setStyleSheet("background:transparent;border:none")
            label.set_item(item, selected=selected, alternate=sum(cell) % 2 == 0)


class CollectorHud(QWidget):
    def __init__(self, parent=None) -> None:
        super().__init__(parent)
        layout = QHBoxLayout(self)
        layout.setContentsMargins(12, 8, 12, 8)
        moves = QVBoxLayout()
        caption = QLabel("Ходы:")
        caption.setStyleSheet("color:#b8cabe;font-size:17px;font-weight:600")
        self.remaining = QLabel("—")
        self.remaining.setStyleSheet("color:#70e5b1;font-size:42px;font-weight:700")
        moves.addWidget(caption)
        moves.addWidget(self.remaining)
        layout.addLayout(moves)
        self.goals = QWidget()
        self.goals.setObjectName("collectorGoals")
        self.goals.setStyleSheet("#collectorGoals {background:#20392d;border:1px solid #3d5b49;border-radius:10px}")
        self.goal_layout = QHBoxLayout(self.goals)
        self.goal_layout.setContentsMargins(8, 6, 8, 6)
        self.goal_layout.setSpacing(12)
        layout.addStretch()
        layout.addWidget(self.goals)
        layout.addStretch()
        self.goal_values: dict[tuple[str, str], QLabel] = {}
        self.set_board(None)

    def set_board(self, board: CollectorState | None) -> None:
        self.remaining.setText("—" if board is None else str(max(0, board.max_count - board.count)))
        while self.goal_layout.count():
            item = self.goal_layout.takeAt(0)
            if item.widget() is not None:
                item.widget().deleteLater()
        self.goal_values.clear()
        groups = () if board is None else (("color", board.targets, dict(board.clears)),
                                          ("type", board.target_types, dict(board.collect_types)))
        for category, goals, counts in groups:
            for key, target in goals:
                container = QWidget()
                container.setStyleSheet("background:transparent")
                column = QVBoxLayout(container)
                column.setContentsMargins(0, 0, 0, 0)
                column.setSpacing(0)
                tile = CollectorTile()
                tile.setFixedSize(50, 50)
                tile.show_strength = False
                tile.set_item(CollectorElement(0, 0, int(key) if category == "color" else 0,
                                               0 if category == "color" else int(key)))
                remaining = max(0, target - counts.get(key, 0))
                value = QLabel("OK" if remaining == 0 else str(remaining))
                value.setAlignment(Qt.AlignmentFlag.AlignCenter)
                value.setStyleSheet(f"color:{'#70e5b1' if remaining == 0 else '#edf5ef'};font-size:18px;font-weight:700")
                value.setToolTip(f"Собрано: {counts.get(key, 0)} / {target}")
                self.goal_values[category, key] = value
                column.addWidget(tile, alignment=Qt.AlignmentFlag.AlignHCenter)
                column.addWidget(value)
                self.goal_layout.addWidget(container)
        if not self.goal_values:
            empty = QLabel("Цели появятся после получения поля" if board is None else "Цели не переданы")
            empty.setStyleSheet("color:#9fb7a8")
            self.goal_layout.addWidget(empty)
        self.goal_layout.addStretch()
