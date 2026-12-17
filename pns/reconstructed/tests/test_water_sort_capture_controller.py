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
from pns_minigamer.core.water_sort import WaterSortMove
from pns_minigamer.ui.water_sort_capture_controller import WaterSortCaptureController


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


class WaterSortCaptureControllerTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.app = QApplication.instance() or QApplication([])

    def start_controller(self):
        process = FakeProcess()
        controller = WaterSortCaptureController(process=process)
        temporary = tempfile.TemporaryDirectory()
        executable = Path(temporary.name) / "tshark.exe"
        executable.touch()
        replacement = patch("pns_minigamer.ui.water_sort_capture_controller.DEFAULT_TSHARK", executable)
        replacement.start()
        self.addCleanup(replacement.stop)
        self.addCleanup(temporary.cleanup)
        connection = GameConnection("192.0.2.10", 58239, "203.0.113.10", 8013, 46880, "ldplayer")
        controller.start(connection, INTERFACE)
        return process, controller

    def test_fragmented_miniwatersort_snapshot_sorts_by_id_and_reverses_top_to_bottom_colors(self):
        _process, controller = self.start_controller()
        outcomes = []
        traffic = []
        controller.reducer_outcome_ready.connect(outcomes.append)
        controller.traffic_changed.connect(traffic.append)

        # Wire colors are top-to-bottom: [3, 10] means top=3, bottom=10 -> internal (10, 3)
        snapshot_msg = {
            "serverData": {
                "result": 0,
                "content": {
                    "challengePassId": 12,
                    "sn": 101,
                    "holderId": "secret-session-holder-value",
                    "bottles": [
                        {"id": 6, "num": 4, "colors": []},
                        {"id": 1, "num": 4, "colors": [3, 10, 0, 0]},
                        {"id": 12, "num": 4, "colors": [10, 5, 5]},
                    ],
                },
            }
        }
        framed = server_frame(snapshot_msg)
        cut_a = 19
        cut_b = 71
        controller._feed_stdout(server_packet(framed[:cut_a], 1000, frame_no=1))
        self.assertEqual(outcomes, [])
        controller._feed_stdout(server_packet(framed[cut_a:cut_b], 1000 + cut_a, frame_no=2))
        self.assertEqual(outcomes, [])
        controller._feed_stdout(server_packet(framed[cut_b:], 1000 + cut_b, frame_no=3))

        self.assertEqual(len(outcomes), 1)
        outcome = outcomes[0]
        self.assertEqual(outcome.status, "snapshot_applied")
        self.assertTrue(outcome.is_initial_or_new_round)
        snap = outcome.snapshot
        self.assertIsNotNone(snap)
        self.assertEqual(snap.bottle_ids, (1, 6, 12))
        self.assertEqual(snap.display_numbers, (1, 2, 3))
        # Reversed from wire [3, 10, 0, 0] -> bottom-to-top (0, 0, 10, 3)
        self.assertEqual(snap.bottles[0].layers, (0, 0, 10, 3))
        self.assertEqual(snap.bottles[1].layers, ())
        self.assertEqual(snap.bottles[2].layers, (5, 5, 10))
        # Ensure holderId is never exposed in shapes
        shapes_flat = " ".join(str(x) for x in traffic[-1]["server_json_shape"])
        self.assertNotIn("holder", shapes_flat.lower())
        controller.shutdown()

    def test_pour_ack_reveal_duplicate_rejection_off_route_and_client_request_isolation(self):
        _process, controller = self.start_controller()
        outcomes = []
        client_candidates = []
        controller.reducer_outcome_ready.connect(outcomes.append)
        controller.client_pour_candidate.connect(client_candidates.append)

        seq = 5000
        init_body = server_frame(
            {
                "serverData": {
                    "result": 0,
                    "passDto": {
                        "challengePassId": 7,
                        "sn": 55,
                        "bottles": [
                            {"id": 1, "num": 4, "colors": [3, 0, 0]},
                            {"id": 2, "num": 4, "colors": [8, 8]},
                            {"id": 3, "num": 4, "colors": []},
                        ],
                    },
                }
            }
        )
        controller._feed_stdout(server_packet(init_body, seq))
        seq += len(init_body)
        self.assertEqual(controller.snapshot.bottles[0].layers, (0, 0, 3))

        # Outbound client pour request alone must NOT mutate bottles or retain holderId
        client_req = b'{"id":1,"targetId":3,"holderId":"sensitive_token_123"}'
        controller._feed_stdout(client_packet(client_req, 900))
        self.assertEqual(len(outcomes), 1)
        self.assertEqual(controller.snapshot.bottles[0].layers, (0, 0, 3))
        self.assertEqual(client_candidates[-1], [{"source_bottle_id": 1, "target_bottle_id": 3}])

        # Rejected server reply (result != 0) keeps bottles intact
        rejected = server_frame({"serverData": {"result": 10042, "sn": 55}})
        controller._feed_stdout(server_packet(rejected, seq))
        seq += len(rejected)
        self.assertEqual(outcomes[-1].status, "rejected")
        self.assertEqual(outcomes[-1].error_code, 10042)
        self.assertEqual(controller.snapshot.bottles[0].layers, (0, 0, 3))

        # Accepted pour 1 -> 3 that also reveals top hidden layer (0 -> 10) in bottle 1
        ack_pour = server_frame(
            {
                "serverData": {
                    "result": 0,
                    "pourWaterResult": {
                        "orgDto": {"id": 1, "num": 4, "colors": [10, 0]},
                        "targetDto": {"id": 3, "num": 4, "colors": [3]},
                        "result": 0,
                        "sn": 55,
                        "challengePassId": 7,
                    },
                }
            }
        )
        controller._feed_stdout(server_packet(ack_pour, seq))
        seq += len(ack_pour)
        pour_outcome = outcomes[-1]
        self.assertEqual(pour_outcome.status, "pour_applied")
        self.assertEqual(pour_outcome.applied_move, WaterSortMove(source=0, destination=2, count=1, color=3))
        self.assertEqual(len(pour_outcome.revealed_layers), 1)
        self.assertEqual(pour_outcome.revealed_layers[0].color, 10)
        self.assertEqual(pour_outcome.revealed_layers[0].layer_index, 1)
        self.assertEqual(controller.snapshot.bottles[0].layers, (0, 10))
        self.assertEqual(controller.snapshot.bottles[2].layers, (3,))

        # Duplicate identical pour ACK is not applied twice
        dup_ack = server_frame(
            {
                "serverData": {
                    "result": 0,
                    "pourWaterResult": {
                        "orgDto": {"id": 1, "num": 4, "colors": [10, 0]},
                        "targetDto": {"id": 3, "num": 4, "colors": [3]},
                        "result": 0,
                        "sn": 55,
                        "challengePassId": 7,
                    },
                }
            }
        )
        controller._feed_stdout(server_packet(dup_ack, seq))
        seq += len(dup_ack)
        self.assertEqual(outcomes[-1].status, "duplicate")
        self.assertEqual(controller.snapshot.bottles[0].layers, (0, 10))
        self.assertEqual(controller.snapshot.bottles[2].layers, (3,))

        # Booster bottleInfo (Add bottle id=4 and Show bottle id=1 bottom layer)
        add_and_show = server_frame(
            {
                "serverData": {
                    "result": 0,
                    "sn": 55,
                    "bottleInfo": [
                        {"id": 1, "num": 4, "colors": [10, 8]},
                        {"id": 4, "num": 2, "colors": []},
                    ],
                }
            }
        )
        controller._feed_stdout(server_packet(add_and_show, seq))
        seq += len(add_and_show)
        info_outcome = outcomes[-1]
        self.assertEqual(info_outcome.status, "bottle_info_applied")
        self.assertEqual(len(controller.snapshot.bottles), 4)
        self.assertEqual(controller.snapshot.bottles[0].layers, (8, 10))
        self.assertEqual(controller.snapshot.bottles[3].display_number, 4)
        self.assertEqual(controller.snapshot.bottles[3].capacity, 2)
        controller.shutdown()

    def test_stale_previous_round_ack_is_ignored_and_missing_baseline_marks_sync_required(self):
        _process, controller = self.start_controller()
        outcomes = []
        controller.reducer_outcome_ready.connect(outcomes.append)

        seq = 100
        # Pour ACK arriving before any snapshot -> sync_required (never guesses bottle state)
        orphan_ack = server_frame(
            {
                "serverData": {
                    "result": 0,
                    "content": {
                        "orgDto": {"id": 1, "num": 4, "colors": []},
                        "targetDto": {"id": 2, "num": 4, "colors": [5, 5]},
                        "result": 0,
                        "sn": 10,
                        "challengePassId": 1,
                    },
                }
            }
        )
        controller._feed_stdout(server_packet(orphan_ack, seq))
        seq += len(orphan_ack)
        self.assertEqual(outcomes[-1].status, "sync_required")
        self.assertTrue(controller.snapshot.sync_required)

        # Round 1 snapshot recovers sync
        round1 = server_frame(
            {
                "serverData": {
                    "result": 0,
                    "content": {
                        "challengePassId": 1,
                        "sn": 10,
                        "bottles": [
                            {"id": 1, "num": 4, "colors": [5]},
                            {"id": 2, "num": 4, "colors": [5]},
                        ],
                    },
                }
            }
        )
        controller._feed_stdout(server_packet(round1, seq))
        seq += len(round1)
        self.assertFalse(controller.snapshot.sync_required)

        # Round 2 snapshot supersedes Round 1 (sn=10, challengePassId=1)
        round2 = server_frame(
            {
                "serverData": {
                    "result": 0,
                    "content": {
                        "challengePassId": 2,
                        "sn": 20,
                        "bottles": [
                            {"id": 1, "num": 4, "colors": [9, 9]},
                            {"id": 2, "num": 4, "colors": []},
                        ],
                    },
                }
            }
        )
        controller._feed_stdout(server_packet(round2, seq))
        seq += len(round2)
        self.assertEqual(controller.snapshot.sn, 20)

        # Late/delayed ACK from Round 1 (sn=10, challengePassId=1) must be ignored without corrupting Round 2
        stale_ack = server_frame(
            {
                "serverData": {
                    "result": 0,
                    "content": {
                        "orgDto": {"id": 1, "num": 4, "colors": []},
                        "targetDto": {"id": 2, "num": 4, "colors": [5, 5]},
                        "result": 0,
                        "sn": 10,
                        "challengePassId": 1,
                    },
                }
            }
        )
        controller._feed_stdout(server_packet(stale_ack, seq))
        self.assertEqual(outcomes[-1].status, "ignored_stale")
        self.assertEqual(controller.snapshot.bottles[0].layers, (9, 9))
        self.assertEqual(controller.snapshot.bottles[1].layers, ())
        controller.shutdown()

    def test_advancing_sn_on_pours_bottle_info_and_win_zero_pass_id(self):
        _process, controller = self.start_controller()
        outcomes = []
        controller.reducer_outcome_ready.connect(outcomes.append)

        seq = 2000
        init_body = server_frame(
            {
                "serverData": {
                    "result": 0,
                    "content": {
                        "challengePassId": 7,
                        "sn": 100,
                        "bottles": [
                            {"id": 1, "num": 2, "colors": [4]},
                            {"id": 2, "num": 2, "colors": [4]},
                            {"id": 3, "num": 2, "colors": []},
                        ],
                    },
                }
            }
        )
        controller._feed_stdout(server_packet(init_body, seq))
        seq += len(init_body)
        self.assertEqual(controller.snapshot.sn, 100)

        # Off-hint pour 1 -> 3 where server increments sn (100 -> 101)
        pour1 = server_frame(
            {
                "serverData": {
                    "result": 0,
                    "content": {
                        "orgDto": {"id": 1, "num": 2, "colors": []},
                        "targetDto": {"id": 3, "num": 2, "colors": [4]},
                        "result": 0,
                        "sn": 101,
                        "challengePassId": 7,
                    },
                }
            }
        )
        controller._feed_stdout(server_packet(pour1, seq))
        seq += len(pour1)
        self.assertEqual(outcomes[-1].status, "pour_applied")
        self.assertEqual(controller.snapshot.sn, 101)
        self.assertEqual(controller.snapshot.bottles[0].layers, ())
        self.assertEqual(controller.snapshot.bottles[2].layers, (4,))

        # Retract/Show/Add bottleInfo increments sn (101 -> 102) and omits challengePassId
        retract_info = server_frame(
            {
                "serverData": {
                    "result": 0,
                    "sn": 102,
                    "retract": 0,
                    "bottleInfo": [
                        {"id": 1, "num": 2, "colors": [4]},
                        {"id": 3, "num": 2, "colors": []},
                    ],
                }
            }
        )
        controller._feed_stdout(server_packet(retract_info, seq))
        seq += len(retract_info)
        self.assertEqual(outcomes[-1].status, "bottle_info_applied")
        self.assertEqual(controller.snapshot.sn, 102)
        self.assertEqual(controller.snapshot.challenge_pass_id, 7)
        self.assertEqual(controller.snapshot.bottles[0].layers, (4,))
        self.assertEqual(controller.snapshot.bottles[2].layers, ())

        # Winning pour (result == 1) increments sn (102 -> 103) and sets challengePassId = 0
        win_pour = server_frame(
            {
                "serverData": {
                    "result": 0,
                    "content": {
                        "orgDto": {"id": 1, "num": 2, "colors": []},
                        "targetDto": {"id": 2, "num": 2, "colors": [4, 4]},
                        "result": 1,
                        "sn": 103,
                        "challengePassId": 0,
                    },
                }
            }
        )
        controller._feed_stdout(server_packet(win_pour, seq))
        self.assertEqual(outcomes[-1].status, "pour_applied")
        self.assertTrue(controller.snapshot.is_win)
        self.assertEqual(controller.snapshot.sn, 103)
        self.assertEqual(controller.snapshot.challenge_pass_id, 7)
        self.assertEqual(controller.snapshot.bottles[1].layers, (4, 4))
        controller.shutdown()

    def test_adventure_and_game_center_minigamedto_json_strings_and_shared_tcp_isolation(self):
        _process, controller = self.start_controller()
        outcomes = []
        failures = []
        controller.reducer_outcome_ready.connect(outcomes.append)
        controller.failed.connect(failures.append)

        seq = 4000
        # Non-Water-Sort mini-games (type=1 Matching Master, type=4 Gem Master) and unrelated TCP 8013 messages
        unrelated_frames = [
            {"serverData": {"result": 0, "passDto": {"type": 1, "miniGameDto": {"cards": [{"id": 1}]}}}},
            {"serverData": {"result": 0, "content": {"type": 4, "miniGameDto": {"passId": 9}}}},
            {"serverData": {"result": 0, "bottles": [{"id": 9999999, "colors": ["invalid"]}]}},
            {"serverData": {"result": 0, "orgDto": {"id": "hero"}, "targetDto": {"id": "npc"}}},
        ]
        for msg in unrelated_frames:
            raw = server_frame(msg)
            controller._feed_stdout(server_packet(raw, seq))
            seq += len(raw)
        self.assertEqual(outcomes, [])
        self.assertEqual(failures, [])

        # Adventure launch (content.type == 2) with JSON-encoded miniGameDto string
        adventure_launch = server_frame(
            {
                "serverData": {
                    "result": 0,
                    "content": {
                        "type": 2,
                        "miniGameDto": json.dumps(
                            {
                                "modeId": 3,
                                "challengePassId": 15,
                                "sn": 301,
                                "bottles": [
                                    {"id": 2, "num": 4, "colors": [6, 6]},
                                    {"id": 1, "num": 4, "colors": [6, 6]},
                                ],
                            }
                        ),
                    },
                }
            }
        )
        controller._feed_stdout(server_packet(adventure_launch, seq))
        seq += len(adventure_launch)
        self.assertEqual(len(outcomes), 1)
        self.assertEqual(outcomes[-1].status, "snapshot_applied")
        self.assertEqual(controller.snapshot.challenge_pass_id, 15)
        self.assertEqual(controller.snapshot.act_id, 3)

        # MiniGameCenter launch (passDto.type == 2 -> passDto.miniGameDto)
        game_center_launch = server_frame(
            {
                "serverData": {
                    "result": 0,
                    "passDto": {
                        "type": 2,
                        "miniGameDto": {
                            "modeId": 3,
                            "challengePassId": 16,
                            "sn": 401,
                            "bottles": [
                                {"id": 1, "num": 4, "colors": [12]},
                                {"id": 2, "num": 4, "colors": []},
                            ],
                        },
                    },
                }
            }
        )
        controller._feed_stdout(server_packet(game_center_launch, seq))
        self.assertEqual(len(outcomes), 2)
        self.assertEqual(outcomes[-1].status, "snapshot_applied")
        self.assertEqual(controller.snapshot.challenge_pass_id, 16)
        self.assertEqual(failures, [])
        controller.shutdown()


if __name__ == "__main__":
    unittest.main()
