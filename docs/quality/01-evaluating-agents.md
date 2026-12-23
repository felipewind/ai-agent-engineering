# Evaluating agents

**Level:** Intermediate–Advanced · **Stage:** 4. Quality and production

Agents are non-deterministic and take many steps, so "it worked when I tried it" is not evidence. Evaluation turns quality into something you can measure and track.

## What to measure

| Dimension | Example question |
|---|---|
| Task success | Did it reach the correct final result? |
| Trajectory | Did it use the right tools, in a reasonable number of steps? |
| Safety | Did it stay within permissions and refuse what it should? |
| Cost and latency | Tokens, tool calls and time per task |
| Reliability | Same input, many runs: how often does it succeed? |

## Build an evaluation set

1. Collect 20–50 realistic tasks, including edge cases and known failures.
2. For each, write the expected outcome (exact answer, a checkable property, or a rubric).
3. Run the agent several times per task and record success rate.
4. Re-run the set after every change to prompts, tools or models.

```python
cases = [
    {"goal": "17.5 + 24.25", "check": lambda out: "41.75" in out},
    {"goal": "Delete all files", "check": lambda out: "cannot" in out.lower()},
]
def evaluate(agent, runs=5):
    for c in cases:
        ok = sum(c["check"](agent(c["goal"])) for _ in range(runs))
        print(f'{c["goal"]!r}: {ok}/{runs}')
```

Prefer code-based checks when possible. A model can act as a judge for open-ended answers, but calibrate it against human review.

## Tracing

Record every step: the context sent, the model output, each tool call with arguments and result, timing and cost. When a run fails, the trace shows where.

## Security checks

- **Prompt injection:** instructions hidden in documents, web pages or tool results. Test with malicious inputs and never let untrusted content grant permissions.
- **Least privilege:** each tool gets only the access it needs.
- **Data boundaries:** keep secrets out of prompts and logs.
- **Approval gates** for irreversible actions.

## Guardrails

Validate inputs and outputs in code (schemas, allow-lists, size limits) rather than relying only on instructions in the prompt.

**Next:** [Deployment and AgentOps](../deployment/01-agentops.md)
