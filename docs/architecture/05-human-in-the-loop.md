# Human-in-the-loop

**Level:** Intermediate · **Stage:** 3. Architecture and protocols

Autonomy is a dial, not a switch. Human-in-the-loop (HITL) design decides where a person approves, corrects, or takes over, so that risky steps are never fully unattended.

## Where to put a human

| Pattern | Human role | Example |
|---|---|---|
| Approval gate | Approve or reject before an action runs | Confirm a payment or an outbound email |
| Review and edit | Modify a draft before it is used | Edit a generated report |
| Clarification | Answer a question the agent cannot resolve | "Which account did you mean?" |
| Escalation | Take over when confidence is low or limits are hit | Hand a hard support case to staff |
| Monitoring | Watch and intervene asynchronously | Dashboard with a pause button |

## Deciding what needs approval

Rate each action on **impact** (cost, harm, visibility) and **reversibility**. Auto-run low-impact reversible steps; gate high-impact or irreversible ones. Start strict, then relax rules for actions that prove safe in your traces.

## Implementation notes

- **Pause and resume.** Persist the full run state at the gate, so approval can arrive minutes or days later and the run continues from the same point.
- **Show enough to decide.** Present the exact action, arguments, and reason, not a vague summary.
- **Bound the wait.** Define timeouts and a safe default (usually "do nothing").
- **Record decisions.** Store who approved what and when for audit.
- **Avoid approval fatigue.** Too many prompts teach people to click "yes". Batch low-risk items and keep gates for what matters.
- **Learn from edits.** Corrections are valuable evaluation data ([Evaluating agents](../quality/01-evaluating-agents.md)).

!!! warning "Approval is not a security boundary alone"
    A person can be fooled by a convincing agent output. Combine HITL with least privilege and sandboxing ([Security and governance](../quality/02-security-and-governance.md)).
