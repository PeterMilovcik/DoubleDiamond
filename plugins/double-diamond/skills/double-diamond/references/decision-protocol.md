# Decision Protocol

How the orchestrator asks questions, sizes decisions, rates options, records decisions, and uses throwaway prototypes. The aim is that the developer spends attention where it changes the outcome and nowhere else.

## 1. Two kinds of question

Before asking anything, decide which kind of question it is.

| Kind | What it is | How to ask |
|---|---|---|
| **Fact question** | Something only the developer or their organisation knows: who uses the report, what the legal constraint is, what happened last time. | Say what you looked for and where you did not find it. Ask the plain question. Give **no recommendation and no guessed options**: a guess presented as an option invites the developer to pick something that is not true. |
| **Decision question** | A choice between options, where evidence and judgement can inform the answer. | Give the options, the trade-offs, and your recommendation, at the depth the triage level below calls for. |

Never ask a question the repository, the tests, the documentation, or a quick experiment can answer. Never answer a fact question yourself and record the answer as a fact; record it as an assumption until the developer confirms it.

## 2. Triage: stakes and closeness

Size every decision on two axes.

- **Stakes** are high when the decision is hard to reverse, changes what gets built or for whom, or touches a public API, a data model, security, privacy, cost, or compatibility. Otherwise stakes are low.
- **Closeness** is close when the options rate similarly against the success criteria, when the evidence is thin, or when the choice depends on the developer's preference. Otherwise the answer is clear.

| | Clear answer | Close call |
|---|---|---|
| **Low stakes** | **Routine.** Decide, record one line under Routine choices, and do not ask. | **Your call.** State your lean in one line. Ask only when the answer is a matter of the developer's taste and asking is cheap; otherwise take the lean and record it. |
| **High stakes** | **Check.** Give the recommendation and the one reason that carries it, and ask for a quick yes or no. | **Decide carefully.** Give two to four distinct options, rate them against the success criteria, name the weakest point of your recommendation, and wait for the answer. |

Rules:

- When you are unsure whether stakes are high, treat them as high.
- Do not lower a level to avoid interrupting, and do not raise one to look careful.
- Tell the developer the level when you ask, so they know how much attention the question needs.
- Ask the question that blocks progress first. Group the questions that are open at the same natural stopping point. While a question that does not block is open, keep working on what does not depend on it.
- The three gates (Problem agreed, Solution chosen, Outcome checked) are never Routine.

## 3. Rating options against the success criteria

In Develop, the columns of the comparison table are the success criteria agreed in Define, by ID. This keeps the comparison tied to the problem that was approved, not to criteria invented after an option became attractive.

- Rate each option against each criterion as **good**, **mixed**, **poor**, or **unknown**, with a few words of evidence in the cell.
- **Unknown** is an honest rating. Say what check or prototype would resolve it.
- Do not add the ratings up or convert them to a score.
- Trade-offs that no criterion covers go in a separate column. If one of them turns out to decide the choice, a criterion was missing: propose it to the developer instead of quietly using it.
- The recommendation always names its **weakest point**: the criterion on which the recommended option rates lowest, and how that will be handled.
- An option that rates poor on a criterion the developer called essential is not eligible unless the developer accepts that explicitly.

## 4. Decision records and dependencies

Give every recorded item a short ID so that other items can refer to it: `F1` for a verified fact, `A1` for an assumption, `AC1` for a success criterion, `D1` for a decision.

Record each Check and Decide carefully decision with:

- **ID and decision:** what was decided, in one sentence.
- **Level:** Check or Decide carefully.
- **Decided by:** the developer, or the orchestrator's recommendation with the developer's agreement.
- **Built on:** the IDs of the facts, assumptions, criteria, and earlier decisions it rests on.
- **Status:** Locked, Stale, or Replaced by `D<n>`.

Routine and Your call choices get one line each under Routine choices. They need no dependency tracking unless a later decision is built on one.

### Reopening a decision

Reopen a locked decision only on new evidence or at the developer's request, never because a later step became inconvenient. When a decision, a fact, an assumption, or a criterion changes:

1. Find every decision whose **Built on** lists the changed item, and every decision built on those.
2. Mark each of them **Stale**.
3. Tell the developer what changed, which decisions are stale, and which work already done rests on them.
4. Re-check each stale decision in dependency order. Either confirm it (status back to Locked, with a note) or replace it.
5. Do not continue work that rests on a stale decision until it has been re-checked. Work that does not depend on it can continue.

An assumption that turns out false is handled the same way: everything built on it is stale.

### Deferred decisions

A decision can be postponed when it does not block the next step. Record it under Deferred with a **reopen trigger**: the event or date at which it must be decided, for example "before the first slice touches the export format". When the trigger arrives, raise the decision before doing the work.

## 5. Throwaway prototypes

In Develop, a disposable prototype can answer a question that discussion cannot: whether an approach works at all, or which of two options the developer actually prefers once they see it.

Build one only when its result would change a Check or Decide carefully decision. State the question it answers before building it.

- Keep it apart from production code, in the work folder (for example `.agent-work/<work-item>/prototype/`) or on a clearly named branch, and say that it is disposable.
- Build the least that answers the question. No tests, no error handling, no polish beyond what the question needs.
- Mark every part you made up as **assumed**: sample data, invented wording, guessed behaviour of another system. The developer must be able to tell what is evidence and what is filler.
- Show it to the developer with the question it answers and what you observed. Record their feedback in the work brief.
- Feedback is evidence. If it contradicts a locked decision or the problem frame, reopen it using the procedure above.
- Do not promote prototype code into the product silently. If part of it is worth keeping, rebuild it in Deliver under the validation contract.
- Remove the prototype, or record where it was left, when the decision it served is locked.

## 6. Terms

When the work uses a word that people could read in two ways, or when two words are being used for one thing, record the term in the work brief with a one-line meaning and the words to avoid. Use the recorded term from then on, in the brief, in handoffs, and in code where it applies.

## Credit

The ideas of triaging decisions by stakes and closeness, rating options on fixed axes with a named weakest axis, tracking what each decision was built on, and marking assumed parts of a prototype follow the grill-with-ui skill (https://github.com/jasonku09/grill-with-ui, MIT). The text here is written for this skill and adapted to the Double Diamond.
