import json
import os
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

from PySide6.QtCore import QObject, QProcess, Signal
from PySide6.QtWidgets import QApplication

from pns_minigamer.core.solitaire_capture import (
    SolitaireStateReducer,
    extract_solitaire_client_actions,
    extract_solitaire_server_events,
    summarize_solitaire_json_shape,
)
from pns_minigamer.core.tetromino_listener import GameConnection
from pns_minigamer.ui.solitaire_capture_controller import SolitaireCaptureController


INTERFACE = r"\Device\NPF_{93E554F8-F95D-4211-9DC1-5B29932C9629}"


def server_frame(body: dict | bytes) -> bytes:
    raw = json.dumps(body, separators=(",", ":")).encode("utf-8") if isinstance(body, dict) else body
    header = bytearray(47)
    header[:2] = b"\xfe "
    header[4:8] = (len(raw) + 39).to_bytes(4, "big")
    header[43:47] = len(raw).to_bytes(4, "big")
    return bytes(header) + raw


def server_packet(payload: bytes, sequence: int, frame_no: int = 1) -> bytes:
    return (
        "\t".join(
            [
                str(frame_no),
                "1.0",
                "203.0.113.10",
                "192.0.2.10",
                "8013",
                "58239",
                str(sequence),
                payload.hex(),
            ]
        )
        + "\n"
    ).encode("ascii")


def client_packet(payload: bytes, sequence: int, frame_no: int = 2) -> bytes:
    return (
        "\t".join(
            [
                str(frame_no),
                "2.0",
                "192.0.2.10",
                "203.0.113.10",
                "58239",
                "8013",
                str(sequence),
                payload.hex(),
            ]
        )
        + "\n"
    ).encode("ascii")


class FakeProcess(QObject):
    readyReadStandardOutput = Signal()
    readyReadStandardError = Signal()
    started = Signal()
    finished = Signal(int, object)
    errorOccurred = Signal(object)

    def __init__(self) -> None:
        super().__init__()
        self.current_state = QProcess.ProcessState.NotRunning
        self.arguments: list[str] = []
        self.starts = 0
        self.kills = 0

    def state(self):
        return self.current_state

    def setProcessChannelMode(self, mode):
        pass

    def setProcessEnvironment(self, environment):
        self.environment = environment

    def setWorkingDirectory(self, directory):
        self.directory = directory

    def setProgram(self, program):
        self.program = program

    def setArguments(self, arguments):
        self.arguments = arguments

    def start(self):
        self.starts += 1
        self.current_state = QProcess.ProcessState.Running
        self.started.emit()

    def kill(self):
        self.kills += 1
        self.current_state = QProcess.ProcessState.NotRunning
        self.finished.emit(1, QProcess.ExitStatus.CrashExit)

    def waitForFinished(self, timeout):
        return self.current_state == QProcess.ProcessState.NotRunning

    def setReadChannel(self, channel):
        pass

    def bytesAvailable(self):
        return 0

    def read(self, size):
        return b""

    def readAllStandardError(self):
        return b""


class SolitaireCaptureControllerTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.app = QApplication.instance() or QApplication([])

    def start_controller(self):
        process = FakeProcess()
        controller = SolitaireCaptureController(process=process)
        temporary = tempfile.TemporaryDirectory()
        executable = Path(temporary.name) / "tshark.exe"
        executable.touch()
        replacement = patch("pns_minigamer.ui.solitaire_capture_controller.DEFAULT_TSHARK", executable)
        replacement.start()
        self.addCleanup(replacement.stop)
        self.addCleanup(temporary.cleanup)
        connection = GameConnection("192.0.2.10", 58239, "203.0.113.10", 8013, 46880, "ldplayer")
        controller.start(connection, INTERFACE)
        return process, controller

    def test_fragmented_start_move_bonus_draw_boosters_and_holder_sanitization(self) -> None:
        _process, controller = self.start_controller()
        outcomes = []
        traffic = []
        client_actions = []
        controller.reducer_outcome_ready.connect(outcomes.append)
        controller.traffic_changed.connect(traffic.append)
        controller.client_action_observed.connect(client_actions.append)

        # 1. Fragmented SolitaireMasterCmd.START = 2 (`serverData.passDto`)
        start_bytes = server_frame(
            {
                "serverData": {
                    "result": 0,
                    "holderId": "secret-holder-999",
                    "passDto": {
                        "holderId": "secret-holder-999",
                        "gameId": 7001,
                        "passId": 12,
                        "operaCardRewardId": 20,  # condition = 4, cardId = 920
                        "operaCardList": [],
                        "solitaireCard": {
                            "id": 90,
                            "cardBaseId": 105,
                            "colour": 1,
                            "cardType": 1,
                            "floor": 0,
                            "x": 0,
                            "y": 0,
                            "show": True,
                            "opera": False,
                        },
                        "waitCardList": [
                            {
                                "id": 1,
                                "cardBaseId": 206,
                                "colour": 2,
                                "cardType": 1,
                                "floor": 1,
                                "x": 0,
                                "y": 2,
                                "show": True,
                                "opera": True,
                            },
                            {
                                "id": 2,
                                "cardBaseId": 931,
                                "colour": 0,
                                "cardType": 3,
                                "floor": 1,
                                "x": 3,
                                "y": 2,
                                "show": True,
                                "opera": True,
                            },
                            {
                                "id": 3,
                                "cardBaseId": 0,
                                "colour": 0,
                                "cardType": 1,
                                "floor": 2,
                                "x": 0,
                                "y": 1,
                                "show": False,
                                "opera": False,
                            },
                        ],
                        "ownCardList": [
                            {"id": 51, "cardBaseId": 0, "colour": 0, "cardType": 1, "floor": 1, "show": False, "opera": False},
                            {"id": 52, "cardBaseId": 0, "colour": 0, "cardType": 1, "floor": 2, "show": False, "opera": False},
                        ],
                    },
                }
            }
        )
        split_at = 60
        controller._feed_stdout(server_packet(start_bytes[:split_at], sequence=1, frame_no=1))
        controller._feed_stdout(server_packet(start_bytes[split_at:], sequence=1 + split_at, frame_no=2))

        self.assertEqual(len(outcomes), 1)
        snap = outcomes[0].snapshot
        self.assertIsNotNone(snap)
        self.assertEqual(outcomes[0].status, "snapshot_applied")
        self.assertEqual(snap.pass_id, 12)
        self.assertEqual(snap.streak_target, 4)
        self.assertEqual(snap.active_card.base_id, 105)
        self.assertEqual(len(snap.pyramid), 3)
        self.assertEqual(len(snap.deck), 2)

        # Ensure holderId is completely stripped from shapes and exported payloads
        payload_dump = json.dumps(snap.to_solver_payload())
        self.assertNotIn("secret-holder-999", payload_dump)
        self.assertNotIn("holderId", payload_dump)
        for shape in traffic[-1]["recent_server_shapes"]:
            for key_path in shape:
                self.assertNotIn("holder", key_path.lower())

        # 2. Client clicks bonus card #2 (`cardType == 3`): active card stays 105, streak stays 0, +3 stock added
        c_req_bonus = json.dumps({"holderId": "secret-holder-999", "cardId": 2}).encode("utf-8")
        controller._feed_stdout(client_packet(c_req_bonus, sequence=1, frame_no=3))
        self.assertEqual(len(client_actions), 1)
        self.assertEqual(client_actions[0].card_id, 2)

        s_resp_bonus = server_frame(
            {
                "serverData": {
                    "result": 0,
                    "refreshWaitCard": [],
                    "operaCardRewardId": 20,
                    "operaCardNum": 0,
                    "addEffectOwnCard": [
                        {"id": 71, "cardBaseId": 0, "floor": 1, "cardType": 1, "colour": 0, "show": False, "opera": False},
                        {"id": 72, "cardBaseId": 0, "floor": 2, "cardType": 1, "colour": 0, "show": False, "opera": False},
                        {"id": 73, "cardBaseId": 0, "floor": 3, "cardType": 1, "colour": 0, "show": False, "opera": False},
                    ],
                    "win": False,
                }
            }
        )
        prev_seq = 1 + len(start_bytes)
        controller._feed_stdout(server_packet(s_resp_bonus, sequence=prev_seq, frame_no=4))
        prev_seq += len(s_resp_bonus)

        self.assertEqual(outcomes[-1].status, "move_applied")
        snap = outcomes[-1].snapshot
        self.assertEqual(snap.active_card.base_id, 105)  # unchanged for cardType 3!
        self.assertEqual(snap.streak_current, 0)
        self.assertEqual(len(snap.deck), 5)
        self.assertNotIn(2, snap.pyramid_by_id)

        # 3. Server SOLITAIRE_CARD without client packet: deterministic inference identifies card #1 and reveals #3
        s_resp_move1 = server_frame(
            {
                "serverData": {
                    "result": 0,
                    "refreshWaitCard": [
                        {
                            "id": 3,
                            "cardBaseId": 307,
                            "colour": 3,
                            "cardType": 1,
                            "floor": 2,
                            "x": 0,
                            "y": 1,
                            "show": True,
                            "opera": True,
                        }
                    ],
                    "operaCardRewardId": 20,
                    "operaCardNum": 1,
                    "win": False,
                }
            }
        )
        controller._feed_stdout(server_packet(s_resp_move1, sequence=prev_seq, frame_no=5))
        prev_seq += len(s_resp_move1)

        self.assertEqual(outcomes[-1].status, "move_applied")
        snap = outcomes[-1].snapshot
        self.assertEqual(snap.active_card.base_id, 206)
        self.assertEqual(snap.streak_current, 1)
        self.assertTrue(snap.pyramid_by_id[3].operable)
        self.assertEqual(snap.pyramid_by_id[3].base_id, 307)

        # 4. Stock draw (`OPERA_OWN_CARD = 103`): reveals top stock card #71 and resets streak to 0
        s_resp_draw = server_frame(
            {
                "serverData": {
                    "result": 0,
                    "content": {
                        "id": 71,
                        "cardBaseId": 408,
                        "colour": 4,
                        "cardType": 1,
                        "floor": 1,
                        "x": 0,
                        "y": 0,
                        "show": True,
                        "opera": True,
                    },
                }
            }
        )
        controller._feed_stdout(server_packet(s_resp_draw, sequence=prev_seq, frame_no=6))
        prev_seq += len(s_resp_draw)

        self.assertEqual(outcomes[-1].status, "draw_applied")
        snap = outcomes[-1].snapshot
        self.assertEqual(snap.active_card.base_id, 408)
        self.assertEqual(snap.streak_current, 0)
        self.assertEqual(len(snap.deck), 4)

        # 5. Wild booster (`USE_ADD_UNIVERSAL_OWN_CARD = 106`) + clear booster (`USE_CLEAR_WAIT_CARD = 107`)
        s_resp_wild = server_frame(
            {
                "serverData": {
                    "result": 0,
                    "solitaireCard": {
                        "id": 9991,
                        "cardBaseId": 999,
                        "colour": 0,
                        "cardType": 2,
                        "floor": 0,
                        "show": True,
                        "opera": False,
                    },
                }
            }
        )
        controller._feed_stdout(server_packet(s_resp_wild, sequence=prev_seq, frame_no=7))
        prev_seq += len(s_resp_wild)
        self.assertEqual(outcomes[-1].snapshot.active_card.base_id, 999)
        self.assertTrue(outcomes[-1].snapshot.active_card.is_wild)

        s_resp_clear = server_frame(
            {
                "serverData": {
                    "result": 0,
                    "clearWaitCard": [
                        {"id": 3, "cardBaseId": 307, "colour": 3, "cardType": 1, "floor": 2, "x": 0, "y": 1, "show": True, "opera": True}
                    ],
                    "refreshWaitCard": [],
                    "win": True,
                }
            }
        )
        controller._feed_stdout(server_packet(s_resp_clear, sequence=prev_seq, frame_no=8))
        self.assertTrue(outcomes[-1].snapshot.is_win)
        self.assertEqual(len(outcomes[-1].snapshot.pyramid), 0)

        controller.shutdown()

    def test_minigame_center_type_7_accepted_and_other_types_ignored(self) -> None:
        # Type 4 (Gem Master) must produce 0 Solitaire events
        gem_payload = {
            "serverData": {
                "result": 0,
                "passDto": {
                    "type": 4,
                    "miniGameDto": {"passId": 5, "blocks": [], "refresh": []},
                },
            }
        }
        self.assertEqual(extract_solitaire_server_events(gem_payload), ())

        # Type 7 (Solitaire Master) produces full_snapshot
        sol_payload = {
            "serverData": {
                "result": 0,
                "passDto": {
                    "type": 7,
                    "holderId": "secret-mg-holder",
                    "miniGameDto": {
                        "gameId": 901,
                        "passId": 3,
                        "operaCardRewardId": 99,
                        "operaCardList": [{"id": 10, "cardBaseId": 101}],
                        "solitaireCard": {"id": 88, "cardBaseId": 413, "colour": 4, "cardType": 1, "show": True, "opera": False},
                        "waitCardList": [
                            {"id": 1, "cardBaseId": 101, "colour": 1, "cardType": 1, "floor": 1, "x": 0, "y": 0, "show": True, "opera": True}
                        ],
                        "ownCardList": [],
                    },
                },
            }
        }
        events = extract_solitaire_server_events(sol_payload)
        self.assertEqual(len(events), 1)
        reducer = SolitaireStateReducer()
        outcome = reducer.apply(events[0])
        self.assertEqual(outcome.status, "snapshot_applied")
        self.assertEqual(outcome.snapshot.pass_id, 3)
        self.assertEqual(outcome.snapshot.streak_current, 1)
        self.assertEqual(outcome.snapshot.streak_target, 6)

        shape = summarize_solitaire_json_shape(sol_payload)
        self.assertTrue(all("holder" not in s.lower() for s in shape))

    def test_client_actions_disambiguated_from_block_stacker(self) -> None:
        self.assertEqual(extract_solitaire_client_actions({"holderId": "abc", "cardId": 14, "cellId": 3}), ())
        actions = extract_solitaire_client_actions({"holderId": "abc", "cardId": 14})
        self.assertEqual(len(actions), 1)
        self.assertEqual(actions[0].card_id, 14)

    def test_game_continue_wild_draw_streak_reward_and_error_handling(self) -> None:
        reducer = SolitaireStateReducer()
        # GAME_CONTINUE = 101 (`serverData.content`)
        cont_events = extract_solitaire_server_events(
            {
                "serverData": {
                    "result": 0,
                    "content": {
                        "gameId": 888,
                        "passId": 7,
                        "operaCardRewardId": 20,  # condition = 4
                        "operaCardList": [{"id": 1}, {"id": 2}, {"id": 3}],
                        "solitaireCard": {"id": 500, "cardBaseId": 205, "colour": 2, "cardType": 1, "show": True, "opera": False},
                        "waitCardList": [
                            {"id": 11, "cardBaseId": 306, "colour": 3, "cardType": 1, "floor": 1, "x": 0, "y": 0, "show": True, "opera": True},
                            {"id": 12, "cardBaseId": 407, "colour": 4, "cardType": 1, "floor": 1, "x": 2, "y": 0, "show": True, "opera": True},
                        ],
                        "ownCardList": [
                            {"id": 61, "cardBaseId": 0, "floor": 1, "show": False, "opera": False},
                        ],
                    },
                }
            }
        )
        self.assertEqual(len(cont_events), 1)
        out0 = reducer.apply(cont_events[0])
        self.assertEqual(out0.status, "snapshot_applied")
        self.assertEqual(out0.snapshot.streak_current, 3)

        # Play #11 -> completes streak 4/4, adds reward card #801 at floor=1, resets streak to 0
        reducer.note_client_action(extract_solitaire_client_actions({"cardId": 11})[0])
        play_events = extract_solitaire_server_events(
            {
                "serverData": {
                    "result": 0,
                    "refreshWaitCard": [],
                    "operaCardRewardId": 2,  # next reward target = 5
                    "operaCardNum": 4,
                    "addRewardOwnCard": [
                        {"id": 801, "cardBaseId": 999, "colour": 0, "cardType": 2, "floor": 1, "show": False, "opera": False},
                    ],
                }
            }
        )
        out1 = reducer.apply(play_events[0])
        self.assertEqual(out1.status, "move_applied")
        self.assertEqual(out1.snapshot.streak_current, 0)
        self.assertEqual(out1.snapshot.streak_target, 5)
        self.assertEqual(out1.snapshot.deck[0].card_id, 801)
        self.assertEqual(len(out1.snapshot.deck), 2)

        # Play #12 -> streak becomes 1
        reducer.note_client_action(extract_solitaire_client_actions({"cardId": 12})[0])
        out2 = reducer.apply(
            extract_solitaire_server_events(
                {"serverData": {"result": 0, "refreshWaitCard": [], "operaCardRewardId": 2, "operaCardNum": 1}}
            )[0]
        )
        self.assertEqual(out2.snapshot.streak_current, 1)

        # Draw wild card #801 (`cardType == 2`) -> streak is preserved at 1 (does NOT reset to 0)
        draw_wild = extract_solitaire_server_events(
            {
                "serverData": {
                    "result": 0,
                    "content": {"id": 801, "cardBaseId": 999, "colour": 0, "cardType": 2, "floor": 1, "show": True, "opera": True},
                }
            }
        )
        out3 = reducer.apply(draw_wild[0])
        self.assertEqual(out3.status, "draw_applied")
        self.assertEqual(out3.snapshot.streak_current, 1)
        self.assertTrue(out3.snapshot.active_card.is_wild)

        # USE_ADD_OWN_CARD = 105 (`addOwnCard`)
        add_ev = extract_solitaire_server_events(
            {
                "serverData": {
                    "result": 0,
                    "addOwnCard": [
                        {"id": 901, "cardBaseId": 0, "floor": 1, "show": False, "opera": False},
                        {"id": 902, "cardBaseId": 0, "floor": 2, "show": False, "opera": False},
                    ],
                }
            }
        )
        out4 = reducer.apply(add_ev[0])
        self.assertEqual(out4.status, "booster_applied")
        self.assertEqual(len(out4.snapshot.deck), 3)

        # Error -10003 marks sync_required=True
        err_ev = extract_solitaire_server_events({"serverData": {"result": -10003}})
        out5 = reducer.apply(err_ev[0])
        self.assertEqual(out5.status, "rejected")
        self.assertTrue(out5.snapshot.sync_required)

    def test_solitaire_window_live_outcome_fast_forwards_and_recalculates(self) -> None:
        from pns_minigamer.ui.solitaire_window import SolitaireWindow

        with patch("pns_minigamer.ui.solitaire_window.list_capture_adapters", return_value=()):
            win = SolitaireWindow()
        try:
            reducer = SolitaireStateReducer()
            snap_ev = extract_solitaire_server_events(
                {
                    "serverData": {
                        "result": 0,
                        "passDto": {
                            "gameId": 1,
                            "passId": 4,
                            "operaCardRewardId": 2,
                            "operaCardList": [],
                            "solitaireCard": {"id": 900, "cardBaseId": 105, "colour": 1, "cardType": 1, "show": True, "opera": False},
                            "waitCardList": [
                                {"id": 1, "cardBaseId": 206, "colour": 2, "cardType": 1, "floor": 1, "x": 0, "y": 0, "show": True, "opera": True},
                                {"id": 2, "cardBaseId": 307, "colour": 3, "cardType": 1, "floor": 1, "x": 2, "y": 0, "show": True, "opera": True},
                            ],
                            "ownCardList": [],
                        },
                    }
                }
            )[0]
            out_init = reducer.apply(snap_ev)
            win._on_reducer_outcome(out_init)
            if win.search_worker is not None:
                self.assertTrue(win.search_worker.wait(5000))
            self.app.processEvents()
            self.assertEqual(win._immediate_sequence, (1, 2))
            self.assertIn("6♣ (#1)", win.play_hint.text())

            # Play card #1 -> updates active card to 6♣ and advances hint to 7♥ (#2)
            reducer.note_client_action(extract_solitaire_client_actions({"cardId": 1})[0])
            move1_ev = extract_solitaire_server_events(
                {"serverData": {"result": 0, "refreshWaitCard": [], "operaCardRewardId": 2, "operaCardNum": 1}}
            )[0]
            out_m1 = reducer.apply(move1_ev)
            win._on_reducer_outcome(out_m1)
            if win.search_worker is not None:
                self.assertTrue(win.search_worker.wait(5000))
            self.app.processEvents()
            self.assertIn("7♥ (#2)", win.play_hint.text())
        finally:
            win.close()


if __name__ == "__main__":
    unittest.main()
