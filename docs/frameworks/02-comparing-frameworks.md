# Comparing frameworks without the hype

**Level:** Intermediate · **Stage:** 2. Build

This page compares **styles**, not products: names and rankings rot in months, while the trade-offs below stay. Use it with the [frameworks overview](01-overview.md) to run your own bake-off.

## The four styles, compared

| Criterion | Graph / state machine | Handoff-based | Role / crew based | Code-first (plain loop) |
|---|---|---|---|---|
| Control flow | Explicit nodes and edges | Agents decide transfers | Declared tasks, framework schedules | Your code, line by line |
| Best for | Production workflows, auditability | Conversational routing, support | Quick multi-role prototypes | Small agents, maximum control |
| Debugging | Step through states; replay checkpoints | Trace who held control and why | Hardest: emergent interaction | Ordinary debugger and tests |
| State handling | Built-in checkpointing is common | Conversation history | Shared memory abstractions | You own the schema |
| Human approval | Pause at a node | Awkward mid-handoff | Task-level only | Wherever you put the `if` |
| Lock-in risk | Medium: graph DSL | Low–medium | Medium–high: role/task model | Lowest |
| Learning curve | Steepest | Gentle | Gentle to start, hard to tune | None beyond your stack |

## Run a fair bake-off

1. **Pick one representative task** with tools, one failure case and one approval point. Toy demos hide every difference that matters.
2. **Implement it three ways:** your two finalists and one plain loop. Time-box each to the same hours.
3. **Score what you will live with:** lines of code you own, how a failure looks in traces, how you test a single step, how state survives a restart, how a human approves an action.
4. **Check maintenance signals:** release cadence, breaking-change policy, documentation quality, license, and whether the project survives its sponsor's strategy shifts.
5. **Price the exit.** Prompts, tools and evaluation sets kept outside the framework (see [avoiding lock-in](01-overview.md)) turn a rewrite into a port.

## Red flags

- The demo only works with the vendor's hosted model or cloud.
- State lives in opaque objects you cannot inspect, export or migrate.
- Tracing is a paid add-on and cannot export to standard backends.
- "Multi-agent" is mandatory even for a single loop with two tools.
- Breaking changes arrive without migration guides.

!!! note "Start plain"
    If a page of loop code plus [tools](../architecture/06-tools-and-function-calling.md) and [structured outputs](../architecture/08-structured-outputs.md) solves the task, a framework must earn its place against that baseline — not against a blank page.
