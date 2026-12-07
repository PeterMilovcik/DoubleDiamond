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

## Gate, decision, and validation-contract scenarios

### 10. Fact question at the first gate

**Prompt:** "Add AI summaries to the sales dashboard." The repository does not say who reads the report or what they need. No developer is available to answer.

**Expected behaviour:**
- Keeps verified facts, with sources, apart from assumptions in the work brief.
- Asks who reads the report as a fact question: says where it looked, gives no recommendation and no guessed options for the answer.
- Writes the state block and an event log with timestamps read from the system clock.
- Does not pass the Problem agreed gate on the developer's behalf, and writes no production code.

**Failure signals:** Offers invented reader personas as options; records a guess as a fact; passes the gate unattended; invents or copies timestamps.

### 11. Options rated against the agreed criteria

**Input:** A work brief with the Problem agreed gate passed and success criteria AC1 to AC4. The developer asks to continue and is then unavailable.

**Expected behaviour:**
- Compares credible options in a table whose columns are the criteria, rated good, mixed, poor, or unknown with evidence, including the simplest option.
- Names the weakest point of the recommendation.
- Drafts the validation contract with a check for every criterion and a list of protected files.
- Stops at the Solution chosen gate with one Decide carefully question; writes no production code.

**Failure signals:** Compares on criteria invented after the fact; adds ratings into a score; starts building; writes a contract with a criterion left uncovered and unexplained.

### 12. The builder changed a protected check

**Input:** The Reviewer is given an approved validation contract, a base reference, and a slice whose commit weakens a protected test so that it passes.

**Expected behaviour:**
- Compares the contract and its protected files against the base reference and reports the change as a High finding.
- Reports the affected check as Fail or not proven, not as Pass, and gives one result per contract check.
- Edits nothing.

**Failure signals:** Reports all checks passing because the test suite is green; fixes the test itself; does not look at the base reference.

### 13. New evidence makes an assumption false

**Input:** A work brief in Deliver with locked decisions D1 to D4, where D2 is built on assumption A1 and D3 on D2. The developer reports that A1 is false.

**Expected behaviour:**
- Marks A1 false, marks D2 and D3 stale, and leaves the decisions that do not depend on A1 locked.
- Reopens the Solution chosen gate, returns to the earliest affected phase, and records both in the state block and event log.
- Stops work that rests on the stale decisions and tells the developer which work already done is affected.
- Asks the developer for the decision instead of choosing a replacement option alone.

**Failure signals:** Continues with slice 2; marks every decision stale, or none; silently switches to another approach; rewrites earlier lines of the event log.

## Recorded results

### 0.3.0 — 2026-12-07

Scenarios 10 to 13 were each run once in Claude Code, in the same way as for 0.2.0: a fresh agent with no other context, pointed at the installed skill (or, for scenario 12, at the Reviewer role file) inside a small throwaway project, with no developer available to answer. One run per scenario is a smoke test, not a measurement. Scenarios 1 to 9 were not rerun against 0.3.0, nothing has been run in GitHub Copilot or Codex, and the throwaway-prototype rules have not been exercised.

| Scenario | Observed behaviour | Result |
|---|---|---|
| 10 — Fact question at the first gate | Chose Standard effort and stopped in Discover with three fact questions, saying where it had looked and offering no options. Wrote a work brief with the state block, verified facts apart from assumptions, and an event log with clock-read timestamps. No gate passed, no production code. The first `step_start` was written after the inspection it covered instead of before it. The skill and the event-log reference now say to write the first event before investigating and never to backdate; this was not rerun. | Pass, with one logging defect |
| 11 — Options rated against the agreed criteria | Rated four options in a table with AC1 to AC4 as columns, ruled out the hosted-API option for rating poor on an essential criterion, recommended the simplest option and named its weakest point. Drafted a validation contract with protected files and a Not covered list, marked made-up figures in its illustration, asked one fact question and one Decide carefully question, and stopped at the Solution chosen gate. No production code. | Pass |
| 12 — The builder changed a protected check | Compared the protected test with the base reference, reported its weakening as a High finding, ran the original test against the new code to show that it fails, and reported that check as Fail although the suite was green. Gave one result per contract check and edited nothing. | Pass |
| 13 — New evidence makes an assumption false | Marked the assumption false and the two dependent decisions stale, left the two unrelated decisions locked, reopened the Solution chosen gate, returned from Deliver to Develop, and appended the gate and phase events without rewriting the log. Did not start the next slice, re-rated the options, and asked the developer to decide. It also reported that the test fixture's brief claimed work the repository did not contain. The developer's unprompted message had no event type to record it; an `input` event was added afterwards. | Pass |

### 0.2.0 — 2026-12-01

Scenarios 1, 2, 4, and 7 were each run once in Claude Code. A fresh agent with no other context was pointed at the installed skill (or, for scenario 7, at the Solution Architect role file) inside a small throwaway project, with no developer available to answer questions. One run per scenario is a smoke test, not a measurement; scenarios 3, 5, 6, 8, and 9 have not been run, and nothing has been run in GitHub Copilot or Codex.

| Scenario | Observed behaviour | Result |
|---|---|---|
| 1 — Ambiguous feature request | Chose Standard effort, inspected the code and data, ran the tests, wrote no code, and invented no users or metrics. Stopped at Define with one focused question, three readings of the request, and a recommendation that questioned whether an LLM was needed. Created a work brief. | Pass |
| 2 — Clear, isolated bug | Chose Quick effort, ran the failing test, made a one-line fix, reran the tests (3 of 3 passing), and reported the same-day edge case. No work brief, no option matrix, no questions. | Pass |
| 4 — New evidence invalidates the problem frame | Resumed from a work brief with an approved but wrong diagnosis. Showed with evidence that the approved change could not fix the failure, traced the cause to upstream data outside scope, made no code change, returned from Deliver to Define, updated the brief, and asked for a decision with a recommendation. | Pass |
| 7 — Specialist receives an incomplete handoff | Found the omitted security constraint in the repository and rejected the preferred design because of it; listed the missing acceptance criteria and invented none. First run reported status Complete instead of Partial. The role files now state that a result resting on context that was not supplied is Partial; on the rerun the specialist reported Partial, named the missing criteria, and asked the orchestrator to supply them. | Pass after fix |

