# War Room Templates

Copy a section, fill it in, and delete any guidance line in *italics*. Leave no section empty: write "N/A, because …" when one doesn't apply.

---

## brief.md
```markdown
# Brief: <name>
Date: <YYYY-MM-DD> · Mode: build | audit | report

## The ask
<the user's words, quoted, plus one-paragraph restatement>

## Users and context
## Must-have outcome
## Constraints
Stack: · Budget: · Deadline: · Hosting: · Compliance:
## Definition of done
- [ ] ...
## Out of scope
```

---

## decision.md (ADR)
```markdown
# Decision: <title>
Status: Proposed | Approved by user on <date> | Superseded
Deciders: user (final), wr-reviewer (synthesis)

## Context
*What forces are at play: from the brief, the proposals and the debate.*

## Disagreement table
| Topic | Position A (who) | Position B (who) | Evidence quality | Cost if wrong | Reversible? | Decision |
|---|---|---|---|---|---|---|

## Decision
*The chosen approach in concrete terms: architecture, stack with versions, design direction, scope for v1, metrics.*

## Rejected alternatives
| Option | Why it lost |
|---|---|

## Consequences
Positive: · Negative / accepted trade-offs: · Follow-ups:

## Risks
| Risk | Likelihood | Impact | Mitigation | Owner |
|---|---|---|---|---|

## File-ownership map (build)
| Path / glob | Owner | Notes |
|---|---|---|

## Milestones
| # | Deliverable | Owner(s) | Exit criteria |
|---|---|---|---|

## Needs your call
1. <question>: options A / B, with the Reviewer's recommendation and why.

## Recorded dissent
*Who disagreed with the final call, and why. Kept for posterity.*
```

---

## qa-matrix.md
```markdown
# QA matrix: <name>
## Risk register
| # | Risk | L | I | Mitigation |
## Strategy
| Level | Tool | Scope | Approx. count |
## Edge cases
| ID | Category | Case | Expected | Level | Priority |
## Quality gates
```

---

## analytics-plan.md
```markdown
# Analytics plan: <name>
## North star · Inputs · Guardrails
## Event taxonomy
| Event (object_action) | Trigger | Properties (type) | PII? | Owner file |
## Use & misuse cases
| Actor | Scenario | Impact | Likelihood | Mitigation | Owner |
## Kill criteria
```

---

## review.md
```markdown
# Review: <name>
**Verdict:** SHIP | SHIP WITH FIXES | DO NOT SHIP — <one sentence>

## Scorecard
| Area | Score (1–5) | Why |
|---|---|---|
| Architecture & scalability | | |
| Security | | |
| Code quality | | |
| UX & visual craft | | |
| Accessibility | | |
| Test depth | | |
| Measurability | | |
| Business soundness | | |

## Findings
| Sev | Area | Location | Problem | Evidence | Required fix |

## What's genuinely good
## Follow-ups after launch
```
