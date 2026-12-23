# Deployment and AgentOps

**Level:** Advanced · **Stage:** 4. Quality and production

Shipping an agent is shipping a long-running, non-deterministic, tool-wielding service. Treat it like any production system, plus a few agent-specific concerns.

## Deployment checklist

- **Package** the agent as a service behind an API; keep model client, tools and config separate.
- **Containerize** it (for example with a container image) so environments match; orchestrate with whatever platform you already run.
- **Configuration and secrets** come from the environment, never from the prompt or the repo.
- **Timeouts and limits:** per-run step, time and spend caps, plus rate limits per user.
- **Idempotency:** retries must not repeat side effects (payments, emails).
- **Version everything:** prompts, tool schemas, model identifiers and evaluation sets.

## Observability

Collect, per run: trace of steps, tool calls, latency, token usage, cost, and outcome. Alert on error rate, cost spikes and runs that hit limits.

## Release safely

```mermaid
flowchart LR
  C[Change] --> E[Run evaluation set] --> S[Staging] --> K[Canary / small traffic] --> P[Full rollout]
  K -->|metrics regress| R[Rollback]
```

Model or prompt changes can alter behavior without any code change, so gate them behind the same evaluation as code.

## Cost and scaling

- Cache what is deterministic; route simple tasks to cheaper models.
- Shrink context: summarize history, retrieve instead of pasting.
- Scale workers horizontally; use queues for long runs.

## AgentOps loop

Observe production traces → find failures → add them to the evaluation set → fix → release. This loop is what keeps an agent improving after launch.

See also: [Evaluating agents](../quality/01-evaluating-agents.md).
