# Reflexion

**In one line:** attempt, critique the attempt, then retry with the critique in context, until it passes a check or hits a retry limit.

## How it works

```mermaid
flowchart LR
  P[Problem] --> S["Solver attempts (often with CoT)"]
  S --> C{Check passes?}
  C -- Yes --> F[Accept answer]
  C -- No --> R["Critic writes feedback / hint"]
  R --> M{Retries left?}
  M -- Yes --> S
  M -- No --> X[Stop: best effort]
```

A typical implementation has a **solver** agent, a **critic** agent and some **deterministic code** for hard limits (max attempts, validators, tests). The critique can be a hint, an error analysis or a concrete suggestion, and it is injected into the solver's next prompt (for example through dynamic instructions).

## It is not learning

No weights change. The improvement comes from the model reading a richer context (its previous attempt plus the critique). Without explicit storage, nothing is remembered across sessions. To reuse lessons, save the hints in memory and load them for similar problems.

## Strengths and limits

- ✅ Explores **depth**: refines one path, usually cheaper than [Tree-of-Thoughts](03-tree-of-thoughts.md).
- ✅ Works well when failures are informative (tests, compiler errors, validators).
- ⚠️ Needs a way to tell right from wrong: known answers, tests or a rubric. A critic with no ground truth may approve mistakes.
- ⚠️ Medium–high cost: each retry is solver + critic calls.

**Use for:** iterative improvement, e.g. code debugging with hints. **Skip for:** one-shot questions.

Next: [Sequential thinking](05-sequential-thinking.md)
