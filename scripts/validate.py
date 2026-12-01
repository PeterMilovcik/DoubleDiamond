#!/usr/bin/env python3
"""Lightweight repository checks; uses only the Python standard library."""

from __future__ import annotations

import json
import re
import sys
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_agents  # noqa: E402 - local module next to this script

errors: list[str] = []


def require(condition: bool, message: str) -> None:
    if not condition:
        errors.append(message)


def read_json(path: Path) -> dict:
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except Exception as exc:  # noqa: BLE001 - validation should report malformed files
        errors.append(f"Invalid JSON in {path.relative_to(ROOT)}: {exc}")
        return {}


# The skill's metadata.version is the single source for the release version.
version = None
skill_dir = ROOT / "plugins/double-diamond/skills/double-diamond"
skill_file = skill_dir / "SKILL.md"
require(skill_file.is_file(), "Missing plugins/double-diamond/skills/double-diamond/SKILL.md")
if skill_file.is_file():
    skill_text = skill_file.read_text(encoding="utf-8").replace("\r\n", "\n")
    require(skill_text.startswith("---\n"), "SKILL.md must start with YAML frontmatter")
    match = re.match(r"^---\n(.*?)\n---\n", skill_text, re.DOTALL)
    require(match is not None, "SKILL.md has no closed YAML frontmatter block")
    if match:
        frontmatter = match.group(1)
        name = re.search(r"^name:\s*['\"]?([^'\"\n]+)", frontmatter, re.MULTILINE)
        description = re.search(r"^description:\s*(.+)$", frontmatter, re.MULTILINE)
        require(name is not None and name.group(1).strip() == "double-diamond", "SKILL.md name must be 'double-diamond'")
        require(description is not None and 10 < len(description.group(1).strip()) <= 1024,
                "SKILL.md needs a description of at most 1024 characters")
        require(re.search(r"^license:\s*\S", frontmatter, re.MULTILINE) is not None, "SKILL.md needs a license field")
        found = re.search(r"^\s+version:\s*['\"](\d+\.\d+\.\d+)['\"]\s*$", frontmatter, re.MULTILINE)
        require(found is not None, "SKILL.md metadata.version must be a quoted x.y.z version")
        version = found.group(1) if found else None
    require(len(skill_text.splitlines()) <= 500, "SKILL.md should stay under 500 lines; move detail to references/")
    # Every file the skill text mentions must ship inside the skill directory.
    mentioned = set(re.findall(r"`((?:references|agents)/[\w.-]+\.md)`", skill_text))
    require(bool(mentioned), "SKILL.md mentions no reference files; the reference check found nothing to verify")
    for rel in sorted(mentioned):
        require((skill_dir / rel).is_file(), f"SKILL.md mentions a missing file: {rel}")
    for ref in sorted((skill_dir / "references").glob("*.md")):
        for rel in re.findall(r"`((?:references|agents)/[\w.-]+\.md|[\w-]+\.md)`", ref.read_text(encoding="utf-8")):
            candidates = [skill_dir / rel, skill_dir / "references" / rel]
            require(any(c.is_file() for c in candidates) or rel in {"AGENTS.md", "CLAUDE.md", "work-brief.md"},
                    f"{ref.name} mentions a missing file: {rel}")

# Validate Claude plugin and marketplace manifests against the skill version.
plugin = read_json(ROOT / "plugins/double-diamond/.claude-plugin/plugin.json")
marketplace = read_json(ROOT / ".claude-plugin/marketplace.json")
require(plugin.get("name") == "double-diamond", "Claude plugin name must be double-diamond")
require(marketplace.get("name") == "double-diamond-marketplace", "Unexpected Claude marketplace name")
entries = [p for p in marketplace.get("plugins", [])
           if p.get("name") == "double-diamond" and p.get("source") == "./plugins/double-diamond"]
require(bool(entries), "Marketplace must point to ./plugins/double-diamond")
if version:
    require(plugin.get("version") == version, f"Claude plugin version must be {version}")
    require(all(p.get("version") == version for p in entries), f"Marketplace plugin version must be {version}")
    changelog = (ROOT / "CHANGELOG.md").read_text(encoding="utf-8") if (ROOT / "CHANGELOG.md").is_file() else ""
    require(f"## {version}" in changelog, f"CHANGELOG.md needs an entry for {version}")

# The license must travel with the skill and the plugin, not only with the repository.
license_file = ROOT / "LICENSE"
if license_file.is_file():
    license_text = license_file.read_text(encoding="utf-8").replace("\r\n", "\n")
    require("Required Notice:" in license_text, "LICENSE must contain the Required Notice lines")
    for copy in (ROOT / "plugins/double-diamond/LICENSE", skill_dir / "LICENSE"):
        require(copy.is_file() and copy.read_text(encoding="utf-8").replace("\r\n", "\n") == license_text,
                f"{copy.relative_to(ROOT).as_posix()} must be an identical copy of LICENSE")

# Native agents must match what build_agents.py generates from the role files.
errors.extend(build_agents.check())

# Validate Codex TOML custom-agent definitions.
codex_agents = sorted((ROOT / "adapters/codex/agents").glob("*.toml"))
for path in codex_agents:
    try:
        data = tomllib.loads(path.read_text(encoding="utf-8"))
        for field in ("name", "description", "developer_instructions"):
            require(isinstance(data.get(field), str) and data[field].strip(),
                    f"{path.relative_to(ROOT)} is missing required string '{field}'")
    except Exception as exc:  # noqa: BLE001
        errors.append(f"Invalid TOML in {path.relative_to(ROOT)}: {exc}")

# Validate presence of native agent adapters for each harness.
expected = {
    "Claude Code": (ROOT / "plugins/double-diamond/agents", "*.md", 4),
    "GitHub Copilot": (ROOT / "adapters/github-copilot/agents", "*.agent.md", 4),
    "Codex": (ROOT / "adapters/codex/agents", "*.toml", 4),
}
for harness, (directory, pattern, count) in expected.items():
    actual = list(directory.glob(pattern)) if directory.exists() else []
    require(len(actual) == count, f"{harness}: expected {count} agent definitions, found {len(actual)}")

# Ensure the installer scripts and release instructions exist.
for rel in (
    "scripts/install-agents.ps1",
    "scripts/install-agents.sh",
    "scripts/build_agents.py",
    "scripts/validate.py",
    "PUBLISHING.md",
    "README.md",
    "LICENSE",
    "COMMERCIAL-LICENSE.md",
):
    require((ROOT / rel).is_file(), f"Missing required repository file: {rel}")

if errors:
    print("Repository validation failed:", file=sys.stderr)
    for error in errors:
        print(f" - {error}", file=sys.stderr)
    raise SystemExit(1)

print(f"Repository validation passed for version {version}.")
print(" - Skill metadata is valid and every file the skill mentions exists.")
print(" - Plugin manifest, marketplace entry, and changelog match the skill version.")
print(" - LICENSE copies inside the plugin and skill folders are identical to the root LICENSE.")
print(" - Native agents match the canonical role files; Codex definitions are valid TOML.")
print(" - Publishing, installation, and license files are present.")
