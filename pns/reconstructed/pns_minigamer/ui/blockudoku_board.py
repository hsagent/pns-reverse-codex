from __future__ import annotations

from PySide6.QtCore import Qt, Signal
from PySide6.QtGui import QBrush, QColor, QMouseEvent, QPen
from PySide6.QtWidgets import QGraphicsScene, QGraphicsView

from ..core.blockudoku import Board, Move, Piece, apply_move


CELL = 48
PIECE_CELL = 18


class BlockudokuBoardView(QGraphicsView):
    cell_clicked = Signal(int, int)

    def __init__(self, parent=None) -> None:
        super().__init__(parent)
        self.setScene(QGraphicsScene(self))
        self.setBackgroundBrush(QBrush(QColor("#20242b")))
        self.setMinimumSize(620, 620)
        self._initial_board = Board.empty()
        self._pieces: tuple[Piece, ...] = ()
        self._slots: tuple[int, ...] = ()
        self._moves: tuple[Move, ...] = ()
        self._completed_steps = 0
        self._editable = False
        self._draw()

    def set_puzzle(self, board: Board, pieces: tuple[Piece, ...], *, slots: tuple[int, ...] = ()) -> None:
        """Вход: поле/фигуры/слоты; выход: немедленный redraw с сохранением пустых слотов."""
        actual_slots = slots or tuple(range(1, len(pieces) + 1))
        if len(actual_slots) != len(pieces) or len(set(actual_slots)) != len(actual_slots):
            raise ValueError("Некорректный набор слотов")
        if any(slot not in (1, 2, 3) for slot in actual_slots):
            raise ValueError("Слоты должны находиться в пределах 1-3")
        self._initial_board = board
        self._pieces = pieces
        self._slots = actual_slots
        self._moves = ()
        self._completed_steps = 0
        self._draw()

    def set_plan(self, moves: tuple[Move, ...], step_index: int = 0) -> None:
        self._moves = moves
        self._completed_steps = max(0, min(step_index, len(moves)))
        self._draw()

    def set_step_index(self, step_index: int) -> None:
        self._completed_steps = max(0, min(step_index, len(self._moves)))
        self._draw()

    @property
    def current_board(self) -> Board:
        return self._state_before_current()

    def set_editable(self, editable: bool) -> None:
        self._editable = editable
        self._draw()

    def _state_before_current(self) -> Board:
        board = self._initial_board
        for move in self._moves[: self._completed_steps]:
            board = apply_move(board, self._pieces[move.piece_index], move.row, move.column).board
        return board

    def _draw(self) -> None:
        scene = self.scene()
        scene.clear()
        board = self._state_before_current()
        current = (
            self._moves[self._completed_steps]
            if self._completed_steps < len(self._moves)
            else None
        )
        highlighted: set[tuple[int, int]] = set()
        if current is not None:
            piece = self._pieces[current.piece_index]
            highlighted = {
                (current.row + row, current.column + column)
                for row, column in piece.cells
            }

        for row in range(9):
            for column in range(9):
                occupied = board.rows[row][column] == 1
                brush = QColor("#45627f") if occupied else QColor("#2b3038")
                pen = QPen(QColor("#ffcc66") if self._editable else QColor("#505966"), 2 if self._editable else 1)
                if (row, column) in highlighted:
                    brush = QColor(57, 255, 102, 70)
                    pen = QPen(QColor("#39ff66"), 4)
                scene.addRect(column * CELL, row * CELL, CELL, CELL, pen, QBrush(brush))

        block_pen = QPen(QColor("#c3cad4"), 3)
        for index in (0, 3, 6, 9):
            scene.addLine(index * CELL, 0, index * CELL, 9 * CELL, block_pen)
            scene.addLine(0, index * CELL, 9 * CELL, index * CELL, block_pen)

        pieces_y = 9 * CELL + 50
        title = scene.addText("Фигуры (слоты 1–3)")
        title.setDefaultTextColor(QColor("#e7e9ed"))
        title.setPos(0, pieces_y - 35)
        colors = (QColor("#68a7ff"), QColor("#ff9d66"), QColor("#b47cff"))
        by_slot = {slot: (index, self._pieces[index]) for index, slot in enumerate(self._slots)}
        for slot in (1, 2, 3):
            origin_x = (slot - 1) * 150
            value = by_slot.get(slot)
            label = scene.addText(f"Слот {slot}")
            label.setDefaultTextColor(QColor("#e7e9ed"))
            label.setPos(origin_x, pieces_y + 80)
            if value is None:
                empty = scene.addText("Пусто")
                empty.setDefaultTextColor(QColor("#8f98a6"))
                empty.setPos(origin_x, pieces_y + 20)
                continue
            index, piece = value
            active = current is not None and current.piece_index == index
            for row, column in piece.cells:
                pen = QPen(QColor("#39ff66"), 3) if active else QPen(QColor("#b9c1cc"), 1)
                scene.addRect(
                    origin_x + column * PIECE_CELL,
                    pieces_y + row * PIECE_CELL,
                    PIECE_CELL,
                    PIECE_CELL,
                    pen,
                    QBrush(colors[(slot - 1) % len(colors)]),
                )
            label.setToolTip(piece.piece_id)

        scene.setSceneRect(scene.itemsBoundingRect().adjusted(-20, -20, 20, 20))
        self.fitInView(scene.sceneRect(), Qt.AspectRatioMode.KeepAspectRatio)

    def mousePressEvent(self, event: QMouseEvent) -> None:
        if self._editable and event.button() == Qt.MouseButton.LeftButton:
            point = self.mapToScene(event.position().toPoint())
            column = int(point.x() // CELL)
            row = int(point.y() // CELL)
            if 0 <= row < 9 and 0 <= column < 9:
                rows = self._initial_board.to_lists()
                rows[row][column] = 0 if rows[row][column] else 1
                self._initial_board = Board.from_rows(rows)
                self._moves = ()
                self._completed_steps = 0
                self._draw()
                self.cell_clicked.emit(row, column)
                event.accept()
                return
        super().mousePressEvent(event)
