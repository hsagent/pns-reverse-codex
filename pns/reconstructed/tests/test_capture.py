import unittest
from pathlib import Path

from pns_minigamer.core.capture import (
    CaptureSettings,
    build_capture_plan,
    parse_interfaces,
    parse_metadata_fields,
    sanitized_capture_environment,
)


INTERFACE = r"\Device\NPF_{C7E6E2FE-A231-4FDB-AE21-A60F3A2EDEAC}"


class CapturePlanningTests(unittest.TestCase):
    def settings(self, **overrides):
        values = {
            "tshark_path": Path(r"C:\Program Files\Wireshark\tshark.exe"),
            "interface_id": INTERFACE,
            "local_ip": "192.0.2.10",
            "remote_ip": "203.0.113.42",
            "local_port": 53124,
            "remote_port": 443,
        }
        values.update(overrides)
        return CaptureSettings(**values)

    def test_parses_only_local_npcap_interfaces(self) -> None:
        output = (
            "1. \\Device\\NPF_{C7E6E2FE-A231-4FDB-AE21-A60F3A2EDEAC} (Ethernet 3)\n"
            "2. rpcap://example.invalid/eth0 (Remote)\n"
            "3. etwdump (ETW reader)\n"
        )
        interfaces = parse_interfaces(output)
        self.assertEqual(len(interfaces), 1)
        self.assertEqual(interfaces[0].interface_id, INTERFACE)

    def test_rejects_any_loopback_remote_and_invalid_ports(self) -> None:
        for interface_id in ("any", r"\Device\NPF_Loopback", "rpcap://host/eth0"):
            with self.subTest(interface_id=interface_id), self.assertRaises(ValueError):
                self.settings(interface_id=interface_id)
        with self.assertRaises(ValueError):
            self.settings(local_port=0)

    def test_builds_bounded_bidirectional_metadata_plan(self) -> None:
        plan = build_capture_plan(self.settings())
        self.assertIn("src host 192.0.2.10", plan.bpf_filter)
        self.assertIn("src host 203.0.113.42", plan.bpf_filter)
        self.assertIn("duration:10", plan.arguments)
        self.assertIn("200", plan.arguments)
        self.assertIn("96", plan.arguments)
        self.assertNotIn("-w", plan.arguments)
        self.assertFalse(plan.writes_raw_capture)
        self.assertEqual(len(plan.approval_fingerprint), 64)

    def test_changed_settings_change_fingerprint(self) -> None:
        first = build_capture_plan(self.settings())
        second = build_capture_plan(self.settings(remote_port=8443))
        self.assertNotEqual(first.approval_fingerprint, second.approval_fingerprint)

    def test_parses_tcp_metadata_without_payload_fields(self) -> None:
        line = "\t".join(
            [
                "1",
                "1794522996.123",
                "74",
                "74",
                "192.0.2.10",
                "203.0.113.42",
                "",
                "",
                "53124",
                "443",
                "",
                "",
                "0x0018",
            ]
        )
        packet = parse_metadata_fields(line, "tcp")
        self.assertEqual(packet.source_port, 53124)
        self.assertNotIn("payload", packet.to_json_line().lower())
        self.assertNotIn("authorization", packet.to_json_line().lower())

    def test_rejects_extra_sensitive_fields(self) -> None:
        line = "\t".join(["1"] * 14)
        with self.assertRaises(ValueError):
            parse_metadata_fields(line, "tcp")

    def test_strips_keylog_and_wireshark_configuration_variables(self) -> None:
        environment = sanitized_capture_environment(
            {"PATH": "safe", "SSLKEYLOGFILE": "secret.log", "WIRESHARK_CONFIG_DIR": "profile"}
        )
        self.assertEqual(environment, {"PATH": "safe"})


if __name__ == "__main__":
    unittest.main()
