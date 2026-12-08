# Prompting and agent instructions

**Level:** Beginner · **Stage:** 1. Foundations

An agent's instructions are the most important configuration you own. They define who the agent is, what it may do, and when it should stop. This page covers how to write them and how to control the model that reads them.

## What belongs in the instructions

| Section | Question it answers | Example |
|---|---|---|
| Role | Who is the agent and for whom? | "You are a support assistant for billing questions." |
| Scope | What is in and out of bounds? | "Do not give legal advice. Hand off refunds above 100." |
| Tool policy | When should each tool be used? | "Look up the order before answering any status question." |
| Output contract | What shape must the answer take? | "Reply with JSON matching the schema." |
| Stop rule | When is the job finished? | "Stop after one confirmed answer or two failed lookups." |

Keep each section short and testable. If you cannot imagine a test that would fail when the rule is broken, the rule is probably too vague.

## Techniques that help

- **Be specific and positive.** Say what to do, not only what to avoid.
- **Show examples.** One or two input/output pairs often beat a paragraph of description.
- **Separate data from instructions.** Wrap retrieved text or user input in clear delimiters and tell the model it is data, not commands.
- **Ask for structure.** Prefer schema-constrained output over free text whenever code consumes the result.
- **Order matters.** Put stable rules first and the changing task last; this also helps prompt caching.

## Common pitfalls

- Contradictory rules ("be brief" and "explain every step").
- Hidden assumptions the model cannot know (internal acronyms, unstated policies).
- One giant prompt doing five jobs. Split it into specialist agents or workflow steps.
- Tuning against one example. Keep a small set of cases and re-run all of them after every change.

## Controlling sampling

Models pick each token from a probability distribution. Two common knobs shape that choice:

- **Temperature** flattens or sharpens the distribution. Low values give consistent, repeatable behavior; high values give variety.
- **Top-p** limits choices to the smallest set of tokens whose probabilities add up to p.

For tool-calling agents, start low (near deterministic). Raise it only for creative tasks, and change one knob at a time.

## Typed outputs

When another program reads the answer, define a schema (fields, types, allowed values) and have the model fill it. Validate the result in your code and retry or fail clearly when it does not match. This turns a fuzzy text step into a dependable interface.

!!! tip "Treat prompts like code"
    Version them, review changes, and run your evaluation set before shipping. See [Evaluating agents](../quality/01-evaluating-agents.md).
