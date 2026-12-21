# ReAct (Reason + Act)

**In one line:** alternate a short thought, a tool action and an observation of the result, in a loop, until the goal is met.

## How it works

ReAct interleaves **thought** steps (what to do next, in natural language) with **action** steps (a tool call, an API query, an MCP call). After each action, the agent **observes** the result and reasons again with that new information.

```mermaid
flowchart LR
  Q[User goal] --> T[Thought]
  T --> A["Action (tool call)"]
  A --> O[Observation]
  O --> D{Goal achieved?}
  D -- No --> T
  D -- Yes --> F[Final answer]
```

## What makes it different from CoT

- The **feedback loop** is the difference, not the tool call. One CoT pass with a tool call inside is still one pass.
- ReAct is **reactive**: each next action depends on the latest observation, not on a global plan made up front.
- The loop (call model → run tool → return observation → call model again) lives in the **agent framework**, not in the model.

## Strengths and limits

- ✅ Recovers from wrong moves, uses fresh data, adapts the plan mid-task.
- ✅ The structural foundation of most production agents and multi-agent systems.
- ⚠️ Medium cost: every iteration is another model call. Cap iterations and tokens.
- ⚠️ No long-range view: for long tasks, keep an explicit plan in state (see [Sequential thinking](05-sequential-thinking.md)).

**Use for:** knowledge-intensive tasks, retrieval-augmented Q&A, anything needing tools. **Skip for:** tasks with no external tools.

Next: [Tree-of-Thoughts](03-tree-of-thoughts.md)
