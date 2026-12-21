# Tree-of-Thoughts (ToT)

**In one line:** generate several candidate reasoning paths, score them, prune the weak ones and expand the promising ones, backtracking when a path fails.

## How it works

ToT is a **search procedure** over reasoning paths, not a single prompt:

1. **Generate** several first thoughts (candidate steps): the first level of the tree.
2. **Expand** each candidate with a next step, growing branches.
3. **Evaluate** each partial solution (e.g. a judge model answers "promising" or "unlikely").
4. **Prune** low-potential branches and keep expanding the best ones.
5. **Stop** when a branch reaches a good solution or a maximum depth; return the best-scoring one.

The loop of steps 2–4 repeats level by level (a one-level diagram is a simplification).

```mermaid
flowchart TD
  P[Problem] --> A[Thought A]
  P --> B[Thought B]
  P --> C[Thought C]
  A --> A1["A → next (score 0.8)"]
  B --> B1["B → next (score 0.2) ✂ pruned"]
  C --> C1["C → next (score 0.6)"]
  A1 --> S[Best solution]
```

## In practice

- Branching and scoring can be approximated with prompts, but **pruning and backtracking need orchestration code** (e.g. LangGraph or a custom loop).
- A common setup uses two agents: a **generator** that proposes next steps and an **evaluator** that rates them.
- Reasoning models now cover part of this natively; explicit ToT still wins when the problem has clear branches and a clear way to score them.

## Strengths and limits

- ✅ Explores **breadth**: good when many strategies are possible and the first one is often wrong.
- ⚠️ High cost: each level multiplies model calls (generate + evaluate per branch).
- ⚠️ Needs a reliable evaluation signal; a bad scorer prunes the right path.

**Use for:** complex planning, puzzles, multi-move games. **Skip for:** time-sensitive applications.

Next: [Reflexion](04-reflexion.md)
