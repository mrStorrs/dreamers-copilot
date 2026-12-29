#!/usr/bin/env python3
"""Build independent local marketplaces for Copilot CLI, Claude Code and Codex."""

import argparse
import json
from pathlib import Path, PurePosixPath
import re
import runpy

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / ".github"
AUTHOR = {"name": "CJ Storrs"}
DESCRIPTION = "Dreamers planning, implementation, review, documentation and PR workflows."


def copilot_files():
    for folder in ("skills", "agents", "dreamers", "instructions"):
        paths = (SOURCE / folder).glob("dreamers*/SKILL.md" if folder == "skills" else "**/*.md")
        for path in paths:
            target = path.relative_to(SOURCE)
            body = path.read_text(encoding="utf-8-sig")
            if folder == "instructions":
                target = Path("dreamers") / target
            resources = "../" * (len(target.parts) - 1) + "dreamers/"
            if folder in ("skills", "agents"):
                header, body = body.split("\n---\n", 1)
                body = (f"{header}\n---\n\nResolve Dreamers resource paths relative to this "
                        f"file's directory. Read all rules in `{resources}instructions/` before proceeding.\n" + body)
            for prefix in ("~/.copilot/dreamers/", ".github/dreamers/"):
                body = body.replace(prefix, resources)
            yield target, body


def claude_files():
    package = runpy.run_path(str(ROOT / "Install-DreamersClaude.py"))["package"]
    home = PurePosixPath("${CLAUDE_PLUGIN_ROOT}")
    for path, body in package(home):
        body = body.replace(str(home / "CLAUDE.md"), "~/.claude/CLAUDE.md")
        body = body.replace("Copilot CLI", "Claude Code")
        body = re.sub(r"(?<![\w.<])/dreamers(?=[-\s`]|$)", "/dreamers:dreamers", body)
        for role in ("echo", "vigil", "sentinel", "probe", "hone"):
            body = body.replace(f'subagent_type: "{role}"', f'subagent_type: "dreamers:{role}"')
            if path.name == "dreamers.instructions.md":
                body = body.replace(f"`{role}`", f"`dreamers:{role}`")
        yield path.relative_to(home), body


def write_text(path, body):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(body, encoding="utf-8")


def write_json(path, data):
    write_text(path, json.dumps(data, indent=2) + "\n")


def build(output):
    output.mkdir(parents=True, exist_ok=False)
    for host, metadata, files in (
        ("copilot", ".plugin", copilot_files()),
        ("claude", ".claude-plugin", claude_files()),
    ):
        root = output / host
        plugin = root / "plugins/dreamers"
        manifest = {"name": "dreamers", "version": "0.1.0", "description": DESCRIPTION, "author": AUTHOR}
        write_json(plugin / metadata / "plugin.json", manifest)
        write_json(root / metadata / "marketplace.json", {
            "name": "dreamers-local", "owner": AUTHOR, "description": DESCRIPTION,
            "plugins": [{**manifest, "source": "./plugins/dreamers"}],
        })
        for path, body in files:
            write_text(plugin / path, body)

    codex = runpy.run_path(str(ROOT / "scripts/build-codex.py"))["package"]()
    name = json.loads(codex[".codex-plugin/plugin.json"])["name"]
    for path, body in codex.items():
        write_text(output / "codex/plugins" / name / path, body)
    write_json(output / "codex/.agents/plugins/marketplace.json", {
        "name": "dreamers-local",
        "plugins": [{
            "name": name, "source": {"source": "local", "path": f"./plugins/{name}"},
            "policy": {"installation": "AVAILABLE", "authentication": "ON_INSTALL"},
            "category": "Productivity",
        }],
    })


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True, help="new directory for the three marketplaces")
    args = parser.parse_args()
    if args.output.exists():
        parser.error("Choose a new output directory to avoid overwriting existing packages.")
    build(args.output)
