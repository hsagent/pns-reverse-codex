import json
import os
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

from PySide6.QtCore import QObject, QProcess, Signal
from PySide6.QtWidgets import QApplication

from pns_minigamer.core.gem_master import GemMasterMove
from pns_minigamer.core.gem_master_capture import extract_gem_master_server_events
from pns_minigamer.core.tetromino_listener import GameConnection
from pns_minigamer.ui.gem_master_capture_controller import GemMasterCaptureController
from pns_minigamer.ui.gem_master_window import GemMasterWindow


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


class GemMasterCaptureControllerTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.app = QApplication.instance() or QApplication([])

    def start_controller(self):
        process = FakeProcess()
        controller = GemMasterCaptureController(process=process)
        temporary = tempfile.TemporaryDirectory()
        executable = Path(temporary.name) / "tshark.exe"
        executable.touch()
        replacement = patch("pns_minigamer.ui.gem_master_capture_controller.DEFAULT_TSHARK", executable)
        replacement.start()
        self.addCleanup(replacement.stop)
        self.addCleanup(temporary.cleanup)
        connection = GameConnection("192.0.2.10", 58239, "203.0.113.10", 8013, 46880, "ldplayer")
        controller.start(connection, INTERFACE)
        return process, controller

    def test_fragmented_start_move_retract_quit_and_holder_id_sanitization(self) -> None:
        _process, controller = self.start_controller()
        outcomes = []
        traffic = []
        client_moves = []
        controller.reducer_outcome_ready.connect(outcomes.append)
        controller.traffic_changed.connect(traffic.append)
        controller.client_move_candidate.connect(client_moves.append)

        # 1. GEM_MASTER_INFO followed by fragmented START (serverData.passDto)
        info_frame = server_frame(
            {
                "serverData": {
                    "result": 0,
                    "content": {
                        "actId": 701,
                        "challengePassId": 9401,
                        "winPassId": 0,
                        "challengeNum": 1,
                        "freeResetTime": 1700000000,
                    },
                }
            }
        )
        seq = 1000
        controller._feed_stdout(server_packet(info_frame, seq, frame_no=1))
        seq += len(info_frame)
        self.assertEqual(len(outcomes), 1)
        self.assertEqual(outcomes[-1].status, "act_info_applied")

        start_msg = {
            "serverData": {
                "result": 0,
                "passDto": {
                    "actId": 701,
                    "passId": 9401,
                    "exist": 0,
                    "sn": 0,
                    "holderId": "secret-holder-token-999",
                    "blocks": [
                        {"id": 1, "x": 0, "floor": 0, "configId": 4},
                        {"id": 2, "x": 0, "floor": 1, "configId": 4},
                    ],
                    "refresh": [1002, 2321],
                    "increaseId": 2,
                    "retractId": 0,
                    "passScore": 0,
                    "randomSeed": 12,
                },
            }
        }
        framed_start = server_frame(start_msg)
        controller._feed_stdout(server_packet(framed_start[:25], seq, frame_no=2))
        self.assertEqual(len(outcomes), 1)
        controller._feed_stdout(server_packet(framed_start[25:95], seq + 25, frame_no=3))
        self.assertEqual(len(outcomes), 1)
        controller._feed_stdout(server_packet(framed_start[95:], seq + 95, frame_no=4))
        seq += len(framed_start)

        self.assertEqual(len(outcomes), 2)
        start_out = outcomes[-1]
        self.assertEqual(start_out.status, "snapshot_applied")
        self.assertTrue(start_out.is_initial_or_new_round)
        snap = start_out.snapshot
        self.assertIsNotNone(snap)
        # Wire floor 0 -> internal floor 1; wire floor 1 -> internal floor 0
        by_id = {b.block_id: b for b in snap.blocks}
        self.assertEqual(by_id[1].floor, 1)
        self.assertEqual(by_id[2].floor, 0)

        # Verify holderId is stripped from shape summaries
        flat_shapes = " ".join(
            " ".join(s) for s in traffic[-1]["server_json_shapes"]
        )
        self.assertNotIn("holder", flat_shapes.lower())

        # 2. Client sends outbound MOVE {id: 1, pos: 4, holderId: "secret"} -> slides #1 to x=4,
        # clearing floor 0 and rising refresh[0]=1002 (0_2|2_1|3_3 -> ids 3, 4, 5)
        c_payload = json.dumps({"id": 1, "pos": 4, "holderId": "secret-holder-token-999"}).encode("utf-8")
        controller._feed_stdout(client_packet(c_payload, 500, frame_no=5))
        self.assertEqual(client_moves[-1], [{"block_id": 1, "new_x": 4}])
        client_shape_flat = " ".join(traffic[-1]["client_json_shape"])
        self.assertNotIn("holder", client_shape_flat.lower())

        # 3. Server confirms MOVE in serverData.content
        move_msg = {
            "serverData": {
                "result": 0,
                "seriesNum": 1,
                "content": {
                    "sn": 1,
                    "holderId": "secret-holder-token-999",
                    "blocks": [
                        {"id": 3, "x": 0, "floor": 0, "configId": 2},
                        {"id": 4, "x": 2, "floor": 0, "configId": 1},
                        {"id": 5, "x": 3, "floor": 0, "configId": 3},
                    ],
                    "refresh": [2321, 1313],
                    "increaseId": 5,
                    "retractId": 1,
                    "passScore": 8,
                    "randomSeed": 12,
                },
            }
        }
        framed_move = server_frame(move_msg)
        controller._feed_stdout(server_packet(framed_move, seq, frame_no=6))
        seq += len(framed_move)

        move_out = outcomes[-1]
        self.assertEqual(move_out.status, "move_applied")
        self.assertEqual(move_out.applied_move, GemMasterMove(block_id=1, new_x=4))
        self.assertTrue(move_out.newly_revealed_refresh)
        self.assertEqual(move_out.snapshot.state.pass_score, 8)
        self.assertEqual(move_out.snapshot.pass_id, 9401)

        # 4. RETRACT = 104: top-level serverData carries blocks/sn/refresh/increaseId while content is item consumption
        retract_msg = {
            "serverData": {
                "result": 0,
                "content": {"items": [{"itemId": 1001, "count": 1}]},
                "sn": 2,
                "blocks": [
                    {"id": 1, "x": 0, "floor": 0, "configId": 4},
                    {"id": 2, "x": 0, "floor": 1, "configId": 4},
                ],
                "refresh": [1002, 2321],
                "increaseId": 2,
            }
        }
        framed_retract = server_frame(retract_msg)
        controller._feed_stdout(server_packet(framed_retract, seq, frame_no=7))
        seq += len(framed_retract)

        retract_out = outcomes[-1]
        self.assertEqual(retract_out.status, "snapshot_applied")
        self.assertEqual(retract_out.snapshot.source, "retract")
        self.assertEqual(retract_out.snapshot.retract_id, 0)
        # Preserves active round passScore / randomSeed / passId when omitted on RETRACT
        self.assertEqual(retract_out.snapshot.state.pass_score, 8)
        self.assertEqual(retract_out.snapshot.state.random_seed, 12)
        self.assertEqual(retract_out.snapshot.pass_id, 9401)

        # 5. BOMB, CUT, rejected DTO, and QUIT_PASS = 106 (with integer holderId)
        bomb_msg = {
            "serverData": {
                "result": 0,
                "ids": [2],
                "passDto": {
                    "actId": 701,
                    "passId": 9401,
                    "sn": 3,
                    "blocks": [{"id": 1, "x": 0, "floor": 0, "configId": 4}],
                    "refresh": [2321],
                    "increaseId": 2,
                    "retractId": 0,
                    "passScore": 12,
                    "randomSeed": 12,
                },
            }
        }
        framed_bomb = server_frame(bomb_msg)
        controller._feed_stdout(server_packet(framed_bomb, seq, frame_no=8))
        seq += len(framed_bomb)
        self.assertEqual(outcomes[-1].status, "snapshot_applied")
        self.assertEqual(outcomes[-1].snapshot.source, "bomb")

        cut_msg = {
            "serverData": {
                "result": 0,
                "dtos": [{"id": 1, "configId": 2}],
                "passDto": {
                    "actId": 701,
                    "passId": 9401,
                    "sn": 4,
                    "blocks": [{"id": 1, "x": 0, "floor": 0, "configId": 2}],
                    "refresh": [2321],
                    "increaseId": 2,
                    "retractId": 0,
                    "passScore": 14,
                    "randomSeed": 12,
                },
            }
        }
        framed_cut = server_frame(cut_msg)
        controller._feed_stdout(server_packet(framed_cut, seq, frame_no=9))
        seq += len(framed_cut)
        self.assertEqual(outcomes[-1].status, "snapshot_applied")
        self.assertEqual(outcomes[-1].snapshot.source, "cut")

        rejected_msg = {
            "serverData": {
                "result": 1005,
                "passScore": 14,
            }
        }
        framed_rej = server_frame(rejected_msg)
        controller._feed_stdout(server_packet(framed_rej, seq, frame_no=10))
        seq += len(framed_rej)
        self.assertEqual(outcomes[-1].status, "rejected")
        self.assertEqual(outcomes[-1].error_code, 1005)
        self.assertEqual(controller.snapshot.sn, 4)

        quit_msg = {
            "serverData": {
                "result": 0,
                "content": 0x3955A4CE9E312,
                "bizResult": {"actDto": {"actId": 701, "challengePassId": 9401, "winPassId": 0}},
            }
        }
        framed_quit = server_frame(quit_msg)
        controller._feed_stdout(server_packet(framed_quit, seq, frame_no=11))
        self.assertEqual(outcomes[-1].status, "quit_applied")
        controller.shutdown()

    def test_ignores_other_minigames_and_minigamecenter_type_4_extracts_cleanly(self) -> None:
        # Matching Master tiles (no `floor`) must be ignored
        mm_payload = {
            "serverData": {
                "result": 0,
                "content": {"blocks": [{"id": 1, "x": 100, "y": 200, "layer": 1, "configId": 3}]},
            }
        }
        self.assertEqual(extract_gem_master_server_events(mm_payload), ())

        # MiniGameCenter type != 4 must be ignored
        other_mgc = {
            "serverData": {
                "result": 0,
                "passDto": {
                    "type": 2,
                    "miniGameDto": {"blocks": [{"id": 1, "x": 0, "floor": 0, "configId": 2}]},
                },
            }
        }
        self.assertEqual(extract_gem_master_server_events(other_mgc), ())

        # MiniGameCenter type == 4 extracts Gem Master board
        gm_mgc = {
            "serverData": {
                "result": 0,
                "passDto": {
                    "type": 4,
                    "passId": 9405,
                    "miniGameDto": {
                        "sn": 0,
                        "blocks": [{"id": 1, "x": 2, "floor": 0, "configId": 3}],
                        "refresh": [1002],
                        "increaseId": 1,
                        "passScore": 0,
                        "randomSeed": 9,
                    },
                },
            }
        }
        evts = extract_gem_master_server_events(gm_mgc)
        self.assertEqual(len(evts), 1)
        self.assertEqual(evts[0].kind, "full_snapshot")
        self.assertEqual(evts[0].pass_id, 9405)

    def test_window_advances_planned_moves_on_matching_server_ack(self) -> None:
        with patch("pns_minigamer.ui.gem_master_window.list_capture_adapters", return_value=()):
            window = GemMasterWindow()
        try:
            window.load_json_to_board()
            if window.search_worker is not None:
                self.assertTrue(window.search_worker.wait(10000))
            self.app.processEvents()
            self.assertGreaterEqual(len(window._planned_moves), 2)
            first_move = window._planned_moves[0]
            second_move = window._planned_moves[1]

            # Simulate live move confirmation matching first_move
            next_state = window._current_snapshot.state.apply_move(first_move.block_id, first_move.new_x)
            from pns_minigamer.core.gem_master_capture import (
                GemMasterBoardSnapshot,
                GemMasterReducerOutcome,
            )

            next_snap = GemMasterBoardSnapshot(
                state=next_state,
                revision=2,
                sn=1,
                source="move",
            )
            window._on_reducer_outcome(
                GemMasterReducerOutcome(
                    status="move_applied",
                    snapshot=next_snap,
                    changed=True,
                    applied_move=first_move,
                )
            )
            self.assertEqual(window._planned_moves[0], second_move)
            self.assertEqual(window.board_view.highlight, (second_move.block_id, second_move.new_x))
        finally:
            window.close()


if __name__ == "__main__":
    unittest.main()
