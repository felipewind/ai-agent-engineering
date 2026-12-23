# Lab 1: a tool-using agent

**Level:** Beginner–Intermediate · **Time:** ~30 minutes · **Stage:** 5. Labs

**Goal:** build a small agent that answers questions by calling tools, with a step limit and logging. It is provider-neutral: you plug in any model client behind one function.

**Prerequisites:** Python 3.10+. Read [The agent loop](../architecture/01-agent-loop.md) first. Runnable code with tests lives in [`labs/tool-using-agent`](https://github.com/felipewind/ai-agent-engineering/tree/main/labs/tool-using-agent) and runs offline with a scripted demo model — plug in any LLM that supports tool calling when you are ready.

## 1. Define tools

```python
import datetime

def get_time() -> str:
    return datetime.datetime.now(datetime.timezone.utc).isoformat()

def add(a: float, b: float) -> float:
    return a + b

TOOLS = {"get_time": get_time, "add": add}
```

Describe each tool to the model with a name, a one-line purpose and a JSON schema for the inputs (the exact format depends on your model client).

## 2. Wrap your model behind one function

```python
def call_model(messages, tool_specs):
    """Return {"type": "answer", "content": str}
    or {"type": "tool", "name": str, "args": dict}."""
    raise NotImplementedError("adapt your model client here")
```

Keeping this boundary is what makes the agent vendor-neutral: swapping providers changes only this function.

## 3. Run the loop with guards

```python
import json

def run(goal, max_steps=6):
    messages = [{"role": "user", "content": goal}]
    for i in range(max_steps):
        step = call_model(messages, list(TOOLS))
        print(f"step {i}: {json.dumps(step)[:120]}")      # simple tracing
        if step["type"] == "answer":
            return step["content"]
        if step["name"] not in TOOLS:
            messages.append({"role": "tool", "content": "unknown tool"}); continue
        try:
            out = TOOLS[step["name"]](**step["args"])
        except Exception as e:                            # report errors to the model
            out = f"error: {e}"
        messages.append({"role": "tool", "name": step["name"], "content": str(out)})
    return "Stopped: step limit reached"
```

## Expected outcome

`run("What is 17.5 + 24.25, and what time is it in UTC?")` should print two tool steps and then a final answer containing `41.75` and a timestamp.

## Extend it

- Add a tool that can fail and check that the agent recovers.
- Add an approval prompt before a tool with side effects.
- Write 5 test goals with expected outcomes (see [Evaluating agents](../quality/01-evaluating-agents.md)).
