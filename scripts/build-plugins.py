#!/usr/bin/env python3
"""Build local marketplaces for Copilot CLI, Claude Code and Codex, and the committed Copilot plugin folder."""

import argparse
import json
from pathlib import Path, PurePosixPath
import re
import runpy
import shutil

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / ".github"
AUTHOR = {"name": "CJ Storrs"}
DESCRIPTION = "Dreamers planning, implementation, review, documentation and PR workflows."
ROLES = ("echo", "vigil", "sentinel", "probe", "hone")
# Raise when publishing changed content so installed copies can see an update.
MANIFEST = {"name": "dreamers", "version": "0.1.0", "description": DESCRIPTION, "author": AUTHOR}
PUBLISHED_PLUGIN = Path("plugins/dreamers")


def copilot_files():
    files = {}
    for folder in ("skills", "agents", "dreamers", "instructions"):
        paths = (SOURCE / folder).glob("dreamers*/SKILL.md" if folder == "skills" else "**/*.md")
        for path in sorted(paths):
            target = path.relative_to(SOURCE)
            body = path.read_text(encoding="utf-8-sig")
            if folder == "instructions":
                target = Path("dreamers") / target
            resources = "../" * (len(target.parts) - 1) + "dreamers/"
            if folder in ("skills", "agents"):
                header, body = body.split("\n---\n", 1)
                note = (f"Resolve Dreamers resource paths relative to this file's directory. "
                        f"Read all rules in `{resources}instructions/` before proceeding.")
                if folder == "agents":
                    note = (f"The rules in `{resources}instructions/` and the Dreamers files named below "
                            "are included at the end of these instructions. Follow those rules.")
                body = f"{header}\n---\n\n{note}\n" + body
            for prefix in ("~/.copilot/dreamers/", ".github/dreamers/"):
                body = body.replace(prefix, resources)
            # Copilot only accepts the plugin-qualified name for a plugin agent.
            for role in ROLES:
                body = body.replace(f'agent_type: "{role}"', f'agent_type: "dreamers:{role}"')
                if path.name == "dreamers.instructions.md":
                    body = body.replace(f"`{role}`", f"`dreamers:{role}`")
            files[target] = body

    rules = [path for path in files if path.parts[:2] == ("dreamers", "instructions")]
    for target, body in files.items():
        if target.parts[0] == "agents":
            # Agents are not told where they were loaded from, so they cannot open bundled files.
            named = [Path(name) for name in re.findall(r"\.\./(dreamers/[\w./-]+\.md)", body)]
            for path in dict.fromkeys(rules + named):
                included = files[path].replace("../../dreamers/", "../dreamers/")
                body += f"\n## Included file: `../{path.as_posix()}`\n\n{included}"
        yield target, body


def published_files():
    """The plugin folder that marketplaces install from this repository by commit."""
    yield PUBLISHED_PLUGIN / ".plugin/plugin.json", json.dumps(MANIFEST, indent=2) + "\n"
    for path, body in copilot_files():
        yield PUBLISHED_PLUGIN / path, body


def publish(root):
    shutil.rmtree(root / PUBLISHED_PLUGIN, ignore_errors=True)
    for path, body in published_files():
        write_text(root / path, body)


def drift(root):
    """Return committed files that are missing, stale or no longer generated."""
    expected = dict(published_files())
    present = {path.relative_to(root) for path in (root / PUBLISHED_PLUGIN).rglob("*") if path.is_file()}
    stale = {path for path, body in expected.items()
             if not (root / path).is_file() or (root / path).read_text(encoding="utf-8") != body}
    return sorted(path.as_posix() for path in stale | (present - expected.keys()))


def claude_files():
    package = runpy.run_path(str(ROOT / "Install-DreamersClaude.py"))["package"]
    home = PurePosixPath("${CLAUDE_PLUGIN_ROOT}")
    for path, body in package(home):
        body = body.replace(str(home / "CLAUDE.md"), "~/.claude/CLAUDE.md")
        body = body.replace("Copilot CLI", "Claude Code")
        body = re.sub(r"(?<![\w.<])/dreamers(?=[-\s`]|$)", "/dreamers:dreamers", body)
        for role in ROLES:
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
        write_json(plugin / metadata / "plugin.json", MANIFEST)
        write_json(root / metadata / "marketplace.json", {
            "name": "dreamers-local", "owner": AUTHOR, "description": DESCRIPTION,
            "plugins": [{**MANIFEST, "source": "./plugins/dreamers"}],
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
    action = parser.add_mutually_exclusive_group(required=True)
    action.add_argument("--output", type=Path, help="new directory for the three marketplaces")
    action.add_argument("--publish", action="store_true", help="rewrite the committed Copilot plugin folder")
    action.add_argument("--check", action="store_true", help="fail if the committed Copilot plugin folder is out of date")
    args = parser.parse_args()
    if args.publish:
        publish(ROOT)
    elif args.check:
        if changed := drift(ROOT):
            parser.exit(1, "Out of date; run scripts/build-plugins.py --publish:\n" + "\n".join(changed) + "\n")
    else:
        if args.output.exists():
            parser.error("Choose a new output directory to avoid overwriting existing packages.")
        build(args.output)
