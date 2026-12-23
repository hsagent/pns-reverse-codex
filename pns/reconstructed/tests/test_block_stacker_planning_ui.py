"""Automatic and manual offline planning, stale-result rejection and cancellation."""
from dataclasses import replace
import json
import os
from pathlib import Path
from tempfile import TemporaryDirectory
from time import monotonic,sleep
import unittest
from unittest.mock import Mock,patch

os.environ.setdefault('QT_QPA_PLATFORM','offscreen')
try:
    from PySide6.QtCore import QObject, Signal
    from PySide6.QtWidgets import QApplication
except ImportError:
    QApplication=None

from pns_minigamer.core.block_stacker import BlockStackerSnapshot,StackCard,StackLayer
from pns_minigamer.core.block_stacker_apk_rules import simulate_apk_placement
from pns_minigamer.core.block_stacker_full_buffer import FullBufferLimits,search_full_buffer
from pns_minigamer.ui.block_stacker_card_art import StackCardGraphicsItem


@unittest.skipUnless(QApplication is not None,'PySide6-Essentials is not installed')
class StackerPlanningUiTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):cls.app=QApplication.instance() or QApplication([])

    def setUp(self):
        self.temp=TemporaryDirectory();self.addCleanup(self.temp.cleanup)
        self.state=BlockStackerSnapshot((),(1,2,3),0,
            (StackCard(1,0,(StackLayer(1,1),)),),(),())
        self.adapters=patch('pns_minigamer.ui.block_stacker_window.list_capture_adapters',return_value=())
        self.adapters.start();self.addCleanup(self.adapters.stop)
        self.deep_threshold=patch('pns_minigamer.ui.block_stacker_window._DEEP_CLEAR_THRESHOLD',0)
        self.deep_threshold.start();self.addCleanup(self.deep_threshold.stop)
        self.capture_path = Path(self.temp.name) / 'snapshot.json'
        self.path=patch('pns_minigamer.ui.block_stacker_window.BlockStackerWindow._snapshot_path',
                        return_value=self.capture_path)
        self.path.start();self.addCleanup(self.path.stop)
        from pns_minigamer.ui.block_stacker_window import BlockStackerWindow
        self.window=BlockStackerWindow(auto_plan=False);self.addCleanup(self.window.close)

    def _process_until(self, condition):
        deadline = monotonic() + 3
        while not condition() and monotonic() < deadline:
            self.app.processEvents()
            sleep(.001)
        self.assertTrue(condition())

    def _wait_for_plan(self):
        self._process_until(lambda: self.window._plan_worker is None)

    def test_compact_window_hides_technical_controls_and_tabs(self):
        window = self.window
        for widget in (
            window.source_label, window.source_combo,
            window.interface_label, window.interface_combo,
            window.refresh_button, window.open_snapshot_button,
            window.plan_profile,
        ):
            self.assertTrue(widget.isHidden())
        self.assertTrue(window.tabs.isTabVisible(window.tabs.indexOf(window.board_tab)))
        self.assertTrue(window.tabs.isTabVisible(window.tabs.indexOf(window.plan_view)))
        self.assertFalse(window.tabs.isTabVisible(window.tabs.indexOf(window.json_view)))
        self.assertFalse(window.tabs.isTabVisible(window.tabs.indexOf(window.protocol_view)))

    def test_default_window_calculates_the_full_buffer_without_a_button_click(self):
        from pns_minigamer.ui.block_stacker_window import BlockStackerWindow

        window = BlockStackerWindow()
        self.addCleanup(window.close)
        with (
            patch('pns_minigamer.ui.block_stacker_window._DEEP_CLEAR_THRESHOLD',7),
            patch('pns_minigamer.ui.block_stacker_search_worker.search_full_buffer',
                  wraps=search_full_buffer) as search,
        ):
            window._snapshot_ready(replace(self.state,cells=tuple(range(1,9))))
            self._process_until(lambda: search.call_count == 2 and window._plan_worker is None)

        self.assertEqual(search.call_count,2)
        self.assertEqual(search.call_args_list[0].kwargs['objective'],'score')
        self.assertEqual(search.call_args_list[1].kwargs['objective'],'space')
        self.assertEqual(search.call_args_list[1].kwargs['limits'],FullBufferLimits(1024,200_000,60))
        self.assertTrue(window.auto_plan_status.text().endswith("включён"))
        self.assertEqual(window.plan_profile.currentData(), FullBufferLimits(128, 100_000, 20))
        self.assertIn("Стопок в маршруте: 1 из 1", window.plan_view.toPlainText())
        self.assertIn("Глубокий приоритет: максимум свободных клеток",window.plan_view.toPlainText())

    def test_deep_clear_stage_is_skipped_when_more_than_seven_cells_remain(self):
        window=self.window
        initial=replace(self.state,cells=tuple(range(1,15)))
        with (
            patch('pns_minigamer.ui.block_stacker_window._DEEP_CLEAR_THRESHOLD',7),
            patch('pns_minigamer.ui.block_stacker_search_worker.search_full_buffer',
                  wraps=search_full_buffer) as search,
        ):
            window._snapshot_ready(initial)
            window.start_plan()
            self._process_until(lambda: search.call_count == 1 and window._plan_worker is None)
        search.assert_called_once()
        self.assertEqual(window._plan_result.objective,'score')

    def test_server_ack_applies_only_validated_placement_and_recalculates_without_persisting_prediction(self):
        from pns_minigamer.ui.block_stacker_window import BlockStackerWindow

        window = BlockStackerWindow(auto_plan=False)
        self.addCleanup(window.close)
        window._snapshot_ready(self.state)
        window._auto_plan_enabled = True
        server_json_before = self.capture_path.read_text(encoding="utf-8")
        expected = simulate_apk_placement(self.state, 1, 1).snapshot

        with patch.object(window, "_queue_plan") as queue_plan:
            window._placement_protocol_event({"kind": "placement_request", "card_id": 1, "cell_id": 1})
            self.assertIs(window.snapshot, self.state)
            # Duplicate full DTOs can arrive before the reply and must not cancel correlation.
            window._snapshot_ready(self.state)
            self.assertEqual(window._pending_protocol_placement, (1, 1))
            window._placement_protocol_event({
                "kind": "placement_ack", "pass_state": False, "score": expected.score, "result": 0, "type": 4,
            })
            self.assertEqual(window.snapshot, expected)
            self.assertTrue(window._snapshot_is_provisional)
            self.assertIn("обновлено локально", window.snapshot_status.text())
            queue_plan.assert_called_once()
        self.assertEqual(self.capture_path.read_text(encoding="utf-8"), server_json_before)

        # A delayed pre-move full DTO must not roll an accepted ACK prediction back.
        window._snapshot_ready(self.state)
        self.assertEqual(window.snapshot, expected)
        self.assertTrue(window._snapshot_is_provisional)
        self.assertEqual(self.capture_path.read_text(encoding="utf-8"), server_json_before)

        window._snapshot_ready(expected)
        self.assertFalse(window._snapshot_is_provisional)

    def test_server_ack_replays_the_observed_off_hint_cell_and_recalculates(self):
        window = self.window
        window._auto_plan_enabled = True
        window._snapshot_ready(self.state)
        expected = simulate_apk_placement(self.state, 1, 2).snapshot

        with patch.object(window, "_queue_plan") as queue_plan:
            window._placement_protocol_event({
                "kind": "placement_request", "card_id": 1, "cell_id": 2,
            })
            # A repeated DTO can arrive before the ACK; it must not discard
            # the request/ACK correlation or replace the immutable base.
            window._snapshot_ready(self.state)
            window._placement_protocol_event({
                "kind": "placement_ack", "pass_state": False,
                "score": expected.score, "result": 0, "type": 4,
            })

        self.assertEqual(
            [(card.card_id, card.cell_id) for card in window.snapshot.cards],
            [(1, 2)],
        )
        queue_plan.assert_called_once()

    def test_server_ack_uses_bounded_fallback_for_off_hint_multi_neighbour_move(self):
        from pns_minigamer.core.block_stacker_apk_rules import APK_SCORE_CONFIG
        from pns_minigamer.core.block_stacker_solver import simulate_placement

        window = self.window
        window._auto_plan_enabled = True
        before = BlockStackerSnapshot(
            cards=tuple(
                StackCard(card_id, cell_id, (StackLayer(2, 1), StackLayer(1, 1)))
                for card_id, cell_id in enumerate((10, 11, 16, 18), start=1)
            ),
            cells=tuple(range(1, 36)),
            score=0,
            waits=(StackCard(100, 0, (StackLayer(1, 1),)),),
            refreshs=(),
            lock_score_cells=(),
            lock_score_cards=(),
        )
        window._snapshot_ready(before)
        expected = simulate_placement(
            before, 100, 17, score_config=APK_SCORE_CONFIG,
        ).snapshot

        with patch.object(window, "_queue_plan") as queue_plan:
            window._placement_protocol_event({
                "kind": "placement_request", "card_id": 100, "cell_id": 17,
            })
            window._placement_protocol_event({
                "kind": "placement_ack", "pass_state": False,
                "score": expected.score, "result": 0, "type": 4,
            })

        self.assertEqual(window.snapshot, expected)
        self.assertIn("резервная проверка", window.status.text())
        queue_plan.assert_called_once()

    def test_server_ack_appends_validated_refresh_groups_and_recalculates(self):
        from pns_minigamer.ui.block_stacker_window import BlockStackerWindow

        window = BlockStackerWindow(auto_plan=False)
        self.addCleanup(window.close)
        window._snapshot_ready(self.state)
        window._auto_plan_enabled = True
        expected = simulate_apk_placement(self.state, 1, 1).snapshot
        refresh_group = [{"id": 99, "cellId": 0,
                          "layers": [{"colour": 4, "count": 2}]}]

        with patch.object(window, "_queue_plan") as queue_plan:
            window._placement_protocol_event({"kind": "placement_request", "card_id": 1, "cell_id": 1})
            window._placement_protocol_event({
                "kind": "placement_ack", "pass_state": False, "score": expected.score,
                "result": 0, "type": 4, "refresh_groups": (tuple(refresh_group),),
            })

        self.assertEqual(window.snapshot.waits, expected.waits)
        self.assertEqual(window.snapshot.refreshs[-1][0].card_id, 99)
        self.assertTrue(window._snapshot_is_provisional)
        queue_plan.assert_called_once()

    def test_mismatched_server_score_does_not_apply_a_provisional_placement(self):
        window = self.window
        window._snapshot_ready(self.state)
        window._placement_protocol_event({"kind": "placement_request", "card_id": 1, "cell_id": 1})
        window._placement_protocol_event({
            "kind": "placement_ack", "pass_state": False, "score": self.state.score + 1,
        })
        self.assertIs(window.snapshot, self.state)
        self.assertFalse(window._snapshot_is_provisional)
        self.assertIn("отличается", window.snapshot_status.text())

    def test_ack_without_goal_state_does_not_change_the_board(self):
        window = self.window
        window._snapshot_ready(self.state)
        window._placement_protocol_event({"kind": "placement_request", "card_id": 1, "cell_id": 1})
        window._placement_protocol_event({
            "kind": "placement_ack", "score": self.state.score,
        })
        self.assertIs(window.snapshot, self.state)
        self.assertFalse(window._snapshot_is_provisional)
        self.assertIn("нет корректного статуса", window.snapshot_status.text())

    def test_unpaired_ack_explains_that_the_actual_cell_was_not_decoded(self):
        window = self.window
        window._snapshot_ready(self.state)
        window._placement_protocol_event({
            "kind": "placement_ack", "pass_state": False,
            "score": self.state.score, "result": 0, "type": 4,
        })
        self.assertIs(window.snapshot, self.state)
        self.assertIn("запрос с фактической клеткой не распознан", window.snapshot_status.text())

    def test_manual_offline_worker_completes_without_capture_or_game_controls(self):
        w=self.window
        self.assertFalse(w.plan_button.isEnabled())
        self.assertEqual(w.goal_spin.value(),600)
        w._snapshot_ready(self.state)
        self.assertTrue(w.plan_button.isEnabled())
        with patch.object(w.capture_controller,'start') as capture:
            w.start_plan()
            self._wait_for_plan()
            self.assertIn('Карта id=1',w.plan_view.toPlainText())
            self.assertIn('карта №1 в снимке',w.plan_view.toPlainText())
            self.assertIsNotNone(w.board_view.highlighted_cell)
            self.assertIn('весь известный буфер',w.solver_status.text())
            self.assertFalse(w.snapshot.solver_ready)
            capture.assert_not_called()

    def test_open_snapshot_searches_waits_and_refresh_groups_with_selected_profile(self):
        window = self.window
        imported = replace(
            self.state, cells=(1, 2, 3, 8),
            refreshs=((StackCard(2, 0, (StackLayer(2, 1),)),
                       StackCard(3, 0, (StackLayer(3, 1),))),),
        )
        input_path = Path(self.temp.name) / 'import.json'
        input_path.write_text(json.dumps(imported.to_dict()), encoding='utf-8')
        with (
            patch('pns_minigamer.ui.block_stacker_window.QFileDialog.getOpenFileName',
                  return_value=(str(input_path), '')) as picker,
            patch.object(window.capture_controller, 'start') as capture,
            patch('pns_minigamer.ui.block_stacker_search_worker.search_full_buffer',
                  wraps=search_full_buffer) as search,
        ):
            window.open_snapshot_button.click()
            picker.assert_called_once()
            self.assertEqual(window.snapshot, imported)
            self.assertTrue(window.plan_button.isEnabled())
            self.assertEqual(window.plan_profile.currentData(), FullBufferLimits(128, 100_000, 20))
            window.plan_profile.setCurrentIndex(1)
            window.plan_button.click()
            self._wait_for_plan()
            search.assert_called_once()
            self.assertEqual(search.call_args.kwargs['limits'], FullBufferLimits(1024, 200_000, 60))
            capture.assert_not_called()

        self.assertFalse(self.capture_path.exists())
        plan = window.plan_view.toPlainText()
        self.assertIn('Стопок в маршруте: 3 из 3', plan)
        for card_id in (1, 2, 3):
            self.assertIn(f'Карта id={card_id}', plan)

    def test_invalid_import_preserves_previous_snapshot_plan_and_capture_file(self):
        window = self.window
        window._snapshot_ready(self.state)
        window.plan_button.click()
        self._wait_for_plan()
        generation = window._plan_generation
        plan = window.plan_view.toPlainText()
        target = window.board_view.highlighted_cell
        self.assertIsNotNone(target)
        saved_capture = self.capture_path.read_bytes()
        input_path = Path(self.temp.name) / 'invalid.json'
        input_path.write_text('{"score": 528}', encoding='utf-8')

        with (
            patch('pns_minigamer.ui.block_stacker_window.QFileDialog.getOpenFileName',
                  return_value=(str(input_path), '')),
            patch.object(window.capture_controller, 'start') as capture,
        ):
            window.open_snapshot_button.click()
            capture.assert_not_called()

        self.assertEqual(window.snapshot, self.state)
        self.assertIn('Файл не содержит полный снимок', window.status.text())
        self.assertEqual(window._plan_generation, generation)
        self.assertEqual(window.plan_view.toPlainText(), plan)
        self.assertEqual(window.board_view.highlighted_cell, target)
        self.assertEqual(self.capture_path.read_bytes(), saved_capture)

    def test_auto_plan_highlights_board_and_active_tray_then_replans_for_new_refresh_group(self):
        window = self.window
        window._auto_plan_enabled = True
        initial = replace(
            self.state,
            cells=(1, 2, 3, 8, 9, 10, 15, 16),
            cards=(StackCard(8, 8, (StackLayer(6, 1),)), StackCard(9, 9, (StackLayer(4, 1),))),
        )
        equivalent = replace(initial, cells=initial.cells[::-1], cards=initial.cards[::-1])
        extended = replace(equivalent, refreshs=((StackCard(2, 0, (StackLayer(2, 1),)),),))

        with patch('pns_minigamer.ui.block_stacker_search_worker.search_full_buffer',
                   wraps=search_full_buffer) as search:
            window._snapshot_ready(initial)
            self._process_until(lambda: search.call_count == 1 and window._plan_worker is None)
            target = window.board_view.highlighted_cell
            self.assertIsNotNone(target)
            self.assertEqual(window.waits_view.highlighted_card, 1)
            self.assertIn(f'→ клетка {target}', window.recommendation.text())
            self.assertIs(window.tabs.currentWidget(), window.board_tab)

            generation = window._plan_generation
            window._snapshot_ready(equivalent)
            self.app.processEvents()
            self.assertEqual(search.call_count, 1)
            self.assertEqual(window._plan_generation, generation)
            self.assertEqual(window.board_view.highlighted_cell, target)
            self.assertEqual(window.waits_view.highlighted_card, 1)

            window._snapshot_ready(extended)
            self.assertEqual(window.waits_view.snapshot, extended)
            self.assertEqual(window.buffer_view.snapshot, extended)
            self._process_until(lambda: search.call_count == 2 and window._plan_worker is None)
            self.assertEqual(search.call_args.args[0], extended)
            self.assertIn('Стопок в маршруте: 2 из 2', window.plan_view.toPlainText())
            self.assertEqual(window.waits_view.highlighted_card, 1)
            self.assertIs(window.tabs.currentWidget(), window.board_tab)

    def test_auto_plan_retains_next_move_after_verified_first_placement(self):
        window = self.window
        window._auto_plan_enabled = True
        initial = replace(
            self.state,
            cells=(1, 2, 3, 8, 9, 10),
            refreshs=((StackCard(2, 0, (StackLayer(2, 1),)),),),
        )

        with patch('pns_minigamer.ui.block_stacker_search_worker.search_full_buffer',
                   wraps=search_full_buffer) as search:
            window._snapshot_ready(initial)
            self._process_until(lambda: search.call_count == 1 and window._plan_worker is None)
            first, second = window._plan_result.moves
            observed = simulate_apk_placement(initial, first.card_id, first.cell_id).snapshot

            window._snapshot_ready(observed)

            self.assertEqual(window._plan_result.moves, (second,))
            self.assertEqual(window.board_view.highlighted_cell, second.cell_id)
            self.assertEqual(window.waits_view.highlighted_card, second.card_id)
            self.assertIn(f'#{second.card_id} → клетка {second.cell_id}', window.recommendation.text())
            self.app.processEvents()
            search.assert_called_once()
            self.assertIsNone(window._plan_worker)

    def test_auto_plan_recalculates_after_placement_in_a_different_cell(self):
        window = self.window
        window._auto_plan_enabled = True
        initial = replace(
            self.state,
            cells=(1, 2, 3, 8, 9, 10),
            waits=self.state.waits + (StackCard(2, 0, (StackLayer(2, 1),)),),
            refreshs=((StackCard(3, 0, (StackLayer(3, 1),)),),),
        )

        with patch('pns_minigamer.ui.block_stacker_search_worker.search_full_buffer',
                   wraps=search_full_buffer) as search:
            window._snapshot_ready(initial)
            self._process_until(lambda: search.call_count == 1 and window._plan_worker is None)
            first, second, _ = window._plan_result.moves
            previous_hint = window.recommendation.text()
            self.assertEqual(window.board_view.highlighted_cell, first.cell_id)
            self.assertNotEqual(first.cell_id, second.cell_id)
            observed = simulate_apk_placement(initial, first.card_id, second.cell_id).snapshot
            self.assertEqual(observed.refreshs, initial.refreshs)
            self.assertEqual(observed.score, initial.score)

            window._snapshot_ready(observed)

            rendered_actual = [item.card for item in window.board_view.scene().items()
                               if isinstance(item, StackCardGraphicsItem)
                               and item.card.card_id == first.card_id]
            self.assertEqual(len(rendered_actual), 1)
            self.assertEqual(rendered_actual[0].cell_id, second.cell_id)
            self.assertIsNone(window.board_view.highlighted_cell)
            self.assertIsNone(window.waits_view.highlighted_card)
            self.assertNotEqual(window.recommendation.text(), previous_hint)
            self.assertIn(
                f'Стопка #{first.card_id} в клетке {second.cell_id} вместо {first.cell_id}',
                window.recommendation.text(),
            )
            self._process_until(lambda: search.call_count == 2 and window._plan_worker is None)
            self.assertEqual(search.call_args.args[0], observed)
            fresh = window._plan_result.moves[0]
            self.assertNotEqual(fresh.cell_id, second.cell_id)
            self.assertEqual(window.board_view.highlighted_cell, fresh.cell_id)
            self.assertEqual(window.waits_view.highlighted_card, fresh.card_id)
            self.assertIn(f'#{fresh.card_id} → клетка {fresh.cell_id}', window.recommendation.text())
            self.assertIs(window.tabs.currentWidget(), window.board_tab)

    def test_auto_plan_keeps_only_latest_pending_snapshot_and_can_cancel_replacement(self):
        class ControlledWorker(QObject):
            result_ready = Signal(object)
            failed = Signal(object)
            finished = Signal()

            def __init__(self, snapshot, goal, generation, parent=None, *, limits, objective="score"):
                super().__init__(parent)
                self.snapshot = snapshot
                self.generation = generation
                self.objective = objective
                self.requestInterruption = Mock()

            def start(self):
                return

            def wait(self, timeout):
                return True

        window = self.window
        window._auto_plan_enabled = True
        stale_result = search_full_buffer(self.state, limits=FullBufferLimits(4, 100, 1))
        latest = replace(self.state, score=2)
        with patch('pns_minigamer.ui.block_stacker_window.BlockStackerSearchWorker',
                   side_effect=ControlledWorker) as workers:
            window._snapshot_ready(self.state)
            self._process_until(lambda: workers.call_count == 1)
            first = window._plan_worker
            first.result_ready.emit((first.generation, stale_result))
            self.assertIsNotNone(window.board_view.highlighted_cell)
            self.assertEqual(window.waits_view.highlighted_card, 1)

            window._snapshot_ready(replace(self.state, score=1))
            window._snapshot_ready(latest)
            self.assertIs(window._plan_worker, first)
            first.requestInterruption.assert_called()
            self.assertEqual(workers.call_count, 1)
            self.assertIsNone(window.board_view.highlighted_cell)
            self.assertIsNone(window.waits_view.highlighted_card)
            waiting_hint = window.recommendation.text()
            waiting_plan = window.plan_view.toPlainText()
            first.result_ready.emit((first.generation, stale_result))
            self.assertEqual(window.recommendation.text(), waiting_hint)
            self.assertEqual(window.plan_view.toPlainText(), waiting_plan)

            first.finished.emit()
            self._process_until(lambda: workers.call_count == 2)
            second = window._plan_worker
            self.assertEqual(second.snapshot, latest)

            window._snapshot_ready(replace(self.state, score=3))
            self.assertTrue(window.cancel_plan_button.isEnabled())
            window.cancel_plan_button.click()
            second.finished.emit()
            self.app.processEvents()
            self.assertEqual(workers.call_count, 2)
            self.assertIsNone(window._plan_worker)
            self.assertIsNone(window.board_view.highlighted_cell)
            self.assertIsNone(window.waits_view.highlighted_card)

    def test_new_snapshot_and_goal_invalidate_old_results(self):
        w=self.window;w._snapshot_ready(self.state)
        old=w._plan_generation
        result=search_full_buffer(self.state,limits=FullBufferLimits(4,100,1))
        w._snapshot_ready(replace(self.state,score=1))
        current=w.plan_view.toPlainText()
        w._plan_ready((old,result))
        self.assertEqual(w.plan_view.toPlainText(),current)
        self.assertIsNone(w.board_view.highlighted_cell)
        before=w._plan_generation
        w.goal_spin.setValue(700)
        self.assertGreater(w._plan_generation,before)

    def test_cancel_requests_interruption_and_discards_late_result(self):
        w=self.window;w._snapshot_ready(self.state)
        worker=Mock();w._plan_worker=worker
        old=w._plan_generation
        w.cancel_plan()
        worker.requestInterruption.assert_called_once()
        result=search_full_buffer(self.state,limits=FullBufferLimits(4,100,1))
        w._plan_ready((old,result))
        self.assertEqual(w.solver_status.text(),'Расчёт отменён.')
        w._plan_finished()
        self.assertTrue(w.plan_button.isEnabled())

    def test_pipelined_requests_advance_waits_and_promote_refreshs_across_consecutive_acks(self):
        window = self.window
        next_group = (
            StackCard(118, 0, (StackLayer(4, 2),)),
            StackCard(119, 0, (StackLayer(5, 3),)),
            StackCard(120, 0, (StackLayer(6, 4),)),
        )
        initial = BlockStackerSnapshot(
            cards=(),
            cells=(1, 2, 3, 8, 9, 10),
            score=510,
            waits=(
                StackCard(115, 0, (StackLayer(1, 2),)),
                StackCard(116, 0, (StackLayer(2, 3),)),
                StackCard(117, 0, (StackLayer(3, 4),)),
            ),
            refreshs=(next_group,),
            lock_score_cells=(),
            lock_score_cards=(),
        )
        step1 = simulate_apk_placement(initial, 115, 1).snapshot
        step2 = simulate_apk_placement(step1, 116, 2).snapshot
        step3 = simulate_apk_placement(step2, 117, 3).snapshot

        window._snapshot_ready(initial)
        # Client pipelines #115, #116, and #117 before ACKs arrive.
        window._placement_protocol_event({"kind": "placement_request", "card_id": 115, "cell_id": 1, "merge_waves": ()})
        window._placement_protocol_event({"kind": "placement_request", "card_id": 116, "cell_id": 2, "merge_waves": ()})
        window._placement_protocol_event({"kind": "placement_request", "card_id": 117, "cell_id": 3, "merge_waves": ()})
        self.assertEqual(window._pending_protocol_placement, (115, 1))

        window._placement_protocol_event({
            "kind": "placement_ack", "pass_state": False, "score": step1.score, "result": 0, "type": 4,
        })
        self.assertEqual(window.snapshot, step1)
        self.assertEqual(window._pending_protocol_placement, (116, 2))

        window._placement_protocol_event({
            "kind": "placement_ack", "pass_state": False, "score": step2.score, "result": 0, "type": 4,
        })
        self.assertEqual(window.snapshot, step2)
        self.assertEqual(window._pending_protocol_placement, (117, 3))

        window._placement_protocol_event({
            "kind": "placement_ack", "pass_state": False, "score": step3.score, "result": 0, "type": 4,
        })
        self.assertEqual(window.snapshot, step3)
        self.assertIsNone(window._pending_protocol_placement)
        self.assertEqual([card.card_id for card in window.snapshot.waits], [118, 119, 120])

        # Stale DTOs from earlier moves must not roll the confirmed board back.
        for stale in (initial, step1, step2):
            window._snapshot_ready(stale)
            self.assertEqual(window.snapshot, step3)
            self.assertTrue(window._snapshot_is_provisional)

    def test_server_ack_accepts_combo_overflow_and_explicit_client_merge_waves(self):
        window = self.window
        # 1) Combo > 7 where require_validated_apk_placement fails closed, tested for both
        # APK overflow (+126) and server saturating (+0) score policies.
        for base_score, saturate_combo, expected_delta in ((0, False, 332), (10, True, 206)):
            overflow_board = BlockStackerSnapshot(
                cards=(
                    StackCard(1, 1, (StackLayer(2, 5), StackLayer(1, 10))),
                    StackCard(2, 2, (StackLayer(2, 5),)),
                    *(
                        StackCard(10 + idx, pos, (StackLayer(1, 10),))
                        for idx, pos in enumerate((4, 10, 17, 24, 30, 31))
                    ),
                ),
                cells=tuple(range(1, 36)),
                score=base_score,
                waits=(StackCard(116, 0, (StackLayer(7, 1),)),),
                refreshs=(),
                lock_score_cells=(),
                lock_score_cards=(),
            )
            expected_score = base_score + expected_delta
            window._snapshot_ready(overflow_board)
            window._placement_protocol_event({"kind": "placement_request", "card_id": 116, "cell_id": 7})
            window._placement_protocol_event({
                "kind": "placement_ack", "pass_state": False, "score": expected_score, "result": 0, "type": 4,
            })
            self.assertEqual(window.snapshot.score, expected_score)
            self.assertEqual(
                window.snapshot,
                simulate_apk_placement(overflow_board, 116, 7, saturate_combo=saturate_combo).snapshot,
            )

        # 2) >=4 mixed neighbours where client merges produce a second burn wave (score 32)
        # while generic simulate_placement stops at 13.
        mixed_board = BlockStackerSnapshot(
            cards=(
                StackCard(1, 10, (StackLayer(2, 4), StackLayer(1, 3))),
                StackCard(2, 11, (StackLayer(2, 4), StackLayer(1, 3))),
                StackCard(3, 16, (StackLayer(2, 4), StackLayer(1, 3))),
                StackCard(4, 18, (StackLayer(2, 1), StackLayer(1, 3))),
            ),
            cells=tuple(range(1, 36)),
            score=0,
            waits=(StackCard(116, 0, (StackLayer(1, 1),)),),
            refreshs=(),
            lock_score_cells=(),
            lock_score_cards=(),
        )
        window._snapshot_ready(mixed_board)
        window._placement_protocol_event({
            "kind": "placement_request",
            "card_id": 116,
            "cell_id": 17,
            "merge_waves": (((18, 17), (17, 10), (11, 10), (16, 10)), ((16, 10), (10, 11), (18, 11))),
        })
        window._placement_protocol_event({
            "kind": "placement_ack", "pass_state": False, "score": 32, "result": 0, "type": 4,
        })
        self.assertEqual(window.snapshot.score, 32)
        self.assertEqual(window.snapshot.cards, ())

    def test_rejected_server_ack_result_code_clears_pending_queue_without_updating_board(self):
        window = self.window
        initial = replace(
            self.state,
            waits=(
                StackCard(116, 0, (StackLayer(1, 1),)),
                StackCard(117, 0, (StackLayer(2, 1),)),
            ),
        )
        for error_code in (-20001, 10042, 1):
            with self.subTest(error_code=error_code):
                window._snapshot_ready(initial)
                window._placement_protocol_event({"kind": "placement_request", "card_id": 116, "cell_id": 1})
                window._placement_protocol_event({"kind": "placement_request", "card_id": 117, "cell_id": 2})
                window._placement_protocol_event({
                    "kind": "placement_ack", "pass_state": False,
                    "score": initial.score, "result": error_code, "type": 4,
                })
                self.assertIs(window.snapshot, initial)
                self.assertIsNone(window._pending_protocol_placement)
                self.assertFalse(window._snapshot_is_provisional)
                self.assertIn("отклонил", window.snapshot_status.text())

    def test_live_result_zero_ack_updates_board_and_advances_last_wait_card_to_next_refresh_group(self):
        """Реальный серверный ответ PLACE=102 имеет result=0 (FlyErrorCode) и продвигает waits из refreshs[0]."""
        window = self.window
        window._auto_plan_enabled = True
        live_like = BlockStackerSnapshot(
            cards=(
                StackCard(89, 19, (StackLayer(3, 7),)),
                StackCard(52, 2, (StackLayer(3, 6),)),
                StackCard(119, 16, (StackLayer(3, 1), StackLayer(6, 1), StackLayer(8, 5))),
            ),
            cells=(1, 2, 3, 10, 15, 16, 19, 30, 33),
            score=433,
            waits=(StackCard(118, 0, (StackLayer(7, 1), StackLayer(3, 1))),),
            refreshs=(
                (
                    StackCard(121, 0, (StackLayer(4, 2), StackLayer(7, 1))),
                    StackCard(122, 0, (StackLayer(1, 2), StackLayer(2, 4))),
                    StackCard(123, 0, (StackLayer(4, 1), StackLayer(5, 1), StackLayer(6, 1))),
                ),
                (
                    StackCard(124, 0, (StackLayer(5, 2), StackLayer(2, 1), StackLayer(7, 3))),
                ),
            ),
            lock_score_cells=(),
            lock_score_cards=(),
        )
        expected = simulate_apk_placement(live_like, 118, 3).snapshot
        window._snapshot_ready(live_like)

        with patch.object(window, "_queue_plan") as queue_plan:
            window._placement_protocol_event({
                "kind": "placement_request",
                "card_id": 118,
                "cell_id": 3,
                "merge_waves": tuple(
                    tuple(tuple(map(int, pair.split("_"))) for pair in wave.split("|") if pair)
                    for wave in ()
                ),
            })
            window._placement_protocol_event({
                "kind": "placement_ack",
                "pass_state": False,
                "score": expected.score,
                "result": 0,
                "type": 1,
            })

        self.assertEqual(window.snapshot, expected)
        self.assertEqual([card.card_id for card in window.snapshot.waits], [121, 122, 123])
        self.assertEqual(len(window.snapshot.refreshs), 1)
        self.assertTrue(window._snapshot_is_provisional)
        queue_plan.assert_called_once()
        if window._plan_worker is not None:
            window.cancel_plan()
            self._wait_for_plan()


if __name__=='__main__':unittest.main()
