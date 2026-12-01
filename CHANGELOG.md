# Changelog

## 0.2.0 — 2026-12-01

- Package the Double Diamond methodology as a portable Agent Skill discoverable by GitHub CLI.
- Add a Claude Code plugin manifest and marketplace catalogue.
- Add native specialist agents for Claude Code, GitHub Copilot, and OpenAI Codex.
- Add PowerShell and Bash installers for the skill and native agent adapters.
- Add local package validation and AI-assisted publication instructions.
- License under PolyForm Shield 1.0.0: free for any use that does not compete with this software; competing products need a commercial license. Ship the license inside the skill and plugin folders.
- Credit the Design Council's Double Diamond (CC BY 4.0).
- Generate all native specialist agents from the canonical role files with `scripts/build_agents.py`, with one shared report format.
- Let the Researcher and Reviewer run tests and read-only commands; they still must not change files or repository state.
- Mark each phase as divergent or convergent, and describe Deliver as testing solutions at small scale.
- Add a fallback for hosts where the native specialists are not installed.
- Narrow the skill description so it does not load for small, fully specified changes.
- Move the evaluation scenarios to `docs/` and record the results of running them.
- Preserve the one-orchestrator, optional-specialist architecture and explicit Shared Work Context contract.

## 0.1.0

- Initial Double Diamond software engineering workflow.
- Four phases: Discover, Define, Develop, Deliver.
- Quick, Standard, and Full effort levels.
- Phase playbook, work-brief template, and evaluation scenarios.
