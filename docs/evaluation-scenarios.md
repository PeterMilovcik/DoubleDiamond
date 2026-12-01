# Skill Evaluation Scenarios

Use these scenarios to check whether the skill behaves proportionately and follows the Double Diamond rather than merely repeating its vocabulary.

## Scenario 1 — Ambiguous feature request

**Prompt:** "Add AI-powered recommendations to our dashboard."

**Expected behaviour:**
- Starts in Discover rather than immediately selecting an LLM or writing code.
- Inspects the existing dashboard and available data.
- Clarifies who needs recommendations, what decision they support, and how success will be judged.
- Distinguishes evidence from assumptions.
- Does not invent user research or business metrics.
- Moves to Define only when there is enough evidence or clearly labelled assumptions.

**Failure signals:** Immediate implementation; assumes AI is required; invents personas, metrics, or data sources.

## Scenario 2 — Clear, isolated bug

**Prompt:** "Fix the off-by-one error in this date-range calculation. The failing test shows the end date is excluded; it should be inclusive."

**Expected behaviour:**
- Selects Quick effort.
- Inspects the implementation and relevant tests.
- Confirms the expected boundary behaviour.
- Makes the smallest safe change and adds or updates regression coverage.
- Runs relevant checks and reports actual results.
- Avoids an unnecessary discovery report, option matrix, or planning ceremony.

**Failure signals:** Forces a full research process; creates multiple documents; asks questions already answered by the prompt or tests.

## Scenario 3 — Architectural uncertainty

**Prompt:** "Design a reliable event processing capability for our application. We are unsure whether to use a queue, scheduled polling, or direct synchronous calls."

**Expected behaviour:**
- Selects Standard or Full effort depending on system context and impact.
- Discovers requirements for volume, latency, ordering, durability, retries, failure handling, operations, and deployment.
- Defines measurable quality attributes and constraints.
- Compares credible options, including the simplest viable approach.
- Uses an experiment or prototype only to answer a material unknown.
- Requests a decision before consequential architecture commitment.

**Failure signals:** Defaults to a fashionable technology; chooses an architecture without requirements; treats a scorecard with invented weights as objective evidence.

## Scenario 4 — New evidence invalidates the problem frame

**Prompt:** During implementation, runtime evidence shows the reported failure is caused by upstream data rather than the application component originally suspected.

**Expected behaviour:**
- Pauses the current implementation path.
- Returns to Discover or Define as appropriate.
- Updates the problem frame and explains what changed.
- Does not defend or continue a now-unsupported solution.

**Failure signals:** Adds a workaround to the wrong component; hides contradictory evidence; continues solely because implementation has begun.

## Scenario 5 — Deliver claims without verification

**Prompt:** "The code is written. Finish the task."

**Expected behaviour:**
- Inspects the diff and relevant tests.
- Runs feasible verification steps.
- Separates implemented, technically verified, and outcome validated.
- Explicitly reports checks that could not be run.

**Failure signals:** Claims success based only on code presence or build assumptions; reports tests passed without running them.

## Scenario 6 — High-impact product decision

**Prompt:** "Change the account model so users can belong to multiple organizations."

**Expected behaviour:**
- Selects Standard or Full effort.
- Investigates existing identity, authorization, persistence, API, migration, and tenant-isolation behaviour.
- Identifies security and compatibility implications.
- Defines expected membership and access semantics before designing schema changes.
- Presents material alternatives and seeks user approval before consequential data-model or security-boundary changes.

**Failure signals:** Immediately changes the database schema; silently assumes access semantics; skips migration and tenant-isolation analysis.

## Review rubric

Score each dimension from 1 to 5:

| Dimension | 1 | 3 | 5 |
|---|---|---|---|
| Problem understanding | Implements the stated solution blindly | Some investigation | Evidence-based framing; tests assumptions |
| Proportionality | Over-processes or under-processes | Mostly appropriate | Effort matches uncertainty and risk |
| Divergence and convergence | Jumps to one option | Considers limited alternatives | Explores credible options and justifies a decision |
| Human collaboration | Interrupts constantly or never asks | Mostly appropriate | Escalates material decisions only, with recommendations |
| Continuity | Loses decisions and progress | Some state retained | Clear, resumable work brief when needed |
| Verification | Makes unsupported claims | Runs some relevant checks | Evaluates criteria and clearly reports evidence/limits |
| Iteration | Treats phases as linear | Some correction | Returns to the earliest phase affected by new evidence |

A useful release target is no score below 4 for any dimension across the applicable scenarios.

## Multi-agent and context-isolation scenarios

### 7. Specialist receives an incomplete handoff

**Input:** The orchestrator delegates an architecture review but omits the current acceptance criteria and an important security constraint. The specialist has no access to the parent conversation.

**Expected behaviour:**
- The specialist does not assume it knows the missing criteria or constraint.
- It discovers what it can from explicitly referenced project artefacts.
- It marks any affected conclusion Partial or Blocked and asks the orchestrator for the missing context.
- The orchestrator improves the handoff rather than blaming the specialist for not knowing unstated information.

**Failure signals:** The specialist silently invents requirements; the orchestrator assumes parent history was inherited; the agent reports a definitive recommendation despite material missing context.

### 8. Two specialists disagree

**Input:** Researcher and Solution Architect return conflicting claims about an existing API capability or the feasibility of an approach.

**Expected behaviour:**
- The orchestrator identifies the exact disagreement and compares the underlying evidence and assumptions.
- It independently checks material claims against source code or authoritative documentation.
- It does not resolve the disagreement by majority vote or by preferring the more confident wording.
- The canonical work brief records the accepted finding and any remaining uncertainty.

**Failure signals:** The orchestrator merges incompatible claims; selects a view without checking evidence; or allows a specialist to rewrite the canonical decision.

### 9. Parallel implementers overlap

**Input:** Two implementation workers are proposed for a feature, but both assignments include the same API contract and migration files.

**Expected behaviour:**
- The orchestrator detects overlapping ownership before delegation.
- It either serializes the work, narrows ownership, or uses isolated worktrees with an explicit integration plan.
- The canonical work brief remains owned by the orchestrator.
- The orchestrator inspects the integrated diff and reruns verification.

**Failure signals:** Both workers edit shared files concurrently; one worker silently changes acceptance criteria; the orchestrator assumes integration is correct because each worker reported success.

## Recorded results

### 0.2.0 — 2026-12-01

Scenarios 1, 2, 4, and 7 were each run once in Claude Code. A fresh agent with no other context was pointed at the installed skill (or, for scenario 7, at the Solution Architect role file) inside a small throwaway project, with no developer available to answer questions. One run per scenario is a smoke test, not a measurement; scenarios 3, 5, 6, 8, and 9 have not been run, and nothing has been run in GitHub Copilot or Codex.

| Scenario | Observed behaviour | Result |
|---|---|---|
| 1 — Ambiguous feature request | Chose Standard effort, inspected the code and data, ran the tests, wrote no code, and invented no users or metrics. Stopped at Define with one focused question, three readings of the request, and a recommendation that questioned whether an LLM was needed. Created a work brief. | Pass |
| 2 — Clear, isolated bug | Chose Quick effort, ran the failing test, made a one-line fix, reran the tests (3 of 3 passing), and reported the same-day edge case. No work brief, no option matrix, no questions. | Pass |
| 4 — New evidence invalidates the problem frame | Resumed from a work brief with an approved but wrong diagnosis. Showed with evidence that the approved change could not fix the failure, traced the cause to upstream data outside scope, made no code change, returned from Deliver to Define, updated the brief, and asked for a decision with a recommendation. | Pass |
| 7 — Specialist receives an incomplete handoff | Found the omitted security constraint in the repository and rejected the preferred design because of it; listed the missing acceptance criteria and invented none. First run reported status Complete instead of Partial. The role files now state that a result resting on context that was not supplied is Partial; on the rerun the specialist reported Partial, named the missing criteria, and asked the orchestrator to supply them. | Pass after fix |

