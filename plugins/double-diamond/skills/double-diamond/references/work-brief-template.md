# Work Brief — <work item>

> Living record for a software task using the Double Diamond. Keep it concise. Link to source material rather than copying it. Delete sections the task does not need.

```yaml
# dd-state
work_item: <short-name>
effort: standard            # quick | standard | full
phase: discover             # discover | define | develop | deliver | complete
status: working             # working | waiting-for-user | blocked | complete
gates:
  problem-agreed: not-reached   # not-reached | waiting | passed | reopened
  solution-chosen: not-reached
  outcome-checked: not-reached
now: "<what is happening, one sentence>"
next: "<what happens after that, one sentence>"
updated: <YYYY-MM-DDTHH:MM:SSZ>
```

Related files in this folder: `events.jsonl` (event log, see `event-log.md`) and `validation-contract.md` (see the reference of the same name).

## Goal

What outcome are we trying to achieve?

## Terms

| Term | Meaning here | Avoid |
|---|---|---|

## Discover — evidence and understanding

### Context and affected users/systems

### Verified facts

Only what was observed or confirmed. Each fact names its source.

| ID | Fact | Source |
|---|---|---|
| F1 |  |  |

### Assumptions

Everything not yet confirmed, including answers the developer has not given. Mark each one **assumed** wherever it is used.

| ID | Assumption | Who or what can confirm it | Status (assumed / confirmed → F-id / false) |
|---|---|---|---|
| A1 |  |  | assumed |

### Hypotheses about the underlying problem

| Hypothesis | Supporting evidence | Contradicting evidence | Confidence | Next check |
|---|---|---|---|---|

### Constraints and unknowns

## Define — problem frame

- **Problem / opportunity:**
- **Affected users or systems:**
- **Current situation:**
- **Desired outcome:**
- **Why it matters:**
- **In scope:**
- **Out of scope:**
- **Dependencies and constraints:**

### Success criteria

These become the columns of the option comparison and the rows of the validation contract.

| ID | Criterion (observable outcome) | Essential? | How it will be observed |
|---|---|---|---|
| AC1 |  |  |  |

## Develop — options and decision

Rate each option against each criterion: good / mixed / poor / unknown, with a few words of evidence.

| Option | AC1 | AC2 | Other trade-offs | Evidence / open questions |
|---|---|---|---|---|

- **Recommendation:**
- **Weakest point:** the criterion on which the recommendation rates lowest, and how it will be handled.
- **Rejected alternatives:**
- **Remaining risks and mitigations:**
- **Prototype, if any:** the question it answered, where it is, what was assumed, and the developer's feedback.

## Decisions

### Locked decisions

| ID | Decision | Level (Check / Decide carefully) | Decided by, date | Built on (F, A, AC, D ids) | Status (Locked / Stale / Replaced by) |
|---|---|---|---|---|---|
| D1 |  |  |  |  | Locked |

### Routine choices

One line each. No approval needed.

-

### Deferred

| Decision | Why it can wait | Reopen trigger |
|---|---|---|

## Deliver — implementation and validation

### Implementation plan

- [ ] Slice 1
- [ ] Slice 2

### Changes made

### Verification

Results of the checks in `validation-contract.md`. Use Pass, Fail, Not run, Blocked, or Not applicable.

| Check | Criterion | Result | Evidence / notes |
|---|---|---|---|
| V1 | AC1 |  |  |

- **Implemented:**
- **Technically verified:**
- **Outcome validated:**

### Feedback and iterations

## Phase changes

| Date | From → to | New evidence or decision | Decisions marked stale |
|---|---|---|---|

## Current next actions

1.

## Residual risks / limitations


## Coordination — optional for delegated work

- **Orchestrator:**
- **Canonical state owner:** orchestrator

| Assignment ID | Specialist | Objective | Status | Result / evidence reference | Parent decision |
|---|---|---|---|---|---|
| DD-001 | dd-researcher |  | Not started |  |  |

### Shared context rules

- This brief is the canonical state for the task; the orchestrator maintains it.
- Specialists receive only relevant excerpts and explicit task context.
- Do not assume they have the parent conversation or previously loaded skills.
- Record accepted findings and decisions here after the orchestrator validates them.
