# Harness Support and Adapter Notes

The Double Diamond Agent is distributed as a portable Agent Skill. Specialist-agent definitions are harness-specific and are therefore kept in separate adapters.

| Harness | Portable skill location | Specialist definitions | Notes |
|---|---|---|---|
| GitHub Copilot (VS Code) | `.github/skills/double-diamond/` (native documented location); compatible shared installs may use `.agents/skills/double-diamond/` | `.github/agents/*.agent.md` | `gh skill install` chooses its supported host path. Copilot custom-agent fields and tool aliases vary by client/harness; the included adapters target VS Code Copilot and are named `dd-researcher`, `dd-solution-architect`, `dd-reviewer`, and `dd-implementer`. |
| Claude Code | `.claude/skills/double-diamond/` | `.claude/agents/*.md` | Or install the full plugin from the repository marketplace to receive skill and specialist agents in one package. |
| OpenAI Codex | `.agents/skills/double-diamond/` | `.codex/agents/*.toml` | Codex custom agents are project-scoped TOML files. They inherit the parent session's sandbox and approval settings. |

## Context sharing

Treat each delegated specialist as a new collaborator. Include a self-contained task, objective, problem framing, acceptance criteria, relevant constraints and decisions, file references, permitted actions, and required output. The orchestrator owns the canonical work brief and reconciles specialist findings.

A shared working tree is not shared conversational memory. Two agents may see the same source files but have different task context. Avoid simultaneous edits to the same files.

## Permission boundaries

The adapters provide role instructions and, where the harness supports it, narrower tool lists. These are not equivalent to a guaranteed filesystem sandbox in every harness:

- The Researcher and Reviewer are given shell access (`Bash` in Claude Code, `execute` in Copilot) so they can run tests and read-only commands. Their instructions forbid changing files or state; nothing enforces that.
- Claude Code supports tool allowlists and permission modes for subagents.
- Copilot tool availability follows the selected Copilot harness and active session configuration.
- Codex custom agents inherit the parent sandbox and approval configuration; agent instructions alone cannot enforce read-only access.

For meaningful write isolation, use the harness's permissions and separate worktrees or branches.

## Codex specifics

Codex project custom agents are stored as TOML files under `.codex/agents/`. Each definition needs `name`, `description`, and `developer_instructions`. Skills are inherited from the parent session unless disabled. This package deliberately leaves model selection unspecified so the custom agent inherits the active model configuration.

## Sources

- [VS Code Agent Skills reference](https://code.visualstudio.com/docs/agents/reference/agent-skills-reference)
- [VS Code custom agent file reference](https://code.visualstudio.com/docs/agents/reference/custom-agent-file-reference)
- [Claude Code subagents](https://code.claude.com/docs/en/sub-agents)
- [Claude Code plugins](https://code.claude.com/docs/en/plugins)
- [OpenAI Codex skills](https://developers.openai.com/codex/skills)
- [OpenAI Codex subagents](https://developers.openai.com/codex/subagents)
- [GitHub CLI skill install](https://cli.github.com/manual/gh_skill_install)
- [GitHub CLI skill publish](https://cli.github.com/manual/gh_skill_publish)
