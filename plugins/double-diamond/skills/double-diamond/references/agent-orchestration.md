# Agent Orchestration Policy

This document defines when and how the Double Diamond orchestrator uses specialist agents. The skill remains useful with one agent only; specialists are optional execution support, not mandatory phases.

## 1. Architecture

Use one primary agent as the **Double Diamond Orchestrator**. It owns:

- The conversation and relationship with the developer.
- The Double Diamond process and current phase.
- The canonical problem statement, scope, acceptance criteria, and decisions.
- The Shared Work Context and persistent work brief.
- Delegation decisions, context packets, and specialist synthesis.
- Final integration, validation, and completion claims.

Specialists perform bounded work and return evidence. They do not own the overall workflow or final decision.

## 2. Capability-based specialists

Do not create one agent per Double Diamond phase. The phases describe the problem-solving process; specialist agents describe capabilities that can be reused across phases.

| Specialist | Use for | Default access | Do not use for |
|---|---|---|---|
| `dd-researcher` | Independent repository/domain/technology research; reproducing behaviour; high-volume exploration | No edits; may run tests and read-only commands | Changing scope, editing production files, making final product decisions |
| `dd-solution-architect` | Independent solution alternatives, architecture trade-offs, challenging an existing recommendation | Read-only | Implementing a selected architecture or replacing the user's decision |
| `dd-reviewer` | Independent review of a design, diff, tests, or delivered result against explicit criteria | No edits; may run tests and read-only commands | Rewriting code or silently redefining acceptance criteria |
| `dd-implementer` | A coherent implementation slice with stable requirements and clear file ownership | Scoped read/write | Broad exploratory work, ambiguous requirements, touching unowned files |

Start with the first three specialists. Implementer is optional and should be introduced only when recurring parallel implementation needs justify it.

"No edits" is an instruction to the specialist, not an enforced sandbox. Where the host offers real permission controls, use them when the stakes justify it.

Specialist names vary by host (`dd-researcher`, `double-diamond:dd-researcher`, `dd_researcher`). If the native specialists are not installed, brief a generic subagent with the matching role file from `agents/`, or do the work in the orchestrator.

## 3. Delegation decision

Delegate only when at least one of these conditions is true:

- The subtask is independently answerable and has a useful deliverable.
- The work produces large intermediate output that would clutter the orchestrator's context.
- An independent perspective is valuable, especially for architecture challenge or review.
- Parallel work can reduce elapsed effort without creating shared-file or dependency conflicts.
- The specialist needs a narrower tool set or a separate permission boundary.

Keep work in the orchestrator when:

- It is a Quick task or a small, obvious change.
- The task depends on continuous back-and-forth with the developer.
- A decision is changing rapidly and the specialist would repeatedly need new context.
- The work is tightly coupled with another task or the same files.
- Delegation, handoff, and synthesis cost more than the expected benefit.

Before spawning a specialist, the orchestrator should be able to state its objective, expected result, relevant context, allowed actions, and stopping condition in a few clear sentences. If it cannot, refine the task first.

## 4. Phase-aware use

| Phase | Useful specialist work | Orchestrator retains |
|---|---|---|
| Discover | Researcher explores code, domain, user workflow evidence, prior art, or competing hypotheses | Decide which evidence matters; maintain hypotheses and problem understanding |
| Define | Researcher validates specific claims; Reviewer checks whether the evidence supports the problem frame | Select the problem, scope, outcomes, and acceptance criteria with the developer |
| Develop | Solution Architect independently develops alternatives, rates them against the success criteria, and challenges the preferred option | Compare options against criteria, write the validation contract, and secure the Solution chosen gate |
| Deliver | Implementer owns a bounded slice; Reviewer independently examines the diff and runs the validation contract | Integrate changes, run final checks, evaluate criteria, and decide whether to iterate |

A specialist can be used in a different phase when the task warrants it. The table is guidance, not a routing restriction.

## 5. Concurrency and coordination

- Begin with one specialist at a time. Use parallel delegation only for genuinely independent work.
- A practical default is at most 2–3 concurrent specialists for ordinary feature work. Increase only when the work has clear workstream boundaries and coordination capacity.
- Prefer independent, non-editing work in parallel: for example, repository exploration and external technology research. Do not run two specialists' test or build commands in the same working tree at the same time if they share output directories.
- Do not parallelize dependent tasks. Wait for the prerequisite finding or decision.
- Do not allow simultaneous edits to the same file or tightly coupled module.
- For parallel implementation, assign explicit file/module ownership and use separate worktrees/branches where supported.
- The main orchestrator should be the only agent that delegates further work by default. Avoid nested delegation unless there is a clear, separately justified need.

## 6. Authority and decision ownership

| Concern | Owner |
|---|---|
| User intent and requirements | Developer, clarified by orchestrator |
| Double Diamond phase and gates | Orchestrator |
| Canonical work brief and decision log | Orchestrator |
| Specialist research findings | Assigned specialist, subject to parent validation |
| Architecture recommendation | Solution Architect may propose; orchestrator synthesizes; developer decides consequential choices |
| Implementation within an assigned slice | Implementer, within approved boundaries |
| Acceptance criteria changes | Developer decision, coordinated by orchestrator |
| Validation contract | Orchestrator writes it; developer approves it and any change to it; Implementer must not edit it or its protected files; Reviewer runs it |
| Event log and state block | Orchestrator |
| Final integration and completion claim | Orchestrator |

A specialist can recommend reopening a previous phase. It cannot unilaterally change the canonical problem statement, acceptance criteria, scope, or an approved decision.

## 7. Context and memory policy

Treat each specialist as a new collaborator unless the active harness explicitly documents a context-fork or persistence feature and it is intentionally used.

Never assume a specialist can see:

- The parent conversation or the user's earlier messages.
- Files already read by the parent.
- Previously invoked skills.
- Parent auto-memory or preferences.
- Results returned by another specialist.
- The parent's current reasoning or unstored decisions.

The specialist may receive project instructions, repository state, or files automatically depending on the harness. These are harness behaviours, not a substitute for an explicit handoff packet.

Use the handoff contract in `handoff-contract.md`. Send the minimum sufficient context, including current problem framing, acceptance criteria, constraints, decisions, relevant evidence, file paths, allowed actions, and output format. For substantial work, point to the canonical work brief and identify exactly which sections to read.

The project filesystem can be shared even when conversation context is isolated. Therefore, shared files must have clear owners and modification rules.

## 8. Context loading and skill reuse

The orchestrator uses the `double-diamond` skill. Specialists do not need the entire skill by default: their role instructions plus the handoff packet should be sufficient and more context-efficient.

If a specialist needs detailed phase methodology, explicitly point it to the relevant reference or preload the skill using the active harness's supported mechanism. Do not assume skills loaded by the parent are inherited.

Harness-specific configuration belongs in adapter files, not in this portable policy.

## 9. Delegation checklist

Before delegation:

- [ ] Is this task genuinely independent or worth isolating?
- [ ] Is the specialist role appropriate?
- [ ] Is the current phase and relevant problem context included?
- [ ] Are acceptance criteria, constraints, and decisions included where applicable?
- [ ] Are facts distinguished from assumptions and open questions?
- [ ] Are tool permissions and file ownership explicit, including the validation contract and its protected files as off limits for an Implementer?
- [ ] Has a `step_start` event been written, when an event log is kept?
- [ ] Is the expected deliverable clear?
- [ ] Is the stopping condition clear?

After delegation:

- [ ] Did the result answer the assigned question?
- [ ] Is evidence cited and independently checkable?
- [ ] Are uncertainty and counter-evidence visible?
- [ ] Were file changes authorized and confined to owned areas?
- [ ] Have key claims been validated by the orchestrator?
- [ ] Has the canonical work brief been updated by the orchestrator, and a `step_end` event written?
- [ ] Is another phase or developer decision now required?
