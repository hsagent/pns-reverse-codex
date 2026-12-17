from __future__ import annotations

from typing import Sequence

from PySide6.QtCore import QPointF, QRectF, Qt
from PySide6.QtGui import QBrush, QColor, QFont, QLinearGradient, QPainter, QPainterPath, QPen
from PySide6.QtWidgets import QGraphicsScene, QGraphicsView

from ..core.solitaire import (
    CARD_RANK,
    JOKER_BASE_ID,
    SolitaireCard,
    can_play_card_on_active,
    compute_blocker_ids,
    get_card_rank_index,
)
from ..core.solitaire_config import SUIT_INFO, get_bonus_card_add_count


CARD_W = 74.0
CARD_H = 100.0
CARD_RADIUS = 9.0
APK_STEP_X = 42.0
APK_STEP_Y = 54.0
FLAT_UNIT_STEP_X = 84.0

MIN_BOARD_WIDTH = 660.0
MIN_ARENA_HEIGHT = 250.0
TOP_BAR_H = 52.0
TRAY_GAP_Y = 26.0
TRAY_H = 136.0
SCENE_PAD = 24.0


def _target_ranks_hint(active_card: SolitaireCard | None) -> str:
    if active_card is None or (active_card.base_id <= 0 and not active_card.is_wild):
        return "Нет активной карты"
    if active_card.is_wild:
        return "Подходит любая открытая карта ★"
    idx = get_card_rank_index(active_card.base_id)
    if idx <= 0:
        return "—"
    low = 13 if idx == 1 else idx - 1
    high = 1 if idx == 13 else idx + 1
    return f"Подходят: {CARD_RANK[low]} или {CARD_RANK[high]} (либо ★ / Бонус)"


class SolitaireBoardView(QGraphicsView):
    """Визуальная сцена «Мастера пасьянса»: серия комбо, пирамида (x, y, floor), колода и активная карта."""

    def __init__(self, parent=None) -> None:
        super().__init__(parent)
        self.scene = QGraphicsScene(self)
        self.setScene(self.scene)
        self.setRenderHints(
            QPainter.RenderHint.Antialiasing
            | QPainter.RenderHint.TextAntialiasing
            | QPainter.RenderHint.SmoothPixmapTransform
        )
        self.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        self.setVerticalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        self.setMinimumSize(640, 460)
        self.setStyleSheet("background: #102a1f; border: 1px solid #244b39; border-radius: 8px;")

        self.pyramid: tuple[SolitaireCard, ...] = ()
        self.active_card: SolitaireCard | None = None
        self.deck: tuple[SolitaireCard, ...] = ()
        self.planned_sequence: tuple[int, ...] = ()
        self.active_step_index: int = 0
        self.recommend_draw: bool = False
        self.streak_current: int = 0
        self.streak_target: int = 0
        self.reward_card_id: int = 0
        self.is_win: bool = False

    def set_board(
        self,
        pyramid: Sequence[SolitaireCard],
        *,
        active_card: SolitaireCard | None = None,
        deck: Sequence[SolitaireCard] = (),
        planned_sequence: Sequence[int] = (),
        active_step_index: int = 0,
        recommend_draw: bool = False,
        streak_current: int = 0,
        streak_target: int = 0,
        reward_card_id: int = 0,
        is_win: bool = False,
    ) -> None:
        self.pyramid = tuple(pyramid)
        self.active_card = active_card
        self.deck = tuple(deck)
        self.planned_sequence = tuple(planned_sequence)
        self.active_step_index = max(0, int(active_step_index))
        self.recommend_draw = bool(recommend_draw)
        self.streak_current = max(0, int(streak_current))
        self.streak_target = max(0, int(streak_target))
        self.reward_card_id = int(reward_card_id)
        self.is_win = bool(is_win)
        self._redraw()

    def resizeEvent(self, event) -> None:
        super().resizeEvent(event)
        rect = self.scene.sceneRect()
        if not rect.isEmpty():
            self.fitInView(rect, Qt.AspectRatioMode.KeepAspectRatio)

    def _add_rounded_rect(
        self,
        rect: QRectF,
        rx: float,
        ry: float,
        pen: QPen,
        brush: QBrush,
    ) -> None:
        path = QPainterPath()
        path.addRoundedRect(rect, rx, ry)
        self.scene.addPath(path, pen, brush)

    def _compute_step_x(self) -> float:
        if len(self.pyramid) <= 1:
            return APK_STEP_X
        floors = {c.floor for c in self.pyramid}
        if len(floors) == 1:
            for i, a in enumerate(self.pyramid):
                for b in self.pyramid[i + 1 :]:
                    if abs(a.y - b.y) < 1e-6 and 0.5 < abs(a.x - b.x) <= 1.0 + 1e-6:
                        return FLAT_UNIT_STEP_X
        return APK_STEP_X

    def _redraw(self) -> None:
        self.scene.clear()

        step_x = self._compute_step_x()
        step_y = APK_STEP_Y

        if self.pyramid:
            min_x = min(c.x for c in self.pyramid)
            max_x = max(c.x for c in self.pyramid)
            min_y = min(c.y for c in self.pyramid)
            max_y = max(c.y for c in self.pyramid)
            raw_arena_w = (max_x - min_x) * step_x + CARD_W + 24.0
            raw_arena_h = (max_y - min_y) * step_y + CARD_H + 24.0
        else:
            min_x = max_x = min_y = max_y = 0.0
            raw_arena_w = MIN_BOARD_WIDTH
            raw_arena_h = MIN_ARENA_HEIGHT

        scene_w = max(MIN_BOARD_WIDTH, raw_arena_w + SCENE_PAD * 2)
        arena_h = max(MIN_ARENA_HEIGHT, raw_arena_h)
        arena_top = SCENE_PAD + TOP_BAR_H
        tray_top = arena_top + arena_h + TRAY_GAP_Y
        scene_h = tray_top + TRAY_H + SCENE_PAD

        # Felt background panel
        bg_grad = QLinearGradient(0, 0, 0, scene_h)
        bg_grad.setColorAt(0.0, QColor("#153a2b"))
        bg_grad.setColorAt(0.65, QColor("#102c20"))
        bg_grad.setColorAt(1.0, QColor("#0b2017"))
        self.scene.addRect(
            QRectF(0, 0, scene_w, scene_h),
            QPen(Qt.PenStyle.NoPen),
            QBrush(bg_grad),
        )

        # 1. Top streak bar
        self._draw_streak_bar(QRectF(SCENE_PAD, SCENE_PAD - 4.0, scene_w - SCENE_PAD * 2, TOP_BAR_H - 6.0))

        # 2. PlayArena felt frame
        arena_rect = QRectF(SCENE_PAD, arena_top, scene_w - SCENE_PAD * 2, arena_h)
        self._add_rounded_rect(
            arena_rect,
            12.0,
            12.0,
            QPen(QColor("#23533e"), 1.5),
            QBrush(QColor(12, 38, 28, 130)),
        )

        step_rank_by_card: dict[int, tuple[int, bool]] = {}
        remaining_seq = self.planned_sequence[self.active_step_index :]
        for offset, cid in enumerate(remaining_seq):
            if cid not in step_rank_by_card:
                step_rank_by_card[cid] = (self.active_step_index + offset + 1, offset == 0)

        active_base = 0 if self.active_card is None else self.active_card.effective_base_id

        if not self.pyramid:
            msg = "🎉 ПОЛЕ ОЧИЩЕНО — ПОБЕДА!" if self.is_win else "Ожидание расклада «Мастер пасьянса»…"
            color = QColor("#7ef0b2") if self.is_win else QColor("#8fb5a3")
            placeholder = self.scene.addText(msg, QFont("Segoe UI", 15, QFont.Weight.Bold))
            placeholder.setDefaultTextColor(color)
            br = placeholder.boundingRect()
            placeholder.setPos(
                arena_rect.center().x() - br.width() / 2.0,
                arena_rect.center().y() - br.height() / 2.0,
            )
        else:
            span_w = (max_x - min_x) * step_x + CARD_W
            span_h = (max_y - min_y) * step_y + CARD_H
            origin_x = arena_rect.left() + (arena_rect.width() - span_w) / 2.0
            origin_y = arena_rect.top() + (arena_rect.height() - span_h) / 2.0

            # Draw from deepest floor (largest `floor`) up to top floor (`floor=1` / `0`)
            ordered = sorted(
                self.pyramid,
                key=lambda c: (-c.floor, 0 if not c.operable else 1, c.y, c.x, c.card_id),
            )
            for card in ordered:
                cx = origin_x + (card.x - min_x) * step_x
                cy = origin_y + (card.y - min_y) * step_y
                blockers = compute_blocker_ids(card, self.pyramid)
                playable_now = can_play_card_on_active(card, active_base)
                step_info = step_rank_by_card.get(card.card_id)
                self._draw_card(
                    QRectF(cx, cy, CARD_W, CARD_H),
                    card,
                    blocker_count=len(blockers),
                    playable_now=playable_now,
                    step_badge=step_info,
                )

        # 3. Bottom tray: Stock (`ownCardList`) + Active (`MarchTarget`)
        self._draw_bottom_tray(QRectF(SCENE_PAD, tray_top, scene_w - SCENE_PAD * 2, TRAY_H))

        final_rect = QRectF(0, 0, scene_w, scene_h)
        self.scene.setSceneRect(final_rect)
        self.fitInView(final_rect, Qt.AspectRatioMode.KeepAspectRatio)

    def _draw_streak_bar(self, rect: QRectF) -> None:
        self._add_rounded_rect(
            rect,
            10.0,
            10.0,
            QPen(QColor("#285c45"), 1.2),
            QBrush(QColor("#133326")),
        )
        target = self.streak_target if self.streak_target > 0 else 5
        title = self.scene.addText(
            f"Серия комбо: {self.streak_current} / {target}",
            QFont("Segoe UI", 10, QFont.Weight.Bold),
        )
        title.setDefaultTextColor(QColor("#d9efe4"))
        title.setPos(rect.left() + 14.0, rect.center().y() - title.boundingRect().height() / 2.0)

        dots_start_x = rect.left() + 185.0
        dot_r = 9.0
        dot_gap = 28.0
        for i in range(target):
            lit = i < self.streak_current
            cx = dots_start_x + i * dot_gap
            cy = rect.center().y()
            fill = QColor("#f7c948") if lit else QColor("#1c4635")
            pen = QPen(QColor("#fff0a8") if lit else QColor("#396f57"), 1.8)
            self.scene.addEllipse(QRectF(cx - dot_r, cy - dot_r, dot_r * 2, dot_r * 2), pen, QBrush(fill))

        if self.reward_card_id == JOKER_BASE_ID:
            reward_text = "Награда серии: ★ Джокер"
            reward_color = QColor("#e3b8ff")
        elif self.reward_card_id > 0:
            cnt = get_bonus_card_add_count(self.reward_card_id)
            reward_text = f"Награда серии: +{cnt} в колоду" if cnt > 0 else f"Награда #{self.reward_card_id}"
            reward_color = QColor("#8ef0c0")
        else:
            reward_text = "Сброс серии при доборе обычной карты"
            reward_color = QColor("#93b8a6")

        rlabel = self.scene.addText(reward_text, QFont("Segoe UI", 9, QFont.Weight.DemiBold))
        rlabel.setDefaultTextColor(reward_color)
        rlabel.setPos(
            rect.right() - rlabel.boundingRect().width() - 14.0,
            rect.center().y() - rlabel.boundingRect().height() / 2.0,
        )

    def _draw_bottom_tray(self, rect: QRectF) -> None:
        self._add_rounded_rect(
            rect,
            12.0,
            12.0,
            QPen(QColor("#285c45"), 1.4),
            QBrush(QColor("#0e291e")),
        )

        # Left side: Stock pile (`ownCardList`)
        stock_x = rect.left() + 26.0
        stock_y = rect.top() + 24.0
        stock_count = len(self.deck)

        stock_title = self.scene.addText(
            f"Колода запаса: {stock_count}",
            QFont("Segoe UI", 10, QFont.Weight.Bold),
        )
        stock_title.setDefaultTextColor(QColor("#ffd970") if self.recommend_draw else QColor("#cfe8dc"))
        stock_title.setPos(stock_x - 4.0, rect.top() + 2.0)

        fan_visible = min(stock_count, 8)
        fan_step = 16.0 if fan_visible <= 6 else 12.0
        if fan_visible == 0:
            empty_rect = QRectF(stock_x, stock_y, CARD_W, CARD_H)
            self._add_rounded_rect(
                empty_rect,
                CARD_RADIUS,
                CARD_RADIUS,
                QPen(QColor("#355e4c"), 1.5, Qt.PenStyle.DashLine),
                QBrush(QColor(20, 48, 36, 90)),
            )
            em = self.scene.addText("ПУСТО", QFont("Segoe UI", 9, QFont.Weight.Bold))
            em.setDefaultTextColor(QColor("#6d9684"))
            em.setPos(
                empty_rect.center().x() - em.boundingRect().width() / 2.0,
                empty_rect.center().y() - em.boundingRect().height() / 2.0,
            )
        else:
            # Draw from bottom of fan to top (`floor == 1` on right/top so top card is prominent)
            for idx in range(fan_visible - 1, -1, -1):
                deck_card = self.deck[idx]
                fx = stock_x + (fan_visible - 1 - idx) * fan_step
                card_rect = QRectF(fx, stock_y, CARD_W, CARD_H)
                is_top_stock = idx == 0
                highlight_draw = is_top_stock and self.recommend_draw
                self._draw_stock_card(card_rect, deck_card, is_top=is_top_stock, highlight_draw=highlight_draw)

            if self.recommend_draw:
                top_fx = stock_x + (fan_visible - 1) * fan_step
                badge_rect = QRectF(top_fx - 6.0, stock_y + CARD_H - 26.0, CARD_W + 12.0, 24.0)
                self._add_rounded_rect(
                    badge_rect,
                    8.0,
                    8.0,
                    QPen(QColor("#ffffff"), 1.5),
                    QBrush(QColor("#f59f00")),
                )
                btxt = self.scene.addText("1 • ВЗЯТЬ", QFont("Segoe UI", 8, QFont.Weight.Black))
                btxt.setDefaultTextColor(QColor("#111915"))
                btxt.setPos(
                    badge_rect.center().x() - btxt.boundingRect().width() / 2.0,
                    badge_rect.center().y() - btxt.boundingRect().height() / 2.0,
                )

        # Right side: Active card (`MarchTarget`)
        active_x = max(rect.center().x() + 36.0, stock_x + 230.0)
        active_rect = QRectF(active_x, stock_y, CARD_W, CARD_H)

        active_title = self.scene.addText(
            "Активная карта",
            QFont("Segoe UI", 10, QFont.Weight.Bold),
        )
        active_title.setDefaultTextColor(QColor("#8ef0c0"))
        active_title.setPos(active_x - 4.0, rect.top() + 2.0)

        if self.active_card is None:
            self._add_rounded_rect(
                active_rect,
                CARD_RADIUS,
                CARD_RADIUS,
                QPen(QColor("#3d6e58"), 1.6, Qt.PenStyle.DashLine),
                QBrush(QColor(20, 52, 39, 100)),
            )
            dash = self.scene.addText("—", QFont("Segoe UI", 16, QFont.Weight.Bold))
            dash.setDefaultTextColor(QColor("#78a390"))
            dash.setPos(
                active_rect.center().x() - dash.boundingRect().width() / 2.0,
                active_rect.center().y() - dash.boundingRect().height() / 2.0,
            )
        else:
            # Subtle halo around active target card
            halo = active_rect.adjusted(-4.0, -4.0, 4.0, 4.0)
            self._add_rounded_rect(
                halo,
                CARD_RADIUS + 3.0,
                CARD_RADIUS + 3.0,
                QPen(QColor("#52e59b"), 2.0),
                QBrush(QColor(82, 229, 155, 36)),
            )
            self._draw_card(
                active_rect,
                self.active_card,
                blocker_count=0,
                playable_now=False,
                step_badge=None,
                force_face_up=True,
            )

        hint_text = _target_ranks_hint(self.active_card)
        hint_item = self.scene.addText(hint_text, QFont("Segoe UI", 9, QFont.Weight.DemiBold))
        hint_item.setDefaultTextColor(QColor("#bfe3d2"))
        hint_item.setPos(active_rect.right() + 16.0, active_rect.center().y() - 22.0)

        if self.active_card is not None:
            id_item = self.scene.addText(
                f"ID #{self.active_card.card_id}",
                QFont("Segoe UI", 8),
            )
            id_item.setDefaultTextColor(QColor("#7fa895"))
            id_item.setPos(active_rect.right() + 16.0, active_rect.center().y() + 2.0)

    def _draw_stock_card(
        self,
        rect: QRectF,
        card: SolitaireCard,
        *,
        is_top: bool,
        highlight_draw: bool,
    ) -> None:
        # Shadow
        self._add_rounded_rect(
            rect.translated(2.0, 3.0),
            CARD_RADIUS,
            CARD_RADIUS,
            QPen(Qt.PenStyle.NoPen),
            QBrush(QColor(0, 0, 0, 90)),
        )
        if card.is_wild:
            grad = QLinearGradient(rect.topLeft(), rect.bottomRight())
            grad.setColorAt(0.0, QColor("#6d36a8"))
            grad.setColorAt(1.0, QColor("#3e1c68"))
        elif card.is_bonus_add:
            grad = QLinearGradient(rect.topLeft(), rect.bottomRight())
            grad.setColorAt(0.0, QColor("#1f7a68"))
            grad.setColorAt(1.0, QColor("#124b40"))
        else:
            grad = QLinearGradient(rect.topLeft(), rect.bottomRight())
            grad.setColorAt(0.0, QColor("#3b4f94"))
            grad.setColorAt(1.0, QColor("#232f5e"))

        border_color = QColor("#ffb703") if highlight_draw else (QColor("#cbd8ff") if is_top else QColor("#6b7db8"))
        border_w = 3.0 if highlight_draw else (1.8 if is_top else 1.2)
        self._add_rounded_rect(rect, CARD_RADIUS, CARD_RADIUS, QPen(border_color, border_w), QBrush(grad))

        inner = rect.adjusted(6.0, 6.0, -6.0, -6.0)
        self._add_rounded_rect(
            inner,
            CARD_RADIUS - 3.0,
            CARD_RADIUS - 3.0,
            QPen(QColor(255, 255, 255, 55), 1.0),
            QBrush(Qt.BrushStyle.NoBrush),
        )

        if is_top and (card.base_id > 0 or card.is_wild):
            lbl = self.scene.addText(card.short_label, QFont("Segoe UI", 11, QFont.Weight.Bold))
            lbl.setDefaultTextColor(QColor("#fff3c4"))
            lbl.setPos(
                rect.center().x() - lbl.boundingRect().width() / 2.0,
                rect.center().y() - lbl.boundingRect().height() / 2.0,
            )

    def _draw_card(
        self,
        rect: QRectF,
        card: SolitaireCard,
        *,
        blocker_count: int,
        playable_now: bool,
        step_badge: tuple[int, bool] | None,
        force_face_up: bool = False,
    ) -> None:
        # Drop shadow
        self._add_rounded_rect(
            rect.translated(2.5, 3.5),
            CARD_RADIUS,
            CARD_RADIUS,
            QPen(Qt.PenStyle.NoPen),
            QBrush(QColor(0, 0, 0, 95)),
        )

        face_up = force_face_up or (card.show and (card.base_id > 0 or card.is_wild or card.is_bonus_add))

        if not face_up:
            # Hidden card back (`pic_jlds_beimian` / special back)
            if card.is_wild:
                back_grad = QLinearGradient(rect.topLeft(), rect.bottomRight())
                back_grad.setColorAt(0.0, QColor("#5d2e91"))
                back_grad.setColorAt(1.0, QColor("#361857"))
            elif card.is_bonus_add:
                back_grad = QLinearGradient(rect.topLeft(), rect.bottomRight())
                back_grad.setColorAt(0.0, QColor("#1f6e5f"))
                back_grad.setColorAt(1.0, QColor("#114238"))
            else:
                back_grad = QLinearGradient(rect.topLeft(), rect.bottomRight())
                back_grad.setColorAt(0.0, QColor("#453578"))
                back_grad.setColorAt(1.0, QColor("#2a1f4d"))

            self._add_rounded_rect(
                rect,
                CARD_RADIUS,
                CARD_RADIUS,
                QPen(QColor("#7d6bb3"), 1.4),
                QBrush(back_grad),
            )
            inner = rect.adjusted(6.0, 6.0, -6.0, -6.0)
            self._add_rounded_rect(
                inner,
                CARD_RADIUS - 3.0,
                CARD_RADIUS - 3.0,
                QPen(QColor(255, 255, 255, 42), 1.0, Qt.PenStyle.DotLine),
                QBrush(Qt.BrushStyle.NoBrush),
            )
            lock_str = f"🔒{blocker_count}" if blocker_count > 0 else f"F{card.floor}"
            lock_lbl = self.scene.addText(lock_str, QFont("Segoe UI", 9, QFont.Weight.Bold))
            lock_lbl.setDefaultTextColor(QColor("#d2c7f5"))
            lock_lbl.setPos(
                rect.center().x() - lock_lbl.boundingRect().width() / 2.0,
                rect.center().y() - lock_lbl.boundingRect().height() / 2.0,
            )
            return

        # Face-up card
        dimmed = not force_face_up and not card.operable
        if card.is_wild:
            face_grad = QLinearGradient(rect.topLeft(), rect.bottomRight())
            face_grad.setColorAt(0.0, QColor("#fff7db" if not dimmed else "#d6ceb4"))
            face_grad.setColorAt(1.0, QColor("#f3dcff" if not dimmed else "#c4b0cf"))
            ink = QColor("#6c1fb8")
        elif card.is_bonus_add:
            face_grad = QLinearGradient(rect.topLeft(), rect.bottomRight())
            face_grad.setColorAt(0.0, QColor("#e6fff7" if not dimmed else "#bfd9d0"))
            face_grad.setColorAt(1.0, QColor("#c4f5e3" if not dimmed else "#9ec7b8"))
            ink = QColor("#0d6b53")
        else:
            face_grad = QLinearGradient(rect.topLeft(), rect.bottomRight())
            face_grad.setColorAt(0.0, QColor("#ffffff" if not dimmed else "#d2dad6"))
            face_grad.setColorAt(1.0, QColor("#eef2f5" if not dimmed else "#bcc6c1"))
            _suit_name, rgb = SUIT_INFO.get(card.colour, ("spades", (32, 38, 48)))
            ink = QColor(*rgb)
            if dimmed:
                ink.setAlpha(175)

        if step_badge is not None:
            _step_no, is_primary = step_badge
            border_pen = QPen(QColor("#00f59b" if is_primary else "#38bdf8"), 3.2 if is_primary else 2.4)
        elif playable_now:
            border_pen = QPen(QColor("#facc15"), 2.3)
        elif dimmed:
            border_pen = QPen(QColor("#75857e"), 1.2)
        else:
            border_pen = QPen(QColor("#b8c4be"), 1.5)

        self._add_rounded_rect(rect, CARD_RADIUS, CARD_RADIUS, border_pen, QBrush(face_grad))

        # Top-left rank + suit
        corner_str = "★" if card.is_wild else (card.rank_label if card.is_bonus_add else f"{card.rank_label}{card.suit_symbol}")
        tl = self.scene.addText(corner_str, QFont("Segoe UI", 10, QFont.Weight.Bold))
        tl.setDefaultTextColor(ink)
        tl.setPos(rect.left() + 4.0, rect.top() + 1.0)

        # Center emblem
        if card.is_wild:
            center_str = "JOK"
            center_font = QFont("Segoe UI", 14, QFont.Weight.Black)
        elif card.is_bonus_add:
            center_str = f"{card.rank_label}\nКАРТЫ"
            center_font = QFont("Segoe UI", 10, QFont.Weight.Black)
        else:
            center_str = card.suit_symbol if card.suit_symbol else card.rank_label
            center_font = QFont("Segoe UI", 20, QFont.Weight.Bold)

        center_item = self.scene.addText(center_str, center_font)
        center_item.setDefaultTextColor(ink)
        cbr = center_item.boundingRect()
        center_item.setPos(
            rect.center().x() - cbr.width() / 2.0,
            rect.center().y() - cbr.height() / 2.0 + 2.0,
        )

        # Card ID footer (`#id`)
        id_lbl = self.scene.addText(f"#{card.card_id}", QFont("Segoe UI", 7))
        id_lbl.setDefaultTextColor(QColor("#66756e"))
        id_lbl.setPos(rect.left() + 5.0, rect.bottom() - 17.0)

        if dimmed and blocker_count > 0:
            lock_item = self.scene.addText(f"🔒{blocker_count}", QFont("Segoe UI", 7, QFont.Weight.Bold))
            lock_item.setDefaultTextColor(QColor("#495952"))
            lock_item.setPos(
                rect.right() - lock_item.boundingRect().width() - 4.0,
                rect.bottom() - 18.0,
            )

        # Planned move step badge (`1`, `2`, `3`, ...)
        if step_badge is not None:
            step_num, is_primary = step_badge
            bw = 26.0 if step_num < 10 else 32.0
            bh = 22.0
            brect = QRectF(rect.right() - bw + 5.0, rect.top() - 6.0, bw, bh)
            bg = QColor("#00e68a") if is_primary else QColor("#0284c7")
            fg = QColor("#062417") if is_primary else QColor("#ffffff")
            self._add_rounded_rect(
                brect,
                9.0,
                9.0,
                QPen(QColor("#ffffff"), 1.6),
                QBrush(bg),
            )
            stxt = self.scene.addText(str(step_num), QFont("Segoe UI", 9, QFont.Weight.Black))
            stxt.setDefaultTextColor(fg)
            stxt.setPos(
                brect.center().x() - stxt.boundingRect().width() / 2.0,
                brect.center().y() - stxt.boundingRect().height() / 2.0,
            )
