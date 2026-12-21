# Chain-of-Thought (CoT)

**In one line:** ask the model to write intermediate reasoning steps before it commits to a final answer.

## How it works

Without guidance, a non-reasoning model answers in a single forward pass and often short-circuits to a plausible but shallow answer. CoT prompting gives it a reusable thought process, so the output becomes a chain of steps that ends in the answer.

```mermaid
flowchart LR
  P[Problem] --> S1[Step 1] --> S2[Step 2] --> S3[Step 3] --> A[Answer]
```

## Example

A time-travel puzzle (from the book): Alex goes back 100 years to an event that lasts 10 days, arrives 3 days early, stays 6 days, jumps 50 years forward for 20 days, then returns for the end of the event. How many days did Alex spend in the past? Models often answer 6, 13 or 27. The right answer is **26**.

Appending a strategy like this helps:

```text
CoT reasoning strategy
Step 1: Define present day as Year 0, past as negative years.
Step 2: Map the traveler's journey: where he goes and how long he stays.
Step 3: Identify which periods count as "in the past" from the traveler's view.
Step 4: Track days spent during each visit to the past.
Step 5: Add up all days spent in the past before the event ends.
Step 6: Verify the sum includes all past time and excludes present/future time.
```

## Strengths and limits

- ✅ Cheap; works with a single prompt; the visible steps show *where* the reasoning went wrong.
- ⚠️ More tokens, more latency, longer output.
- ⚠️ It does not add new capability: it helps strong models more than it rescues weak ones. If it fails, adapt the steps to your model's style.
- ⚠️ No feedback from the world: if a step needs a fact the model does not have, use [ReAct](02-react.md).

**Use for:** logic and math puzzles, multi-constraint decisions. **Skip for:** simple factual questions.

Next: [ReAct](02-react.md)
