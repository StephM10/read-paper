"""Check what a user gets by copying only read-paper into a skills directory."""
from pathlib import Path
import re
import shutil
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / ".agents" / "skills"
PACKAGE = SKILLS / "read-paper"


def local_links(guide):
    for link in re.findall(r"\]\(([^)]+)\)", guide.read_text(encoding="utf-8")):
        if link.startswith(("https://", "http://")):
            continue
        name, _, anchor = link.partition("#")
        yield (guide.parent / name if name else guide).resolve(), anchor


class PackageTest(unittest.TestCase):
    def test_one_discoverable_skill(self):
        self.assertEqual(sorted(SKILLS.rglob("SKILL.md")), [PACKAGE / "SKILL.md"],
                         "Use ordinary Markdown for internal components.")
        entry = (PACKAGE / "SKILL.md").read_text(encoding="utf-8")
        self.assertIn("name: read-paper", entry.splitlines())
        self.assertIn("$read-paper ", (PACKAGE / "agents/openai.yaml").read_text(encoding="utf-8"))
        self.assertEqual((PACKAGE / "LICENSE").read_bytes(), (ROOT / "LICENSE").read_bytes())

    def test_bundled_routes(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp).resolve() / "read-paper"
            shutil.copytree(PACKAGE, root)
            entry = root / "SKILL.md"
            routes = {path for path, _ in local_links(entry)}
            for name in ("discovery", "overview", "close-reading", "artifacts"):
                component = root / "components" / (name + ".md")
                self.assertIn(component, routes, f"Missing route to {component.name}")
                self.assertTrue(component.is_file(), f"Missing bundled file {component.name}")
            close = root / "components/close-reading.md"
            steps = [path for path, _ in local_links(close)]
            required = [root / "references" / name for name in
                        ("introduction.md", "evidence.md", "synthesis.md")]
            self.assertEqual([p for p in steps if p in required], required,
                             "Check the full reading path from research design through synthesis.")
            self.assertIn(root / "references/learning.md", routes)
            self.assertIn(root / "references/authors.md", routes)
            self.assertTrue((root / "scripts/notes.py").is_file())
            for guide in root.rglob("*.md"):
                self.check_links(root, guide)

    def check_links(self, root, guide):
        for target, anchor in local_links(guide):
            self.assertTrue(target.is_relative_to(root) and target.exists(), (guide, target))
            if anchor:
                headings = re.findall(r"^#+ (.+)$", target.read_text(encoding="utf-8"), re.M)
                slugs = {re.sub(r"[^\w -]", "", h.lower()).replace(" ", "-") for h in headings}
                self.assertIn(anchor, slugs, (guide, target, anchor))

    def test_documentation_links(self):
        for guide in [*ROOT.glob("README*.md"), *ROOT.glob("docs/*.md"), *ROOT.glob("tests/*.md")]:
            self.check_links(ROOT, guide)


if __name__ == "__main__":
    unittest.main()
