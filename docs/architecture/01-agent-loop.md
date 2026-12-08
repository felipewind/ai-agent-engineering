# The agent loop

**Level:** Beginner–Intermediate · **Stage:** 2. Agent Development

An agent is a model running in a loop: it decides, acts through tools, observes the result, and repeats until it can answer or must stop. (If you are not sure you need an agent, read [Workflow vs. AI Agent](../tips/01-workflow-vs-agent.md) first.)

```mermaid
flowchart LR
  G[Goal] --> D{Decide}
  D -->|call a tool| T[Tool]
  T --> O[Observe result]
  O --> S[(State and memory)]
  S --> D
  D -->|done or limit hit| A[Answer]
```

## The parts

| Part | Role |
|---|---|
| Model | Chooses the next step from the current context |
| Tools | Functions and APIs the agent may call, described by name, purpose and input schema |
| State | What has happened in this run (messages, tool results, plan) |
| Memory | Information kept across runs: summaries, preferences, retrieved knowledge |
| Controller | Your code: runs the loop, validates calls, enforces limits |

## A minimal loop

```python
def run(goal, model, tools, max_steps=8):
    state = [{"role": "user", "content": goal}]
    for _ in range(max_steps):                      # hard limit: always
        step = model(state, tools=list(tools))      # returns a tool call or an answer
        if step["type"] == "answer":
            return step["content"]
        result = tools[step["name"]](**step["args"])  # validate args first
        state.append({"role": "tool", "name": step["name"], "content": str(result)})
    return "Stopped: step limit reached"
```

## Design decisions that matter

- **Limits:** cap steps, time and spend; decide what happens when a limit is hit.
- **Tool design:** few, well-named tools with narrow inputs beat many vague ones.
- **Planning:** let the model plan only when the task needs it; fixed steps are cheaper and more predictable.
- **State vs. memory:** keep run state small; store long-term memory outside the context and retrieve it on demand.
- **Human in the loop:** require approval for irreversible actions.

!!! warning "Failure modes"
    Infinite loops, repeating the same failing call, calling tools with invalid arguments, and context growing until quality drops. Each needs a guard in the controller.

**Next:** [Hands-on lab: a tool-using agent](../labs/01-tool-using-agent.md)
