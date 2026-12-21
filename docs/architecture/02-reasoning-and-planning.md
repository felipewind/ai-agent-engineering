# Reasoning and planning

**Level:** Intermediate · **Stage:** 2. Agent Development

A model that answers in one shot often fails on multi-step problems. Reasoning and planning patterns give it room to think, check, and revise before or while it acts.

## Core patterns

| Pattern | Idea | Use when | Cost |
|---|---|---|---|
| Step-by-step reasoning | Ask for intermediate steps before the answer | Math, logic, multi-constraint decisions | Low |
| Reason + act (ReAct) | Alternate a short thought, a tool call, and an observation | Tasks that need fresh facts or side effects | Medium |
| Plan then execute | Draft the full plan first, then run each step | Long tasks with predictable steps | Medium |
| Branch and select | Explore several candidate paths, score them, keep the best | Puzzles and search-like problems with a checkable goal | High |
| Reflect and retry | After a failure or draft, critique it and try again with that critique in context | Tasks with a clear success test | Medium–High |

```mermaid
flowchart LR
  T[Thought] --> A[Action: tool call]
  A --> O[Observation]
  O --> T
  O --> F[Final answer]
```

## Choosing a pattern

1. Start with the simplest one that could work (plain step-by-step, or ReAct if tools are needed).
2. Add planning only when runs drift or repeat work.
3. Add branching or reflection only when you have an automatic check (tests, a validator, a rubric) to decide which result is better.
4. Measure: each pattern multiplies tokens and latency. Compare success rate against cost on your own cases.

## Planning in practice

- Keep the plan as **data** in state (a list of steps with status), not buried in prose.
- Let the controller **re-plan** when a step fails or new facts appear.
- Cap iterations and tokens so a bad plan cannot loop forever.
- Prefer small, verifiable steps; each one should produce something you can check.

## Three nested loops

It helps to see agent behavior at three scales:

1. **Inner loop:** one decision cycle (observe, decide, act, learn from the result).
2. **Task loop:** repeat the inner loop until a termination gate says the goal is met or a budget is exhausted.
3. **Meta loop:** an orchestrator that assigns tasks to several agents and reviews the combined result.

A good termination gate checks evidence (is the required output present and valid?) instead of trusting the model's statement that it is done.

!!! note "Dedicated reasoning models"
    Some models reason internally before answering. You still need limits, tools, and evaluation around them; the loop does not go away.

Deep dive: [Reasoning patterns](../reasoning/index.md) (CoT, ReAct, Tree-of-Thoughts, Reflexion, sequential thinking).

Next: [The agent loop](01-agent-loop.md), [Memory and retrieval](03-memory-and-rag.md).
