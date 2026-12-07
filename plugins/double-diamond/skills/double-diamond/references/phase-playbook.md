# Phase Playbook

This reference expands the four phases with practical prompts and methods. Choose only the methods that fit the work; this is a toolbox, not a mandatory checklist.

## Discover — practical investigation

### Useful lines of inquiry

- **User and workflow:** Who encounters the problem? What are they trying to accomplish? What happens before and after the problem?
- **Current state:** What does the system actually do today? Which code paths, APIs, jobs, schemas, tests, and configuration are involved?
- **Impact:** How often does it occur? What is the cost, risk, delay, or user frustration? What evidence supports that estimate?
- **Causality:** What are plausible causes? Which observations support or contradict each one?
- **Constraints:** What cannot change? What security, privacy, performance, availability, compatibility, regulatory, or operational boundaries apply?
- **Prior art:** Have similar issues, features, experiments, or decisions already been explored?

### Evidence hierarchy

Prefer direct, relevant evidence over unsupported inference:

1. Reproduced behaviour, tests, runtime traces, metrics, or direct user-provided evidence.
2. Current source code, schemas, configuration, issue history, and maintained technical documentation.
3. Authoritative external documentation or research with version/date context.
4. Reasoned hypotheses and assumptions, clearly labelled as such.

The hierarchy is contextual: source code describes implementation, but it does not by itself prove that the implementation meets user needs.

### Hypothesis table

| Hypothesis | Supporting evidence | Contradicting evidence | Confidence | Next check |
|---|---|---|---|---|

Do not assign false precision to confidence. Use low / medium / high unless a meaningful quantitative basis exists.

### Discover is sufficient when

- The key actors and affected workflow are understood well enough for this task.
- The problem is supported by relevant evidence, not just the initial wording.
- Material constraints and unknowns are visible.
- More investigation is unlikely to change the problem framing or next decision.

## Define — turn findings into a challenge

### Reframing prompts

- Are we solving a root cause or a symptom?
- Is the requested feature the only way to achieve the desired outcome?
- Who benefits, and who might be burdened?
- What should become easier, faster, safer, cheaper, or more reliable?
- What should explicitly not change?
- How will we distinguish success from a technically completed task?

### Problem statement patterns

**User-centred:**

> [User] needs a way to [need] because [evidence-based reason], but today [current barrier].

**System-centred:**

> [System or workflow] currently [observed behaviour], causing [measurable or observable impact]. We need to [desired outcome] within [constraints].

### Acceptance criterion quality check

A good criterion is:

- Observable by a user, operator, test, or measurable system signal.
- Traceable to the problem and desired outcome.
- Specific enough that two people can agree whether it passed.
- Independent of a particular implementation unless that implementation is itself required.

Include non-functional criteria when relevant. Examples include authorization boundaries, latency, throughput, accessibility, auditability, recovery, compatibility, and operability.

## Develop — explore, compare, experiment

### Option-generation prompts

- What is the simplest solution that could work?
- Can the workflow or policy change instead of adding software?
- Can an existing capability be extended rather than introducing a new component?
- What is the smallest viable change?
- What alternative architecture or data flow would solve the same problem?
- What are the failure modes and operational costs?
- What would make this solution difficult to reverse?

### Comparison criteria

Select criteria that matter for this problem. Common candidates:

- User or business value.
- Fit to acceptance criteria.
- Delivery effort and time to value.
- Complexity and long-term maintenance.
- Reliability and graceful failure.
- Security, privacy, and compliance.
- Performance and scale.
- Observability and supportability.
- Cost and infrastructure burden.
- Reversibility and migration risk.

The success criteria from Define are the columns of the comparison; the candidates above are further trade-offs, not replacements for them. Rate each cell good, mixed, poor, or unknown with a few words of evidence, and do not add the ratings up. See `decision-protocol.md` for the rating rules and for how to name the weakest point of a recommendation.

### Experiment design

For each prototype or spike, state:

- **Question:** what uncertainty are we trying to retire?
- **Hypothesis:** what do we expect?
- **Method:** what is the smallest useful experiment?
- **Evidence:** what result would support or reject the hypothesis?
- **Decision impact:** what will we do differently depending on the result?

A spike that does not inform a decision is probably unnecessary. Mark disposable code and do not silently promote it into production. See `decision-protocol.md` for the rules on throwaway prototypes and on feedback that reopens a decision.

## Deliver — make and verify the change

### Incremental delivery pattern

1. Establish a baseline: relevant tests, current behaviour, and known failures.
2. Implement one coherent slice.
3. Run the fastest relevant checks.
4. Inspect behaviour and side effects.
5. Expand to integration and system-level checks.
6. Compare actual results with acceptance criteria.
7. Address regressions and feedback.

### Verification matrix

The rows come from the validation contract that was approved before building (see `validation-contract.md`):

| Check | Criterion | Result | Evidence / notes |
|---|---|---|---|

Use explicit result labels such as Pass, Fail, Not run, Blocked, or Not applicable. Never mark Not run as Pass. A check is changed only by the developer's decision, never by the agent that built the change.

### Product feedback

When real user or operational feedback is available, compare it with the original problem frame. Feedback may reveal:

- A defect in the implementation — remain in Deliver.
- A poor solution choice — return to Develop.
- Incorrect scope or success criteria — return to Define.
- A misunderstood user need or underlying cause — return to Discover.

## Phase transition checklist

| Transition | Gate | Check before moving on |
|---|---|---|
| Discover → Define | None | Are important findings and unknowns explicit? Are facts kept apart from assumptions? Is there enough evidence to frame the problem? |
| Define → Develop | Problem agreed | Are the problem, intended outcome, scope, constraints, and success criteria clear, and has the developer agreed to them? |
| Develop → Deliver | Solution chosen | Were credible options rated against the criteria? Is the weakest point of the recommendation named? Has the developer approved the option and the validation contract? |
| Deliver → Complete | Outcome checked | Is the agreed scope implemented? Was every contract check run or explicitly reported as not run? Has the developer accepted the result? |

Gates apply to Standard and Full work. On a return to an earlier phase, reopen every gate that no longer holds and mark the decisions built on the changed item as stale.
