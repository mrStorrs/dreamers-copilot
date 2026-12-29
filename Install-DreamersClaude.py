#!/usr/bin/env python3
"""Install Dreamers skills, agents and shared resources for Claude Code."""

import argparse
import os
from pathlib import Path
import re
import sys

SOURCE = Path(__file__).resolve().parent / ".github"


def translate(text, home):
    for old, new in (
        ("~/.copilot/copilot-instructions.md", str(home / "CLAUDE.md")),
        (".github/copilot-instructions.md", "CLAUDE.md"),
        ("~/.copilot/dreamers/", f"{home}/dreamers/"),
        (".github/dreamers/", f"{home}/dreamers/"),
        ("agent_type:", "subagent_type:"),
        ('task(subagent_type: "echo", mode: "sync")', 'Agent(subagent_type: "echo")'),
        ("task()", "Agent"),
        ('mode: "sync"', "run_in_background: false"),
        ("mode: sync", "run_in_background: false"),
        ("request_information", "AskUserQuestion"),
        ("manage_todo_list", "TaskCreate and TaskUpdate"),
    ):
        text = text.replace(old, new)
    return text


def package(home):
    for folder in ("skills", "agents", "dreamers/refs", "dreamers/templates", "instructions"):
        source = SOURCE / folder
        paths = source.glob("dreamers*/SKILL.md") if folder == "skills" else source.glob("*.md")
        for path in sorted(paths):
            target = path.relative_to(SOURCE)
            body = translate(path.read_text(encoding="utf-8-sig"), home)
            if folder == "agents":
                target = target.with_name(path.name.removesuffix(".agent.md") + ".md")
            elif folder == "instructions":
                target = Path("dreamers") / target
                body = re.sub(r"\A---\n.*?\n---\n", "", body, count=1, flags=re.S)
            if folder in ("skills", "agents"):
                header, body = body.split("\n---\n", 1)
                rules = home / "dreamers/instructions"
                body = (header + "\n---\n\nRead the Dreamers rules in "
                        + ", ".join(f"`{rules / p.name}`" for p in sorted((SOURCE / "instructions").glob("*.md")))
                        + " before proceeding.\n" + body)
            yield home / target, body


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--claude-home", type=Path,
                        default=Path(os.environ.get("CLAUDE_CONFIG_DIR") or "~/.claude"))
    parser.add_argument("--force", action="store_true", help="replace existing Dreamers files")
    args = parser.parse_args()
    home = args.claude_home.expanduser().resolve()
    written = skipped = 0
    for dest, body in package(home):
        if dest.is_symlink() or not dest.resolve().is_relative_to(home):
            raise ValueError(f"Unsafe install path: {dest}")
        dest.parent.mkdir(parents=True, exist_ok=True)
        try:
            with dest.open("w" if args.force else "x", encoding="utf-8") as output:
                output.write(body)
        except FileExistsError:
            skipped += 1
        else:
            written += 1
    print(f"Dreamers for Claude Code: {written} files installed, {skipped} skipped in {home}")


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError) as error:
        sys.exit(str(error))
