from __future__ import annotations

from PySide6.QtCore import QRectF, Qt
from PySide6.QtGui import QColor, QPaintEvent, QPainter, QPen
from PySide6.QtWidgets import (
    QFrame, QGridLayout, QHBoxLayout, QLabel, QScrollArea, QVBoxLayout, QWidget,
)

from ..core.block_stacker import BlockStackerSnapshot, StackCard
from .block_stacker_card_art import card_description, draw_stack_card


class _StackCardView(QWidget):
    """Compact raised-hex icon for a current or upcoming game stack."""

    def __init__(self, card: StackCard) -> None:
        super().__init__()
        self.card = card
        self.highlighted = False
        self.setMinimumSize(56, 76)
        self.setMaximumHeight(76)
        description = card_description(card)
        self.setToolTip(description)
        self.setAccessibleName(description)

    def set_highlighted(self, highlighted: bool) -> None:
        if self.highlighted != highlighted:
            self.highlighted = highlighted
            self.update()

    def paintEvent(self, _event: QPaintEvent) -> None:
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        if self.highlighted:
            painter.setPen(QPen(QColor("#65d7ff"), 1.5))
            painter.setBrush(QColor(101, 215, 255, 22))
            painter.drawRoundedRect(QRectF(self.rect()).adjusted(1, 1, -1, -1), 8, 8)
        draw_stack_card(painter, QRectF(self.rect()).adjusted(2, 0, -2, 0), self.card,
                        highlighted=self.highlighted, show_card_id=True)
        painter.end()


class BlockStackerBufferView(QWidget):
    """The current tray or the known future groups, in snapshot order."""

    def __init__(self, parent: QWidget | None = None, *, show_waits: bool = False) -> None:
        super().__init__(parent)
        self.snapshot: BlockStackerSnapshot | None = None
        self.highlighted_card: int | None = None
        self._show_waits = show_waits
        self._visible_groups: tuple[tuple[StackCard, ...], ...] | None = None
        self._cards: list[_StackCardView] = []

        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(4)
        self._title = QLabel()
        title_font = self._title.font()
        title_font.setBold(True)
        self._title.setFont(title_font)
        self._title.setToolTip("Цветная полоса — слой, число — количество блоков. Верхний слой показан первым.")
        layout.addWidget(self._title)

        self._scroll = QScrollArea()
        self._scroll.setFrameShape(QFrame.Shape.NoFrame)
        self._scroll.setWidgetResizable(True)
        layout.addWidget(self._scroll)
        if show_waits:
            self._scroll.setVerticalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
            self._scroll.setFixedHeight(80)
            self.setMaximumHeight(106)
        else:
            self._scroll.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
            self.setMinimumWidth(190)
        self.draw_snapshot(None)

    def draw_snapshot(self, snapshot: BlockStackerSnapshot | None, *, highlight_card: int | None = None) -> None:
        self.snapshot = snapshot
        groups = None
        if snapshot is not None:
            groups = (snapshot.waits,) if self._show_waits else snapshot.refreshs
        if self._scroll.widget() is None or groups != self._visible_groups:
            self._visible_groups = groups
            self._draw_groups(groups)

        self.highlighted_card = (
            highlight_card
            if self._show_waits and any(view.card.card_id == highlight_card for view in self._cards)
            else None
        )
        for view in self._cards:
            view.set_highlighted(view.card.card_id == self.highlighted_card)

    def _draw_groups(self, groups: tuple[tuple[StackCard, ...], ...] | None) -> None:
        self._cards.clear()
        title = "Текущие стопки" if self._show_waits else "Буфер"
        count = sum(len(group) for group in groups or ())
        self._title.setText(f"{title} · {count}" if groups is not None else title)

        content = QWidget()
        layout = QVBoxLayout(content)
        layout.setContentsMargins(2, 0, 2, 0)
        layout.setSpacing(0 if self._show_waits else 5)
        if groups is None or count == 0:
            label = QLabel("Ожидание снимка" if groups is None else "Нет стопок")
            label.setAlignment(Qt.AlignmentFlag.AlignCenter)
            layout.addWidget(label, stretch=1)
        elif self._show_waits:
            row = QHBoxLayout()
            row.setSpacing(6)
            row.addStretch()
            for card in groups[0]:
                view = _StackCardView(card)
                view.setMaximumWidth(82)
                self._cards.append(view)
                row.addWidget(view, stretch=1)
            row.addStretch()
            layout.addLayout(row)
            layout.addStretch()
        else:
            for index, group in enumerate(groups, 1):
                layout.addWidget(QLabel(f"Группа {index}"))
                grid = QGridLayout()
                grid.setContentsMargins(0, 0, 0, 0)
                grid.setHorizontalSpacing(3)
                grid.setVerticalSpacing(2)
                for column in range(3):
                    grid.setColumnStretch(column, 1)
                for position, card in enumerate(group):
                    row, column = divmod(position, 3)
                    grid.addWidget(_StackCardView(card), row, column)
                layout.addLayout(grid)
            layout.addStretch()
        self._scroll.setWidget(content)
