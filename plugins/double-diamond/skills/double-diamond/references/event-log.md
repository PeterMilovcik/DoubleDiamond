# Event Log and State Block

Two small machine-readable records sit beside the prose of the work brief. They let a tool, a later session, or the developer see where the work is and where the time went, without parsing the conversation.

Use both for Standard and Full work that has a work brief. Quick work needs neither.

## 1. State block

The work brief starts with one fenced `yaml` block whose first line is `# dd-state`. Keep it current: update it whenever the phase, the status, or a gate changes.

```yaml
# dd-state
work_item: ai-summaries
effort: standard            # quick | standard | full
phase: define               # discover | define | develop | deliver | complete
status: waiting-for-user    # working | waiting-for-user | blocked | complete
gates:
  problem-agreed: waiting   # not-reached | waiting | passed | reopened
  solution-chosen: not-reached
  outcome-checked: not-reached
now: "Problem frame drafted; it needs the developer's agreement"
next: "Explore solution options against the success criteria"
updated: 2026-12-07T10:04:00Z
```

Keep the keys and the allowed values exactly as shown. `now` and `next` are one short sentence each. The prose sections of the brief stay the source for everything else.

## 2. Event log

The event log is the file `events.jsonl` in the same folder as the work brief. Each line is one JSON object. Lines are only ever appended; never rewrite or reorder the file. The orchestrator is its only writer.

### Events

| `type` | Write it when | Fields besides `t` and `type` |
|---|---|---|
| `step_start` | The orchestrator or a specialist starts a distinct piece of work | `id`, `phase`, `actor`, `title` |
| `step_end` | That work ends | `id`, `status`: `complete`, `partial`, `blocked`, or `cancelled` |
| `ask` | A question or gate is put to the developer | `id`, `phase`, `kind`: `fact` or `decision`, `level`: `check`, `your-call`, or `decide-carefully` (decision questions only), `title`, and `gate` when the question is a gate |
| `answer` | The developer answers | `id` (of the `ask`), `summary` |
| `input` | The developer gives evidence, a correction, or an instruction that was not asked for | `phase`, `summary` |
| `gate` | A gate changes | `gate`: `problem-agreed`, `solution-chosen`, or `outcome-checked`; `status`: `passed` or `reopened` |
| `phase` | The work moves to another phase, forwards or back | `from`, `to`, `reason` |

- `t` is the time in UTC, ISO 8601, to the second: `2026-12-07T09:14:05Z`.
- `actor` is `orchestrator`, `dd-researcher`, `dd-solution-architect`, `dd-reviewer`, or `dd-implementer`.
- Step IDs are `S1`, `S2`, …; question IDs are `Q1`, `Q2`, …. An ID is used once.
- A step is a piece of work worth seeing on a timeline: an investigation, a draft of the problem frame, an option comparison, an implementation slice, a review. Do not log single tool calls.

### Example

```json
{"t":"2026-12-07T09:00:10Z","type":"step_start","id":"S1","phase":"discover","actor":"dd-researcher","title":"Trace how the Monday report is built"}
{"t":"2026-12-07T09:12:40Z","type":"step_end","id":"S1","status":"complete"}
{"t":"2026-12-07T09:13:02Z","type":"ask","id":"Q1","phase":"discover","kind":"fact","title":"Who reads the Monday report, and what do they do next?"}
{"t":"2026-12-07T09:55:31Z","type":"answer","id":"Q1","summary":"Regional sales managers; they compare with last week"}
{"t":"2026-12-07T10:04:00Z","type":"ask","id":"Q2","phase":"define","kind":"decision","level":"decide-carefully","gate":"problem-agreed","title":"Agree the problem frame"}
{"t":"2026-12-07T13:10:12Z","type":"answer","id":"Q2","summary":"Agreed as drafted"}
{"t":"2026-12-07T13:10:20Z","type":"gate","gate":"problem-agreed","status":"passed"}
{"t":"2026-12-07T13:10:25Z","type":"phase","from":"define","to":"develop","reason":"Problem agreed"}
```

### Getting the time

Read the time from the system clock with a command each time you write an event. Never estimate or invent a timestamp, and never copy an earlier one.

```bash
date -u +%Y-%m-%dT%H:%M:%SZ
```

```powershell
(Get-Date).ToUniversalTime().ToString("yyyy-MM-ddTHH:mm:ssZ")
```

If the host cannot run commands, do not keep an event log; say so in the work brief.

### Rules

- Write the event when the thing happens, not in a batch afterwards. An `answer` is written when the developer's reply arrives, before acting on it; the time between `ask` and `answer` is the time the work waited for a person.
- Write `step_start` before the work it covers begins, and `step_end` when it ends. For a specialist, that is before delegating and when its report returns. The first `step_start` is written as soon as the effort level is chosen, before the first investigation.
- Never backdate. If a step was not logged when it started, write it with the current time and put "(logged late)" in its title, so the gap is visible instead of hidden.
- A loop back is one `phase` event with the earlier phase in `to`, plus a `gate` event with `reopened` for each gate that no longer holds.
- Keep titles and summaries short and free of secrets and personal data. The log may be shared.
- A malformed line must not stop the work. If you notice one, append a corrected event; do not edit the old line.
- Like the work brief, the log is working state. Follow the repository's convention on whether such files are committed; when there is none, leave it uncommitted.
