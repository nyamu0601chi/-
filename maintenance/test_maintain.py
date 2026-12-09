"""Exercise the maintenance runner without invoking external toolchains."""
import contextlib
import importlib.util
import io
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

spec = importlib.util.spec_from_file_location("maintain", Path(__file__).with_name("maintain.py"))
maintain = importlib.util.module_from_spec(spec)
spec.loader.exec_module(maintain)

class RunnerTests(unittest.TestCase):
    def run_checks(self, commands):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "maintenance").mkdir()
            (root / "maintenance/config.json").write_text(
                json.dumps({"checks": commands}), encoding="utf-8")
            with patch.object(maintain, "ROOT", root), contextlib.redirect_stdout(io.StringIO()):
                code = maintain.main()
            report = json.loads((root / "maintenance-report.json").read_text(encoding="utf-8"))
            return code, report["checks"]

    def test_success_and_python_placeholder(self):
        code, checks = self.run_checks([["$python", "-c", "print('ok')"]])
        self.assertEqual(code, 0)
        self.assertEqual(checks[0]["command"][0], sys.executable)
        self.assertEqual(checks[0]["status"], "passed")

    def test_failure_does_not_stop_later_checks(self):
        code, checks = self.run_checks([["$python", "-c", "raise SystemExit(7)"],
                                        ["$python", "-c", "pass"]])
        self.assertEqual(code, 1)
        self.assertEqual([c["status"] for c in checks], ["failed", "passed"])
        self.assertEqual(checks[0]["exit_code"], 7)

    def test_missing_executable(self):
        with patch.object(maintain.shutil, "which", return_value=None):
            code, checks = self.run_checks([["missing-tool"]])
        self.assertEqual(code, 1)
        self.assertEqual(checks[0]["status"], "skipped")

    def test_timeout(self):
        with patch.object(maintain.subprocess, "run", side_effect=subprocess.TimeoutExpired("python", 120)):
            code, checks = self.run_checks([["$python", "-c", "pass"]])
        self.assertEqual(code, 1)
        self.assertEqual(checks[0]["reason"], "TimeoutExpired")

if __name__ == "__main__":
    unittest.main()
