# Structured outputs

**Level:** Beginner–Intermediate · **Stage:** 2. Build

Free text is for humans. When the next step is code — a database write, a UI, another agent — the model should return **data with a schema**, validated before anything acts on it. Structured outputs turn "parse and pray" into a contract.

## The contract

```mermaid
flowchart LR
  S[JSON schema] --> M[Model]
  M --> V{Validate}
  V -- ok --> C[Your code]
  V -- invalid --> R[Repair: send error back, retry capped]
  R --> M
```

1. **Define the schema first.** Fields, types, enums, required vs. optional, numeric ranges. The schema is the specification; field descriptions are instructions to the model.
2. **Ask for JSON matching the schema**, using your provider's structured-output or tool-calling mechanism when available — it constrains generation far better than "please reply in JSON".
3. **Validate anyway.** Schema-valid is not the same as true: check ids exist, totals add up, dates are sane, enum values are allowed for this user.
4. **Repair with a cap.** On validation failure, send the specific error back and retry a bounded number of times; then fall back or escalate instead of looping.

## Design rules

| Rule | Why |
|---|---|
| Flat beats nested | Deep nesting multiplies the ways to be invalid |
| Enums over free strings | `status: "pending" \| "paid" \| "failed"` cannot be misspelled into a new state |
| Optional means "may be absent" | Do not make the model invent values for required fields it cannot know; allow `null` with a reason field |
| One schema per decision | A giant schema for every task invites cross-field contamination; split by step |
| Version the schema | Consumers break when fields change; treat it like an API |
| Keep reasoning outside | If you need rationale, ask for it in a separate field or step, not mixed into the data |

## Where it fits

- **Tool arguments** are structured outputs with side effects — see [Tools and function calling](06-tools-and-function-calling.md).
- **Extraction** (invoices, tickets, forms) is the classic case: schema in, rows out, humans review low-confidence fields — see [Human-in-the-loop](05-human-in-the-loop.md).
- **Agent-to-agent messages** need schemas both sides can validate; protocols such as [A2A](../protocols/a2a-01-basics.md) standardize the envelope.

!!! warning "Valid JSON, wrong facts"
    Structured output guarantees shape, not truth. A perfectly valid `{"total": 41.75, "currency": "USD"}` can still be the wrong total in the wrong currency. Ground values in tools and retrieval, and evaluate with real cases — see [Evaluating agents](../quality/01-evaluating-agents.md).

Next: [Reasoning and planning](02-reasoning-and-planning.md).
