# Reasoning and planning patterns

A **reasoning pattern** is a structure you build around an LLM so it works through a problem in steps instead of jumping to a shallow answer. The pattern shapes and biases how the model reasons; it does not control it. The same agent can still produce different traces on different runs.

This section covers four reasoning patterns (CoT, ReAct, Tree-of-Thoughts, Reflexion) plus one complementary mechanism, the Sequential Thinking MCP, which works as external planning memory. They can be combined. Each one adds tokens and latency, so pick the simplest one that solves your task.

| Pattern | Core idea | Best for | Cost | Avoid when |
|---|---|---|---|---|
| [Chain-of-Thought](01-chain-of-thought.md) | One linear pass of intermediate steps before the answer | Logic and math problems, multi-constraint decisions | Low | Simple factual questions |
| [ReAct](02-react.md) | Loop of Thought → Action (tool) → Observation | Tasks that need fresh facts or tools (e.g. RAG Q&A) | Medium | No external tools are needed |
| [Tree-of-Thoughts](03-tree-of-thoughts.md) | Branch into several candidate paths, score, prune, backtrack | Complex planning, puzzles, games | High | Time-sensitive applications |
| [Reflexion](04-reflexion.md) | Try, critique the result, retry with the critique in context | Iterative improvement (e.g. debugging with hints) | Medium–High | One-shot questions |
| [Sequential thinking](05-sequential-thinking.md) | Store numbered, revisable thoughts in an external scratchpad (MCP tool) | Long, multi-step planning that needs revision | Medium | Short tasks a single pass can handle |

```mermaid
flowchart LR
  Q{Does the task need tools or fresh data?} -- No --> C[Chain-of-Thought]
  Q -- Yes --> R[ReAct]
  R --> D{Still unreliable?}
  C --> D
  D -- "Many possible paths, checkable goal" --> T[Tree-of-Thoughts]
  D -- "First try fails but the error is informative" --> X[Reflexion]
  D -- "Long plan that must be revised" --> S[Sequential thinking]
```

## How the patterns relate

- **CoT** reasons in a single pass, with no feedback from the outside world.
- **ReAct** closes the loop: each observation feeds the next thought. It is the foundation of most production agents.
- **Tree-of-Thoughts** explores **breadth** (many paths in parallel); **Reflexion** explores **depth** (one path, revised).
- **Sequential thinking (MCP)** is not a reasoning pattern itself but a **complementary mechanism (planning memory)**: it gives any of the above an external memory for the plan, so the agent can revise or branch its own thoughts.
- Advanced patterns build on the simpler ones: ToT branches are often CoT chains, and Reflexion's attempts often use CoT or ReAct.

!!! note "Reasoning models"
    Models with a built-in thinking phase (extended thinking, reasoning modes) already produce intermediate steps without CoT prompting. You still design the structure around them: tools, loops, limits, critics and evaluation do not go away.

**Source:** based on *AI Agents in Action, 2nd ed.* (Micheal Lanham, Manning, 2026), chapter 5. See also [Reasoning and planning](../architecture/02-reasoning-and-planning.md) and [Tip 2](../tips/02-reasoning-patterns.md).
