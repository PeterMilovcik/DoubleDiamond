# Specialist Handoff Contract

Use this contract whenever the orchestrator delegates work to a specialist. The goal is to make the assignment self-contained without copying the entire conversation into another context window.

## 1. Assignment packet

The orchestrator prepares a task-specific packet containing:

```yaml
assignment:
  id: "DD-<sequence>"
  specialist: "researcher | solution-architect | reviewer | implementer"
  double_diamond_phase: "discover | define | develop | deliver"
  objective: "One bounded question or deliverable"
  reason_for_delegation: "Why independent context or expertise helps"
  effort: "quick | standard | full"

context:
  user_goal: "The outcome requested by the user"
  current_problem_statement: "Current agreed framing, or explicitly undecided"
  acceptance_criteria: []        # with their IDs (AC1, AC2, ...) and which are essential
  scope_in: []
  scope_out: []
  constraints: []
  assumptions: []                # unconfirmed items, marked as assumed
  relevant_findings: []          # verified facts with their sources
  decisions: []                  # with their IDs (D1, D2, ...)
  open_questions: []
  relevant_paths_or_urls: []

execution:
  expected_deliverable: "What the parent needs back"
  allowed_actions: "No edits (observe only) | scoped file edits | other explicitly permitted work"
  files_or_areas_owned: []
  files_or_areas_off_limits: []  # for an Implementer: always the validation contract and its protected files
  validation_contract: "Path to the approved contract, or 'none yet'"
  verification_required: []
  review_inputs: "For a review: base reference or changed-file list, and the test commands to rerun"
  time_or_depth_boundary: "Stop when the decision can be informed"
```

This is a conceptual template, not a requirement to use literal YAML in every prompt. Send only fields relevant to the task. Include exact file paths, issue identifiers, URLs, test commands, and decision references when known.

## 2. Context preparation rules

The orchestrator must:

1. State the task in a way that can be understood without the parent conversation.
2. Distinguish confirmed facts from assumptions, hypotheses, and unresolved questions.
3. Include the current problem statement and acceptance criteria when they exist. If they do not exist yet, say so; do not invite the specialist to invent them.
4. Include decisions and constraints that the specialist must preserve.
5. Identify relevant source files and ask the specialist to verify paths before relying on them.
6. State whether the assignment permits no edits or scoped modifications.
7. For a review, name the base reference or the changed files and the test commands, so the Reviewer can inspect the real diff and rerun the checks instead of relying on a summary.
8. For an implementation slice, list the validation contract and its protected files as off limits. For a review at Deliver, give the path of the contract and ask for a result per check.
9. Keep verified facts and assumptions apart in the packet, as they are in the work brief.
10. Define the expected output and stopping condition.
11. Never assume that the specialist has seen the parent's conversation, previously read files, invoked skills, auto-memory, or tool results.

Do not pass the full work brief by default. Pass the relevant extract or tell the specialist exactly which canonical files to read. Avoid duplicate or contradictory context.

## 3. Specialist response contract

Every specialist returns the same report structure. The role files in `agents/` list these sections and say what each role puts in them:

```markdown
## Assignment: DD-<sequence>

### Status
Complete | Partial | Blocked

### Summary
The answer in 2–5 sentences.

### Findings
| Finding | Evidence | Confidence | Implication |
|---|---|---|---|

### Recommendation
A recommended action, or "No recommendation" when evidence is insufficient.

### Alternatives and counter-evidence
Material alternatives, contradictions, or evidence that weakens the recommendation.

### Assumptions and unknowns
What remains unverified.

### Files changed
None, or exact paths and purpose.

### Verification
Commands, checks, and observed outcomes. Do not claim checks that were not run.

### Parent action
What the orchestrator should decide, validate, record, or delegate next.
```

Role-specific content goes inside these sections: the Solution Architect puts the option comparison in Findings, rated against the success criteria, and names the weakest point of its recommendation; the Reviewer orders Findings by severity, reports each validation-contract check under Verification, and lists unverified criteria under Assumptions and unknowns; the Implementer lists the criteria it addressed in Findings.

For a small task, the report can be shorter, but it must still state status, evidence, uncertainty, and the next action.

## 4. Evidence rules

- Cite exact repository paths and line ranges or symbols when practical.
- For external research, include the source URL, publication/version date when relevant, and the claim it supports.
- Separate direct observations from interpretation.
- Do not fabricate files, tests, metrics, stakeholder feedback, or external sources.
- Call out contradictory evidence instead of smoothing it away.
- Use low / medium / high confidence unless there is a defensible quantitative basis.
- Say "not checked" when something was not verified.

## 5. Parent synthesis rules

The orchestrator remains accountable for the integrated result. It must:

1. Check that the response answers the assigned question and stayed within scope.
2. Validate important findings against source files, authoritative sources, or reproducible checks before relying on them.
3. Reconcile contradictions between specialists. Do not resolve disagreement by majority vote; compare evidence and assumptions.
4. Reject recommendations that conflict with the problem definition, constraints, or user decisions unless new evidence justifies reopening them.
5. Decide which findings become part of the canonical work brief and decision record.
6. Update the work brief itself. Specialists do not own or silently rewrite the shared project state.
7. Tell the user when a specialist's result is partial, blocked, or materially uncertain.

## 6. Shared files and modification safety

The shared filesystem is not the same thing as shared conversational context. Two agents may see the same repository files while having different understandings of the task.

Default rules:

- Researcher, Solution Architect, and Reviewer do not edit files. Researcher and Reviewer may run tests and read-only commands; they must not change repository or environment state.
- The orchestrator is the sole writer of the canonical work brief and decision log.
- An Implementer may edit only the files or module explicitly assigned to it.
- Do not let two agents edit the same file concurrently.
- The validation contract and the protected files it lists are off limits for an Implementer. The Reviewer compares them against the base reference.
- Do not let a specialist change acceptance criteria, project scope, or architecture decisions. It may recommend a change; the orchestrator resolves it with the user where needed.
- Use separate worktrees/branches for parallel code changes when the harness supports them and the work justifies the overhead.
- Before integration, inspect the diff and run relevant verification from the orchestrator's context.

## 7. Missing or stale context

If a required item is missing, the specialist should not guess. A specialist usually cannot ask questions while it works, so it should:

1. Identify the missing item.
2. Use allowed sources to discover it if possible.
3. Continue only on work that does not depend on the missing item.
4. Mark the result Partial or Blocked when the gap materially affects the conclusion.
5. Return the exact question or evidence needed from the orchestrator.

If the canonical work brief conflicts with the delegation prompt, stop and report the conflict. The orchestrator resolves the discrepancy before consequential work continues.
