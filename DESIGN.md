# Design Rationale

## Objective

Create a reusable agentic software-engineering workflow that moves from an initial request to a validated implementation using the Design Council's Double Diamond. Keep the methodology portable while providing native specialist-agent adapters for the major coding harnesses.

## Core methodology

| Phase | Thinking mode | Primary responsibility | Main output |
|---|---|---|---|
| Discover | Diverge | Investigate the situation and test assumptions | Evidence and hypotheses |
| Define | Converge | Select and frame the problem | Problem frame and acceptance criteria |
| Develop | Diverge | Generate, compare, and test solutions | Recommendation and decision rationale |
| Deliver | Converge | Implement, verify, learn, and improve | Working change and validation evidence |

The phases are not assigned to separate agents. They are modes of reasoning owned by the orchestrator. Evidence may send the work back to any earlier phase.

## Architecture: one orchestrator with optional specialists

A single primary agent, the **Double Diamond Orchestrator**, owns:

- The developer conversation and user intent.
- Phase transitions and effort calibration.
- The canonical problem statement, scope, acceptance criteria, and decisions.
- The persistent Shared Work Context.
- Delegation, context preparation, synthesis, integration, and final verification.

Specialists are capability-based rather than phase-based:

- **Researcher:** focused investigation that does not edit files; it may run tests and read-only commands to reproduce behaviour.
- **Solution Architect:** independent solution alternatives and challenge.
- **Reviewer:** independent assessment against criteria; it may inspect the diff and rerun checks, but does not fix anything.
- **Implementer:** optional scoped implementation worker.

This avoids a handoff at every phase while retaining the benefits of context isolation, independent perspectives, and bounded execution. The default remains one agent for Quick tasks and tightly coupled work.

## Shared Work Context

Subagents generally operate in separate conversational contexts. A worker cannot be assumed to know the parent's reasoning, conversation history, previous file reads, invoked skills, auto-memory, or another worker's result. Some harnesses provide project instructions, Git state, or filesystem access automatically, but the exact behavior differs.

Therefore, context transfer is explicit:

1. The orchestrator maintains one canonical work brief.
2. Each specialist receives a self-contained assignment packet containing only the relevant context.
3. The specialist returns a structured report with evidence, uncertainty, and next actions.
4. The orchestrator validates important claims, reconciles disagreements, and updates the canonical brief.

The project filesystem may be shared while conversational memory is isolated. These are separate channels and must not be conflated.

## Single source for specialist instructions

The role files in the skill's `agents/` directory are the canonical specialist prompts. `scripts/build_agents.py` wraps each one in the frontmatter each harness expects, and `scripts/validate.py` fails when a generated adapter differs from its role file. Edit the role file, then regenerate; never edit a generated adapter by hand.

## Harness-specific packaging

The core skill follows the open Agent Skills format. The repository nests it at `plugins/double-diamond/skills/double-diamond/SKILL.md`, which also matches the GitHub CLI discovery convention for plugin-contained skills.

Harness adapters remain separate because custom-agent frontmatter, tool names, permission controls, and discovery paths differ:

| Harness | Skill directory in a project | Specialist-agent format | Distribution |
|---|---|---|---|
| Claude Code | `.claude/skills/double-diamond/` | `.md` subagent definitions | Native Claude Code plugin marketplace or local installer |
| GitHub Copilot (VS Code) | `.github/skills/double-diamond/` | `.agent.md` custom agents | GitHub CLI skill install plus adapter installer |
| OpenAI Codex | `.agents/skills/double-diamond/` | `.toml` custom agents in `.codex/agents/` | GitHub CLI skill install plus adapter installer |

The portable skill is the primary distribution unit. Native adapters add reusable specialist definitions; they are not required to use the methodology.

## Context and permissions differ by harness

- **Claude Code:** subagents use separate context windows unless a documented fork mode is intentionally used. Skill preloading can be configured explicitly. Tool allowlists, disallowed tools, and permission modes are available.
- **GitHub Copilot:** custom agents use their own agent context and receive delegated task context. Skill loading can be requested through the custom-agent `skills` field; the included specialists do not use it, because their role instructions and the handoff packet are sufficient and the full orchestrator skill would blur their role. Tool identifiers and runtime capabilities depend on the Copilot harness/client.
- **Codex:** custom agents are project-scoped TOML files in `.codex/agents/` or personal files in `~/.codex/agents/`. They inherit parent sandbox/approval permissions and project skills. An agent's text instructions are not a separate security sandbox.

Never rely on conversational memory as the handoff mechanism. Use the `handoff-contract.md` and the canonical work brief.

## Why optional implementation workers?

Implementation often reveals requirements and architectural facts that benefit from continuous context. The orchestrator should implement small or tightly coupled changes itself. A separate Implementer is useful when requirements and interfaces are stable, the slice is independently owned, and work can proceed without overlapping files. For parallel changes, use separate worktrees when the harness supports them and the added coordination cost is justified.

## What the skill is not

- Not a replacement for product ownership, user research, architecture review, security review, or engineering judgement.
- Not a requirement to use AI or a multi-agent architecture.
- Not a mandatory sequence of documents or agents.
- Not a guarantee that prompts alone enforce tool or file permissions.
- Not permission to take destructive, production, or externally visible actions.

## Release scope — 0.2.0

- Portable core Double Diamond skill and supporting references.
- Shared Work Context, orchestration policy, and specialist handoff contract.
- Claude Code plugin and marketplace manifest.
- Claude Code, GitHub Copilot, and OpenAI Codex specialist definitions.
- PowerShell and Bash installation scripts.
- Repository validation and AI-assisted publication instructions.

## Validation plan

Run the local package validator and available native harness validators. Then test the skill and each adapter using the scenarios in `docs/evaluation-scenarios.md`. Verify discovery, tool restrictions, delegation context, returned result quality, file ownership, and parent synthesis. Instructions alone do not guarantee compliance; actual agent tool calls and edited files must be inspected.
