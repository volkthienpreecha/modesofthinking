#!/usr/bin/env python3
"""Generate platform command adapters and the Codex marketplace package."""

from __future__ import annotations

import argparse
import filecmp
import json
import shutil
import sys
import tempfile
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
REGISTRY = ROOT / "commands" / "registry.json"


def claude_command(name: str, description: str, hint: str) -> str:
    council_guard = (
        " Before doing any council work, ask the user to choose 2, 3, or 4 agents "
        "when `agents=N` is missing; reject any other count."
        if name == "council"
        else ""
    )
    return (
        "---\n"
        f"description: {description}\n"
        f'argument-hint: "{hint}"\n'
        "---\n\n"
        f"Use the `modes-of-thinking` skill in `{name}` mode. Follow that mode's "
        "workflow and output contract exactly. Treat the text below as the user's "
        f"request.{council_guard}\n\n$ARGUMENTS\n"
    )


def gemini_command(name: str, description: str) -> str:
    safe_description = description.replace('"', '\\"')
    council_guard = (
        " Before doing any council work, ask the user to choose 2, 3, or 4 agents "
        "when `agents=N` is missing; reject any other count."
        if name == "council"
        else ""
    )
    return (
        f'description = "{safe_description}"\n'
        'prompt = """\n'
        f"Activate the `modes-of-thinking` skill and run its `{name}` mode. "
        f"Follow that mode's workflow and output contract exactly.{council_guard}\n\n"
        "User request:\n{{args}}\n"
        '"""\n'
    )


def build(destination: Path) -> None:
    data = json.loads(REGISTRY.read_text(encoding="utf-8"))
    commands_dir = destination / "commands"
    commands_dir.mkdir(parents=True, exist_ok=True)

    for command in data["commands"]:
        name = command["name"]
        (commands_dir / f"{name}.md").write_text(
            claude_command(name, command["description"], command["argument_hint"]),
            encoding="utf-8",
            newline="\n",
        )
        (commands_dir / f"{name}.toml").write_text(
            gemini_command(name, command["description"]),
            encoding="utf-8",
            newline="\n",
        )

    plugin_dir = destination / "plugins" / "modesofthinking"
    (plugin_dir / ".codex-plugin").mkdir(parents=True, exist_ok=True)
    shutil.copy2(ROOT / ".codex-plugin" / "plugin.json", plugin_dir / ".codex-plugin" / "plugin.json")
    shutil.copytree(ROOT / "skills", plugin_dir / "skills", dirs_exist_ok=True)


def compare_trees(expected: Path, actual: Path) -> list[str]:
    differences: list[str] = []
    comparison = filecmp.dircmp(expected, actual)
    differences.extend(f"missing: {item}" for item in comparison.left_only)
    differences.extend(f"unexpected: {item}" for item in comparison.right_only)
    differences.extend(f"changed: {item}" for item in comparison.diff_files)
    for name, child in comparison.subdirs.items():
        differences.extend(f"{name}/{item}" for item in compare_trees(child.left, child.right))
    return differences


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true", help="Fail if generated files are stale")
    args = parser.parse_args()

    if args.check:
        with tempfile.TemporaryDirectory(prefix="modesofthinking-") as temp:
            expected = Path(temp)
            build(expected)
            differences = compare_trees(expected / "commands", ROOT / "commands")
            differences = [item for item in differences if item != "unexpected: registry.json"]
            differences += [
                f"plugins/modesofthinking/{item}"
                for item in compare_trees(
                    expected / "plugins" / "modesofthinking",
                    ROOT / "plugins" / "modesofthinking",
                )
            ]
            if differences:
                print("Generated files are stale:")
                print("\n".join(f"- {item}" for item in differences))
                return 1
            print("Generated adapters and Codex package are current.")
            return 0

    for pattern in ("*.md", "*.toml"):
        for path in (ROOT / "commands").glob(pattern):
            path.unlink()
    plugin_dir = ROOT / "plugins" / "modesofthinking"
    if plugin_dir.exists():
        shutil.rmtree(plugin_dir)
    build(ROOT)
    print("Generated 10 Claude commands, 10 Gemini commands, and the Codex package.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
