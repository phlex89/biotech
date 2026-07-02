#!/usr/bin/env python3
"""Validate the biotech skill repository structure.

The script intentionally uses only the Python standard library so a fresh clone
can run it before any project-specific dependencies are installed.
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
FRONTMATTER_RE = re.compile(r"^---\n(.*?)\n---\n", re.DOTALL)


def parse_frontmatter(path: Path) -> dict[str, str]:
    text = path.read_text(encoding="utf-8")
    match = FRONTMATTER_RE.match(text)
    if not match:
        raise ValueError(f"{path}: missing YAML frontmatter")

    data: dict[str, str] = {}
    for line in match.group(1).splitlines():
        if not line.strip() or line.strip().startswith("#"):
            continue
        if ":" not in line:
            raise ValueError(f"{path}: invalid frontmatter line: {line}")
        key, value = line.split(":", 1)
        data[key.strip()] = value.strip().strip('"').strip("'")
    return data


def fail(message: str, errors: list[str]) -> None:
    errors.append(message)


def main() -> int:
    errors: list[str] = []

    if not (ROOT / "AGENTS.md").is_file():
        fail("AGENTS.md is missing", errors)

    manifest_path = ROOT / "skills" / "manifest.json"
    if not manifest_path.is_file():
        fail("skills/manifest.json is missing", errors)
        manifest = {"skills": []}
    else:
        try:
            manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            fail(f"skills/manifest.json is invalid JSON: {exc}", errors)
            manifest = {"skills": []}

    manifest_names = {
        entry.get("name")
        for entry in manifest.get("skills", [])
        if isinstance(entry, dict)
    }

    skill_dirs = sorted(
        path for path in (ROOT / "skills").glob("*") if (path / "SKILL.md").is_file()
    )
    if not skill_dirs:
        fail("no installable skills found under skills/*/SKILL.md", errors)

    for skill_dir in skill_dirs:
        skill_md = skill_dir / "SKILL.md"
        name = skill_dir.name
        try:
            frontmatter = parse_frontmatter(skill_md)
        except ValueError as exc:
            fail(str(exc), errors)
            continue

        fm_name = frontmatter.get("name")
        description = frontmatter.get("description")
        if fm_name != name:
            fail(f"{skill_md}: frontmatter name '{fm_name}' must match folder '{name}'", errors)
        if not description:
            fail(f"{skill_md}: description is required", errors)
        elif len(description) < 80:
            fail(f"{skill_md}: description should be trigger-friendly and specific", errors)
        if name not in manifest_names:
            fail(f"{skill_md}: missing from skills/manifest.json", errors)

    for entry in manifest.get("skills", []):
        if not isinstance(entry, dict):
            fail("skills/manifest.json: every skill entry must be an object", errors)
            continue
        name = entry.get("name")
        rel_path = entry.get("path")
        if not name or not rel_path:
            fail("skills/manifest.json: every skill needs name and path", errors)
            continue
        if not (ROOT / rel_path / "SKILL.md").is_file():
            fail(f"manifest entry '{name}' points to missing skill path: {rel_path}", errors)
        for agent_path in entry.get("primary_agents", []):
            if not (ROOT / agent_path).is_file():
                fail(f"manifest entry '{name}' points to missing agent: {agent_path}", errors)
        for script_path in entry.get("recommended_scripts", []):
            if not (ROOT / script_path).is_file():
                fail(f"manifest entry '{name}' points to missing script: {script_path}", errors)

    if errors:
        print("Validation failed:")
        for error in errors:
            print(f"- {error}")
        return 1

    print(f"Validation passed: {len(skill_dirs)} skills found.")
    return 0


if __name__ == "__main__":
    sys.exit(main())

