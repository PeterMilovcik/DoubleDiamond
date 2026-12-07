# Double Diamond Agent

**Version 0.3.0** · A portable Agent Skill for taking software work from an initial request to a validated implementation using the Double Diamond process.

The recommended architecture is one **Double Diamond Orchestrator** with optional, capability-based specialists. The skill works without subagents; specialists are included for Claude Code, GitHub Copilot, and OpenAI Codex.

## What it provides

- **Discover:** investigate the situation, user needs, evidence, constraints, and hypotheses.
- **Define:** agree on the problem, scope, desired outcomes, and testable acceptance criteria.
- **Develop:** explore credible solution alternatives, evaluate trade-offs, and test important assumptions.
- **Deliver:** implement incrementally, verify behaviour, evaluate outcomes, and feed learning back into earlier phases.

Around the four phases, version 0.3.0 adds:

- **Three gates** for Standard and Full work: Problem agreed, Solution chosen, Outcome checked. The agent stops at each and waits for your answer.
- **Sized decisions.** Each decision is rated by stakes and closeness, so you are asked about what matters (Check, Decide carefully), not about routine choices. Fact questions, which only you can answer, come without a guessed recommendation.
- **Options rated against your success criteria.** The criteria you agree in Define are the columns of the comparison in Develop, and every recommendation names its weakest point.
- **A validation contract.** The checks for each success criterion are agreed before building. The builder may not change them, and the Reviewer runs them.
- **Decision dependencies.** Each decision records what it was built on. When something changes, the decisions that rest on it are marked stale and re-checked.
- **A sharper work brief** with a machine-readable state block, verified facts kept apart from assumptions, and an append-only event log that shows where the time went, including time spent waiting for you.
- **Throwaway prototypes** in Develop, with made-up parts marked as assumed and your feedback treated as evidence.

The process is iterative, not a waterfall. The orchestrator owns the user's intent, current phase, canonical work brief, key decisions, delegation, synthesis, integration, and final verification.

## Repository layout

```text
DoubleDiamond/
├── .claude-plugin/
│   └── marketplace.json                 # Claude Code marketplace catalogue
├── plugins/
│   └── double-diamond/
│       ├── .claude-plugin/plugin.json   # Claude Code plugin manifest
│       ├── agents/                      # Claude Code specialist agents (generated)
│       └── skills/double-diamond/       # Canonical portable Agent Skill
│           ├── SKILL.md
│           ├── agents/                  # Canonical specialist role prompts (source of truth)
│           ├── references/              # Phase playbook, work brief, decisions, validation contract,
│           │                            #   event log, orchestration, handoff
│           └── LICENSE
├── adapters/
│   ├── github-copilot/agents/           # VS Code Copilot .agent.md files (generated)
│   └── codex/agents/                    # Codex custom-agent TOML files (generated)
├── scripts/
│   ├── install-agents.ps1               # Windows / PowerShell installer
│   ├── install-agents.sh                # Bash installer
│   ├── build_agents.py                  # Generates native agents from the role prompts
│   └── validate.py                      # Local package checks
├── docs/
│   ├── HARNESS_SUPPORT.md
│   ├── evaluation-scenarios.md          # Test scenarios and recorded results
│   └── research/                        # Background research for the roadmap
├── PUBLISHING.md
├── UPLOAD_AND_PUBLISH_WITH_AI.md        # Task brief for a coding agent
├── DESIGN.md
├── CHANGELOG.md
├── CONTRIBUTING.md
├── LICENSE                          # PolyForm Shield 1.0.0
└── COMMERCIAL-LICENSE.md            # How to obtain a paid commercial license
```

The skill is stored at `plugins/double-diamond/skills/double-diamond/SKILL.md`. This follows the GitHub CLI `gh skill publish` discovery convention for plugin-contained skills and keeps the Claude Code plugin self-contained.

## Quick install: skill only

The simplest route is GitHub CLI. `gh skill` is currently documented as a public-preview feature; install a current GitHub CLI version and inspect the skill before installing it.

```bash
# GitHub Copilot
gh skill install PeterMilovcik/DoubleDiamond double-diamond@v0.3.0 --agent github-copilot --scope project

# Claude Code (portable skill, not the full plugin)
gh skill install PeterMilovcik/DoubleDiamond double-diamond@v0.3.0 --agent claude-code --scope project

# OpenAI Codex
gh skill install PeterMilovcik/DoubleDiamond double-diamond@v0.3.0 --agent codex --scope project
```

Use `--scope user` instead of `--scope project` for a user-level installation shared across projects. The CLI chooses the target host's supported directory. VS Code Copilot documents `.github/skills/` as its native project location; compatible hosts including Copilot and Codex may also use the shared `.agents/skills/` location. Claude Code uses `.claude/skills/`.

Preview before installation:

```bash
gh skill preview PeterMilovcik/DoubleDiamond double-diamond
```

Update later:

```bash
gh skill update double-diamond
```

For exact flags and supported host identifiers, see the [GitHub CLI install manual](https://cli.github.com/manual/gh_skill_install).

## Install the full Claude Code plugin

The Claude Code plugin includes the skill and all four specialist agents. Register the repository as a marketplace, then install the plugin:

```text
/plugin marketplace add PeterMilovcik/DoubleDiamond
/plugin install double-diamond@double-diamond-marketplace
```

The plugin skill is namespaced by Claude Code. Invoke it as:

```text
/double-diamond:double-diamond
```

You can also ask Claude to use the Double Diamond workflow in natural language.

## Install specialist agents for Copilot or Codex

`gh skill install` installs the portable skill. It does not install these repository-specific specialist-agent adapters. To install both the skill and the three recommended specialists, clone/download this repository and run the matching installer from your target project directory.

### GitHub Copilot (VS Code)

```powershell
pwsh /path/to/DoubleDiamond/scripts/install-agents.ps1 -Harness github-copilot
```

### OpenAI Codex

```powershell
pwsh /path/to/DoubleDiamond/scripts/install-agents.ps1 -Harness codex
```

### Claude Code without the plugin marketplace

```powershell
pwsh /path/to/DoubleDiamond/scripts/install-agents.ps1 -Harness claude-code
```

Bash alternative:

```bash
/path/to/DoubleDiamond/scripts/install-agents.sh --harness codex
```

By default, the installer adds Researcher, Solution Architect, and Reviewer. The Implementer is optional:

```powershell
pwsh /path/to/DoubleDiamond/scripts/install-agents.ps1 -Harness codex -IncludeImplementer
```

Use `-Force` (PowerShell) or `--force` (Bash) to replace an existing Double Diamond skill directory and selected adapter files. The script does not delete unrelated agents or project files. Run it from the root of the project where the skill should be installed.

## How to use it

Example request:

```text
Use the double-diamond skill to build a capability that helps developers
understand why automated tests fail in our CI system.
```

For substantial tasks, select an effort level:

```text
Use the Double Diamond process to design a new authentication subsystem.
Use Full effort.
```

The skill chooses the lightest level that responsibly manages uncertainty and risk. It does not force four lengthy ceremonies for a small, well-understood change.

## Specialist architecture

| Specialist | Responsibility | Default role |
|---|---|---|
| `dd-researcher` | Independent repository, domain, and technology investigation | No edits; may run tests and read-only commands |
| `dd-solution-architect` | Alternative solutions, trade-offs, and design challenge | Read-only |
| `dd-reviewer` | Independent review against requirements and evidence | No edits; may run tests and read-only commands |
| `dd-implementer` | A bounded implementation slice with clear file ownership | Optional worker |

The orchestrator owns the authoritative Shared Work Context. Subagents receive explicit, self-contained handoff packets and return evidence-backed reports. Do not assume that parent conversation history, previously read files, or invoked skills are automatically shared across agents.

**Permission note:** The Researcher and Reviewer have shell access so they can reproduce behaviour, run tests, and inspect diffs. Their instructions forbid changing files or repository state, but that is an instruction, not an enforced sandbox. Role instructions and restricted tool lists reduce accidental misuse; they are not a universal security boundary. Codex custom agents inherit the parent session's sandbox and permissions; Copilot tool availability depends on the active harness. Use the host's permission controls and isolated worktrees when stronger enforcement is needed.

## Validate locally

From the repository root:

```bash
python scripts/validate.py
bash -n scripts/install-agents.sh
```

Additional native checks:

```bash
# GitHub CLI skill discovery / frontmatter validation
gh skill publish --dry-run

# Claude plugin + marketplace validation
claude plugin validate ./plugins/double-diamond --strict
claude plugin validate . --strict
```

`gh skill publish` is public preview and its behaviour may change. The local validator checks package structure, manifests, references, and Codex TOML files; native harness validation remains authoritative.

## Publishing

See [PUBLISHING.md](PUBLISHING.md) for the release workflow and [UPLOAD_AND_PUBLISH_WITH_AI.md](UPLOAD_AND_PUBLISH_WITH_AI.md) for a ready-to-give task brief for Claude Code, GitHub Copilot, Codex, or another coding agent.

## License

Copyright 2026 Peter Miľovčík. Licensed under the [PolyForm Shield License 1.0.0](LICENSE).

- **Free for any use that does not compete with this software**, including at work in a for-profit company. Software you build while using the skill is yours. When you share this repository or anything based on it, keep the `Required Notice:` lines from `LICENSE` and credit the author.
- **Competing products need a paid commercial license**, for example selling this skill or a modified version, or offering a product built from it as an alternative to it. See [COMMERCIAL-LICENSE.md](COMMERCIAL-LICENSE.md).

## Credit

The Double Diamond is the work of the [Design Council](https://www.designcouncil.org.uk/resources/the-double-diamond/) and is licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). This repository adapts it for agentic software engineering. It is not affiliated with or endorsed by the Design Council.

The decision triage, the rating of options on fixed criteria with a named weakest point, and the tracking of what each decision was built on follow ideas from the [grill-with-ui](https://github.com/jasonku09/grill-with-ui) skill (MIT). The text in this repository is its own.

## Roadmap

A local browser board that shows the diamond, a timeline of agent work and waiting time, and the decisions waiting for you is planned for 0.4.0. It will read the state block and event log that 0.3.0 defines. The reasoning is in [docs/research/software-factory-research.md](docs/research/software-factory-research.md); that report is background research, not a commitment.

## References

- [Design Council — The Double Diamond](https://www.designcouncil.org.uk/resources/the-double-diamond/)
- [Agent Skills specification](https://agentskills.io/specification)
- [GitHub CLI — `gh skill install`](https://cli.github.com/manual/gh_skill_install)
- [GitHub CLI — `gh skill publish`](https://cli.github.com/manual/gh_skill_publish)
- [VS Code — Agent Skills](https://code.visualstudio.com/docs/agent-customization/agent-skills)
- [VS Code — Custom agent file reference](https://code.visualstudio.com/docs/agents/reference/custom-agent-file-reference)
- [Claude Code — Plugins](https://code.claude.com/docs/en/plugins)
- [Claude Code — Create custom subagents](https://code.claude.com/docs/en/sub-agents)
- [OpenAI Codex — Skills](https://developers.openai.com/codex/skills)
- [OpenAI Codex — Subagents](https://developers.openai.com/codex/subagents)
