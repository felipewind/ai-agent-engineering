# Multi-agent patterns

**Level:** Intermediate–Advanced · **Stage:** 3. Architecture and protocols

Start with one agent. Split into several only when a single prompt or tool set becomes too broad to behave reliably, or when parts of the work need different permissions, models, or owners.

## Three shapes

```mermaid
flowchart LR
  subgraph Pipeline
    A1[Agent A] --> A2[Agent B] --> A3[Agent C]
  end
  subgraph Orchestrator
    O[Orchestrator] --> W1[Worker 1]
    O --> W2[Worker 2]
    O --> W3[Worker 3]
  end
  subgraph Team
    P1[Peer 1] <--> P2[Peer 2]
    P2 <--> P3[Peer 3]
    P1 <--> P3
  end
```

| Shape | How it works | Good for | Watch out for |
|---|---|---|---|
| Pipeline | Fixed order; each agent hands its output to the next | Draft, review, publish flows | Errors propagate downstream |
| Orchestrator (hub and spoke) | One coordinator delegates and merges | Tasks that split into independent parts | Coordinator becomes a bottleneck |
| Team (peers) | Agents negotiate or debate directly | Open-ended or creative problems | Hard to predict, costly, can loop |

Prefer the most constrained shape that solves the problem.

## Handoffs

A **handoff** transfers control (and relevant context) from one agent to another, for example from a triage agent to a billing specialist. Good handoffs:

- pass only the context the next agent needs, not the whole history;
- state the reason and the expected result;
- are visible in traces so you can see who decided what;
- have a way back or an escalation path when the specialist cannot finish.

## How agents share information

| Mechanism | Idea | Trade-off |
|---|---|---|
| Message passing | Send explicit messages or task objects | Clear, auditable; more tokens |
| Shared state / blackboard | Read and write a common store | Simple; needs conflict rules |
| Protocols | Standard tool and agent interfaces ([MCP](../protocols/mcp-01-basics.md), [A2A](../protocols/a2a-01-basics.md)) | Interoperable across vendors; setup effort |

## Guardrails between agents

Validate at the boundaries: check inputs before an agent starts and outputs before they are passed on. A guardrail can be plain code (schema check, regex, allow-list) or a small checking agent that scores relevance, safety, or policy compliance. Run cheap checks first, and block or escalate on failure.

## Design checklist

- Each agent has one clear job, a minimal tool set, and its own limits.
- One agent owns the final answer to the user.
- Total steps, tokens, and wall time are capped for the whole system, not only per agent.
- Every handoff and tool call is traced.
- You can run each agent alone in tests.

See also [Security and governance](../quality/02-security-and-governance.md).
