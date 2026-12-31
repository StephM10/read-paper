"""Exercise the installed CLI contract with a fresh home for every test."""
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


SCRIPT = Path(__file__).resolve().parents[1] / ".agents/skills/read-paper/scripts/notes.py"


class NotesTest(unittest.TestCase):
    def setUp(self):
        home = tempfile.TemporaryDirectory()
        self.addCleanup(home.cleanup)
        self.env = dict(os.environ, HOME=home.name, USERPROFILE=home.name, PYTHONUTF8="1")
        actual = subprocess.check_output(
            [sys.executable, "-B", "-c", "from pathlib import Path; print(Path.home())"],
            env=self.env, encoding="utf-8")
        self.assertEqual(Path(actual.strip()).resolve(), Path(home.name).resolve())
        self.folder = Path(home.name) / "Reading Knowledge"

    def cli(self, *args, body="", error=None):
        p = subprocess.run([sys.executable, "-B", str(SCRIPT), *args],
                           env=self.env, input=body, capture_output=True, encoding="utf-8")
        if error is None:
            self.assertEqual(p.returncode, 0, p.stderr)
            return p.stdout.strip()
        self.assertNotEqual(p.returncode, 0)
        self.assertIn(error, p.stderr)

    def test_opt_in_and_existing_folder(self):
        self.cli("find", "events", error="off")
        self.assertFalse(self.folder.exists())
        self.folder.mkdir()
        (self.folder / "mine.md").write_text("keep", encoding="utf-8")
        self.cli("init", error="empty")
        self.assertFalse((self.folder / ".read-paper-local").exists())

    def test_recall_correction_and_stale_revision(self):
        self.cli("init")
        self.assertEqual(json.loads(self.cli("find", "unrelated")), [])
        title, alias = "Dwell time", "\u9a7b\u7559\u65f6\u95f4"
        old = "Synthetic X. Frame errors always shorten visits."
        fix = "Correction from Y. Merging visits can lengthen them."
        self.cli("new", title, "--alias", alias, body=old)
        self.cli("init")
        self.assertEqual(json.loads(self.cli("find", alias)), [title])
        self.assertEqual(json.loads(self.cli("find", "FRAME ERRORS")), [title])
        before = self.cli("read", title)
        token = before.splitlines()[0].split()[1]
        self.cli("append", title, token, body=fix)
        self.cli("append", title, token, body="stale", error="changed")
        self.cli("new", title, body="overwrite", error="exists")
        after = self.cli("read", title)
        self.assertIn(old, after)
        self.assertEqual(after.count(fix), 1)
        self.assertNotIn("stale", after)
        self.assertNotIn("overwrite", after)
        self.assertTrue(after.index(old) < after.index(fix))
        self.assertIn(alias, after)

    def test_external_edit_pending_transaction_and_bad_paths(self):
        self.cli("init")
        self.cli("new", "../outside", body="escape", error="title")
        self.cli("new", "Test", body="", error="stdin")
        self.cli("new", "Test", body="original")
        token = self.cli("read", "Test").splitlines()[0].split()[1]
        note = self.folder / "Test.md"
        note.write_text("user edit", encoding="utf-8")
        self.cli("append", "Test", token, body="replace", error="changed")
        lock = self.folder / ".read-paper-pending"
        lock.write_text("another task", encoding="utf-8")
        self.cli("new", "Another", body="replace", error="transaction")
        self.assertEqual(note.read_text(encoding="utf-8"), "user edit")
        self.assertEqual(lock.read_text(encoding="utf-8"), "another task")
        self.assertFalse((self.folder / "Another.md").exists())

    def test_field_recall_across_languages_and_new_context(self):
        self.cli("init")
        title = "Field - Microrheology"
        alias = "\u5fae\u6d41\u53d8\u5b66"
        self.cli("new", "Exposure", body="Tracer mobility in microrheology.")
        self.cli("new", "Reading focus", body="Microrheology in a fictional lesson.")
        self.cli("new", title, "--alias", alias, body="Synthetic A. Follow tracer mobility.")
        self.assertEqual(json.loads(self.cli("find", "--fields", alias)), [title])
        self.assertEqual(json.loads(self.cli("find", "--fields", "MICRORHEOLOGY")), [title])
        token = self.cli("read", title).splitlines()[0].split()[1]
        self.cli("append", title, token, body="Synthetic B. Check [[Exposure]] before comparing.")
        self.assertEqual(json.loads(self.cli("find", "--fields", "exposure")), [title])
        self.assertEqual(json.loads(self.cli("find", "--fields", "no such concept")), [])
        self.assertEqual(set(json.loads(self.cli("find", "tracer mobility"))), {"Exposure", title})
        self.assertIn("Synthetic A", self.cli("read", title))

    def test_relocation_preserves_notes_and_revision(self):
        self.assertEqual(self.cli("status"), "off")
        self.assertFalse(self.folder.exists())
        self.cli("init")
        title = "Field - Imaging"
        self.cli("new", title, "--alias", "Optical imaging", body="First observation.")
        before = self.cli("read", title)
        destination = self.folder.parent / "Studies" / "Personal notes"
        destination.parent.mkdir()
        self.folder.rename(destination)
        config = self.folder.parent / ".config" / "read-paper" / "notes-root.txt"
        config.parent.mkdir(parents=True)
        config.write_text(str(destination) + "\n", encoding="utf-8-sig")
        self.assertEqual(self.cli("status"), "enabled")
        self.assertEqual(self.cli("read", title), before)
        self.cli("append", title, before.splitlines()[0].split()[1], body="New exposure window.")
        self.assertEqual(json.loads(self.cli("find", "--fields", "exposure")), [title])
        self.assertFalse(self.folder.exists())
        (destination / ".read-paper-pending").touch()
        self.cli("status", error="transaction")

    def test_invalid_config_never_falls_back_to_default(self):
        self.cli("init")
        config = self.folder.parent / ".config" / "read-paper" / "notes-root.txt"
        config.parent.mkdir(parents=True)
        for bad in ("", "relative", str(self.folder) + "\nsecond path"):
            config.write_text(bad, encoding="utf-8")
            self.cli("new", "Misplaced", body="Ignored", error="absolute")
        self.assertFalse((self.folder / "Misplaced.md").exists())

    def test_managed_folder(self):
        self.cli("init")
        (self.folder / "AGENTS.md").touch()
        self.cli("new", "One", body="test", error="authorized workflow")


if __name__ == "__main__":
    unittest.main()
