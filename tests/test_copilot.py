"""Check the structure of the shared source that every package is built from."""

import json
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / ".github"
SKILLS = sorted((SOURCE / "skills").glob("*/SKILL.md"))
AGENTS = sorted((SOURCE / "agents").glob("*.agent.md"))


def header(path):
    block = re.match(r"---\n(.*?)\n---\n", path.read_text(encoding="utf-8"), re.S)
    return dict(re.findall(r"^([\w-]+): '?(.*?)'?$", block[1], re.M)) if block else {}


class SourceTests(unittest.TestCase):
    def test_frontmatter_names_match_files(self):
        for path in SKILLS + AGENTS:
            expected = path.parent.name if path.name == "SKILL.md" else path.name.removesuffix(".agent.md")
            self.assertEqual(expected, header(path).get("name"), path)
            self.assertTrue(header(path).get("description"), path)

    def test_catalog_matches_source(self):
        catalog = json.loads((SOURCE / "catalog.json").read_text(encoding="utf-8"))
        for item in catalog["items"]:
            path = ROOT / item["path"]
            self.assertEqual((item["slug"], item["description"]),
                             (header(path)["name"], header(path)["description"].replace("''", "'")))

    def test_references_resolve(self):
        commands = {p.parent.name for p in SKILLS}
        resources = {p.relative_to(SOURCE).as_posix() for p in (SOURCE / "dreamers").rglob("*.md")}
        used = set()
        for path in SOURCE.rglob("*.md"):
            text = path.read_text(encoding="utf-8")
            used |= set(re.findall(r"~/\.copilot/(dreamers/[\w/.-]+\.md)", text))
            named = set(re.findall(r"(?<![\w./-])/(dreamers(?:-[a-z]+)*)", text))
            self.assertLessEqual(named, commands, path)
        self.assertEqual(resources, used)

    def test_retired_files_are_gone(self):
        for name in (ROOT / "scripts/retired-files.txt").read_text(encoding="utf-8").splitlines():
            self.assertFalse((SOURCE / name).exists(), name)


if __name__ == "__main__":
    unittest.main()
