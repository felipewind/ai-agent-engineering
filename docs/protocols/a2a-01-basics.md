# A2A basics: how agents talk to agents

<div class="keypoint" markdown>
**New: step-by-step slide deck.** [Open the A2A presentation](../slides/a2a.html){ target=_blank } and use the arrow keys to walk from first principles to the full message flow.
</div>

**A2A (Agent2Agent)** is an open protocol, now under the Linux Foundation, that lets AI agents built by different teams or frameworks discover each other and work together.

![A2A vs. MCP](../assets/img/a2a-basic.en.svg)

<div class="grid2" markdown>
<div class="card agent" markdown>
**A2A: agent ↔ agent**

Delegate a goal to another agent that decides how to do it. Agents stay opaque: you share results, not internals.
</div>
<div class="card workflow" markdown>
**MCP: agent ↔ tool**

Give one agent access to tools and data through a fixed interface. Deterministic calls, no autonomy on the other side.
</div>
</div>

## The pieces

- **Client agent:** asks for work.
- **Remote agent:** does the work and returns results.
- **Agent Card:** a JSON "business card" describing who the remote agent is, what it can do and how to reach it.
- **Task:** one unit of work with a state, from request to result.

## Do I need it?

Only if you have real agents (see [Tip 1](../tips/01-workflow-vs-agent.md)). A fixed workflow calling its own steps does not need A2A. Reach for it when agents owned by different teams or vendors must collaborate.

<div class="keypoint" markdown>
**Key takeaway:** MCP gives an agent hands (tools). A2A gives agents colleagues.
</div>

Next: [Intermediate](a2a-02-intermediate.md).

**Sources:** [Agent2Agent (A2A) Protocol](https://a2a-protocol.org) — specification and documentation.
