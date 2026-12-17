from __future__ import annotations

from PySide6.QtCore import QPointF, QRectF, QSize, Qt, Signal
from PySide6.QtGui import QBrush, QColor, QFont, QMouseEvent, QPainter, QPainterPath, QPen
from PySide6.QtWidgets import QWidget

from ..core.tidy_master import (
    TidyBoardState,
    TidyCart,
    TidyMove,
    TidyStack,
    color_hex,
)
from ..core.tidy_master_layouts import ClientLayout, resolve_client_layout


class TidyMasterBoardView(QWidget):
    """Визуализация поля «Сортировка книг» (тележки, буфер и книжные полки)."""

    stack_clicked = Signal(int)

    def __init__(self, parent: QWidget | None = None, *, title_id: str = "puzzles_survival") -> None:
        super().__init__(parent)
        self._board: TidyBoardState | None = None
        self._layout: ClientLayout | None = None
        self._layout_override: int | None = None
        self._planned_moves: tuple[TidyMove, ...] = ()
        self._active_step_index: int = 0
        self._title_id: str = title_id
        self._box_rects: dict[int, QRectF] = {}
        self.setMinimumSize(780, 560)

    @property
    def board(self) -> TidyBoardState | None:
        return self._board

    @property
    def active_layout(self) -> ClientLayout | None:
        return self._layout

    @property
    def stacks(self) -> tuple[TidyStack, ...]:
        return () if self._board is None else self._board.stacks

    @property
    def title_id(self) -> str:
        return self._title_id

    def set_title_id(self, title_id: str) -> None:
        if title_id != self._title_id:
            self._title_id = title_id
            self.update()

    def set_layout_override(self, layout_id: int | None) -> None:
        if layout_id != self._layout_override:
            self._layout_override = layout_id
            self._recompute_layout()
            self._update_minimum_height()
            self.update()

    def _recompute_layout(self) -> None:
        if self._board is None:
            self._layout = None
            return
        eff_id = self._layout_override if self._layout_override is not None else self._board.layout_id
        self._layout = resolve_client_layout(
            [s.box_num for s in self._board.stacks],
            pass_id=self._board.pass_id,
            sort_type=self._board.sort_type,
            layout_id=eff_id,
        )

    def set_board(
        self,
        board: TidyBoardState | None,
        *,
        planned_moves: tuple[TidyMove, ...] = (),
        active_step_index: int = 0,
        layout_override: int | None = None,
    ) -> None:
        self._board = board
        self._layout_override = layout_override
        self._recompute_layout()
        self._planned_moves = planned_moves
        self._active_step_index = max(0, active_step_index)
        self._box_rects.clear()
        self._update_minimum_height()
        self.update()

    def _update_minimum_height(self) -> None:
        if self._board is None or self._layout is None:
            self.setMinimumHeight(520)
            return
        max_books = max((len(s.books) for s in self._board.stacks), default=6)
        row_count = max(1, len(self._layout.rows))
        stack_h = max(128, 42 + max_books * 15)
        needed = 112 + 78 + row_count * (stack_h + 22) + 32
        self.setMinimumHeight(max(520, needed))

    def sizeHint(self) -> QSize:
        return QSize(900, max(580, self.minimumHeight()))

    def mousePressEvent(self, event: QMouseEvent) -> None:
        if event.button() == Qt.MouseButton.LeftButton:
            pos = event.position()
            for box_num, rect in self._box_rects.items():
                if rect.contains(pos):
                    self.stack_clicked.emit(box_num)
                    event.accept()
                    return
        super().mousePressEvent(event)

    def paintEvent(self, _event) -> None:  # noqa: ANN001
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing, True)
        painter.fillRect(self.rect(), QColor("#141922"))

        self._box_rects.clear()
        board = self._board
        if board is None:
            painter.setPen(QColor("#8a95a7"))
            font = QFont("Segoe UI", 12)
            painter.setFont(font)
            painter.drawText(
                self.rect(),
                Qt.AlignmentFlag.AlignCenter,
                "Откройте «Сортировку книг» в игре (при включённом мониторе)\n"
                "или загрузите тестовый JSON во вкладке «JSON / Ручной тест».",
            )
            return

        w = float(self.width())
        margin = 16.0
        usable_w = max(400.0, w - margin * 2)

        # 1. Trolleys row (active cart + next cart)
        cart_y = 12.0
        cart_h = 88.0
        gap = 16.0
        active_w = usable_w * 0.54 - gap * 0.5
        next_w = usable_w - active_w - gap
        active_rect = QRectF(margin, cart_y, active_w, cart_h)
        next_rect = QRectF(margin + active_w + gap, cart_y, next_w, cart_h)

        self._draw_trolley(
            painter,
            active_rect,
            board.active_cart,
            title="Текущая тележка (shelfZone)",
            is_active=True,
        )
        self._draw_trolley(
            painter,
            next_rect,
            board.next_cart,
            title="Следующая в очереди (nextShelfZone)",
            is_active=False,
        )

        # 2. Temporary shelf row (tempZone)
        temp_y = cart_y + cart_h + 14.0
        temp_h = 66.0
        temp_rect = QRectF(margin, temp_y, usable_w, temp_h)
        self._draw_temp_shelf(painter, temp_rect, board)

        # 3. Book stacks grid (selectionZone arranged by ClientLayout)
        stacks_top = temp_y + temp_h + 16.0
        stacks_rect = QRectF(margin, stacks_top, usable_w, max(200.0, self.height() - stacks_top - 14.0))
        self._draw_stacks_area(painter, stacks_rect, board)

    def _draw_trolley(
        self,
        painter: QPainter,
        rect: QRectF,
        cart: TidyCart | None,
        *,
        title: str,
        is_active: bool,
    ) -> None:
        bg = QColor("#1d2635") if is_active else QColor("#18202c")
        border = QColor("#4da3ff") if is_active else QColor("#364256")
        path = QPainterPath()
        path.addRoundedRect(rect.adjusted(0, 0, 0, -6), 10.0, 10.0)
        painter.fillPath(path, bg)
        painter.setPen(QPen(border, 1.6 if is_active else 1.1))
        painter.drawPath(path)

        # Wheels
        wheel_color = QColor("#5d6c85") if is_active else QColor("#424e63")
        painter.setBrush(QBrush(wheel_color))
        painter.setPen(QPen(QColor("#0e131b"), 1.2))
        for wx in (rect.left() + 28.0, rect.right() - 40.0):
            painter.drawEllipse(QRectF(wx, rect.bottom() - 11.0, 12.0, 12.0))

        # Header
        header_font = QFont("Segoe UI", 9, QFont.Weight.DemiBold)
        painter.setFont(header_font)
        painter.setPen(QColor("#dce6f5" if is_active else "#9aa8be"))
        painter.drawText(
            QRectF(rect.left() + 12.0, rect.top() + 5.0, rect.width() - 24.0, 18.0),
            Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignVCenter,
            title,
        )

        body_top = rect.top() + 26.0
        body_h = rect.height() - 38.0
        if cart is None or not cart.sections:
            painter.setPen(QColor("#6f7d94"))
            painter.setFont(QFont("Segoe UI", 9))
            painter.drawText(
                QRectF(rect.left() + 12.0, body_top, rect.width() - 24.0, body_h),
                Qt.AlignmentFlag.AlignCenter,
                "Пусто / очередь завершена",
            )
            return

        sec_count = len(cart.sections)
        sec_gap = 8.0
        inner_w = rect.width() - 20.0
        total_cap = max(1, cart.total_capacity)

        cur_x = rect.left() + 10.0
        avail_w = inner_w - sec_gap * (sec_count - 1)
        for idx, sec in enumerate(cart.sections):
            if idx == sec_count - 1:
                sec_w = rect.right() - 10.0 - cur_x
            else:
                sec_w = max(72.0, avail_w * (sec.capacity / total_cap))
            sec_rect = QRectF(cur_x, body_top, sec_w, body_h)
            cur_x += sec_w + sec_gap

            target_hex = color_hex(sec.color, self._title_id) if sec.color > 0 else "#687984"
            base_col = QColor("#4d5968") if sec.locked else QColor(target_hex)

            sec_bg = QColor(base_col)
            sec_bg.setAlpha(55 if sec.locked else 75)
            sec_path = QPainterPath()
            sec_path.addRoundedRect(sec_rect, 7.0, 7.0)
            painter.fillPath(sec_path, sec_bg)
            painter.setPen(QPen(QColor(target_hex), 1.6 if not sec.locked else 1.2, Qt.PenStyle.DashLine if sec.locked else Qt.PenStyle.SolidLine))
            painter.drawPath(sec_path)

            # Label inside compartment
            lock_prefix = "🔒 " if sec.locked else ""
            sec_label = f"{lock_prefix}#{sec.color}  {sec.count}/{sec.capacity}"
            painter.setFont(QFont("Segoe UI", 8, QFont.Weight.Bold))
            painter.setPen(QColor("#f3f7fd" if not sec.locked else "#cbd5e1"))
            painter.drawText(
                QRectF(sec_rect.left() + 6.0, sec_rect.top() + 2.0, sec_rect.width() - 12.0, 15.0),
                Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignVCenter,
                sec_label,
            )

            # Individual book slots inside compartment
            slots_y = sec_rect.top() + 19.0
            slots_h = max(12.0, sec_rect.height() - 24.0)
            slots_w = sec_rect.width() - 10.0
            slot_step = slots_w / max(1, sec.capacity)
            bar_w = max(3.0, min(14.0, slot_step - 2.0))
            for s_idx in range(sec.capacity):
                sx = sec_rect.left() + 5.0 + s_idx * slot_step
                s_rect = QRectF(sx, slots_y, bar_w, slots_h)
                if s_idx < sec.count:
                    painter.setBrush(QBrush(QColor(target_hex)))
                    painter.setPen(QPen(QColor("#10151d"), 0.8))
                else:
                    empty_c = QColor("#0f151f")
                    empty_c.setAlpha(150)
                    painter.setBrush(QBrush(empty_c))
                    painter.setPen(QPen(QColor("#38465b"), 0.7))
                painter.drawRoundedRect(s_rect, 2.0, 2.0)

    def _draw_temp_shelf(
        self,
        painter: QPainter,
        rect: QRectF,
        board: TidyBoardState,
    ) -> None:
        used = len(board.temp_shelf)
        cap = max(1, board.temp_capacity)
        ratio = used / cap
        border_col = (
            QColor("#ff6b6b")
            if ratio >= 0.85
            else QColor("#f59f00")
            if ratio >= 0.65
            else QColor("#39485e")
        )

        path = QPainterPath()
        path.addRoundedRect(rect, 9.0, 9.0)
        painter.fillPath(path, QColor("#19212e"))
        painter.setPen(QPen(border_col, 1.4))
        painter.drawPath(path)

        painter.setFont(QFont("Segoe UI", 9, QFont.Weight.DemiBold))
        painter.setPen(QColor("#dce6f5"))
        painter.drawText(
            QRectF(rect.left() + 12.0, rect.top() + 4.0, rect.width() - 24.0, 18.0),
            Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignVCenter,
            f"Временная полка / буфер (tempZone): {used} / {cap}  (свободно: {board.temp_free_slots})",
        )

        slots_top = rect.top() + 24.0
        slots_h = rect.height() - 31.0
        inner_w = rect.width() - 24.0
        step = inner_w / cap
        book_w = max(8.0, min(32.0, step - 4.0))

        for i in range(cap):
            bx = rect.left() + 12.0 + i * step
            b_rect = QRectF(bx, slots_top, book_w, slots_h)
            if i < used:
                col_id = board.temp_shelf[i]
                hex_c = color_hex(col_id, self._title_id)
                painter.setBrush(QBrush(QColor(hex_c)))
                painter.setPen(QPen(QColor("#0e131b"), 1.0))
                painter.drawRoundedRect(b_rect, 4.0, 4.0)
                painter.setFont(QFont("Segoe UI", 7, QFont.Weight.Bold))
                painter.setPen(self._contrast_text(QColor(hex_c)))
                painter.drawText(b_rect, Qt.AlignmentFlag.AlignCenter, str(col_id))
            else:
                painter.setBrush(QBrush(QColor("#111722")))
                painter.setPen(QPen(QColor("#2c384a"), 1.0, Qt.PenStyle.DashLine))
                painter.drawRoundedRect(b_rect, 4.0, 4.0)

    def _draw_stacks_area(
        self,
        painter: QPainter,
        rect: QRectF,
        board: TidyBoardState,
    ) -> None:
        layout = self._layout or board.resolve_layout()
        rows = layout.rows
        row_count = max(1, len(rows))
        row_gap = 14.0
        row_h = max(124.0, (rect.height() - row_gap * (row_count - 1)) / row_count)

        # Map box_num -> list of 1-based step indices from active_step_index onward
        step_badges: dict[int, list[int]] = {}
        active_box_num: int | None = None
        remaining_moves = self._planned_moves[self._active_step_index :]
        for offset, mv in enumerate(remaining_moves):
            if mv.kind == "click" and mv.box_num is not None:
                step_no = self._active_step_index + offset + 1
                if offset == 0:
                    active_box_num = mv.box_num
                if len(step_badges.setdefault(mv.box_num, [])) < 2:
                    step_badges[mv.box_num].append(step_no)

        stack_map = {s.box_num: s for s in board.stacks}
        max_books_global = max((len(s.books) for s in board.stacks), default=6)

        for r_idx, row_groups in enumerate(rows):
            ry = rect.top() + r_idx * (row_h + row_gap)
            # Shelf plank background
            plank_rect = QRectF(rect.left(), ry + row_h - 8.0, rect.width(), 6.0)
            painter.setBrush(QBrush(QColor("#2c3647")))
            painter.setPen(Qt.PenStyle.NoPen)
            painter.drawRoundedRect(plank_rect, 3.0, 3.0)

            total_boxes_in_row = sum(len(g) for g in row_groups)
            if total_boxes_in_row == 0:
                continue
            group_gap = 22.0
            adj_gap = 6.0
            num_group_gaps = max(0, len(row_groups) - 1)
            num_adj_gaps = sum(max(0, len(g) - 1) for g in row_groups)
            avail_for_boxes = rect.width() - 24.0 - num_group_gaps * group_gap - num_adj_gaps * adj_gap
            box_w = max(56.0, min(116.0, avail_for_boxes / total_boxes_in_row))
            used_row_w = (
                total_boxes_in_row * box_w
                + num_group_gaps * group_gap
                + num_adj_gaps * adj_gap
            )
            cur_x = rect.left() + max(6.0, (rect.width() - used_row_w) * 0.5)

            for g_idx, group in enumerate(row_groups):
                if g_idx > 0:
                    cur_x += group_gap
                for b_idx, box_num in enumerate(group):
                    if b_idx > 0:
                        cur_x += adj_gap
                    box_rect = QRectF(cur_x, ry, box_w, row_h - 10.0)
                    self._box_rects[box_num] = box_rect
                    stack = stack_map.get(box_num, TidyStack(box_num=box_num, books=()))
                    self._draw_single_stack(
                        painter,
                        box_rect,
                        board,
                        stack,
                        is_recommended=(box_num == active_box_num),
                        badges=step_badges.get(box_num, []),
                        max_books_global=max_books_global,
                    )
                    cur_x += box_w

    def _draw_single_stack(
        self,
        painter: QPainter,
        rect: QRectF,
        board: TidyBoardState,
        stack: TidyStack,
        *,
        is_recommended: bool,
        badges: list[int],
        max_books_global: int,
    ) -> None:
        dist = board.click_distribution(stack.box_num)
        clickable = dist is not None

        if is_recommended:
            bg = QColor("#21342b")
            border = QColor("#51cf66")
            pen_w = 2.6
        elif badges:
            bg = QColor("#1f2b3d")
            border = QColor("#fcc419")
            pen_w = 1.8
        elif stack.is_empty:
            bg = QColor("#151b24")
            border = QColor("#252f3f")
            pen_w = 1.0
        elif clickable:
            bg = QColor("#1b2432")
            border = QColor("#3e4f69")
            pen_w = 1.2
        else:
            bg = QColor("#1a1d26")
            border = QColor("#5c3b44")
            pen_w = 1.1

        card_path = QPainterPath()
        card_path.addRoundedRect(rect, 8.0, 8.0)
        painter.fillPath(card_path, bg)
        painter.setPen(QPen(border, pen_w))
        painter.drawPath(card_path)

        # Box header (#num + step badge)
        painter.setFont(QFont("Segoe UI", 8, QFont.Weight.Bold))
        painter.setPen(QColor("#e6eef8" if not stack.is_empty else "#667387"))
        painter.drawText(
            QRectF(rect.left() + 6.0, rect.top() + 3.0, rect.width() - 12.0, 16.0),
            Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignVCenter,
            f"#{stack.box_num}",
        )

        if badges:
            badge_text = (
                f"ШАГ {badges[0]}"
                if is_recommended
                else ",".join(str(b) for b in badges)
            )
            badge_bg = QColor("#40c057") if is_recommended else QColor("#f08c00")
            bw = max(22.0, min(rect.width() - 28.0, 10.0 + len(badge_text) * 6.5))
            b_rect = QRectF(rect.right() - bw - 4.0, rect.top() + 3.0, bw, 15.0)
            painter.setBrush(QBrush(badge_bg))
            painter.setPen(Qt.PenStyle.NoPen)
            painter.drawRoundedRect(b_rect, 4.0, 4.0)
            painter.setFont(QFont("Segoe UI", 7, QFont.Weight.Bold))
            painter.setPen(QColor("#0b1218"))
            painter.drawText(b_rect, Qt.AlignmentFlag.AlignCenter, badge_text)

        if stack.is_empty:
            painter.setFont(QFont("Segoe UI", 8))
            painter.setPen(QColor("#4f5b6e"))
            painter.drawText(rect, Qt.AlignmentFlag.AlignCenter, "пусто")
            return

        # Draw vertical stack of books: books[0] is TOP clickable book, books[-1] rests at bottom
        inner_top = rect.top() + 22.0
        inner_bottom = rect.bottom() - 6.0
        avail_h = max(36.0, inner_bottom - inner_top)
        count = len(stack.books)
        denom = max(count, min(max_books_global, 8))
        spine_h = max(10.0, min(20.0, (avail_h - (count - 1) * 2.0) / max(1, count)))
        if count * spine_h + (count - 1) * 2.0 > avail_h:
            spine_h = max(7.0, (avail_h - (count - 1) * 1.5) / count)
            gap_y = 1.5
        else:
            gap_y = 2.0
        _ = denom

        total_stack_h = count * spine_h + (count - 1) * gap_y
        start_y = inner_bottom - total_stack_h
        run_len = stack.top_run_length

        for idx, color_id in enumerate(stack.books):
            by = start_y + idx * (spine_h + gap_y)
            in_top_run = idx < run_len
            inset = 5.0 if in_top_run else 8.0
            b_rect = QRectF(rect.left() + inset, by, rect.width() - inset * 2.0, spine_h)
            hex_c = color_hex(color_id, self._title_id)
            fill_c = QColor(hex_c)
            if not in_top_run:
                fill_c = fill_c.darker(118)
            painter.setBrush(QBrush(fill_c))
            if in_top_run and is_recommended:
                painter.setPen(QPen(QColor("#ffffff"), 1.4))
            elif in_top_run and clickable:
                painter.setPen(QPen(QColor("#e9ecef"), 1.0))
            else:
                painter.setPen(QPen(QColor("#0d121a"), 0.9))
            painter.drawRoundedRect(b_rect, 3.5, 3.5)

            if spine_h >= 10.0:
                painter.setFont(QFont("Segoe UI", 7, QFont.Weight.Bold))
                painter.setPen(self._contrast_text(fill_c))
                label = f"{color_id} ▲" if idx == 0 and clickable else str(color_id)
                painter.drawText(b_rect, Qt.AlignmentFlag.AlignCenter, label)

        # Bracket around top run when run_len > 1
        if run_len > 1:
            run_h = run_len * spine_h + (run_len - 1) * gap_y
            bracket = QRectF(rect.left() + 3.0, start_y - 1.5, rect.width() - 6.0, run_h + 3.0)
            b_col = QColor("#69db7c") if is_recommended else QColor("#dee2e6" if clickable else "#ff8787")
            b_col.setAlpha(170)
            painter.setBrush(Qt.BrushStyle.NoBrush)
            painter.setPen(QPen(b_col, 1.1, Qt.PenStyle.DotLine))
            painter.drawRoundedRect(bracket, 4.5, 4.5)

        if not clickable:
            # Subtle blocked badge at top-right if no step badge occupies it
            if not badges:
                painter.setFont(QFont("Segoe UI", 7, QFont.Weight.DemiBold))
                painter.setPen(QColor("#ff8787"))
                painter.drawText(
                    QRectF(rect.left() + 6.0, rect.top() + 3.0, rect.width() - 12.0, 16.0),
                    Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignVCenter,
                    "нет места",
                )

    @staticmethod
    def _contrast_text(bg: QColor) -> QColor:
        lum = 0.299 * bg.red() + 0.587 * bg.green() + 0.114 * bg.blue()
        return QColor("#0d1219") if lum > 148 else QColor("#f8fafc")
