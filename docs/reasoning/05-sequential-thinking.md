# Sequential thinking (MCP)

!!! info "Complementary mechanism (planning memory)"
    Unlike CoT, ReAct, ToT and Reflexion, this is not a reasoning pattern. It is a tool that stores thoughts and plans so any of those patterns can keep state across steps.

**In one line:** give the agent an external scratchpad (an MCP tool) where it writes numbered thoughts it can revise, branch and extend while it works.

## How it works

Anthropic's reference **Sequential Thinking MCP server** (`@modelcontextprotocol/server-sequential-thinking`) exposes a single tool. The name is a bit misleading: the server does **no thinking**. It stores the outputs of the agent's thinking, which the agent rereads on each step to keep continuity across calls.

Each tool call carries one thought plus metadata:

| Field | Meaning |
|---|---|
| `thought` | The current step: analysis, hypothesis, verification, change of approach |
| `thought_number` / `total_thoughts` | Position and current estimate (can go up or down) |
| `next_thought_needed` | `true` until the agent is really done |
| `is_revision` / `revises_thought` | Marks a thought that corrects an earlier one |
| `branch_from_thought` / `branch_id` | Starts an alternative line of reasoning |

```mermaid
flowchart LR
  A[Agent] -- "thought #1..n" --> ST[(Sequential Thinking MCP)]
  ST -- "history of thoughts" --> A
  A --> D{next_thought_needed?}
  D -- Yes --> A
  D -- No --> F[Final answer / plan]
```

## Minimal setup (OpenAI Agents SDK, Python)

```python
from agents import Agent
from agents.mcp import MCPServerStdio

thinking = MCPServerStdio(
    name="sequential-thinking",
    params={"command": "npx",
            "args": ["-y", "@modelcontextprotocol/server-sequential-thinking"]},
)
agent = Agent(name="Planner",
              instructions="Plan step by step with the sequential thinking tool.",
              mcp_servers=[thinking])
```

## Why it helps

- Turns the plan into **data outside the model** (the LLM has no persistent state between calls).
- Combines ideas from the other patterns: CoT-style steps, Reflexion-style revisions and ToT-style branches.
- Makes long reasoning **inspectable**: you can trace every thought.

## Limits

- ⚠️ More tool calls means more tokens and latency.
- ⚠️ The agent decides when to use it; the tool description and instructions matter.

**Use for:** long, multi-step planning that may need revision. **Skip for:** short tasks a single pass can solve.

Back to: [Reasoning patterns overview](index.md)
