# Changelog

## 0.3.0 — 2026-12-07

- Add three named gates for Standard and Full work: Problem agreed, Solution chosen, and Outcome checked. The agent waits for an explicit answer at each.
- Size every decision by stakes and closeness into Routine, Your call, Check, or Decide carefully, and tell the user the level when asking.
- Separate fact questions (no recommendation, no guessed options) from decision questions.
- Use the Define success criteria, with IDs, as the columns of the Develop comparison. Rate options good, mixed, poor, or unknown, and name the weakest point of every recommendation.
- Add the validation contract: checks for each success criterion, approved before building, off limits to the Implementer, and run by the Reviewer, who also confirms the checks were not changed.
- Record what each decision was built on. When a fact, assumption, criterion, or decision changes, mark dependent decisions stale and re-check them.
- Rework the work brief: machine-readable state block, terms, verified facts apart from assumptions, locked decisions, routine choices, and deferred decisions with a reopen trigger.
- Add an append-only event log (`events.jsonl`) of steps, questions, answers, gates, and phase changes with real timestamps.
- Add rules for throwaway prototypes in Develop: kept apart from production code, made-up parts marked as assumed, feedback treated as evidence.
- Update the four specialist roles and the handoff contract for the above, and regenerate the native agents.
- Add `references/decision-protocol.md`, `references/validation-contract.md`, and `references/event-log.md`.
- Add evaluation scenarios 10 to 13 and record the 0.3.0 results.
- Publish the background research for the roadmap in `docs/research/`.
- Credit the grill-with-ui skill (MIT) for the ideas behind the decision triage, option ratings, and decision dependencies.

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
