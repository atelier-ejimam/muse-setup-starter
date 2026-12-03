"""Synthetic fixtures for the repository publication checks."""

from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


CHECKER = Path(__file__).resolve().parents[1] / "scripts" / "check_docs.py"


class CheckDocsTests(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory()
        self.addCleanup(self.temporary.cleanup)
        self.root = Path(self.temporary.name) / "repo"
        self.root.mkdir()
        self.git("init", "--quiet")

    def git(self, *args):
        subprocess.run(["git", "-C", str(self.root), *args], check=True, capture_output=True)

    def write(self, name, text=""):
        path = self.root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
        return path

    def run_checker(self, expected_status):
        result = subprocess.run(
            [sys.executable, str(CHECKER), "--root", str(self.root)],
            capture_output=True,
            text=True,
        )
        self.assertEqual(result.returncode, expected_status, result.stdout + result.stderr)
        return result

    def test_relative_images_and_links_with_spaces_fragments_and_query(self):
        self.write("docs/a b#c.md", "# Heading")
        self.write("docs/with (parens).md")
        self.write("assets/example image.png")
        self.write("docs/README.md", """[with fragment](a%20b%23c.md#heading)
[with query](a%20b%23c.md?view=1#heading)
[angled](<a b%23c.md>)
[with title](a%20b%23c.md "A title")
[local anchor](#heading)
[[label with code](a%20b%23c.md)](a%20b%23c.md)
[`label with code`](a%20b%23c.md)
![image](../assets/example%20image.png)
[external](https://example.com/that-does-not-exist)
[protocol-relative](//example.com/unreachable)
[mail](mailto:docs@example.com)
[reference]: <with (parens).md>
""")
        self.run_checker(0)

    def test_reports_missing_and_escaping_targets(self):
        outside = Path(self.temporary.name) / "outside.md"
        outside.write_text("outside", encoding="utf-8")
        (self.root / "redirect").symlink_to(outside.parent, target_is_directory=True)
        self.write("README.md", """[missing](missing.md#heading)
![missing image](assets/fake.png)
[escaping](../outside.md)
[encoded escape](%2E%2E/outside.md)
[reference]: gone.md
[symlink](redirect/outside.md)
[absolute](/outside.md)
[windows absolute](C:/outside.md)
[file URI](file:///outside.md)
""")
        result = self.run_checker(1)
        self.assertEqual(result.stderr.count("file link target does not exist"), 3)
        self.assertEqual(result.stderr.count("file link escapes the repository"), 3)
        self.assertEqual(result.stderr.count("invalid or absolute file link"), 2)
        self.assertIn("file URL is outside the repository", result.stderr)

    def test_fenced_examples_and_inline_code_are_not_links(self):
        self.write("README.md", """`[pseudo](inline.md)`
````markdown
[snippet](inside.md)
```
[snippet](inside-longer-fence.md)
````
  ~~~ text
![snippet](inside.png)
  ~~~
[real](missing.md)
""")
        result = self.run_checker(1)
        self.assertEqual(result.stderr.strip(), "'README.md':10: file link target does not exist")

    def test_skill_frontmatter_must_have_a_matching_name_and_description(self):
        self.write("skills/good/SKILL.md", """---
name: "good"
description: >-
  Explain the work.
---
""")
        self.write("skills/wrong/SKILL.md", """---
name: other
description: ''
---
""")
        self.write("skills/missing/SKILL.md", "# Only body")
        result = self.run_checker(1)
        self.assertNotIn("skills/good", result.stderr)
        self.assertIn("skills/wrong/SKILL.md': missing description", result.stderr)
        self.assertIn("skills/wrong/SKILL.md': skill name must match its directory", result.stderr)
        self.assertIn("skills/missing/SKILL.md': missing name", result.stderr)
        self.assertIn("skills/missing/SKILL.md': missing description", result.stderr)

    def test_detects_credential_filenames_and_keeps_example_files(self):
        self.write(".env", "VALUE=example")
        self.write("config/.env.production")
        self.write("config/.env.example")
        self.write("config/.env.production.example")
        self.write("config/credentials.json.example")
        self.write("keys/id_ed25519")
        self.write("keys/id_ed25519.pub")
        self.write("profile/cookies.sqlite")
        self.write("docs/aux.md")
        self.write(".gitignore", ".env.local\n")
        self.write(".env.local")
        self.git("add", "--", ".env", "config", "keys", "profile", "docs")
        result = self.run_checker(1)
        self.assertEqual(result.stderr.count("credential filename"), 4)
        self.assertIn("'docs/aux.md': unsafe filename", result.stderr)
        self.assertNotIn(".example", result.stderr)
        self.assertNotIn(".pub", result.stderr)
        self.assertNotIn(".env.local", result.stderr)

    def test_credential_diagnostics_omit_matched_values(self):
        synthetic_token = "github_" + "pat_" + "a" * 48
        synthetic_header = "-----BEGIN " + "OPENSSH " + "PRIVATE KEY-----"
        self.write("example.txt", f"prelude\nTOKEN={synthetic_token}\n{synthetic_header}\n")
        self.git("add", "--", "example.txt")
        result = self.run_checker(1)
        self.assertEqual(result.stderr.count("possible credential in file"), 2)
        self.assertIn("'example.txt':2:", result.stderr)
        self.assertIn("'example.txt':3:", result.stderr)
        self.assertNotIn(synthetic_token, result.stderr + result.stdout)
        self.assertNotIn(synthetic_header, result.stderr + result.stdout)

    def test_checker_and_tests_do_not_trigger_their_own_rules(self):
        self.write("scripts/check_docs.py", CHECKER.read_text(encoding="utf-8"))
        self.write("tests/test_check_docs.py", Path(__file__).read_text(encoding="utf-8"))
        self.run_checker(0)


if __name__ == "__main__":
    unittest.main()
