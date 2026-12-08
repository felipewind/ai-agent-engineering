# Frameworks: a vendor-neutral overview

**Level:** Intermediate · **Stage:** 2. Agent Development

Agent frameworks package the loop, tool calling, state, tracing, and multi-agent wiring so you do not rebuild them. They are optional: the loop in [The agent loop](../architecture/01-agent-loop.md) fits in a page of code.

## What frameworks typically provide

| Capability | What to look for |
|---|---|
| Model abstraction | Switch providers without rewriting agents |
| Tool definition | Typed schemas generated from functions |
| State and memory | Checkpointing, persistence, resume after failure |
| Orchestration | Graphs, handoffs, or role-based teams |
| Guardrails | Input and output validation hooks |
| Tracing | Built-in spans and export to standard backends |
| Protocol support | MCP and A2A clients or servers |
| Deployment | Streaming, async, and server wrappers |

## Orchestration styles

- **Graph or state machine:** you define nodes and edges; explicit and testable, good for production workflows.
- **Handoff-based:** agents transfer control to one another; light and conversational.
- **Role or crew based:** declare roles and tasks; quick to prototype, less control over flow.
- **Code-first loops:** plain functions plus a small library; maximum control, more to build yourself.

## How to choose

1. List your hard requirements (languages, hosting, compliance, persistence, human approval).
2. Prototype the same small task in two candidates and one plain implementation.
3. Compare code size, debuggability, trace quality, and how easily you can test each step.
4. Check maintenance signals: release cadence, documentation, community, license.
5. Keep your prompts, tools, and evaluation set **outside** the framework so you can switch.

## Avoiding lock-in

- Put business logic in plain functions; let the framework only call them.
- Expose tools through [MCP](../protocols/mcp-01-basics.md) so any client can use them.
- Keep state in your own storage, with a documented schema.
- Wrap the model call behind one small interface.

!!! note "No product ranking here"
    The landscape changes fast. This guide stays neutral and focuses on criteria; check each project's current documentation before you decide.
