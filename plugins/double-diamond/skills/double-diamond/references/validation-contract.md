# Validation Contract

The validation contract is the agreed definition of done: for each success criterion from Define, the check that will show whether it is met. It is written before building starts and is not changed by whoever builds.

The reason is simple. An agent that can edit the checks it is judged by can pass them without solving the problem, by weakening a test or by testing what it built instead of what was asked. Keeping the checks out of the builder's hands removes that shortcut.

## When to use it

- **Standard and Full work:** always. The contract is part of the Solution chosen gate.
- **Quick work:** state the acceptance check in the conversation before changing code. No file is needed.

## Where it lives

Next to the work brief, as `validation-contract.md` in the same folder. The work brief links to it. The orchestrator is its only writer.

## How it is written

1. In Define, each success criterion gets an ID (`AC1`, `AC2`, …) and an observable outcome.
2. In Develop, once an option is recommended, the orchestrator writes one or more checks for each criterion. A check says how to run it and what result counts as a pass.
3. The developer approves the contract together with the chosen option at the **Solution chosen** gate. The orchestrator records the approval and the date in the contract.
4. Only then does Deliver start.

Write checks against the outcome, not against a particular implementation. A check written before the code exists can name a test that does not exist yet; record its path and what it must assert, and mark it "to be written by the orchestrator". The orchestrator, not the Implementer, writes or approves the body of such a test.

Prefer checks a machine can run. Where the outcome can only be judged by a person, write the manual check as exact steps and an expected observation, and say who performs it.

## Template

```markdown
# Validation Contract — <work item>

- **Approved by:** <developer> on <YYYY-MM-DD>, with decision <D-id> (chosen option)
- **Status:** Draft | Approved | Changed on <date> by decision <D-id>

## Checks

| ID | Criterion | Check | How to run | Pass when |
|---|---|---|---|---|
| V1 | AC1 | automated test | `<command>` | <observable result> |
| V2 | AC1 | manual | <exact steps> | <expected observation> |
| V3 | AC2 | measurement | `<command>` | <threshold and its source> |

## Protected files

Files the Implementer must not create, edit, or delete:

- `validation-contract.md` (this file)
- <paths of the tests, fixtures, or scripts that the checks above depend on>

## Not covered

Criteria or risks with no check, and why. An empty list must be stated as "None".

## Changes

| Date | Change | Reason | Approved by |
|---|---|---|---|
```

## Rules

- **Every criterion has at least one check**, or appears under Not covered with a reason the developer has seen.
- **The Implementer does not touch the contract or its protected files.** The assignment lists them as off limits. If a protected test looks wrong, the Implementer stops and reports it.
- **Only a developer decision changes the contract.** A check that turns out wrong, impossible, or too weak is raised with the developer, changed by the orchestrator, and logged under Changes. Changing a criterion is a return to Define.
- **Never make a failing check pass by changing the check** in the same step as the code it judges.
- **The Reviewer runs the contract.** At Deliver the Reviewer runs every check it can, reports each as Pass, Fail, Not run, or Blocked with the evidence, and compares the contract and the protected files against the base reference to confirm that the builder did not change them.
- **The orchestrator presents the results** per criterion at the **Outcome checked** gate. Not run is never reported as Pass.

## What this does not guarantee

In most hosts these rules are instructions, not an enforced sandbox. Where the host offers real controls, such as file permissions, a separate worktree for the Implementer, or a branch protection rule on the test paths, use them when the stakes justify it. The Reviewer's comparison against the base reference is the check that works everywhere.

Passing the contract shows the work is technically verified against the agreed criteria. It does not by itself show that the outcome is validated with real users.
