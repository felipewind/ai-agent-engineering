# Context engineering

**Level:** Intermediate · **Stage:** 2. Build

Prompting writes one message. **Context engineering** designs everything the model sees on every turn: instructions, conversation history, tool definitions and results, retrieved documents, state and examples — and decides what to leave out. Most "the model got dumber" bugs are context bugs.

## What competes for the window

| Layer | Contents | Typical failure |
|---|---|---|
| System instructions | Role, rules, output format | Grows into a rulebook nobody can follow; rules contradict each other |
| Tool definitions | Names, descriptions, schemas | Dozens of tools eat the budget before the task starts |
| History | Prior turns, tool calls and results | Old, irrelevant turns drown the current goal |
| Retrieved data | RAG chunks, files, records | Too much, too little, or stale — see [Memory and retrieval](03-memory-and-rag.md) |
| Working state | Plan, checklist, intermediate results | Kept only in prose, so the model loses track of what is done |
| Examples | Few-shot demonstrations | Examples that contradict the instructions teach the wrong lesson |

## Principles

1. **Budget deliberately.** Know roughly how many tokens each layer may use, and measure. Context is a resource with a price and a quality curve: more is not better past the point of relevance.
2. **Put the goal where it survives.** Restate the task and the current step near the end of the context, not only in the first message of a long history.
3. **State as data.** Keep the plan, decisions and completed steps in structured state your code manages, and inject a compact rendering each turn. Prose history is a lossy database.
4. **Summarize, don't just truncate.** When history grows, compress old turns into decisions, facts and open questions. Dropping the middle silently deletes constraints.
5. **Retrieve just in time.** Fetch documents and records when the step needs them instead of preloading everything "just in case".
6. **Isolate sub-tasks.** A sub-agent or a fresh call with a clean, minimal context often beats one giant context carrying every detail — see [Multi-agent patterns](04-multi-agent-patterns.md).
7. **Mark trust levels.** Instructions from you, data from tools and text from users are different kinds of content. Delimit them clearly so the model — and your filters — can tell them apart.

## Debugging context

When an agent misbehaves, read the exact context it received before changing the prompt. Log it per turn (with secrets masked), and check: Was the needed fact present? Was it contradicted by something newer or older? Was it buried under tool output? Tracing this is covered in [LLM-as-judge and tracing](../quality/03-judges-and-tracing.md).

!!! note "Context rot"
    Long contexts degrade attention: facts in the middle get used less reliably than facts at the start or end. Shorter, curated context usually beats a bigger window filled with everything you have.

**Sources:** [Effective context engineering for AI agents](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents) (Anthropic).

Next: [Reasoning and planning](02-reasoning-and-planning.md).
