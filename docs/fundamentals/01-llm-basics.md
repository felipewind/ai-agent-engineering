# LLM fundamentals for agent engineers

**New: beginner slide deck.** [How an LLM works](../slides/llm-basics.html){ target=_blank }: prompt → tokens → next-token prediction → feedback loop, with a temperature slider.

**Level:** Beginner · **Stage:** 1. Foundations

Every agent is built on a language model. You do not need the math, but you do need a working mental model of what the model sees, what it costs, and where it fails.

## Tokens and context windows

A model reads and writes **tokens** (word pieces), not characters or words. Everything you send, plus everything it answers, must fit in the **context window**. Tokens drive cost, latency and the limit on how much an agent can "remember" in one run.

!!! tip "Rule of thumb"
    Treat the context window as a budget. Instructions, tool descriptions, retrieved documents, conversation history and the answer all compete for it.

## Prompting

- Be explicit about the role, the task, the constraints and the output format.
- Show one or two examples when the format matters.
- Keep instructions stable and put changing data in clearly delimited sections.

## Structured outputs

Agents need machine-readable answers. Ask for JSON that follows a schema and **validate it in code**; retry or repair when validation fails. Never assume the model followed the format.

```python
import json

def parse_decision(text: str) -> dict:
    data = json.loads(text)                      # may raise: handle it
    assert data["action"] in {"search", "answer"}  # validate the contract
    return data
```

## Embeddings

An embedding turns text into a vector so that similar meanings are close together. They power semantic search and retrieval, a common way to give an agent knowledge that is not in its prompt.

## Context engineering

Context engineering is deciding **what goes into the context window at each step**: which instructions, which tools, which memories, which documents. Most agent quality problems are context problems.

??? question "Checklist: is my context healthy?"
    - Is every item relevant to the current step?
    - Is anything stale, duplicated or contradictory?
    - Is there room left for the answer?
    - Could a smaller, more specific context do the job?

## Where models fail

Hallucinated facts, ignored instructions in long contexts, and sensitivity to wording. Design for it: validate outputs, ground answers in retrieved sources, and evaluate (see [Evaluating agents](../quality/01-evaluating-agents.md)).

**Next:** [Agent architecture: the agent loop](../architecture/01-agent-loop.md)
