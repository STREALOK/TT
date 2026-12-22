# SPDX-License-Identifier: AGPL-3.0-only
"""Run with python -m unittest -v test_dictionary.py inside the template."""
import contextlib
import io
import json
from pathlib import Path
import tempfile
import unittest

import check_dictionary as checker


class DictionaryTests(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name)
        self.line = "- **Café** (aka: counter, desk) [Confirmed] — meeting place\n  - owner: A\n"
        self.human = self.root / "HUMAN.md"
        self.human.write_text(self.line, encoding="utf-8")
        for name in ("FORMAL.md", "MATH.md"):
            (self.root / name).write_text("", encoding="utf-8")

    def invoke(self, *options, expected=0):
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = checker.main(["--dir", str(self.root), *options])
        self.assertEqual(code, expected, err.getvalue())
        if code:
            self.assertEqual(out.getvalue(), "")
            self.assertTrue(err.getvalue())
        return out.getvalue().strip()

    def test_exact_alias_and_status(self):
        entry = json.loads(self.invoke("--lookup", " Desk "))
        self.assertEqual(entry, json.loads(self.invoke("--lookup", "CAFÉ")))
        self.assertEqual(entry["fields"]["owner"], "A")
        self.assertEqual(entry["status"], "Confirmed")
        self.invoke("--lookup", "des", expected=1)

    def test_unresolved_stays_unresolved(self):
        self.human.write_text("- **idea** [Unresolved] — a guess", encoding="utf-8")
        self.assertEqual(json.loads(self.invoke("--lookup", "idea"))["status"], "Unresolved")

    def test_fingerprint_includes_aliases_and_fields(self):
        before = self.invoke("--digest")
        for value in (self.line.replace("counter", "table"), self.line.replace(": A", ": B"),
                      self.line + "  - measure: hours\n", self.line + "  - crosswalk: note\n"):
            self.human.write_text(value, encoding="utf-8")
            self.assertNotEqual(before, self.invoke("--digest"))
        self.human.write_text("\n" + self.line.replace("counter, desk", "desk, counter"), encoding="utf-8")
        self.assertEqual(before, self.invoke("--digest"))

    def test_invalid_input_never_gives_a_fingerprint_or_a_hit(self):
        for value in (self.line + self.line, self.line + "  - OWNER: B",
                      self.line.replace("counter", ""), self.line.replace("Café", " "),
                      self.line.replace("meeting place", ""), self.line.splitlines()[0]):
            self.human.write_text(value, encoding="utf-8")
            self.invoke("--digest", expected=1)
            self.invoke("--lookup", "desk", expected=1)
        self.human.write_bytes(b"\xff")
        self.invoke("--digest", expected=1)
        self.human.unlink()
        self.invoke("--digest", expected=1)

    def test_only_and_extra_are_distinct(self):
        (self.root / "extra.md").write_text(self.line, encoding="utf-8")
        self.invoke("--with", "extra.md", "--digest", expected=1)
        self.assertEqual(json.loads(self.invoke("--only", "extra.md", "--lookup", "desk"))["file"], "X1")

    def test_usage_error(self):
        for args in (["--only"], ["--digest", "--lookup", "desk"], ["--only", "a", "--with", "b"]):
            with self.assertRaises(SystemExit) as error, contextlib.redirect_stderr(io.StringIO()):
                checker.main(args)
            self.assertEqual(error.exception.code, 2)
