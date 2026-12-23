# Tools and function calling

**Level:** Beginner–Intermediate · **Stage:** 2. Build

An LLM only produces text. **Tools** are how an agent touches the real world: reading data, calling APIs, running code, sending messages. Function calling is the contract that lets the model ask for a tool instead of describing one.

## The contract

```mermaid
sequenceDiagram
  participant M as Model
  participant A as Agent code
  participant T as Tool
  M->>A: tool call (name + JSON arguments)
  A->>A: validate arguments, check permissions
  A->>T: execute
  T-->>A: result (or error)
  A-->>M: tool result in context
  M->>M: decide next step or answer
```

The model never executes anything. It emits a structured request; **your code** validates, authorizes and runs it, then returns the result as context for the next turn of [the agent loop](01-agent-loop.md).

## Designing a tool

A tool is an API whose only caller is a model. Design for that caller:

| Aspect | Guidance |
|---|---|
| Name | Verb + noun, unambiguous: `search_orders`, not `orders` or `do_search_v2` |
| Description | Say when to use it, when not to, and what it returns. The description is prompt, not documentation |
| Parameters | Few, typed, with enums and formats. Every optional parameter is a decision the model can get wrong |
| Result | Compact and structured. Return what the next decision needs, not the raw database row |
| Errors | Return errors as data the model can react to ("order 123 not found; check the id"), not stack traces |
| Side effects | Reads are cheap to retry; writes need idempotency keys and, for irreversible actions, [human approval](05-human-in-the-loop.md) |

## Failure modes to engineer for

- **Hallucinated arguments:** ids, dates and enum values the model invented. Validate against schema and reality before executing; reject with a message that teaches the correction.
- **Wrong tool choice:** usually a description problem. Overlapping tools confuse selection — merge them or sharpen the boundary in both descriptions.
- **Tool result poisoning:** text returned by a tool (a web page, a ticket, an email) can contain instructions. Treat tool output as untrusted data, never as commands; see [Security and governance](../quality/02-security-and-governance.md).
- **Runaway loops:** cap tool calls per task and per tool, and make repeated identical calls fail fast.
- **Silent partial failure:** if one of five parallel calls fails, say so in the result instead of letting the model assume success.

## How many tools?

Fewer, sharper tools beat many overlapping ones. Every tool definition costs context tokens on every turn and adds a selection decision. When the catalog grows, group tools by domain and load only the relevant group per task, or expose search-over-tools as a tool itself. Protocols such as [MCP](../protocols/mcp-01-basics.md) standardize how tools are described and served, but the design rules above apply either way.

**Lab:** [Lab 1: Tool-using agent](../labs/01-tool-using-agent.md).
Next: [Context engineering](07-context-engineering.md).
