#!/usr/bin/env python3
"""Run repository-level structural checks without external dependencies."""

from __future__ import annotations

import json
import re
import subprocess
import sys
import tomllib
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills" / "modes-of-thinking" / "SKILL.md"
REGISTRY = ROOT / "commands" / "registry.json"
EXPECTED_MODES = {
    "think",
    "deepthink",
    "council",
    "sweep",
    "reframe",
    "decide",
    "forecast",
    "redteam",
    "experiment",
    "debrief",
}


def fail(message: str) -> None:
    raise AssertionError(message)


def main() -> int:
    text = SKILL.read_text(encoding="utf-8")
    if "[TODO" in text:
        fail("SKILL.md still contains a TODO")
    if len(text.split()) >= 5000:
        fail("SKILL.md must stay below 5,000 words")
    if len(text.splitlines()) >= 500:
        fail("SKILL.md must stay below 500 lines")
    if not re.search(r"^name: modes-of-thinking$", text, re.MULTILINE):
        fail("Skill name is missing or invalid")
    description_match = re.search(r"^description: (.+)$", text, re.MULTILINE)
    if not description_match:
        fail("Skill description is missing")
    description_words = description_match.group(1).split()
    if len(description_words) > 40:
        fail(f"Skill description exceeds the 40-word discovery budget: {len(description_words)}")
    for mode in EXPECTED_MODES:
        if mode not in description_match.group(1):
            fail(f"Skill description is missing mode trigger: {mode}")

    data = json.loads(REGISTRY.read_text(encoding="utf-8"))
    registry_version = data.get("version")
    if not re.fullmatch(r"\d+\.\d+\.\d+", registry_version or ""):
        fail(f"Command registry has an invalid version: {registry_version}")
    modes = [item["name"] for item in data["commands"]]
    if len(modes) != len(set(modes)):
        fail("Command registry contains duplicate modes")
    if set(modes) != EXPECTED_MODES:
        fail(f"Command registry mismatch: {set(modes) ^ EXPECTED_MODES}")

    for mode in modes:
        claude_adapter = ROOT / "commands" / f"{mode}.md"
        gemini_adapter = ROOT / "commands" / f"{mode}.toml"
        claude_text = claude_adapter.read_text(encoding="utf-8")
        if f"`{mode}` mode" not in claude_text:
            fail(f"Claude adapter does not route {mode}")
        gemini_payload = tomllib.loads(gemini_adapter.read_text(encoding="utf-8"))
        gemini_prompt = gemini_payload.get("prompt", "")
        if f"`{mode}` mode" not in gemini_prompt:
            fail(f"Gemini adapter does not route {mode}")
        if mode == "council":
            for adapter_name, adapter_text in (
                ("Claude", claude_text),
                ("Gemini", gemini_prompt),
            ):
                if "choose 2, 3, or 4 agents" not in adapter_text:
                    fail(f"{adapter_name} council adapter does not require an agent count")
                if "reject any other count" not in adapter_text:
                    fail(f"{adapter_name} council adapter does not reject invalid counts")

    for required in (
        "ask the user how many agents to spawn",
        "2, 3, or 4",
        "main agent is the chair",
        "Do not permit nested delegation",
        "Never claim that subagents were spawned",
        "Save context on transport and repetition, not on reasoning quality",
        "Do not save tokens by hiding uncertainty",
    ):
        if required.lower() not in text.lower():
            fail(f"Council contract is missing: {required}")

    efficiency_reference = SKILL.parent / "references" / "efficiency-protocol.md"
    if not efficiency_reference.is_file():
        fail("Efficiency protocol reference is missing")
    efficiency_text = efficiency_reference.read_text(encoding="utf-8")
    for required in (
        "Retrieve progressively",
        "compact evidence ledger",
        "Make councils share evidence, not conclusions",
        "decision-based stopping rules",
    ):
        if required.lower() not in efficiency_text.lower():
            fail(f"Efficiency protocol is missing: {required}")

    versions = []
    for manifest in (
        ROOT / ".codex-plugin" / "plugin.json",
        ROOT / ".claude-plugin" / "plugin.json",
        ROOT / "gemini-extension.json",
    ):
        payload = json.loads(manifest.read_text(encoding="utf-8"))
        versions.append(payload.get("version"))
        if payload.get("name") != "modesofthinking":
            fail(f"Wrong package name in {manifest}")
    if versions != [registry_version, registry_version, registry_version]:
        fail(f"Version mismatch: {versions}")

    claude_marketplace = json.loads(
        (ROOT / ".claude-plugin" / "marketplace.json").read_text(encoding="utf-8")
    )
    marketplace_versions = [
        item.get("version")
        for item in claude_marketplace.get("plugins", [])
        if item.get("name") == "modesofthinking"
    ]
    if marketplace_versions != [registry_version]:
        fail(f"Claude marketplace version mismatch: {marketplace_versions}")

    result = subprocess.run(
        [sys.executable, str(ROOT / "scripts" / "generate_adapters.py"), "--check"],
        cwd=ROOT,
        check=False,
    )
    if result.returncode:
        return result.returncode

    print("Repository structure and contracts are valid.")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (AssertionError, json.JSONDecodeError) as error:
        print(f"Validation failed: {error}", file=sys.stderr)
        sys.exit(1)
