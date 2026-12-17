from __future__ import annotations

from typing import Mapping, Sequence

from PySide6.QtCore import QPointF, QRectF, Qt
from PySide6.QtGui import QBrush, QColor, QFont, QLinearGradient, QPainter, QPainterPath, QPen, QPolygonF
from PySide6.QtWidgets import QGraphicsScene, QGraphicsView

from ..core.gem_master import GemBlock
from ..core.gem_master_data import (
    GEM_MASTER_PALETTE,
    GEM_MASTER_REFRESH,
    GRID_HEIGHT,
    GRID_WIDTH,
    WARNING_FLOOR,
    generate_gem_color_id,
    get_block_length,
    get_refresh_row_specs,
    is_special_config,
)


CELL_W = 48.0
CELL_H = 36.0
LEFT_MARGIN = 40.0
TOP_MARGIN = 30.0
TIP_GAP = 14.0

PANEL_GAP = 38.0
BUF_LABEL_W = 30.0
BUF_CELL_W = 36.0
BUF_CELL_H = 32.0
MIN_BUFFER_SLOTS = 10
MAX_VISIBLE_BUFFER_SLOTS = 12

# Glossy top/mid/bottom RGB stops matching in-game pic_baoshi_* sprites
_GEM_GRADIENT_STOPS: dict[int, tuple[tuple[int, int, int], tuple[int, int, int], tuple[int, int, int]]] = {
    0: ((156, 166, 180), (124, 134, 148), (92, 100, 114)),
    1: ((84, 198, 255), (36, 150, 238), (20, 98, 188)),     # Синий (pic_baoshi_blue)
    2: ((142, 242, 70), (85, 204, 36), (48, 146, 18)),      # Зелёный (pic_baoshi_green)
    3: ((252, 112, 226), (222, 52, 182), (156, 24, 126)),   # Розовый (pic_baoshi_pink)
    4: ((182, 98, 255), (136, 44, 226), (86, 20, 162)),     # Фиолетовый (pic_baoshi_purple)
    5: ((252, 98, 82), (222, 46, 36), (154, 22, 16)),       # Красный (pic_baoshi_red)
    6: ((255, 216, 76), (238, 164, 30), (178, 104, 12)),    # Золотой (pic_baoshi_orange)
}


def _block_fill_brush(color_id: int, rect: QRectF, *, special: bool = False, alpha: int = 242) -> QBrush:
    if special or color_id == 7:
        grad = QLinearGradient(rect.topLeft(), rect.bottomRight())
        grad.setColorAt(0.0, QColor(255, 96, 182, alpha))
        grad.setColorAt(0.28, QColor(255, 206, 76, alpha))
        grad.setColorAt(0.56, QColor(82, 226, 136, alpha))
        grad.setColorAt(0.82, QColor(78, 168, 255, alpha))
        grad.setColorAt(1.0, QColor(180, 98, 255, alpha))
        return QBrush(grad)
    stops = _GEM_GRADIENT_STOPS.get(color_id)
    if stops is not None:
        top_rgb, mid_rgb, bot_rgb = stops
        grad = QLinearGradient(rect.topLeft(), rect.bottomLeft())
        grad.setColorAt(0.0, QColor(*top_rgb, alpha))
        grad.setColorAt(0.48, QColor(*mid_rgb, alpha))
        grad.setColorAt(1.0, QColor(*bot_rgb, alpha))
        return QBrush(grad)
    _name, rgb = GEM_MASTER_PALETTE.get(color_id, GEM_MASTER_PALETTE[1])
    base = QColor(*rgb)
    base.setAlpha(alpha)
    grad = QLinearGradient(rect.topLeft(), rect.bottomLeft())
    grad.setColorAt(0.0, base.lighter(120))
    grad.setColorAt(1.0, base.darker(118))
    return QBrush(grad)


def _gem_text_color(color_id: int, *, special: bool = False) -> QColor:
    if special or color_id in (2, 6, 7):
        return QColor("#12161f")
    return QColor("#f8fafc")


class GemMasterBoardView(QGraphicsView):
    """Визуальная доска 8×10 Мастера самоцветов с полным буфером очереди (+1…+N) и подсветкой хода."""

    def __init__(self, parent=None) -> None:
        super().__init__(parent)
        self.scene = QGraphicsScene(self)
        self.setScene(self.scene)
        self.setRenderHint(QPainter.RenderHint.Antialiasing, True)
        self.setMinimumHeight(470)
        self.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAsNeeded)
        self.setVerticalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAsNeeded)
        self.setStyleSheet("background: #141923; border: 1px solid #2b3344; border-radius: 8px;")

        self.blocks: tuple[GemBlock, ...] = ()
        self.next_row_id: int | None = None
        self.refresh_queue: tuple[int, ...] = ()
        self.extra_refresh: dict[int, tuple[tuple[int, int], ...]] | None = None
        self.increase_id: int = 0
        self.random_seed: int = 0
        self.highlight: tuple[int, int] | None = None  # (block_id, new_x)

    def set_board(
        self,
        blocks: Sequence[GemBlock],
        *,
        next_row_id: int | None = None,
        refresh_queue: Sequence[int] | None = None,
        extra_refresh: Mapping[int, tuple[tuple[int, int], ...]] | None = None,
        increase_id: int = 0,
        random_seed: int = 0,
        highlight: tuple[int, int] | None = None,
    ) -> None:
        self.blocks = tuple(blocks)
        if refresh_queue is not None:
            self.refresh_queue = tuple(refresh_queue)
            self.next_row_id = self.refresh_queue[0] if self.refresh_queue else next_row_id
        elif next_row_id is not None:
            self.refresh_queue = (next_row_id,)
            self.next_row_id = next_row_id
        else:
            self.refresh_queue = ()
            self.next_row_id = None
        self.extra_refresh = dict(extra_refresh) if extra_refresh is not None else None
        self.increase_id = increase_id
        self.random_seed = random_seed
        self.highlight = highlight
        self._redraw()

    def set_highlight(self, highlight: tuple[int, int] | None) -> None:
        if self.highlight != highlight:
            self.highlight = highlight
            self._redraw()

    def resizeEvent(self, event) -> None:
        super().resizeEvent(event)
        self._apply_responsive_scale()

    def _apply_responsive_scale(self) -> None:
        rect = self.scene.sceneRect()
        if rect.width() <= 0 or rect.height() <= 0:
            return
        vp = self.viewport().rect()
        if vp.width() <= 20 or vp.height() <= 20:
            return
        if vp.width() < rect.width() or vp.height() < rect.height():
            self.fitInView(rect, Qt.AspectRatioMode.KeepAspectRatio)
        else:
            self.resetTransform()

    def _floor_to_y(self, floor: int) -> float:
        return TOP_MARGIN + (GRID_HEIGHT - 1 - floor) * CELL_H

    def _col_to_x(self, col: int) -> float:
        return LEFT_MARGIN + col * CELL_W

    def _draw_gem_rect(
        self,
        rect: QRectF,
        *,
        color_id: int,
        special: bool,
        caption: str | None,
        font: QFont,
        is_highlighted: bool = False,
        alpha: int = 242,
        radius: float = 6.5,
    ) -> None:
        path = QPainterPath()
        path.addRoundedRect(rect, radius, radius)
        brush = _block_fill_brush(color_id, rect, special=special, alpha=alpha)
        if is_highlighted:
            border = QPen(QColor("#ffe066"), 3.0)
        elif special:
            border = QPen(QColor("#fff3c4"), 1.7)
        else:
            border = QPen(QColor("#a8844c"), 1.35)
        self.scene.addPath(path, border, brush)

        # Subtle top specular sheen like in-game gem facets
        if rect.height() >= 18.0 and rect.width() >= 16.0:
            sheen_rect = QRectF(rect.x() + 3.0, rect.y() + 2.0, rect.width() - 6.0, max(3.5, rect.height() * 0.22))
            sheen_path = QPainterPath()
            sheen_path.addRoundedRect(sheen_rect, 3.0, 3.0)
            self.scene.addPath(sheen_path, QPen(Qt.PenStyle.NoPen), QBrush(QColor(255, 255, 255, 52)))

        if caption:
            txt = self.scene.addText(caption, font)
            if txt.boundingRect().width() > rect.width() - 2.0 and caption.startswith("#"):
                self.scene.removeItem(txt)
                compact_font = QFont(font)
                compact_font.setPointSize(max(6, font.pointSize() - 1))
                txt = self.scene.addText(caption[1:], compact_font)
            txt.setDefaultTextColor(_gem_text_color(color_id, special=special))
            txt.setPos(
                rect.center().x() - txt.boundingRect().width() / 2.0,
                rect.center().y() - txt.boundingRect().height() / 2.0,
            )

    def _decode_buffer_rows(self) -> list[tuple[int, list[tuple[int, int, int, int, bool]] | None]]:
        """
        Computes upcoming rows `(row_id, blocks_or_none)` where each block is
        `(block_id, x, length, color_id, special)`, matching APK `GenerateTipGems`.
        """
        decoded: list[tuple[int, list[tuple[int, int, int, int, bool]] | None]] = []
        running_id = self.increase_id
        for row_id in self.refresh_queue:
            raw_specs = GEM_MASTER_REFRESH.get(row_id)
            if raw_specs is None and self.extra_refresh is not None:
                raw_specs = self.extra_refresh.get(row_id)
            if raw_specs is None:
                specs_check = get_refresh_row_specs(row_id, filter_in_bounds=False, extra_refresh=self.extra_refresh)
                if specs_check is None:
                    decoded.append((row_id, None))
                    continue
                raw_specs = specs_check

            row_blocks: list[tuple[int, int, int, int, bool]] = []
            for bx, cfg_id in raw_specs:
                running_id += 1
                length = get_block_length(cfg_id)
                if 0 <= bx and bx + length <= GRID_WIDTH:
                    spec = is_special_config(cfg_id)
                    cid = generate_gem_color_id(running_id, self.random_seed, special=spec)
                    row_blocks.append((running_id, bx, length, cid, spec))
            decoded.append((row_id, row_blocks))
        return decoded

    def _redraw(self) -> None:
        self.scene.clear()
        board_w = GRID_WIDTH * CELL_W
        board_h = GRID_HEIGHT * CELL_H
        tip_y = TOP_MARGIN + board_h + TIP_GAP

        decoded_buffer = self._decode_buffer_rows()
        queue_count = len(decoded_buffer)
        buf_slots = min(MAX_VISIBLE_BUFFER_SLOTS, max(MIN_BUFFER_SLOTS, queue_count))
        extra_overflow = max(0, queue_count - buf_slots)
        buf_panel_x = LEFT_MARGIN + board_w + PANEL_GAP
        buf_grid_x = buf_panel_x + BUF_LABEL_W
        buf_grid_w = GRID_WIDTH * BUF_CELL_W
        buf_grid_top = TOP_MARGIN + 22.0
        buf_bottom = buf_grid_top + buf_slots * BUF_CELL_H + (20.0 if extra_overflow > 0 else 0.0)

        total_w = buf_grid_x + buf_grid_w + 18.0
        total_h = max(tip_y + CELL_H + 18.0, buf_bottom + 16.0)
        self.scene.setSceneRect(0.0, 0.0, total_w, total_h)

        header_font = QFont("Segoe UI", 9, QFont.Weight.Bold)
        small_font = QFont("Segoe UI", 8)
        small_bold = QFont("Segoe UI", 8, QFont.Weight.Bold)
        block_font = QFont("Segoe UI", 9, QFont.Weight.Bold)
        buf_block_font = QFont("Segoe UI", 7, QFont.Weight.Bold)

        # Column headers for main 8x10 board (1..8)
        for col in range(GRID_WIDTH):
            cx = self._col_to_x(col)
            lbl = self.scene.addText(f"{col + 1}", header_font)
            lbl.setDefaultTextColor(QColor("#b8c2d4"))
            lbl.setPos(cx + (CELL_W - lbl.boundingRect().width()) / 2.0, 6.0)

        # Grid cells & row labels (bottom = 1..10)
        grid_pen = QPen(QColor("#252e3f"), 1.0)
        warn_bg = QBrush(QColor(255, 92, 92, 22))
        over_bg = QBrush(QColor(255, 64, 64, 38))
        normal_base_a = QBrush(QColor("#1a2232"))
        normal_base_b = QBrush(QColor("#171e2c"))

        for floor in range(GRID_HEIGHT):
            ry = self._floor_to_y(floor)
            row_lbl = self.scene.addText(f"{floor + 1}", small_font)
            row_lbl.setDefaultTextColor(
                QColor("#ff8585") if floor >= WARNING_FLOOR else QColor("#6e7b91")
            )
            row_lbl.setPos(8.0, ry + (CELL_H - row_lbl.boundingRect().height()) / 2.0)

            for col in range(GRID_WIDTH):
                cx = self._col_to_x(col)
                if floor > WARNING_FLOOR:
                    cell_brush = over_bg
                elif floor == WARNING_FLOOR:
                    cell_brush = warn_bg
                else:
                    cell_brush = normal_base_a if (floor + col) % 2 == 0 else normal_base_b
                self.scene.addRect(QRectF(cx, ry, CELL_W, CELL_H), grid_pen, cell_brush)

        # Warning threshold line above floor 7 (entering floor 8)
        warn_line_y = self._floor_to_y(WARNING_FLOOR - 1)
        warn_pen = QPen(QColor("#ff6b6b"), 1.6, Qt.PenStyle.DashLine)
        self.scene.addLine(LEFT_MARGIN, warn_line_y, LEFT_MARGIN + board_w, warn_line_y, warn_pen)

        # Draw active blocks on 8x10 board
        highlighted_block: GemBlock | None = None
        hl_id = self.highlight[0] if self.highlight is not None else None

        for block in self.blocks:
            if block.x < 0 or block.x + block.length > GRID_WIDTH or not (0 <= block.floor < GRID_HEIGHT):
                continue
            is_src = hl_id is not None and block.block_id == hl_id
            if is_src:
                highlighted_block = block
            rect = QRectF(
                self._col_to_x(block.x) + 2.2,
                self._floor_to_y(block.floor) + 2.2,
                block.length * CELL_W - 4.4,
                CELL_H - 4.4,
            )
            caption = "?" if block.is_gray else (f"★#{block.block_id}" if block.special else f"#{block.block_id}")
            self._draw_gem_rect(
                rect,
                color_id=0 if block.is_gray else block.color_id,
                special=block.special,
                caption=caption,
                font=block_font,
                is_highlighted=is_src,
            )

        # Draw ghost destination & arrow for highlighted move
        if highlighted_block is not None and self.highlight is not None:
            _bid, new_x = self.highlight
            if 0 <= new_x and new_x + highlighted_block.length <= GRID_WIDTH and new_x != highlighted_block.x:
                dst_rect = QRectF(
                    self._col_to_x(new_x) + 2.8,
                    self._floor_to_y(highlighted_block.floor) + 2.8,
                    highlighted_block.length * CELL_W - 5.6,
                    CELL_H - 5.6,
                )
                dst_path = QPainterPath()
                dst_path.addRoundedRect(dst_rect, 6.5, 6.5)
                ghost_pen = QPen(QColor("#7ae0a8"), 2.6, Qt.PenStyle.DashLine)
                ghost_brush = QBrush(QColor(122, 224, 168, 58))
                self.scene.addPath(dst_path, ghost_pen, ghost_brush)

                src_cx = self._col_to_x(highlighted_block.x) + (highlighted_block.length * CELL_W) / 2.0
                dst_cx = self._col_to_x(new_x) + (highlighted_block.length * CELL_W) / 2.0
                mid_y = dst_rect.center().y()
                arrow_pen = QPen(QColor("#ffe066"), 2.8)
                self.scene.addLine(src_cx, mid_y, dst_cx, mid_y, arrow_pen)

                direction = 1.0 if dst_cx > src_cx else -1.0
                head = QPolygonF(
                    [
                        QPointF(dst_cx, mid_y),
                        QPointF(dst_cx - direction * 9.0, mid_y - 5.5),
                        QPointF(dst_cx - direction * 9.0, mid_y + 5.5),
                    ]
                )
                self.scene.addPolygon(head, QPen(QColor("#ffe066"), 1.0), QBrush(QColor("#ffe066")))

        # Immediate next row (+1) aligned directly under main 8x10 board
        tip_label = self.scene.addText("+1:", small_bold)
        tip_label.setDefaultTextColor(QColor("#ffd166"))
        tip_label.setPos(8.0, tip_y + (CELL_H - tip_label.boundingRect().height()) / 2.0)

        for col in range(GRID_WIDTH):
            cx = self._col_to_x(col)
            self.scene.addRect(
                QRectF(cx, tip_y, CELL_W, CELL_H),
                QPen(QColor("#2c3548"), 1.0),
                QBrush(QColor("#161d2a")),
            )

        if decoded_buffer:
            first_row_id, first_blocks = decoded_buffer[0]
            if first_blocks is None:
                gray_rect = QRectF(LEFT_MARGIN + 3.0, tip_y + 4.5, board_w - 6.0, CELL_H - 9.0)
                gpath = QPainterPath()
                gpath.addRoundedRect(gray_rect, 6.0, 6.0)
                self.scene.addPath(
                    gpath,
                    QPen(QColor("#8c96a6"), 1.3, Qt.PenStyle.DashLine),
                    QBrush(QColor(124, 134, 148, 145)),
                )
                gtxt = self.scene.addText(f"Неизвестная строка (id={first_row_id})", small_font)
                gtxt.setDefaultTextColor(QColor("#eef2f8"))
                gtxt.setPos(
                    gray_rect.center().x() - gtxt.boundingRect().width() / 2.0,
                    gray_rect.center().y() - gtxt.boundingRect().height() / 2.0,
                )
            else:
                for bid, bx, length, cid, spec in first_blocks:
                    trect = QRectF(
                        self._col_to_x(bx) + 2.6,
                        tip_y + 4.0,
                        length * CELL_W - 5.2,
                        CELL_H - 8.0,
                    )
                    tcap = f"★#{bid}" if spec else f"#{bid}"
                    self._draw_gem_rect(
                        trect,
                        color_id=cid,
                        special=spec,
                        caption=tcap,
                        font=small_bold,
                        alpha=215,
                        radius=5.5,
                    )

        # Expanded right-hand Buffer Panel (+1 .. +N)
        queue_count = len(decoded_buffer)
        buf_title_text = (
            f"Буфер очереди ({queue_count} строк)"
            if queue_count > 0
            else "Буфер очереди (ожидание)"
        )
        buf_title = self.scene.addText(buf_title_text, header_font)
        buf_title.setDefaultTextColor(QColor("#dbe4f3"))
        buf_title.setPos(buf_grid_x, 4.0)

        for col in range(GRID_WIDTH):
            bcx = buf_grid_x + col * BUF_CELL_W
            clbl = self.scene.addText(f"{col + 1}", small_font)
            clbl.setDefaultTextColor(QColor("#8e9bb0"))
            clbl.setPos(bcx + (BUF_CELL_W - clbl.boundingRect().width()) / 2.0, TOP_MARGIN + 3.0)

        buf_cell_pen = QPen(QColor("#232c3d"), 1.0)
        buf_cell_bg = QBrush(QColor("#161d2b"))
        buf_first_bg = QBrush(QColor(255, 209, 102, 16))

        for slot_idx in range(buf_slots):
            ry = buf_grid_top + slot_idx * BUF_CELL_H
            is_next_slot = slot_idx == 0 and queue_count > 0
            idx_lbl = self.scene.addText(f"+{slot_idx + 1}", small_bold if is_next_slot else small_font)
            idx_lbl.setDefaultTextColor(
                QColor("#ffd166") if is_next_slot else QColor("#6e7b91")
            )
            idx_lbl.setPos(
                buf_panel_x,
                ry + (BUF_CELL_H - idx_lbl.boundingRect().height()) / 2.0,
            )

            row_bg = buf_first_bg if is_next_slot else buf_cell_bg
            for col in range(GRID_WIDTH):
                bcx = buf_grid_x + col * BUF_CELL_W
                self.scene.addRect(QRectF(bcx, ry, BUF_CELL_W, BUF_CELL_H), buf_cell_pen, row_bg)

            if is_next_slot:
                hl_row_rect = QRectF(buf_grid_x, ry, buf_grid_w, BUF_CELL_H)
                self.scene.addRect(hl_row_rect, QPen(QColor(255, 209, 102, 110), 1.3), QBrush(Qt.BrushStyle.NoBrush))

            if slot_idx >= queue_count:
                continue

            row_id, row_blocks = decoded_buffer[slot_idx]
            if row_blocks is None:
                grect = QRectF(buf_grid_x + 2.5, ry + 3.5, buf_grid_w - 5.0, BUF_CELL_H - 7.0)
                gpath = QPainterPath()
                gpath.addRoundedRect(grect, 5.0, 5.0)
                self.scene.addPath(
                    gpath,
                    QPen(QColor("#8c96a6"), 1.1, Qt.PenStyle.DashLine),
                    QBrush(QColor(124, 134, 148, 135)),
                )
                gtxt = self.scene.addText(f"Неизв. ({row_id})", small_font)
                gtxt.setDefaultTextColor(QColor("#eef2f8"))
                gtxt.setPos(
                    grect.center().x() - gtxt.boundingRect().width() / 2.0,
                    grect.center().y() - gtxt.boundingRect().height() / 2.0,
                )
                continue

            for bid, bx, length, cid, spec in row_blocks:
                brect = QRectF(
                    buf_grid_x + bx * BUF_CELL_W + 2.0,
                    ry + 3.0,
                    length * BUF_CELL_W - 4.0,
                    BUF_CELL_H - 6.0,
                )
                bcap = f"★{bid}" if spec else f"#{bid}"
                self._draw_gem_rect(
                    brect,
                    color_id=cid,
                    special=spec,
                    caption=bcap,
                    font=buf_block_font,
                    alpha=235 if slot_idx == 0 else 210,
                    radius=5.0,
                )

        if extra_overflow > 0:
            more_lbl = self.scene.addText(
                f"… ещё {extra_overflow} строк в очереди (всего {queue_count})",
                small_font,
            )
            more_lbl.setDefaultTextColor(QColor("#8e9bb0"))
            more_lbl.setPos(buf_grid_x, buf_grid_top + buf_slots * BUF_CELL_H + 2.0)

        self._apply_responsive_scale()
