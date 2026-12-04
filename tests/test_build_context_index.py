import json
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import unittest
from urllib.parse import unquote


SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "build_context_index.py"


class BuildContextIndexTest(unittest.TestCase):
    def setUp(self) -> None:
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name).resolve()

    def run_index(self, *args: str) -> subprocess.CompletedProcess[str]:
        return subprocess.run(
            [sys.executable, str(SCRIPT), *args],
            capture_output=True,
            text=True,
            encoding="utf-8",
            check=False,
            timeout=5,
        )

    def test_build_and_check_roundtrip(self) -> None:
        notes = self.root / "decisions"
        notes.mkdir()
        (notes / "2026-12-01-alpha.md").write_text(
            "---\ntags: [design, git]\n---\n# Alpha Decision\n\nFirst summary line.\n",
            encoding="utf-8",
        )
        (notes / "2026-12-04-beta.md").write_text(
            "<!-- comment\nignored\n-->\n# Beta Decision\n\nSecond summary line.\n",
            encoding="utf-8",
        )
        (notes / "README.md").write_text("# Ignored\n", encoding="utf-8")

        built = self.run_index("--source", str(notes), "--out-dir", str(notes), "--title", "Decisions")
        self.assertEqual(built.returncode, 0)
        self.assertIn("status=built entries=2", built.stdout)

        payload = json.loads((notes / "index.json").read_text(encoding="utf-8"))
        self.assertEqual(payload["count"], 2)
        self.assertEqual(payload["entries"][0]["path"], "2026-12-04-beta.md")
        self.assertEqual(payload["entries"][1]["tags"], ["design", "git"])

        fresh = self.run_index("--source", str(notes), "--out-dir", str(notes), "--title", "Decisions", "--check")
        self.assertEqual(fresh.returncode, 0)

        (notes / "2026-12-05-gamma.md").write_text("# Gamma\n\nNew item.\n", encoding="utf-8")
        stale = self.run_index("--source", str(notes), "--out-dir", str(notes), "--title", "Decisions", "--check")
        self.assertEqual(stale.returncode, 1)

    def test_refuses_to_overwrite_handwritten_index_and_keeps_paths_private(self) -> None:
        secret_dir = self.root / "private-topic-name"
        secret_dir.mkdir()
        (secret_dir / "index.md").write_text("# Handwritten Index\n\nKeep me safe.\n", encoding="utf-8")
        (secret_dir / "2026-12-04-note.md").write_text("# Private Title\n\nPrivate body.\n", encoding="utf-8")

        result = self.run_index("--source", str(secret_dir), "--out-dir", str(secret_dir))
        self.assertEqual(result.returncode, 2)
        combined = result.stdout + result.stderr
        for sensitive in (str(secret_dir), "private-topic-name", "Private Title", "Private body"):
            self.assertNotIn(sensitive, combined)
        self.assertEqual((secret_dir / "index.md").read_text(encoding="utf-8"), "# Handwritten Index\n\nKeep me safe.\n")

    def test_relative_links_resolve_when_output_dir_differs(self) -> None:
        source = self.root / "notes dir"
        sub = source / "nested"
        sub.mkdir(parents=True)
        (sub / "item (1).md").write_text(
            "---\ndate: 2026-12-04\ntags: [a|b, ja]\n---\n# Decision\n\nSummary.\n",
            encoding="utf-8",
        )
        out_dir = self.root / "generated" / "index"
        res = self.run_index("--source", str(source), "--out-dir", str(out_dir))
        self.assertEqual(res.returncode, 0)

        md = (out_dir / "index.md").read_text(encoding="utf-8")
        links = re.findall(r"\]\(([^()\s]+)\)", md)
        self.assertEqual([(out_dir / unquote(link)).resolve() for link in links], [(sub / "item (1).md").resolve()])


if __name__ == "__main__":
    unittest.main()
