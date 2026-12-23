import os
import json
import unittest
from unittest.mock import patch

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

from PySide6.QtCore import QObject, Signal
from PySide6.QtWidgets import QApplication

from pns_minigamer.core.water_sort import WaterSortMove, WaterSortPlanResult
from pns_minigamer.core.water_sort_capture import (
    WaterSortBottleDto,
    WaterSortServerEvent,
    WaterSortStateReducer,
)
from pns_minigamer.ui.water_sort_window import WaterSortWindow


class ManualWorker(QObject):
    """Deterministic controllable search stub for race-condition tests."""

    result_ready = Signal(int, object)
    failed = Signal(int, str)
    finished = Signal()
    instances: list["ManualWorker"] = []

    def __init__(self, puzzle, revision: int = 0, parent=None) -> None:
        super().__init__(parent)
        self.puzzle = puzzle
        self.revision = revision
        self._running = False
        self.instances.append(self)

    def start(self) -> None:
        self._running = True

    def isRunning(self) -> bool:
        return self._running

    def wait(self, _timeout: int = 0) -> bool:
        self._running = False
        return True

    def deleteLater(self) -> None:
        pass

    def complete(self, result: WaterSortPlanResult) -> None:
        self._running = False
        self.result_ready.emit(self.revision, result)
        self.finished.emit()


class WaterSortWindowTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.app = QApplication.instance() or QApplication([])

    def _wait_search(self, window: WaterSortWindow) -> None:
        worker = window.search_worker
        if worker is not None:
            self.assertTrue(worker.wait(10000))
        self.app.processEvents()

    def test_offline_json_solver_runs_in_worker_and_updates_output(self) -> None:
        with patch("pns_minigamer.ui.water_sort_window.list_capture_adapters", return_value=()):
            window = WaterSortWindow()
        try:
            window.solve_puzzle()
            worker = window._offline_worker
            self.assertIsNotNone(worker)
            self.assertFalse(window.solve_json_button.isEnabled())
            self.assertTrue(worker.wait(10000))
            self.app.processEvents()
            self.assertIsNone(window._offline_worker)
            self.assertTrue(window.solve_json_button.isEnabled())
            self.assertTrue(json.loads(window.output.toPlainText())["solved"])
        finally:
            window.close()

    def test_initial_snapshot_route_advance_off_route_reveal_win_and_new_round(self) -> None:
        with patch("pns_minigamer.ui.water_sort_window.list_capture_adapters", return_value=()):
            window = WaterSortWindow()
        reducer = WaterSortStateReducer()
        try:
            # 1. Initial board with non-contiguous server IDs (10, 20, 30, 40 -> visible #1, #2, #3, #4)
            init_outcome = reducer.apply_event(
                WaterSortServerEvent(
                    kind="full_snapshot",
                    bottles=(
                        WaterSortBottleDto(bottle_id=20, capacity=2, layers=(2, 1)),
                        WaterSortBottleDto(bottle_id=10, capacity=2, layers=(1, 2)),
                        WaterSortBottleDto(bottle_id=40, capacity=2, layers=()),
                        WaterSortBottleDto(bottle_id=30, capacity=2, layers=()),
                    ),
                    challenge_pass_id=1,
                    sn=100,
                )
            )
            window._on_reducer_outcome(init_outcome)
            self._wait_search(window)

            self.assertEqual(len(window._planned_moves), 3)
            first_move = window._planned_moves[0]
            self.assertEqual(
                window.board_view.highlighted_display_pour,
                (first_move.source + 1, first_move.destination + 1),
            )
            self.assertIn(
                f"Колба {first_move.source + 1} → {first_move.destination + 1}",
                window.play_hint.text(),
            )
            # Actual board state is shown, NOT the predicted end-of-route state
            self.assertEqual(window.board_view.bottles[2].layers, ())
            self.assertEqual(window.board_view.bottles[3].layers, ())

            # 2. Matching pour on route advances hint without starting a new search worker
            src_b = reducer.current.bottles[first_move.source]
            dst_b = reducer.current.bottles[first_move.destination]
            with patch("pns_minigamer.ui.water_sort_window.WaterSortSearchWorker") as worker_cls:
                pour1 = reducer.apply_event(
                    WaterSortServerEvent(
                        kind="pour_ack",
                        org_bottle=WaterSortBottleDto(
                            bottle_id=src_b.bottle_id,
                            capacity=2,
                            layers=src_b.layers[: -first_move.count],
                        ),
                        target_bottle=WaterSortBottleDto(
                            bottle_id=dst_b.bottle_id,
                            capacity=2,
                            layers=(*dst_b.layers, *([first_move.color] * first_move.count)),
                        ),
                        challenge_pass_id=1,
                        sn=100,
                    )
                )
                self.assertEqual(pour1.status, "pour_applied")
                window._on_reducer_outcome(pour1)
                worker_cls.assert_not_called()
            self.assertEqual(len(window._planned_moves), 2)

            # 3. Legal gameplay off-route pour (pouring dst_b into the other empty bottle #4, id=40)
            # updates both bottles immediately and clears route without auto-search
            other_empty_id = 40 if dst_b.bottle_id != 40 else 30
            updated_dst = next(b for b in reducer.current.bottles if b.bottle_id == dst_b.bottle_id)
            off_route_pour = reducer.apply_event(
                WaterSortServerEvent(
                    kind="pour_ack",
                    org_bottle=WaterSortBottleDto(
                        bottle_id=updated_dst.bottle_id,
                        capacity=2,
                        layers=(),
                    ),
                    target_bottle=WaterSortBottleDto(
                        bottle_id=other_empty_id,
                        capacity=2,
                        layers=updated_dst.layers,
                    ),
                    challenge_pass_id=1,
                    sn=100,
                )
            )
            self.assertEqual(off_route_pour.status, "pour_applied")
            with patch("pns_minigamer.ui.water_sort_window.WaterSortSearchWorker") as worker_cls:
                window._on_reducer_outcome(off_route_pour)
                worker_cls.assert_not_called()
            self.assertEqual(window._planned_moves, [])
            self.assertIsNone(window.board_view.highlighted_pour)
            self.assertIn("Пересчитать", window.play_hint.text())

            # 4. New round with a hidden layer (0) -> auto-search finds reveal route;
            # then pour revealing 0 -> 5 triggers automatic recalculation!
            round2 = reducer.apply_event(
                WaterSortServerEvent(
                    kind="full_snapshot",
                    bottles=(
                        WaterSortBottleDto(bottle_id=1, capacity=2, layers=(0, 3)),
                        WaterSortBottleDto(bottle_id=2, capacity=2, layers=(5,)),
                        WaterSortBottleDto(bottle_id=3, capacity=2, layers=()),
                    ),
                    challenge_pass_id=2,
                    sn=200,
                )
            )
            window._on_reducer_outcome(round2)
            self._wait_search(window)
            self.assertEqual(window._planned_moves, [WaterSortMove(source=0, destination=2, count=1, color=3)])

            reveal_pour = reducer.apply_event(
                WaterSortServerEvent(
                    kind="pour_ack",
                    org_bottle=WaterSortBottleDto(bottle_id=1, capacity=2, layers=(5,)),
                    target_bottle=WaterSortBottleDto(bottle_id=3, capacity=2, layers=(3,)),
                    challenge_pass_id=2,
                    sn=200,
                )
            )
            window._on_reducer_outcome(reveal_pour)
            self._wait_search(window)
            self.assertEqual(window.board_view.bottles[0].layers, (5,))

            # 5. Level completion (is_win=True) clears route and displays completion
            win_round = reducer.apply_event(
                WaterSortServerEvent(
                    kind="full_snapshot",
                    bottles=(
                        WaterSortBottleDto(bottle_id=1, capacity=2, layers=(5,)),
                        WaterSortBottleDto(bottle_id=2, capacity=2, layers=(5,)),
                    ),
                    challenge_pass_id=3,
                    sn=300,
                )
            )
            window._on_reducer_outcome(win_round)
            self._wait_search(window)
            win_pour = reducer.apply_event(
                WaterSortServerEvent(
                    kind="pour_ack",
                    org_bottle=WaterSortBottleDto(bottle_id=1, capacity=2, layers=()),
                    target_bottle=WaterSortBottleDto(bottle_id=2, capacity=2, layers=(5, 5)),
                    challenge_pass_id=3,
                    sn=300,
                    is_win=True,
                )
            )
            window._on_reducer_outcome(win_pour)
            self.assertEqual(window._planned_moves, [])
            self.assertIn("завершён", window.play_hint.text().lower())

            # Resize preserves valid scene rect and bottle count
            window.resize(620, 500)
            self.app.processEvents()
            self.assertEqual(len(window.board_view.bottles), 2)
        finally:
            window.close()

    def test_stale_worker_result_does_not_overwrite_newer_round_and_rebases_matching_pour(self) -> None:
        ManualWorker.instances.clear()

        with patch("pns_minigamer.ui.water_sort_window.list_capture_adapters", return_value=()), patch(
            "pns_minigamer.ui.water_sort_window.WaterSortSearchWorker",
            ManualWorker,
        ):
            window = WaterSortWindow()
            reducer = WaterSortStateReducer()
            try:
                snap1 = reducer.apply_event(
                    WaterSortServerEvent(
                        kind="full_snapshot",
                        bottles=(
                            WaterSortBottleDto(bottle_id=1, capacity=2, layers=(1, 2)),
                            WaterSortBottleDto(bottle_id=2, capacity=2, layers=(2, 1)),
                            WaterSortBottleDto(bottle_id=3, capacity=2, layers=()),
                        ),
                        challenge_pass_id=1,
                        sn=10,
                    )
                )
                window._on_reducer_outcome(snap1)
                self.assertEqual(len(ManualWorker.instances), 1)
                worker1 = ManualWorker.instances[0]

                # Player performs move 0 -> 2 while worker1 is still running!
                pour_during_search = reducer.apply_event(
                    WaterSortServerEvent(
                        kind="pour_ack",
                        org_bottle=WaterSortBottleDto(bottle_id=1, capacity=2, layers=(1,)),
                        target_bottle=WaterSortBottleDto(bottle_id=3, capacity=2, layers=(2,)),
                        challenge_pass_id=1,
                        sn=10,
                    )
                )
                window._on_reducer_outcome(pour_during_search)

                # Worker1 finishes with 3-move plan starting with 0 -> 2 -> rebased to remaining 2 moves!
                worker1.complete(
                    WaterSortPlanResult(
                        outcome="full_solution",
                        solved=True,
                        moves=(
                            WaterSortMove(0, 2, 1, 2),
                            WaterSortMove(1, 0, 1, 1),
                            WaterSortMove(1, 2, 1, 2),
                        ),
                        final_state=((1, 1), (), (2, 2)),
                        termination="solved",
                        visited_nodes=6,
                        unknown_layers=0,
                        newly_exposed_unknowns=0,
                        message="Полное решение найдено.",
                    )
                )
                self.assertEqual(
                    window._planned_moves,
                    [WaterSortMove(1, 0, 1, 1), WaterSortMove(1, 2, 1, 2)],
                )

                # Now start manual recalculate (worker2), then a new round arrives before worker2 completes
                window.plan_progress()
                self.assertEqual(len(ManualWorker.instances), 2)
                worker2 = ManualWorker.instances[1]

                snap2 = reducer.apply_event(
                    WaterSortServerEvent(
                        kind="full_snapshot",
                        bottles=(
                            WaterSortBottleDto(bottle_id=1, capacity=2, layers=(9,)),
                            WaterSortBottleDto(bottle_id=2, capacity=2, layers=(9,)),
                        ),
                        challenge_pass_id=2,
                        sn=20,
                    )
                )
                window._on_reducer_outcome(snap2)
                # Worker2 finishes with stale round-1 plan -> must be discarded, and round-2 worker3 starts!
                worker2.complete(
                    WaterSortPlanResult(
                        outcome="full_solution",
                        solved=True,
                        moves=(WaterSortMove(1, 0, 1, 1),),
                        final_state=((1, 1), ()),
                        termination="solved",
                        visited_nodes=3,
                        unknown_layers=0,
                        newly_exposed_unknowns=0,
                        message="Устаревшее решение.",
                    )
                )
                self.assertEqual(window._planned_moves, [])
                self.assertEqual(len(ManualWorker.instances), 3)
                ManualWorker.instances[2].complete(
                    WaterSortPlanResult(
                        outcome="full_solution",
                        solved=True,
                        moves=(WaterSortMove(0, 1, 1, 9),),
                        final_state=((), (9, 9)),
                        termination="solved",
                        visited_nodes=2,
                        unknown_layers=0,
                        newly_exposed_unknowns=0,
                        message="Полное решение найдено.",
                    )
                )
                self.assertEqual(window._planned_moves, [WaterSortMove(0, 1, 1, 9)])
            finally:
                window.close()

    def test_off_route_pour_with_advancing_sn_updates_board_and_advances_queued_search_revision(self) -> None:
        ManualWorker.instances.clear()

        with patch("pns_minigamer.ui.water_sort_window.list_capture_adapters", return_value=()), patch(
            "pns_minigamer.ui.water_sort_window.WaterSortSearchWorker",
            ManualWorker,
        ):
            window = WaterSortWindow()
            reducer = WaterSortStateReducer()
            try:
                snap = reducer.apply_event(
                    WaterSortServerEvent(
                        kind="full_snapshot",
                        bottles=(
                            WaterSortBottleDto(bottle_id=1, capacity=3, layers=(0, 3)),
                            WaterSortBottleDto(bottle_id=2, capacity=3, layers=(5,)),
                            WaterSortBottleDto(bottle_id=3, capacity=3, layers=()),
                            WaterSortBottleDto(bottle_id=4, capacity=3, layers=()),
                        ),
                        challenge_pass_id=9,
                        sn=10,
                    )
                )
                window._on_reducer_outcome(snap)
                self.assertEqual(len(ManualWorker.instances), 1)
                worker1 = ManualWorker.instances[0]

                # Pour 1 (sn=11) reveals 0 -> 5 while worker1 is running -> queues pending search
                pour_reveal = reducer.apply_event(
                    WaterSortServerEvent(
                        kind="pour_ack",
                        org_bottle=WaterSortBottleDto(bottle_id=1, capacity=3, layers=(5,)),
                        target_bottle=WaterSortBottleDto(bottle_id=3, capacity=3, layers=(3,)),
                        challenge_pass_id=9,
                        sn=11,
                    )
                )
                self.assertEqual(pour_reveal.status, "pour_applied")
                window._on_reducer_outcome(pour_reveal)
                self.assertIsNotNone(window._pending_search_revision)
                self.assertEqual(window.board_view.bottles[0].layers, (5,))
                self.assertEqual(window.board_view.bottles[2].layers, (3,))

                # Pour 2 (sn=12) is an ordinary pour (bottle #3 -> bottle #4) BEFORE worker1 finishes:
                # board updates immediately and _pending_search_revision advances to the latest revision!
                pour_off_hint = reducer.apply_event(
                    WaterSortServerEvent(
                        kind="pour_ack",
                        org_bottle=WaterSortBottleDto(bottle_id=3, capacity=3, layers=()),
                        target_bottle=WaterSortBottleDto(bottle_id=4, capacity=3, layers=(3,)),
                        challenge_pass_id=9,
                        sn=12,
                    )
                )
                self.assertEqual(pour_off_hint.status, "pour_applied")
                window._on_reducer_outcome(pour_off_hint)
                self.assertEqual(window.board_view.bottles[2].layers, ())
                self.assertEqual(window.board_view.bottles[3].layers, (3,))
                self.assertEqual(window._pending_search_revision, window._board_revision)

                # Worker1 finishes -> discarded in favor of worker2 on the latest post-Pour-2 board
                worker1.complete(
                    WaterSortPlanResult(
                        outcome="reveal_required",
                        solved=False,
                        moves=(WaterSortMove(0, 2, 1, 3),),
                        final_state=((0,), (5,), (3,), ()),
                        termination="solved",
                        visited_nodes=4,
                        unknown_layers=1,
                        newly_exposed_unknowns=1,
                        message="Раскрытие.",
                    )
                )
                self.assertEqual(len(ManualWorker.instances), 2)
                worker2 = ManualWorker.instances[1]
                self.assertEqual(worker2.puzzle.bottles, ((5,), (5,), (), (3,)))

                worker2.complete(
                    WaterSortPlanResult(
                        outcome="full_solution",
                        solved=True,
                        moves=(WaterSortMove(0, 1, 1, 5),),
                        final_state=((), (5, 5), (), (3,)),
                        termination="solved",
                        visited_nodes=2,
                        unknown_layers=0,
                        newly_exposed_unknowns=0,
                        message="Маршрут найден.",
                    )
                )
                self.assertEqual(window._planned_moves, [WaterSortMove(0, 1, 1, 5)])

                # Player now makes an off-hint pour (bottle #1 -> bottle #3 instead of #1 -> #2) with sn=13:
                # board updates immediately, stale highlight clears, and UI prompts «Пересчитать»
                off_route_idle = reducer.apply_event(
                    WaterSortServerEvent(
                        kind="pour_ack",
                        org_bottle=WaterSortBottleDto(bottle_id=1, capacity=3, layers=()),
                        target_bottle=WaterSortBottleDto(bottle_id=3, capacity=3, layers=(5,)),
                        challenge_pass_id=9,
                        sn=13,
                    )
                )
                self.assertEqual(off_route_idle.status, "pour_applied")
                window._on_reducer_outcome(off_route_idle)
                self.assertEqual(window.board_view.bottles[0].layers, ())
                self.assertEqual(window.board_view.bottles[2].layers, (5,))
                self.assertEqual(window._planned_moves, [])
                self.assertIsNone(window.board_view.highlighted_pour)
                self.assertIn("Пересчитать", window.play_hint.text())
                self.assertEqual(len(ManualWorker.instances), 2)
            finally:
                window.close()


if __name__ == "__main__":
    unittest.main()
