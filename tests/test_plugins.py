"""Check the installed layout by following each marketplace entry."""

import json
from pathlib import Path
import re
import runpy
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / ".github"


class PluginTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        tmp = tempfile.TemporaryDirectory()
        cls.addClassCleanup(tmp.cleanup)
        cls.output = Path(tmp.name) / "plugin builds"
        cls.command = [sys.executable, ROOT / "scripts/build-plugins.py", "--output", cls.output]
        subprocess.run(cls.command, check=True)

    def test_marketplaces(self):
        skills = {p.parent.name for p in (SOURCE / "skills").glob("dreamers*/SKILL.md")}
        agents = {p.name.removesuffix(".agent.md") for p in (SOURCE / "agents").glob("*.agent.md")}
        for host, metadata, suffix in (
            ("claude", ".claude-plugin", ".md"),
            ("copilot", ".plugin", ".agent.md"),
            ("codex", ".agents/plugins", ".toml"),
        ):
            with self.subTest(host=host):
                root = self.output / host
                market = json.loads((root / metadata / "marketplace.json").read_text())
                entry, = market["plugins"]
                source = entry["source"]
                if host == "codex":
                    self.assertEqual(source["source"], "local")
                    source = source["path"]
                    metadata = ".codex-plugin"
                plugin = root / source
                manifest = json.loads((plugin / metadata / "plugin.json").read_text())
                self.assertEqual(entry["name"], manifest["name"])
                self.assertEqual(skills, {p.parent.name for p in plugin.glob("skills/*/SKILL.md")})
                self.assertEqual(agents, {p.name.removesuffix(suffix) for p in plugin.glob(f"agents/*{suffix}")})
                for folder in ("refs", "templates", "instructions"):
                    src = SOURCE / ("instructions" if folder == "instructions" else f"dreamers/{folder}")
                    for path in src.glob("*.md"):
                        self.assertTrue((plugin / "dreamers" / folder / path.name).is_file(), path)

    def test_claude_references(self):
        plugin = self.output / "claude/plugins/dreamers"
        docs = (plugin / "skills/dreamers-docs/SKILL.md").read_text()
        self.assertIn('Agent(subagent_type: "dreamers:echo")', docs)
        self.assertIn("</dreamers-kernel>", docs)
        review = (plugin / "skills/dreamers-review/SKILL.md").read_text()
        self.assertNotIn("`dreamers:probe`", review)
        rules = (plugin / "dreamers/instructions/dreamers.instructions.md").read_text()
        self.assertIn("`dreamers:probe`", rules)
        lite = (plugin / "skills/dreamers-lite/SKILL.md").read_text()
        self.assertIn("/dreamers:dreamers-review", lite)
        self.assertIn("${CLAUDE_PLUGIN_ROOT}/dreamers/instructions/", lite)
        self.assertNotIn(str(self.output), lite)

    def test_copilot_resources(self):
        plugin = self.output / "copilot/plugins/dreamers"
        for path in plugin.rglob("*.md"):
            body = path.read_text()
            self.assertNotIn("~/.copilot/dreamers/", body)
            self.assertNotIn(".github/dreamers/", body)
            if path.name == "SKILL.md" or path.name.endswith(".agent.md"):
                self.assertIn("dreamers/instructions/", body)
            for resource in re.findall(r"`((?:\.\./)+dreamers/[^`]+)`", body):
                self.assertTrue((path.parent / resource).exists(), (path, resource))

    def test_copilot_agents(self):
        plugin = self.output / "copilot/plugins/dreamers"
        docs = (plugin / "skills/dreamers-docs/SKILL.md").read_text()
        self.assertIn('task(agent_type: "dreamers:echo"', docs)
        rules = (plugin / "dreamers/instructions/dreamers.instructions.md").read_text()
        self.assertIn("`dreamers:vigil`", rules)
        for path in plugin.glob("agents/*.agent.md"):
            body = path.read_text()
            self.assertIn("## Included file: `../dreamers/instructions/dreamers.instructions.md`", body)
            self.assertLess(len(body), 30_000, path)
        vigil = (plugin / "agents/vigil.agent.md").read_text()
        self.assertIn("## Included file: `../dreamers/refs/reviewer-findings-format.md`", vigil)

    def test_check_reports_drift(self):
        script = runpy.run_path(str(ROOT / "scripts/build-plugins.py"))
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            script["publish"](root)
            self.assertEqual(script["drift"](root), [])
            (root / "plugins/dreamers/agents/vigil.agent.md").write_text("edited")
            (root / "plugins/dreamers/extra.md").write_text("extra")
            shutil.rmtree(root / "plugins/dreamers/.plugin")
            self.assertEqual(script["drift"](root), [
                "plugins/dreamers/.plugin/plugin.json",
                "plugins/dreamers/agents/vigil.agent.md",
                "plugins/dreamers/extra.md",
            ])

    def test_rebuild_preserves_existing_files(self):
        marker = self.output / "keep"
        marker.write_text("existing")
        result = subprocess.run(self.command, capture_output=True)
        self.assertNotEqual(result.returncode, 0)
        self.assertEqual(marker.read_text(), "existing")


if __name__ == "__main__":
    unittest.main()
