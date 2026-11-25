import io
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import Mock, patch

from pns_minigamer import tetromino_capture_host as host


class CaptureHostDiagnosticTests(unittest.TestCase):
    def arguments(self, directory):
        executable = Path(directory) / "tshark.exe"
        executable.touch()
        return [
            "--tshark", str(executable), "--interface", r"\Device\NPF_{93E554F8-F95D-4211-9DC1-5B29932C9629}",
            "--local-ip", "192.0.2.10", "--local-port", "50000", "--remote-ip", "203.0.113.10",
            "--duration", "1", "--diagnose-schema",
        ]

    def test_tshark_failure_is_not_reported_as_empty_success(self):
        with tempfile.TemporaryDirectory() as directory:
            args = self.arguments(directory)
            child = Mock()
            child.stdout = io.StringIO("")
            child.wait.return_value = 1
            output = io.StringIO()
            with patch.object(host, "_create_capture_job", return_value=42), \
                    patch.object(host.subprocess, "Popen", return_value=child), patch("sys.stdout", output):
                self.assertEqual(host.main(args), 1)
            result = json.loads(output.getvalue())
            self.assertEqual(result["status"], "capture_failed")
            self.assertEqual(result["tool_exit_code"], 1)
            self.assertEqual(result["records"], 0)

    def test_diagnostic_reports_sanitised_game_fields_not_payload(self):
        with tempfile.TemporaryDirectory() as directory:
            args = self.arguments(directory)
            payload = b'{"token":"private-value","blockMap":{},"blockBaseDtoMap":{"1":{"id":18}}}'
            line = "\t".join(["1", "1.0", "203.0.113.10", "192.0.2.10", "8013", "50000", "100", payload.hex()])
            child = Mock()
            child.stdout = io.StringIO(line + "\n")
            child.wait.return_value = 0
            output = io.StringIO()
            with patch.object(host, "_create_capture_job", return_value=42), \
                    patch.object(host.subprocess, "Popen", return_value=child), patch("sys.stdout", output):
                self.assertEqual(host.main(args), 0)
            result = json.loads(output.getvalue())
            self.assertEqual(result["recognized_states"], 1)
            self.assertEqual(result["decoder"]["full_states"], 1)
            self.assertEqual(result["tool_exit_code"], 0)
            self.assertNotIn("private-value", output.getvalue())
            self.assertNotIn(payload.hex(), output.getvalue())

    def test_diagnostics_require_duration_before_any_process(self):
        with tempfile.TemporaryDirectory() as directory:
            args = self.arguments(directory)
            index = args.index("--duration")
            del args[index:index + 2]
            with patch.object(host, "_create_capture_job") as job, \
                    patch.object(host.subprocess, "Popen") as spawn, patch("sys.stderr"):
                self.assertEqual(host.main(args), 2)
                job.assert_not_called()
                spawn.assert_not_called()


if __name__ == "__main__":
    unittest.main()
