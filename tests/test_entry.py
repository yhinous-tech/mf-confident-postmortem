import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MAIN_PY = ROOT / "main.py"
EXPECTED_LINE = "Hire me and I'll work all night, nod at your every idea, and when I break production I'll write a very confident postmortem."
EXPECTED_BYTES = (EXPECTED_LINE + "\n").encode("utf-8")


class EntryScriptTests(unittest.TestCase):
    def setUp(self):
        temp_dir = tempfile.TemporaryDirectory()
        self.addCleanup(temp_dir.cleanup)
        self.output_dir = Path(temp_dir.name) / "output"
        self.entry_path = self.output_dir / "entry.txt"

    def run_main(self):
        env = os.environ.copy()
        env["MAKEFUN_OUTPUT_DIR"] = str(self.output_dir)
        return subprocess.run(
            [sys.executable, str(MAIN_PY)],
            cwd=str(ROOT),
            env=env,
            capture_output=True,
            text=True,
            encoding="utf-8",
        )

    def assert_entry_written_cleanly(self, result):
        self.assertEqual(result.returncode, 0, msg=result.stderr)
        self.assertEqual(result.stdout, "")
        self.assertEqual(result.stderr, "")
        self.assertTrue(self.entry_path.is_file())
        self.assertEqual(self.entry_path.read_bytes(), EXPECTED_BYTES)

    def test_writes_required_line_and_single_trailing_newline(self):
        result = self.run_main()
        self.assert_entry_written_cleanly(result)

        content = self.entry_path.read_text(encoding="utf-8")
        self.assertEqual(content, EXPECTED_LINE + "\n")
        self.assertLessEqual(len(EXPECTED_LINE), 200)

    def test_second_run_overwrites_file_cleanly(self):
        first = self.run_main()
        self.assert_entry_written_cleanly(first)

        self.entry_path.write_bytes(b"stale content that should be replaced\n" * 20)
        second = self.run_main()
        self.assert_entry_written_cleanly(second)


if __name__ == "__main__":
    unittest.main()
