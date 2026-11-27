# Debate Protocol

The goal is a better decision, not a winner. The format below makes weak arguments obvious and strong ones easy to act on.

## Round structure
| Round | Who | What | Output |
|---|---|---|---|
| 0 | All five, in isolation | Research and propose without reading the others | `proposals/<role>.md` |
| 1 | All five | Read every proposal, then challenge it | entries appended to `debate.md` |
| 2 | Each agent that was challenged | Respond: concede, rebut or revise | responses in `debate.md`, plus revised proposals |
| Decision | Reviewer | Synthesize and decide, or escalate | `decision.md` |

Two rounds at most. If a BLOCKER is still open after round 2, the Reviewer either decides it (when it's cheap and reversible) or puts it to the user under *Needs your call*.

## Critique entry format
```
### [R1] <from> → <to>: <short title>
Severity: BLOCKER | MAJOR | MINOR
Steelman: <their position, stated so they'd agree with it, in one sentence>
Challenge: <what's wrong, and the concrete failure scenario>
Evidence: <file:line | URL (with date) | calculation | benchmark | WCAG/OWASP id>
Alternative: <what to do instead, and what it costs>
```

## Response entry format
```
### [R2] <from> re: <title>
Response: CONCEDE | REBUT | REVISE
Reasoning: <the new evidence, or what changed your mind>
Change: <the exact change to the proposal, or "none">
```

## Rules
- **Coverage.** In round 1, each agent must challenge at least two other proposals, and must name at least one thing it would keep from each proposal it reads. Silence isn't agreement.
- **Lane discipline, with cross-lane licence.** Argue hardest in your own lane, but you're expected to raise cross-lane issues: Designer on cost, Engineer on UX regressions, Analyst on scope, QA on everything.
- **No vague objections.** "This might not scale" gets sent back. "At 2k writes/s the single Postgres primary hits its IOPS ceiling (calc: …)" stands.
- **No pile-ons.** If your point has already been made, add new evidence or stay out.
- **Concession is a strength.** A fast CONCEDE with the reason is better than a weak REBUT.
- **Ties.** The Reviewer weighs evidence quality, the cost of being wrong and reversibility. Seniority and repetition count for nothing.
- **Agent-team transport.** Direct messages are fine for quick clarifications. Anything that changes a position must be written into `debate.md` so the decision record stays complete.

## The Reviewer's disagreement table (goes in `decision.md`)
| Topic | Position A (who) | Position B (who) | Evidence quality | Cost if wrong | Reversible? | Decision |
|---|---|---|---|---|---|---|
