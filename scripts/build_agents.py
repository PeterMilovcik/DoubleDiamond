#!/usr/bin/env python3
"""Generate the native specialist-agent adapters from the canonical role files.

The role files in plugins/double-diamond/skills/double-diamond/agents/ are the single
source of truth for specialist instructions. This script wraps each one in the
frontmatter that Claude Code, GitHub Copilot, and Codex expect.

Usage:
    python scripts/build_agents.py           # rewrite the adapter files
    python scripts/build_agents.py --check   # fail if an adapter is out of date

Uses only the Python standard library.
"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ROLE_DIR = ROOT / "plugins/double-diamond/skills/double-diamond/agents"

# Tool lists are harness-specific. Researcher and Reviewer get a shell so they can run
# tests and read-only Git commands; their instructions forbid changing files or state.
ROLES = {
    "researcher": {
        "description": (
            "Specialist for independent repository, domain, and technology research. Delegate bounded "
            "investigations that benefit from focused context or produce large intermediate output. "
            "Does not edit files; may run tests and read-only commands."
        ),
        "claude_tools": "Read, Grep, Glob, Bash, WebSearch, WebFetch",
        "copilot_tools": ["read", "search", "execute", "web"],
    },
    "solution-architect": {
        "description": (
            "Read-only specialist that independently explores software solution alternatives, compares "
            "architecture trade-offs, and challenges a proposed direction."
        ),
        "claude_tools": "Read, Grep, Glob, WebSearch, WebFetch",
        "copilot_tools": ["read", "search", "web"],
    },
    "reviewer": {
        "description": (
            "Independent reviewer of proposed designs, code changes, tests, and delivery evidence against "
            "agreed acceptance criteria. Does not edit files; may run tests and read-only commands."
        ),
        "claude_tools": "Read, Grep, Glob, Bash",
        "copilot_tools": ["read", "search", "execute"],
    },
    "implementer": {
        "description": (
            "Optional implementation worker for a clearly specified, approved, independently owned software "
            "slice with explicit acceptance criteria and file boundaries."
        ),
        "claude_tools": "Read, Grep, Glob, Edit, Write, Bash",
        "copilot_tools": ["read", "search", "edit", "execute"],
    },
}


def role_body(role: str) -> str:
    """Return the role file without its H1 title line."""
    text = (ROLE_DIR / f"{role}.md").read_text(encoding="utf-8")
    lines = text.splitlines()
    if not lines or not lines[0].startswith("# "):
        raise SystemExit(f"{role}.md must start with an H1 title")
    return "\n".join(lines[1:]).strip() + "\n"


def render() -> dict[Path, str]:
    out: dict[Path, str] = {}
    for role, meta in ROLES.items():
        body = role_body(role)
        if "'''" in body:
            raise SystemExit(f"{role}.md must not contain ''' (breaks the Codex TOML string)")
        name = f"dd-{role}"
        out[ROOT / f"plugins/double-diamond/agents/{name}.md"] = (
            f"---\nname: {name}\ndescription: {meta['description']}\n"
            f"tools: {meta['claude_tools']}\n---\n\n{body}"
        )
        tools = ", ".join(f"'{t}'" for t in meta["copilot_tools"])
        out[ROOT / f"adapters/github-copilot/agents/{name}.agent.md"] = (
            f"---\nname: {name}\ndescription: {meta['description']}\n"
            f"tools: [{tools}]\nuser-invocable: false\n---\n\n{body}"
        )
        codex_name = name.replace("-", "_")
        out[ROOT / f"adapters/codex/agents/{codex_name}.toml"] = (
            f'name = "{codex_name}"\ndescription = "{meta["description"]}"\n'
            f"developer_instructions = '''\n{body}'''\n"
        )
    return out


def check() -> list[str]:
    """Return one message per adapter that differs from the generated content."""
    problems = []
    for path, expected in render().items():
        rel = path.relative_to(ROOT).as_posix()
        if not path.is_file():
            problems.append(f"{rel} is missing; run python scripts/build_agents.py")
        elif path.read_text(encoding="utf-8").replace("\r\n", "\n") != expected:
            problems.append(f"{rel} is out of date with its role file; run python scripts/build_agents.py")
    return problems


def main() -> int:
    if "--check" in sys.argv[1:]:
        problems = check()
        for problem in problems:
            print(problem, file=sys.stderr)
        return 1 if problems else 0
    for path, content in render().items():
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8", newline="\n")
        print(f"wrote {path.relative_to(ROOT).as_posix()}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
