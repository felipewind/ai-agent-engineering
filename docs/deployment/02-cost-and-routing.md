# Cost control and model routing

**Level:** Intermediate–Advanced · **Stage:** 4. Quality and production

Agents multiply model calls, so cost and latency grow quickly. Treat them as design constraints from the start, next to quality.

## Where the money goes

Cost per run is roughly: (input tokens × input price) + (output tokens × output price) across every step, plus tool and infrastructure costs. Long loops, large contexts resent each step, and big tool outputs are the usual culprits.

## Levers, in rough order of payoff

1. **Use a workflow where an agent is not needed** ([Workflow vs. AI Agent](../tips/01-workflow-vs-agent.md)).
2. **Trim context.** Summarize history, return compact tool outputs, retrieve only top passages.
3. **Cache.** Reuse results for repeated tool calls, and place stable prompt content first so provider prompt caching can apply.
4. **Route by difficulty.** Send easy or high-volume steps to a small, fast model and hard ones to a stronger model.
5. **Cap the loop.** Maximum steps, tokens, wall time, and spend per run and per user.
6. **Batch** non-urgent work through cheaper asynchronous options where available.
7. **Parallelize** independent calls to cut latency (not cost).

## Model routing

| Strategy | How | Risk |
|---|---|---|
| Static by step | Fixed model per role (classifier small, planner large) | Needs a good split |
| Cascade | Try the cheap model; escalate if a check or confidence test fails | Extra latency on escalations |
| Router model | A small model or rules pick the target per request | Router mistakes; maintain it |
| Fallback | Switch model or provider on error or timeout | Behavior differences |

Always validate routing with your evaluation set: record quality, cost, and latency per route, and move traffic only when quality holds.

## Reliability patterns

- **Timeouts** on every call, with retries using exponential backoff and jitter.
- **Idempotency keys** so a retry never repeats a side effect.
- **Fallbacks** to another model or a degraded answer.
- **Budgets** that stop a run and report why, rather than silently overspending.
- **Alerts** on spend per user, per agent, and per day.

## Measure

Track cost per successful task (not per call), p50 and p95 latency, steps per run, and cache hit rate. Display them next to quality scores so trade-offs are explicit. See [Deployment and AgentOps](01-agentops.md).
