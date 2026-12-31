"""Verify the packages in isolation and test a change to their shared source."""
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / ".agents" / "skills"
SYNC = Path("tools/sync_skills.py")


def run_sync(root, *args):
    return subprocess.run([sys.executable, "-B", str(root / SYNC), *args],
                          capture_output=True, encoding="utf-8", cwd=root)


class PackageTest(unittest.TestCase):
    def test_current_exports(self):
        check = run_sync(ROOT, "--check")
        self.assertEqual(check.returncode, 0, check.stderr)

    def test_shared_guide_update(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / SYNC).parent.mkdir()
            shutil.copyfile(ROOT / SYNC, root / SYNC)
            skills = root / ".agents" / "skills"
            shutil.copytree(SKILLS, skills)
            source = skills / "read-paper/references/learning.md"
            copy = skills / "literature-discovery/references/learning.md"
            before = copy.read_bytes()
            # Checkouts may use CRLF even when generated Markdown is written with LF.
            changed = source.read_text(encoding="utf-8") + "\nA new example.\n"
            source.write_bytes(changed.replace("\n", "\r\n").encode("utf-8"))
            check = run_sync(root, "--check")
            self.assertNotEqual(check.returncode, 0)
            self.assertIn("learning.md", check.stderr)
            self.assertEqual(copy.read_bytes(), before)
            build = run_sync(root)
            self.assertEqual(build.returncode, 0, build.stderr)
            for folder in skills.glob("*/SKILL.md"):
                exported = folder.parent / "references/learning.md"
                self.assertEqual(exported.read_text(encoding="utf-8"), changed)
            self.assertEqual(run_sync(root, "--check").returncode, 0)

    def test_standalone_packages(self):
        for entry in SKILLS.glob("*/SKILL.md"):
            folder = entry.parent
            with self.subTest(package=folder.name):
                self.assertEqual((folder / "LICENSE").read_bytes(), (ROOT / "LICENSE").read_bytes())
                self.assertIn("name: " + folder.name, entry.read_text(encoding="utf-8").splitlines())
                menu = (folder / "agents/openai.yaml").read_text(encoding="utf-8")
                self.assertIn("$" + folder.name + " ", menu)
                for guide in folder.rglob("*.md"):
                    text = guide.read_text(encoding="utf-8")
                    for link in re.findall(r"\]\(([^)]+)\)", text):
                        if link.startswith(("https://", "http://")):
                            continue
                        path, _, anchor = link.partition("#")
                        target = (guide.parent / path if path else guide).resolve()
                        self.assertTrue(target.is_relative_to(folder) and target.is_file(), (guide, link))
                        if anchor:
                            headings = re.findall(r"^#+ (.+)$", target.read_text(encoding="utf-8"), re.M)
                            slugs = {re.sub(r"[^\w -]", "", h.lower()).replace(" ", "-") for h in headings}
                            self.assertIn(anchor, slugs, (guide, link))


if __name__ == "__main__":
    unittest.main()
