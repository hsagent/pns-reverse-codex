import json
import os
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

from PySide6.QtCore import QObject, QProcess, Signal
from PySide6.QtWidgets import QApplication

from pns_minigamer.core.tetromino_listener import GameConnection
from pns_minigamer.core.tidy_master_capture import (
    TidyMasterStateReducer,
    extract_tidy_master_client_actions,
    extract_tidy_master_server_events,
    summarize_tidy_master_json_shape,
)
from pns_minigamer.ui.tidy_master_capture_controller import TidyMasterCaptureController


INTERFACE = r"\Device\NPF_{93E554F8-F95D-4211-9DC1-5B29932C9629}"

# Exact 6-step APK TidyMasterTutorial wire payloads (passId=999, sn=0..6)
TUTORIAL_SNAPSHOT_JSON = {
    "cmd": 2,
    "dest": 1135,
    "serverData": {
        "passDto": {
            "holderId": 987654321,
            "type": 1,
            "passId": 999,
            "sn": 0,
            "tempZoneNum": 15,
            "tempZone": [],
            "shelfZone": [{"color": 1, "num": 10, "lockStatus": 0, "cardDtoList": []}],
            "nextShelfZone": [
                {"color": 3, "num": 5, "lockStatus": 0, "cardDtoList": []},
                {"color": 6, "num": 5, "lockStatus": 0, "cardDtoList": []},
            ],
            "selectionZone": [
                {
                    "num": 1,
                    "cardDtoList": [
                        {"onlyId": 1000010000000455, "color": 1},
                        {"onlyId": 1000010000000456, "color": 1},
                        {"onlyId": 1000010000000457, "color": 1},
                        {"onlyId": 1000010000000458, "color": 1},
                        {"onlyId": 1000010000000459, "color": 1},
                        {"onlyId": 1000010000000460, "color": 6},
                        {"onlyId": 1000010000000461, "color": 6},
                    ],
                },
                {
                    "num": 2,
                    "cardDtoList": [
                        {"onlyId": 1000010000000462, "color": 3},
                        {"onlyId": 1000010000000463, "color": 3},
                        {"onlyId": 1000010000000464, "color": 1},
                        {"onlyId": 1000010000000465, "color": 1},
                        {"onlyId": 1000010000000466, "color": 1},
                        {"onlyId": 1000010000000467, "color": 1},
                        {"onlyId": 1000010000000468, "color": 1},
                    ],
                },
                {
                    "num": 3,
                    "cardDtoList": [
                        {"onlyId": 1000010000000469, "color": 6},
                        {"onlyId": 1000010000000470, "color": 6},
                        {"onlyId": 1000010000000471, "color": 6},
                        {"onlyId": 1000010000000472, "color": 3},
                        {"onlyId": 1000010000000473, "color": 3},
                        {"onlyId": 1000010000000474, "color": 3},
                    ],
                },
            ],
        }
    },
}

TUTORIAL_ROUND_STEPS = (
    (
        1,
        {
            "cmd": 102,
            "dest": 1135,
            "serverData": {
                "content": {
                    "sn": 1,
                    "actionDtoList": [
                        {
                            "type": 1,
                            "data": {
                                "boxNum2CardIdList": {
                                    "1": [
                                        1000010000000455,
                                        1000010000000456,
                                        1000010000000457,
                                        1000010000000458,
                                        1000010000000459,
                                    ]
                                }
                            },
                        },
                        {
                            "type": 3,
                            "data": {
                                "cardIdList": [
                                    1000010000000455,
                                    1000010000000456,
                                    1000010000000457,
                                    1000010000000458,
                                    1000010000000459,
                                ]
                            },
                        },
                    ],
                    "passStatus": 0,
                }
            },
        },
    ),
    (
        2,
        {
            "cmd": 102,
            "dest": 1135,
            "serverData": {
                "content": {
                    "sn": 2,
                    "actionDtoList": [
                        {
                            "type": 1,
                            "data": {
                                "boxNum2CardIdList": {
                                    "2": [1000010000000462, 1000010000000463]
                                }
                            },
                        },
                        {
                            "type": 2,
                            "data": {
                                "cardIdList": [1000010000000462, 1000010000000463]
                            },
                        },
                    ],
                    "passStatus": 0,
                }
            },
        },
    ),
    (
        2,
        {
            "cmd": 102,
            "dest": 1135,
            "serverData": {
                "content": {
                    "sn": 3,
                    "actionDtoList": [
                        {
                            "type": 1,
                            "data": {
                                "boxNum2CardIdList": {
                                    "2": [
                                        1000010000000464,
                                        1000010000000465,
                                        1000010000000466,
                                        1000010000000467,
                                        1000010000000468,
                                    ]
                                }
                            },
                        },
                        {
                            "type": 3,
                            "data": {
                                "cardIdList": [
                                    1000010000000464,
                                    1000010000000465,
                                    1000010000000466,
                                    1000010000000467,
                                    1000010000000468,
                                ]
                            },
                        },
                        {
                            "type": 4,
                            "data": {
                                "newShelfZone": [
                                    {"color": 3, "num": 5, "lockStatus": 0, "cardDtoList": []},
                                    {"color": 6, "num": 5, "lockStatus": 0, "cardDtoList": []},
                                ],
                                "newNextShelfZone": [],
                            },
                        },
                        {
                            "type": 5,
                            "data": {
                                "cardIdList": [1000010000000462, 1000010000000463]
                            },
                        },
                    ],
                    "passStatus": 0,
                }
            },
        },
    ),
    (
        3,
        {
            "cmd": 102,
            "dest": 1135,
            "serverData": {
                "content": {
                    "sn": 4,
                    "actionDtoList": [
                        {
                            "type": 1,
                            "data": {
                                "boxNum2CardIdList": {
                                    "3": [
                                        1000010000000469,
                                        1000010000000470,
                                        1000010000000471,
                                    ]
                                }
                            },
                        },
                        {
                            "type": 3,
                            "data": {
                                "cardIdList": [
                                    1000010000000469,
                                    1000010000000470,
                                    1000010000000471,
                                ]
                            },
                        },
                    ],
                    "passStatus": 0,
                }
            },
        },
    ),
    (
        3,
        {
            "cmd": 102,
            "dest": 1135,
            "serverData": {
                "content": {
                    "sn": 5,
                    "actionDtoList": [
                        {
                            "type": 1,
                            "data": {
                                "boxNum2CardIdList": {
                                    "3": [
                                        1000010000000472,
                                        1000010000000473,
                                        1000010000000474,
                                    ]
                                }
                            },
                        },
                        {
                            "type": 3,
                            "data": {
                                "cardIdList": [
                                    1000010000000472,
                                    1000010000000473,
                                    1000010000000474,
                                ]
                            },
                        },
                    ],
                    "passStatus": 0,
                }
            },
        },
    ),
    (
        1,
        {
            "cmd": 102,
            "dest": 1135,
            "serverData": {
                "content": {
                    "sn": 6,
                    "actionDtoList": [
                        {
                            "type": 1,
                            "data": {
                                "boxNum2CardIdList": {
                                    "1": [1000010000000460, 1000010000000461]
                                }
                            },
                        },
                        {
                            "type": 3,
                            "data": {
                                "cardIdList": [1000010000000460, 1000010000000461]
                            },
                        },
                        {
                            "type": 4,
                            "data": {"newShelfZone": [], "newNextShelfZone": []},
                        },
                    ],
                    "passStatus": 1,
                }
            },
        },
    ),
)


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


class TidyMasterCaptureTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.app = QApplication.instance() or QApplication([])

    def start_controller(self):
        process = FakeProcess()
        controller = TidyMasterCaptureController(process=process)
        temporary = tempfile.TemporaryDirectory()
        executable = Path(temporary.name) / "tshark.exe"
        executable.touch()
        replacement = patch(
            "pns_minigamer.ui.tidy_master_capture_controller.DEFAULT_TSHARK", executable
        )
        replacement.start()
        self.addCleanup(replacement.stop)
        self.addCleanup(temporary.cleanup)
        connection = GameConnection("192.0.2.10", 58239, "203.0.113.10", 8013, 46880, "ldplayer")
        controller.start(connection, INTERFACE)
        return process, controller

    def test_full_six_step_tutorial_wire_replay_matches_pure_board_and_strips_secrets(self) -> None:
        reducer = TidyMasterStateReducer()
        init_outcomes = reducer.feed_server_payload(TUTORIAL_SNAPSHOT_JSON)
        self.assertEqual(len(init_outcomes), 1)
        snap = init_outcomes[0].snapshot
        self.assertIsNotNone(snap)
        assert snap is not None
        self.assertEqual(snap.pass_id, 999)
        self.assertEqual(snap.sort_type, 999)

        # Ensure holderId and onlyId never leak into snapshot or shape summary
        serialized = json.dumps(snap.to_solver_payload())
        self.assertNotIn("987654321", serialized)
        self.assertNotIn("1000010000000455", serialized)
        self.assertNotIn("holder", serialized.lower())
        self.assertNotIn("onlyid", serialized.lower())

        shape = summarize_tidy_master_json_shape(TUTORIAL_SNAPSHOT_JSON)
        joined_shape = " ".join(shape).lower()
        self.assertNotIn("holder", joined_shape)
        self.assertNotIn("onlyid", joined_shape)

        pure_board = snap.board
        for expected_box, wire_step in TUTORIAL_ROUND_STEPS:
            pure_board = pure_board.apply_move(expected_box)
            step_outcomes = reducer.feed_server_payload(wire_step)
            self.assertEqual(len(step_outcomes), 1)
            out = step_outcomes[0]
            self.assertEqual(out.status, "move_applied")
            self.assertEqual(out.clicked_box_num, expected_box)
            assert out.snapshot is not None
            self.assertEqual(out.snapshot.board.canonical_key(), pure_board.canonical_key())

        assert reducer.current is not None
        self.assertTrue(reducer.current.is_win)
        self.assertTrue(reducer.current.board.is_solved)

        # Duplicate sn=6 must be ignored cleanly
        dup = reducer.feed_server_payload(TUTORIAL_ROUND_STEPS[-1][1])[0]
        self.assertEqual(dup.status, "duplicate")
        self.assertFalse(dup.changed)

    def test_view_minigamecenter_and_action_types_6_7_8_9(self) -> None:
        # 1. MinigamecenterCmd.START (dest=1113, cmd=3, passDto.type == 9 -> miniGameDto)
        mgc_payload = {
            "cmd": 3,
            "dest": 1113,
            "serverData": {
                "passDto": {
                    "type": 9,
                    "passId": 10,
                    "miniGameDto": {
                        "sn": 0,
                        "tempZoneNum": 20,
                        "tempZone": [{"onlyId": 501, "color": 4}],
                        "shelfZone": [
                            {"color": 1, "num": 5, "lockStatus": 0, "cardDtoList": []},
                            {"color": 4, "num": 5, "lockStatus": 1, "cardDtoList": []},
                        ],
                        "nextShelfZone": [
                            {"color": 2, "num": 5, "lockStatus": 0, "cardDtoList": []}
                        ],
                        "selectionZone": [
                            {
                                "num": 1,
                                "cardDtoList": [
                                    {"onlyId": 601, "color": 2},
                                    {"onlyId": 602, "color": 1},
                                ],
                            }
                        ],
                    },
                }
            },
        }
        reducer = TidyMasterStateReducer()
        out0 = reducer.feed_server_payload(mgc_payload)[0]
        self.assertEqual(out0.status, "snapshot_applied")
        assert out0.snapshot is not None
        self.assertEqual(out0.snapshot.source, "minigamecenter_start")
        self.assertEqual(out0.snapshot.pass_id, 10)
        self.assertEqual(out0.snapshot.sort_type, 11)  # TidyMasterPass[10] -> 11
        self.assertEqual(out0.snapshot.board.temp_capacity, 20)

        # 2. Type 7 (unlock section 2) + Type 5 (drain temp book 501 into unlocked section 2)
        unlock_step = {
            "cmd": 102,
            "dest": 1135,
            "serverData": {
                "content": {
                    "sn": 1,
                    "actionDtoList": [
                        {"type": 7, "data": {}},
                        {"type": 5, "data": {"cardIdList": [501]}},
                    ],
                    "passStatus": 0,
                }
            },
        }
        out1 = reducer.feed_server_payload(unlock_step)[0]
        assert out1.snapshot is not None
        self.assertEqual(out1.snapshot.board.temp_shelf, ())
        sec2 = out1.snapshot.board.active_cart.sections[1]
        self.assertFalse(sec2.locked)
        self.assertEqual(sec2.count, 1)

        # 3. Type 9 (Magnet: pull buried book 602 of color 1 from box 1 directly into shelfZone)
        magnet_step = {
            "cmd": 103,
            "dest": 1135,
            "serverData": {
                "content": {
                    "sn": 2,
                    "actionDtoList": [
                        {"type": 9, "data": {"boxNum2CardIdList": {"1": [602]}}}
                    ],
                    "passStatus": 0,
                }
            },
        }
        out2 = reducer.feed_server_payload(magnet_step)[0]
        self.assertEqual(out2.status, "booster_applied")
        self.assertEqual(out2.booster_kind, "magnet")
        assert out2.snapshot is not None
        self.assertEqual(out2.snapshot.board.stack_by_num(1).books, (2,))
        self.assertEqual(out2.snapshot.board.active_cart.sections[0].count, 1)

        # 4. Type 8 (Skip: swap shelfZone and nextShelfZone)
        skip_step = {
            "cmd": 104,
            "dest": 1135,
            "serverData": {
                "content": {"sn": 3, "actionDtoList": [{"type": 8, "data": {}}], "passStatus": 0}
            },
        }
        out3 = reducer.feed_server_payload(skip_step)[0]
        self.assertEqual(out3.status, "booster_applied")
        self.assertEqual(out3.booster_kind, "skip")
        assert out3.snapshot is not None
        self.assertEqual(out3.snapshot.board.active_cart.sections[0].color, 2)

        # 5. Put book 601 into tempZone, then Type 6 (Recycle back onto box 1)
        to_temp_step = {
            "cmd": 102,
            "dest": 1135,
            "serverData": {
                "content": {
                    "sn": 4,
                    "actionDtoList": [
                        {"type": 1, "data": {"boxNum2CardIdList": {"1": [601]}}},
                        {"type": 2, "data": {"cardIdList": [601]}},
                    ],
                    "passStatus": 0,
                }
            },
        }
        reducer.feed_server_payload(to_temp_step)
        recycle_step = {
            "cmd": 105,
            "dest": 1135,
            "serverData": {
                "content": {
                    "sn": 5,
                    "actionDtoList": [
                        {"type": 6, "data": {"boxNum2CardIdList": {"1": [601]}}}
                    ],
                    "passStatus": 0,
                }
            },
        }
        out5 = reducer.feed_server_payload(recycle_step)[0]
        self.assertEqual(out5.status, "booster_applied")
        self.assertEqual(out5.booster_kind, "recycle")
        assert out5.snapshot is not None
        self.assertEqual(out5.snapshot.board.temp_shelf, ())
        self.assertEqual(out5.snapshot.board.stack_by_num(1).books, (2,))

        # Non-Tidy Minigamecenter type (e.g. type=7 Solitaire) is ignored
        sol_payload = {"cmd": 3, "dest": 1113, "serverData": {"passDto": {"type": 7}}}
        self.assertEqual(extract_tidy_master_server_events(sol_payload), [])

    def test_capture_controller_bidirectional_stream_and_window_fast_forward(self) -> None:
        from pns_minigamer.ui.tidy_master_window import TidyMasterWindow

        _process, controller = self.start_controller()
        outcomes = []
        client_actions = []
        controller.reducer_outcome_ready.connect(outcomes.append)
        controller.client_action_observed.connect(client_actions.append)

        # Split server frame across two TCP segments to verify reassembly
        framed = server_frame(TUTORIAL_SNAPSHOT_JSON)
        mid = len(framed) // 2
        controller._feed_stdout(server_packet(framed[:mid], sequence=100, frame_no=1))
        self.assertEqual(len(outcomes), 0)
        controller._feed_stdout(server_packet(framed[mid:], sequence=100 + mid, frame_no=2))
        self.assertEqual(len(outcomes), 1)
        self.assertEqual(outcomes[0].status, "snapshot_applied")

        # Client click packet with holderId stripped
        cli_raw = json.dumps({"holderId": 987654321, "boxNum": 1}).encode("utf-8")
        controller._feed_stdout(client_packet(cli_raw, sequence=500, frame_no=3))
        self.assertEqual(len(client_actions), 1)
        self.assertEqual(client_actions[0].box_num, 1)

        # Feed round sn=1
        framed_step1 = server_frame(TUTORIAL_ROUND_STEPS[0][1])
        controller._feed_stdout(
            server_packet(framed_step1, sequence=100 + len(framed), frame_no=4)
        )
        self.assertEqual(len(outcomes), 2)
        self.assertEqual(outcomes[1].status, "move_applied")

        controller.shutdown()

        # Verify TidyMasterWindow fast-forwards when live move matches plan
        with patch("pns_minigamer.ui.tidy_master_window.list_capture_adapters", return_value=()):
            window = TidyMasterWindow(title_id="puzzles_conquest")
            try:
                window.auto_recalc.setChecked(False)
                window._on_reducer_outcome(outcomes[0])
                if window.search_worker is not None:
                    self.assertTrue(window.search_worker.wait(10000))
                self.app.processEvents()
                self.assertGreaterEqual(len(window._planned_moves), 2)
                first_planned_box = window._planned_moves[0].box_num

                # Feed matching move if tutorial step 1 matches first_planned_box
                if first_planned_box == 1:
                    window._on_reducer_outcome(outcomes[1])
                    self.assertEqual(window._step_index, 1)
            finally:
                window.close()

        # Verify TidyMasterWindow layout_combo manual override & seasonal theme2 auto-palette
        with patch("pns_minigamer.ui.tidy_master_window.list_capture_adapters", return_value=()):
            window2 = TidyMasterWindow(title_id="puzzles_survival")
            try:
                window2.auto_recalc.setChecked(False)
                raw_9904 = {
                    "pass_id": 9904,
                    "temp_capacity": 15,
                    "temp_shelf": [],
                    "shelf_zone": [{"color": 5, "capacity": 10, "count": 0, "locked": False}],
                    "next_shelf_zone": [],
                    "selection_zone": [{"num": i, "books": [5 if i == 6 else 1]} for i in range(1, 12)],
                }
                window2.input.setPlainText(json.dumps(raw_9904))
                window2.load_json_to_board()
                if window2.search_worker is not None:
                    self.assertTrue(window2.search_worker.wait(10000))
                self.app.processEvents()
                self.assertEqual(window2.palette_combo.currentData(), "puzzles_survival")
                idx_402 = window2.layout_combo.findData(402)
                self.assertGreaterEqual(idx_402, 1)
                window2.layout_combo.setCurrentIndex(idx_402)
                assert window2.board_view.active_layout is not None
                self.assertEqual(window2.board_view.active_layout.layout_id, 402)
            finally:
                window2.close()


if __name__ == "__main__":
    unittest.main()
