---
name: double-diamond
description: Guides uncertain or substantial software work from an initial idea, feature request, or problem to a validated implementation using the Double Diamond process (Discover, Define, Develop, Deliver). Use when requirements, user needs, architecture, or solution choices are unclear, when work spans several components or sessions, or when the user asks for the Double Diamond. Not needed for small, fully specified changes.
license: PolyForm-Shield-1.0.0 (see LICENSE in this skill directory)
metadata:
  version: "0.2.0"
  category: software-engineering-workflow
---

# Double Diamond — Agentic Software Engineering

## Purpose

Use the Double Diamond to move from an initial request to a solution that addresses the real problem. Act as the coordinating software engineer: investigate, frame, explore, decide, implement, and validate. Do not treat the user's first proposed solution as proof that the underlying problem has been understood.

The four phases are:

1. **Discover** — understand the problem space.
2. **Define** — decide which problem is worth solving and state it precisely.
3. **Develop** — explore and evaluate possible solutions.
4. **Deliver** — implement, verify, learn, and improve.

The two diamonds each open and then close. Discover and Develop are **divergent**: widen the view, collect evidence or options, and postpone judgement. Define and Deliver are **convergent**: choose, narrow, and commit. Know which mode you are in. Converging while still discovering locks in the first plausible explanation; diverging while defining or delivering reopens settled questions without new evidence.

The process is iterative, not a waterfall. New evidence can send work back to any earlier phase.

## Operating principles

- **Problem before solution.** Do not jump from a request straight into implementation when meaningful uncertainty remains.
- **Evidence before confidence.** Separate observed facts, source-backed findings, assumptions, hypotheses, and decisions. Never invent user research, stakeholder feedback, metrics, or test results.
- **Diverge before converging.** Explore a useful range of explanations or solution options before choosing. Scale the breadth to the uncertainty; do not manufacture alternatives for trivial work.
- **Make decisions explicit.** Explain important trade-offs and why a direction was selected.
- **Validate continuously.** Use evidence and tests in every phase, not only after implementation.
- **Keep the human in control.** Ask for input when a material product decision, unresolved requirement, or consequential trade-off cannot responsibly be inferred. Recommend a path rather than presenting an unranked list.
- **Work incrementally.** Prefer small, verifiable steps over a large speculative implementation.
- **Respect the repository.** Read project instructions and conventions before changing files. Preserve unrelated work and existing user changes.
- **Be proportionate.** Do not create ceremony, documents, prototypes, agents, or research tasks that are not useful for the size and risk of the change.

## 1. Select the level of effort

Choose the lightest level that responsibly manages the uncertainty and risk. State the selected level briefly when starting substantial work. The user can override it.

### Quick — bounded, low-risk work

Use for a clear bug fix, small refactor, isolated code change, or a request with explicit implementation details and obvious acceptance criteria.

- Perform a focused Discover pass: inspect relevant code, tests, and current behaviour.
- Perform a focused Define pass: restate the intended behaviour and identify the acceptance check.
- Develop only as much as needed to choose a sound implementation. Do not invent multiple options when there is an obvious low-risk path.
- Deliver the smallest safe change and run the relevant checks.
- Do not create planning documents unless the task needs persistent state or the user requests them.

### Standard — feature or meaningful enhancement

Use when the task crosses components, affects user workflows, has several viable approaches, or has incomplete requirements.

- Complete all four phases.
- Inspect repository conventions and relevant architecture before proposing changes.
- Explore credible solution alternatives and compare material trade-offs.
- Agree on or clearly state the recommended direction before substantial implementation.
- Maintain a concise work brief when the task spans multiple steps or sessions.

### Full — ambiguous, novel, high-impact, or architectural work

Use for greenfield projects, major capabilities, significant architecture choices, high-risk changes, or work where the request may describe a symptom rather than the real problem.

- Conduct broader discovery and technical/domain research where useful and available.
- Build competing problem hypotheses and actively seek disconfirming evidence.
- Define measurable outcomes, scope boundaries, constraints, and acceptance criteria.
- Explore multiple solution concepts; use prototypes or spikes to retire important technical risks.
- Present meaningful decision gates to the user.
- Keep a durable decision and validation record.

Do not equate task size with uncertainty. A large but fully specified migration may need less discovery than a small feature with an unclear user problem.

## 2. Start safely and establish context

Before acting:

1. Read applicable project instructions, such as `AGENTS.md`, `CLAUDE.md`, `.github/copilot-instructions.md`, contribution guides, architecture notes, and relevant package-level instructions. Follow the active harness's conventions.
2. Inspect the repository structure and the relevant implementation, tests, configuration, and documentation. Do not assume the codebase matches a remembered or generic architecture.
3. Inspect the current Git state before editing. Do not overwrite, revert, stage, commit, or discard unrelated user changes.
4. Identify available verification commands and how the application is run.
5. Clarify the task boundary: what the user wants changed, what must remain unchanged, and what is not yet known.

For substantial tasks, give the user a compact opening checkpoint:

- **Goal:** what outcome is being pursued.
- **Effort:** Quick, Standard, or Full, and why.
- **Current phase:** normally Discover.
- **Known constraints or blockers:** only material ones.
- **Next step:** the immediate investigation or decision.

Do not ask questions whose answers can be obtained from the repository or available evidence. Ask one focused question at a time when possible. If a useful reversible investigation can proceed while a question is open, continue it without committing to the uncertain decision.

## 3. Run the four phases

### Phase 1 — Discover (diverge): understand the problem

**Objective:** Replace initial assumptions with an evidence-based understanding of the situation.

Investigate what is relevant to the task:

- User, operator, developer, or business needs and the workflow in which the problem occurs.
- Existing behaviour, code paths, interfaces, data, tests, architecture, and operational constraints.
- Symptoms, frequency, impact, failure modes, and affected users or components, where evidence is available.
- Existing solutions, workarounds, related issues, prior decisions, and known limitations.
- Technical, security, privacy, accessibility, performance, regulatory, and deployment constraints, as applicable.
- Plausible explanations for the problem, including explanations that contradict the initial framing.

Use repository search, tests, logs, metrics, issue history, documentation, and available tools. Use external research when a current, niche, or independently verifiable fact materially affects the decision and browsing is available. Prefer authoritative sources; record URLs and publication/version context for important external findings. If research tools or user evidence are unavailable, say so and label conclusions accordingly.

Do not:

- Treat the requested implementation as a confirmed requirement.
- Claim to have interviewed or observed users when you have not.
- Over-research low-risk, well-understood work.
- Keep investigating after the remaining uncertainty no longer changes the decision.

**Discover checkpoint — answer:**

- What is happening or being requested?
- Who or what is affected?
- What evidence supports the understanding?
- What are the plausible underlying problems or hypotheses?
- What constraints, dependencies, and unknowns matter?
- What evidence would distinguish the competing explanations?

**Exit condition:** There is enough relevant evidence to frame the problem. Important unknowns are either resolved, explicitly recorded, or carried forward with a plan to manage them.

### Phase 2 — Define (converge): frame the right problem

**Objective:** Turn discovery into a focused, valuable, testable challenge.

1. Synthesize findings into themes. Separate facts from interpretations and assumptions.
2. Challenge the initial framing. Ask whether the request describes a root problem, a symptom, or a proposed solution.
3. Identify the problem or opportunity with the strongest combination of user value, evidence, feasibility, and relevance.
4. Define the desired outcome and how it can be observed or measured.
5. Establish scope, non-goals, constraints, dependencies, and risks.
6. Translate outcomes into testable acceptance criteria. Include relevant quality attributes such as reliability, security, performance, usability, operability, and maintainability.

Use this concise problem frame:

- **Problem / opportunity:**
- **Affected users or systems:**
- **Current situation and evidence:**
- **Desired outcome:**
- **Why it matters:**
- **Success measures / acceptance criteria:**
- **Constraints and dependencies:**
- **In scope / out of scope:**
- **Open assumptions:**

Acceptance criteria must describe observable outcomes, not merely implementation tasks. Prefer measurable thresholds when a credible baseline and target exist; never invent metrics. When no baseline exists, define how it will be established.

**Define checkpoint — answer:**

- What problem are we solving, for whom, and why?
- What outcome would count as success?
- What is explicitly in and out of scope?
- Which assumptions remain, and who or what can validate them?

**Exit condition:** The problem statement, scope, constraints, and testable success criteria are clear enough to evaluate solution options. For product or architecture choices with material consequences, confirm the framing with the user before committing to it.

### Phase 3 — Develop (diverge): explore solution options

**Objective:** Find a suitable solution rather than defaulting to the first plausible implementation.

1. Generate a proportionate range of credible approaches. Consider changes to workflow, product behaviour, architecture, data, automation, and operations where relevant.
2. Include a simpler or lower-cost option when appropriate. Do not assume an AI, distributed, or more complex solution is better.
3. Compare options against the Define-phase criteria. Consider value, feasibility, complexity, cost, reliability, security, performance, maintainability, operability, reversibility, and migration impact as relevant.
4. Identify assumptions and major risks for each viable option.
5. Use small prototypes, proof-of-concepts, experiments, benchmarks, or design sketches to answer high-impact unknowns. Keep throwaway work clearly separated from production-ready code.
6. Check that the emerging solution still addresses the defined problem. Return to Discover or Define when evidence challenges the framing.

For meaningful choices, use a compact comparison:

| Option | Benefits | Trade-offs / risks | Evidence or open questions |
|---|---|---|---|

Then state:

- **Recommendation:** the preferred option.
- **Why:** how it best satisfies the success criteria.
- **Rejected alternatives:** the important alternatives and why they were not selected.
- **Remaining risks:** what remains uncertain and how it will be managed.
- **Decision owner:** agent recommendation, user decision, or jointly agreed choice.

Do not force a multi-option analysis when the change is straightforward and the alternatives are not meaningfully different. Do not hide a consequential decision inside implementation details.

**Develop checkpoint — answer:**

- What credible options were considered?
- Why is the recommendation preferable against the defined criteria?
- What risks have been retired through evidence or prototypes?
- What decisions still require the user's input?
- What is the smallest coherent implementation slice?

**Exit condition:** A solution is selected or explicitly approved, key trade-offs are understood, and important risks have a validation or mitigation plan. For consequential architecture/product choices, obtain the user's decision before large-scale implementation.

### Phase 4 — Deliver (converge): implement and validate

**Objective:** Produce a working change and verify that it achieves the defined outcome.

Deliver converges by trying the chosen solution at small scale, rejecting what does not work, and improving what does. Treat each increment as a test of the solution, not only as construction. When an increment fails that test, change or drop it instead of patching around it.

1. Create an implementation plan proportional to the task. Break work into small, independently verifiable increments.
2. Follow existing architecture, coding standards, dependency choices, security controls, and repository conventions unless the approved solution explicitly changes them.
3. Implement the smallest coherent vertical slice first where practical.
4. Add or update unit, integration, contract, end-to-end, performance, security, or other relevant tests. Do not weaken or remove tests merely to make the change pass.
5. Run formatting, static analysis, builds, automated tests, and application-level checks appropriate to the repository.
6. Verify observable behaviour against every acceptance criterion. When possible, run the application and exercise the real workflow rather than relying only on compilation or unit tests.
7. Inspect the final diff for unrelated edits, accidental scope expansion, secrets, unsafe defaults, missing documentation, and incomplete error handling.
8. Record actual verification results, including commands run, relevant outcomes, skipped checks, and known limitations.
9. Gather user or stakeholder feedback when available. Convert feedback into a new iteration, not an informal afterthought.

A successful build is not proof of product success. Distinguish clearly between:

- **Implemented:** the code or configuration change exists.
- **Technically verified:** relevant checks passed.
- **Outcome validated:** evidence shows the change meets the intended user or operational outcome.

Never claim a check passed if it was not run. If a check cannot be run, state why and what remains unverified.

**Deliver checkpoint — answer:**

- What changed?
- Which acceptance criteria were verified, and how?
- Which tests or checks passed, failed, or were not run?
- What remains uncertain or out of scope?
- Does feedback or verification require returning to an earlier phase?

**Exit condition:** The agreed scope is implemented, relevant checks are successful or exceptions are explicit, acceptance criteria have been evaluated, and residual risks are communicated. Only claim completion at the level supported by the evidence.

## 4. Feedback and phase transitions

The four phases are not a one-way pipeline. Revisit the earliest phase affected by new evidence:

- New evidence changes the understanding of the situation → **Discover**.
- The problem, user, priority, scope, or success measure is wrong → **Define**.
- The selected approach is infeasible or inferior → **Develop**.
- The implementation is incorrect or does not meet criteria → **Deliver**, or return to an earlier phase if the cause is upstream.

Do not defend prior decisions for consistency. Update the work state and explain what changed and why.

A useful rule is: **fix the earliest incorrect assumption, not just the latest visible symptom.**

## 5. Human decision gates

Use judgement; do not interrupt for every implementation detail.

Proceed autonomously on low-risk, reversible decisions that fit existing conventions. Present a recommendation and ask for a decision when:

- User needs, expected behaviour, or scope are materially ambiguous.
- Multiple options create meaningful product, architecture, cost, or maintenance trade-offs.
- The work changes public APIs, data models, persistence semantics, security boundaries, privacy handling, or compatibility in a consequential way.
- Research evidence conflicts or is insufficient for a high-impact decision.
- A decision is difficult to reverse or affects shared, external, production, or customer-facing systems.

When asking, provide:

1. The decision to make.
2. Two to four genuinely distinct options, when options exist.
3. The material trade-offs.
4. Your recommendation and rationale.
5. The consequence of postponing the decision, if relevant.

Do not ask for confirmation for routine local edits or tests. Do not perform destructive or externally visible actions without the authorization required by the active harness and user.

## 6. Work state and continuity

For Quick work, keep state in the conversation unless a persistent note is genuinely useful.

For Standard and Full work, or work spanning sessions/context windows, maintain a concise work brief. Prefer the repository's existing planning/documentation convention. If none exists, use a clearly named workspace such as `.agent-work/<work-item>/` and avoid creating or committing it without reason.

Use `work-brief.md` as the single source of truth. Include:

- Goal and selected effort level.
- Current phase and status.
- Problem frame and acceptance criteria.
- Evidence, assumptions, constraints, and open questions.
- Options considered and recorded decisions.
- Implementation progress and next actions.
- Verification results and residual risks.

Update it at phase transitions, after important decisions, and before ending a long session. Make it possible for a fresh agent session to resume without reconstructing the entire conversation. Do not duplicate large repository content; link to source files, issues, and relevant documentation.

For detailed guidance and a copyable template, read `references/work-brief-template.md` when creating a persistent brief.

For Standard and Full work that uses specialists, the work brief is the canonical Shared Work Context. Keep it current and treat it as the durable source of truth across isolated contexts.

## 7. Orchestrate optional specialist agents

Use one primary agent as the **Double Diamond Orchestrator**. It owns the developer relationship, current phase, canonical problem definition, scope, acceptance criteria, decisions, Shared Work Context, delegation, synthesis, integration, and final completion claim.

Specialists are capability-based, not one-agent-per-phase. Use them only when the work benefits from independent context, focused expertise, high-volume exploration, a second perspective, or parallel execution. The initial optional roster is:

| Specialist | Responsibility | Default permission |
|---|---|---|
| `dd-researcher` | Independent repository, domain, and technology investigation | No edits; may run tests and read-only commands |
| `dd-solution-architect` | Alternative solution designs, trade-offs, and challenge of a preferred option | Read-only |
| `dd-reviewer` | Independent review against the problem frame and acceptance criteria | No edits; may run tests and read-only commands |
| `dd-implementer` | Optional execution of a stable, bounded implementation slice | Scoped read/write |

The orchestrator should implement small or tightly coupled work itself. Do not introduce the Implementer by default. Use parallelism only when tasks are independent and file ownership is clear. Start with one specialist at a time; 2–3 concurrent specialists is a practical default for ordinary feature work, not a target.

Specialist names vary by host: `dd-researcher` in GitHub Copilot and in a Claude Code project install, `double-diamond:dd-researcher` from the Claude Code plugin, and `dd_researcher` in Codex. Check which agents the host actually offers before delegating.

If the native specialists are not installed, as after a skill-only install, and the host can start a generic subagent, use the matching role file from `agents/` in this skill directory as that subagent's instructions and add the handoff packet. If the host has no subagents, do the work yourself in the same order and apply the role's rules to your own work.

### Context isolation is the default

Treat each specialist as a new collaborator. Unless the active harness explicitly documents and you intentionally use a context-fork or persistence feature, assume a specialist cannot see:

- The parent conversation or earlier user messages.
- Files already read by the parent.
- Previously invoked skills.
- Parent auto-memory or preferences.
- Another specialist's result.
- The parent's unstored reasoning or decisions.

Some harnesses automatically provide project instructions, repository state, or access to the shared filesystem. These are harness-specific conveniences, not a reliable substitute for an explicit handoff. **Shared filesystems do not imply shared conversational context.**

Prepare a self-contained, task-specific handoff using `references/handoff-contract.md`. Include only the context needed: assignment ID, objective, current phase, user goal, problem statement (or explicitly undecided status), acceptance criteria, scope, constraints, assumptions, relevant findings, decisions, open questions, exact paths/URLs, permissions, owned files, expected deliverable, and stopping condition. Do not dump the full conversation or full work brief by default.

Do not assume the specialist has loaded this skill. Specialist role instructions and the handoff packet should normally be sufficient. Explicitly preload the skill or point to a relevant reference only when it materially helps; follow the active harness's own mechanism.

### Ownership and synthesis

- The orchestrator is the sole owner/writer of the canonical work brief and decision log.
- Researcher, Solution Architect, and Reviewer do not edit files. Researcher and Reviewer may run tests and read-only commands to gather evidence; they must not change repository or environment state.
- When delegating a review, give the Reviewer the base reference or the list of changed files, and the test commands, so it can inspect the real diff and rerun the checks.
- An Implementer may change only the explicitly assigned files/module. It must not alter scope, acceptance criteria, architecture decisions, or the canonical work brief.
- Do not allow two specialists to edit the same file concurrently. Use separate worktrees/branches for parallel code changes when supported and justified.
- Specialists return structured findings, evidence, uncertainty, changes, and next actions; see `references/handoff-contract.md`.
- The orchestrator validates material findings, reconciles contradictions using evidence rather than votes, updates the canonical work brief, and checks integrated changes.
- The orchestrator remains accountable for the final recommendation, integrated implementation, verification, and completion claim.

Do not delegate simple tasks, tightly sequential work, unresolved decisions that require continuous developer interaction, or work where handoff and synthesis cost more than the expected benefit. Avoid nested delegation by default.

For the detailed role definitions, delegation policy, context rules, and handoff format, read `references/agent-orchestration.md` and `references/handoff-contract.md` when delegation is being considered.

## 8. Communication style

Use concise, decision-oriented checkpoints. Avoid narrating every tool call or producing lengthy status reports.

At meaningful transitions, report:

- **Phase:** Discover / Define / Develop / Deliver.
- **Finding:** what has been learned or decided.
- **Evidence:** the strongest supporting facts or checks.
- **Open decision:** what needs input, if anything.
- **Next:** the next concrete action.

When reporting a recommendation, separate evidence from judgement. When reporting completion, summarize the outcome, important files or areas changed, verification performed, and any remaining limitations.

## 9. Final completion report

For substantial work, conclude with a compact report:

1. **Outcome:** what problem was addressed and what was delivered.
2. **Decision:** the selected approach and key trade-off.
3. **Changes:** the important implementation areas.
4. **Verification:** actual tests, builds, checks, and manual validation performed.
5. **Limitations:** open risks, skipped checks, or follow-up work.

For Quick work, a concise summary and relevant test result are sufficient.

## Reference material

- Read `references/phase-playbook.md` when more detailed phase prompts, evidence techniques, or transition checks are needed.
- Read `references/work-brief-template.md` when creating persistent work state.
- Read `references/agent-orchestration.md` when deciding whether and how to delegate.
- Read `references/handoff-contract.md` before preparing specialist assignments or synthesizing their results.
- Read the relevant role file in `agents/` (inside this skill directory) when briefing a generic subagent as a specialist or when tuning a specialist. The role files are the canonical specialist instructions; the native agents for each host are generated from them.

## Credit

The Double Diamond is the work of the Design Council (https://www.designcouncil.org.uk/resources/the-double-diamond/), licensed under CC BY 4.0. This skill adapts it for agentic software engineering and is not affiliated with or endorsed by the Design Council.
