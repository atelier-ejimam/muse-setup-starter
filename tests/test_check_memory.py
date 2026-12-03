import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "check_memory.py"


class CheckMemoryTest(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.memory = Path(directory.name) / "private-person-name.md"

    def run_check(self, *args):
        return subprocess.run(
            [sys.executable, str(SCRIPT), str(self.memory), *args],
            capture_output=True,
            text=True,
            encoding="utf-8",
            check=False,
            timeout=5,
        )

    def assert_private(self, result, *private_text):
        output = result.stdout + result.stderr
        for value in (str(self.memory), self.memory.name, *private_text):
            self.assertNotIn(value, output)

    def test_multibyte_headings_and_preamble_are_measured_without_changes(self):
        sections = ["前置き\r\n", "## 非公開の名前\r\n秘密の本文\r\n", "### 別の節\n内容"]
        encoded_sections = [section.encode("utf-8") for section in sections]
        data = b"".join(encoded_sections)
        self.memory.write_bytes(data)
        old_mtime = self.memory.stat().st_mtime_ns

        result = self.run_check()

        self.assertEqual(result.returncode, 0)
        self.assertEqual(result.stderr, "")
        self.assertEqual(
            result.stdout.splitlines(),
            [
                "status=normal",
                f"bytes={len(data)} lines=5 sections=3",
                *(f"section={index} bytes={len(section)}"
                  for index, section in enumerate(encoded_sections, start=1)),
            ],
        )
        self.assert_private(result, "前置き", "非公開の名前", "秘密の本文", "別の節")
        self.assertEqual(self.memory.read_bytes(), data)
        self.assertEqual(self.memory.stat().st_mtime_ns, old_mtime)

    def test_fenced_heading_does_not_start_section(self):
        first = b"# First\n````md\n```\n## Inside\n````\n"
        second = b"## Second\n~~~\n### Also inside\n~~~\n"
        self.memory.write_bytes(first + second)

        result = self.run_check()

        self.assertEqual(result.returncode, 0)
        self.assertIn("lines=9 sections=2", result.stdout)
        self.assertIn(f"section=1 bytes={len(first)}\n", result.stdout)
        self.assertIn(f"section=2 bytes={len(second)}\n", result.stdout)

    def test_empty_file(self):
        self.memory.touch()

        result = self.run_check()

        self.assertEqual(result.returncode, 0)
        self.assertEqual(result.stdout, "status=normal\nbytes=0 lines=0 sections=0\n")

    def test_thresholds_include_exact_boundary(self):
        for size, status, exit_code in [
            (3, "normal", 0),
            (4, "soft-warning", 0),
            (5, "soft-warning", 0),
            (6, "hard-limit", 1),
            (7, "hard-limit", 1),
        ]:
            with self.subTest(size=size):
                self.memory.write_bytes(b"x" * size)

                result = self.run_check("--soft-bytes", "4", "--hard-bytes", "6")

                self.assertEqual(result.returncode, exit_code)
                self.assertIn(f"status={status}\n", result.stdout)

    def test_equal_thresholds_prioritize_hard_limit(self):
        self.memory.write_bytes(b"abcd")

        result = self.run_check("--soft-bytes", "4", "--hard-bytes", "4")

        self.assertEqual(result.returncode, 1)
        self.assertIn("status=hard-limit\n", result.stdout)

    def test_errors_keep_input_private(self):
        missing = self.run_check()
        self.memory.write_bytes(b"Secret name\n\xff")
        invalid = self.run_check()
        missing_value = self.run_check("--soft-bytes")
        extra_path = self.run_check("/private/extra-name")
        invalid_bytes = self.run_check("--hard-bytes", "name-in-argument")
        reversed_limits = self.run_check("--soft-bytes", "10", "--hard-bytes", "1")
        zero_limit = self.run_check("--soft-bytes", "0")
        negative_limit = self.run_check("--soft-bytes", "-2")

        for result in (
            missing, invalid, missing_value, extra_path, invalid_bytes,
            reversed_limits, zero_limit, negative_limit,
        ):
            with self.subTest(error=result.stderr):
                self.assertEqual(result.returncode, 2)
                self.assertEqual(result.stdout, "")
                self.assertTrue(result.stderr.startswith("error:"))
                self.assert_private(
                    result, "Secret name", "/private/extra-name", "name-in-argument"
                )

    @unittest.skipUnless(hasattr(os, "mkfifo"), "requires a POSIX FIFO")
    def test_nonregular_input_does_not_block(self):
        os.mkfifo(self.memory)

        result = self.run_check()

        self.assertEqual(result.returncode, 2)
        self.assert_private(result)


if __name__ == "__main__":
    unittest.main()
