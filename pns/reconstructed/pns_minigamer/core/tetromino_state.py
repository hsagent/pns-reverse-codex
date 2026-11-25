from __future__ import annotations

from dataclasses import dataclass, replace
from typing import Any, Mapping

from .blockudoku import Board, Piece, SolveResult, apply_move, replay_solution
from .blockudoku_adapter import BlockudokuPuzzle, board_from_payload, state_to_puzzle
from .blockudoku_capture import SHAPE_CATALOG_XY


@dataclass(frozen=True, slots=True)
class _RecommendedPlacement:
    """Размещение привязано к слоту, а не к меняющемуся индексу массива фигур."""

    slot: int
    piece: Piece
    row: int
    column: int


class TetrominoState:
    """Независимое от GUI состояние поля и полного снимка трёх слотов."""

    def __init__(self, axis_order: str = "xy") -> None:
        """Вход: оси карты; выход: пустая сессия без запуска сети или поиска."""
        if axis_order not in {"xy", "rc"}:
            raise ValueError("Неизвестный порядок осей")
        self.axis_order = axis_order
        self.board: Board | None = None
        self.board_current = False
        self.model_current = False
        self.track_recommendations = False
        self.board_source = "unknown"
        self.pieces_seen = False
        self.unknown_shape_ids: tuple[int, ...] = ()
        self.pass_score = 0
        self.validation_issues: tuple[str, ...] = ()
        self.revision = 0
        self._wire_board: Mapping[str, Any] | None = None
        self._figures = BlockudokuPuzzle(Board.empty(), (), (), 0, axis_order)
        self._recommendation: tuple[_RecommendedPlacement, ...] = ()

    @property
    def puzzle(self) -> BlockudokuPuzzle:
        """Возвращает визуальный снимок; неизвестное поле не считается актуальным."""
        return replace(
            self._figures, board=self.board or Board.empty(),
            pass_score=self.pass_score, axis_order=self.axis_order,
        )

    @property
    def can_solve(self) -> bool:
        """Выход: можно ли рассчитывать текущие фигуры без подмены устаревшего поля."""
        current = self.board_current or (self.track_recommendations and self.model_current)
        return current and self.pieces_seen and bool(self._figures.pieces) and not self.unknown_shape_ids

    @property
    def input_key(self) -> tuple[Any, ...]:
        """Выход: неизменяемый ключ входов solver; счёт и номер события в него не входят."""
        return (
            self.board, self._figures.pieces, self._figures.slots,
            self.unknown_shape_ids, self.axis_order, self.can_solve,
        )

    def reset(self) -> None:
        """Очищает данные сеанса; поле становится неизвестным, версия не повторяется."""
        revision = self.revision + 1
        axis = self.axis_order
        track = self.track_recommendations
        self.__init__(axis)
        self.track_recommendations = track
        self.revision = revision

    def apply_event(self, event: Mapping[str, Any]) -> bool:
        """Применяет одно серверное событие сразу; возвращает факт его распознавания."""
        if event.get("kind") == "placement_observed":
            return self._apply_observed_placement(event)
        if event.get("kind") not in {"full_state", "pieces_update", "state_invalidated"}:
            return False
        issues = event.get("validation_issues", [])
        allowed_issues = {"board_values", "board_coordinates", "board_map", "board_size", "piece_map", "invalid_data"}
        if not isinstance(issues, list) or len(issues) > 3 or any(type(value) is not str or value not in allowed_issues for value in issues):
            raise ValueError("Некорректные признаки валидации")
        has_board = event.get("board_current", event.get("kind") == "full_state") is True
        has_pieces = event.get("pieces_current", "pieces" in event) is True
        if not has_board and not has_pieces and not issues:
            return False

        previous_input = self.input_key
        previous_recommendation = self._recommendation

        board = board_from_payload(event.get("board"), self.axis_order) if has_board else self.board
        figures = self._figures
        unknown = self.unknown_shape_ids
        score = event.get("passScore", self.pass_score)
        if type(score) is not int or not 0 <= score < 1 << 31:
            raise ValueError("Некорректный счёт Tetromino")
        if has_pieces:
            raw = event.get("pieces")
            unknown_values = event.get("unknown_shape_ids", [])
            if not isinstance(raw, list) or len(raw) > 3:
                raise ValueError("Некорректный снимок слотов")
            if not isinstance(unknown_values, list) or len(unknown_values) + len(raw) > 3:
                raise ValueError("Некорректный список неизвестных фигур")
            if any(type(value) is not int or not 0 <= value < 1 << 31 for value in unknown_values):
                raise ValueError("Некорректный ID неизвестной фигуры")
            unknown = tuple(unknown_values)
            if raw:
                incoming = state_to_puzzle(
                    {"pieces": raw, "unknown_shape_ids": [], "pieces_current": True, "passScore": score},
                    self.axis_order,
                    confirmed_board={"size": 9, "occupied_pairs": []},
                )
            else:
                incoming = BlockudokuPuzzle(Board.empty(), (), (), score, self.axis_order)
            figures = incoming

        # Проверки выполняются до изменения сессии: некорректное событие атомарно отклоняется.
        changed_pieces = (
            figures.pieces != self._figures.pieces or unknown != self.unknown_shape_ids
        )
        if has_board:
            self._wire_board = {
                "size": 9,
                "occupied_pairs": [list(pair) for pair in event["board"]["occupied_pairs"]],
            }
            self.board_source = "network"
            self.board_current = True
            self.model_current = False
            self._recommendation = ()
        elif has_pieces and self.pieces_seen and changed_pieces:
            empty_deal = not self._figures.pieces and not self.unknown_shape_ids
            preserve_network_board = self.board_current and (
                empty_deal or self.board_source == "traffic_placement"
            )
            if empty_deal and (self.board_current or self.model_current):
                # Между пустым набором слотов и новой выдачей фигуры не размещались.
                projected = self.board
            else:
                projected = (
                    self._project_recommended_moves(figures, unknown)
                    if not issues else None
                )
            if projected is not None:
                board = projected
                if preserve_network_board:
                    self.model_current = False
                else:
                    self.board_source = "prediction"
                    self.model_current = True
            else:
                self.model_current = False
                self._recommendation = ()
            # Локальная модель не выдаётся за подтверждённое сетевое поле.
            self.board_current = preserve_network_board
        self.board = board
        self._figures = figures
        self.unknown_shape_ids = unknown
        self.pieces_seen = self.pieces_seen or has_pieces
        self.pass_score = score
        self.validation_issues = tuple(issues)
        if any(value.startswith("board_") for value in issues):
            self.board_current = False
            self.model_current = False
            self._recommendation = ()
        if "piece_map" in issues:
            self._figures = BlockudokuPuzzle(Board.empty(), (), (), score, self.axis_order, ())
            self.unknown_shape_ids = ()
            self.pieces_seen = False
            self.model_current = False
            self._recommendation = ()
        if "invalid_data" in issues:
            self.board_current = False
            self.model_current = False
            self.pieces_seen = False
            self._figures = BlockudokuPuzzle(Board.empty(), (), (), score, self.axis_order, ())
            self.unknown_shape_ids = ()
            self._recommendation = ()
        self.revision += 1
        if not issues and self.input_key == previous_input:
            self._recommendation = previous_recommendation
        return True

    def _apply_observed_placement(self, event: Mapping[str, Any]) -> bool:
        """Применяет подтверждённый исходящий slot/coord к текущему сетевому полю."""
        if self.board is None or not self.pieces_seen:
            return False
        slot = event.get("slot")
        first = event.get("first")
        second = event.get("second")
        if type(slot) is not int or slot not in self._figures.slots:
            return False
        if type(first) is not int or type(second) is not int:
            return False
        row, column = (first, second) if self.axis_order == "rc" else (second, first)
        piece_index = self._figures.slots.index(slot)
        try:
            placed = apply_move(self.board, self._figures.pieces[piece_index], row, column)
        except ValueError:
            return False
        remaining = tuple(index for index in range(len(self._figures.pieces)) if index != piece_index)
        self.board = placed.board
        self.board_source = "traffic_placement"
        self.board_current = True
        self.model_current = False
        self._recommendation = ()
        self._figures = BlockudokuPuzzle(
            Board.empty(),
            tuple(self._figures.pieces[index] for index in remaining),
            tuple(self._figures.shape_ids[index] for index in remaining),
            self.pass_score,
            self.axis_order,
            tuple(self._figures.slots[index] for index in remaining),
        )
        self.validation_issues = ()
        self.revision += 1
        return True

    def set_recommendation(self, result: SolveResult, revision: int) -> bool:
        """Вход: проверенный solver-result/версия; выход: принят ли план этой версии."""
        if revision != self.revision or not self.can_solve:
            return False
        if replay_solution(self.puzzle.board, self.puzzle.pieces, result.moves) != result.final_board:
            raise ValueError("Результат поиска не соответствует текущему полю")
        self._recommendation = tuple(
            _RecommendedPlacement(self._figures.slots[move.piece_index],
                                  self._figures.pieces[move.piece_index], move.row, move.column)
            for move in result.moves
        )
        return True

    def _project_recommended_moves(
        self,
        figures: BlockudokuPuzzle,
        unknown: tuple[int, ...],
    ) -> Board | None:
        """По убытию слотов воспроизводит подсказанный путь только как локальную модель."""
        if not self.track_recommendations or not self._recommendation or self.board is None or unknown:
            return None
        before = dict(zip(self._figures.slots, self._figures.shape_ids, strict=True))
        after = dict(zip(figures.slots, figures.shape_ids, strict=True))
        removed = set(before) - set(after)
        refill = set(after) == {1, 2, 3} and len(before) < 3
        if refill:
            removed = set(before)
        elif not removed or any(before[slot] != after[slot] for slot in before.keys() & after.keys()):
            return None
        prefix: list[_RecommendedPlacement] = []
        for placement in self._recommendation:
            if placement.slot not in removed:
                break
            prefix.append(placement)
        if {placement.slot for placement in prefix} != removed:
            return None
        board = self.board
        for placement in prefix:
            board = apply_move(board, placement.piece, placement.row, placement.column).board
        self._recommendation = self._recommendation[len(prefix):]
        return board

    def confirm_board(self, board: Board) -> None:
        """Вход: вручную сверенное поле; выход: новая актуальная версия для расчёта."""
        self.board = board
        self.board_source = "manual"
        self.board_current = True
        self.model_current = False
        self._recommendation = ()
        self._wire_board = None
        self.revision += 1

    def restore_board(self, payload: Mapping[str, Any]) -> None:
        """Вход: сохранённые клетки/оси; выход: last-known поле, не новая сетевая версия."""
        if not isinstance(payload, Mapping):
            raise ValueError("Сохранённое поле должно быть объектом")
        axis = payload.get("axis_order", self.axis_order)
        # Ранее сохранённый формат помечал оси словом manual_confirmed.
        if axis == "manual_confirmed":
            axis = self.axis_order
        board = board_from_payload(payload, axis)
        self.axis_order = axis
        self.board = board
        self.board_source = "saved"
        self.board_current = False
        self.model_current = False
        self._recommendation = ()
        self._wire_board = None
        self.revision += 1

    def set_axis(self, axis_order: str) -> None:
        """Вход: XY/RC; выход: пересчитанное сетевое поле без поворота ручной разметки."""
        if axis_order not in {"xy", "rc"}:
            raise ValueError("Неизвестный порядок осей")
        if axis_order == self.axis_order:
            return
        if self._wire_board is not None:
            self.board = board_from_payload(self._wire_board, axis_order)
        self.axis_order = axis_order
        if self.model_current:
            self.model_current = False
        self._recommendation = ()
        self.revision += 1

    def mark_cached(self) -> None:
        """Помечает снимок с диска: поле и фигуры видны, но не получены в текущем сеансе."""
        self.board_current = False
        self.model_current = False
        self.pieces_seen = False
        self.board_source = "saved" if self.board is not None else "unknown"
        self._recommendation = ()
        self.revision += 1

    def board_payload(self) -> dict[str, Any] | None:
        """Выход: только занятые клетки и оси; без сетевых адресов и идентификаторов."""
        if self.board is None:
            return None
        pairs = [
            [column, row] if self.axis_order == "xy" else [row, column]
            for row in range(9) for column in range(9) if self.board.rows[row][column]
        ]
        return {"size": 9, "occupied_pairs": pairs, "axis_order": self.axis_order,
                "board_source": self.board_source}

    def snapshot(self) -> dict[str, Any]:
        """Выход: очищенный текущий снимок; absent slots не дополняются старыми фигурами."""
        pieces = [
            {"slot": slot, "shape_id": shape_id,
             "cells_xy_unconfirmed": [list(cell) for cell in SHAPE_CATALOG_XY[shape_id]]}
            for slot, shape_id in zip(self._figures.slots, self._figures.shape_ids, strict=True)
        ]
        return {
            "kind": "full_state" if self.board_current else "pieces_update",
            "board": self.board_payload(), "board_current": self.board_current,
            "pieces": pieces, "pieces_current": self.pieces_seen,
            "unknown_shape_ids": list(self.unknown_shape_ids), "passScore": self.pass_score,
            "board_source": self.board_source,
            "board_model_current": self.model_current,
            "validation_issues": list(self.validation_issues),
        }
