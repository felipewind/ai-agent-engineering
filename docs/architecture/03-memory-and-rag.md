# Memory and retrieval (RAG)

**Level:** Intermediate · **Stage:** 2. Agent Development

A model only knows its training data and what is in its context window. Memory and retrieval let an agent use private, fresh, or long-lived information without retraining.

## Kinds of memory

| Kind | Holds | Typical storage | Lifetime |
|---|---|---|---|
| Working | Current messages, tool results, plan | Context window | One run |
| Episodic | What happened in past runs | Event log, summaries | Days to months |
| Semantic | Facts and preferences | Key-value store, vector or graph store | Long |
| Procedural | How to do things (playbooks, learned rules) | Prompt files, skills, tool definitions | Long, versioned |

## Retrieval-augmented generation

RAG fetches relevant passages at question time and places them in the prompt.

```mermaid
flowchart LR
  Q[Question] --> E[Embed query]
  E --> S[Search index]
  D[(Documents: chunk, embed, index)] --> S
  S --> R[Top passages]
  R --> P[Prompt with sources]
  P --> M[Model answer + citations]
```

**Embeddings** turn text into vectors so that similar meaning means nearby vectors. A vector database finds nearest neighbors quickly.

## Making retrieval good

- **Chunking:** split by meaning (sections, paragraphs) with a little overlap; too small loses context, too large dilutes relevance.
- **Hybrid search:** combine keyword search (exact names, codes) with vector search (paraphrases), then merge the rankings.
- **Reranking:** re-score the top candidates with a stronger model before using them.
- **Metadata filters:** restrict by date, tenant, or document type to cut noise and enforce access rules.
- **Citations:** return source ids so answers can be checked.

## Memory as a tool

Treat memory operations as tools the agent calls: `remember(fact)`, `recall(query)`, `forget(id)`. This keeps writes explicit and auditable. Graph stores help when relationships matter (who reports to whom); vector stores help for fuzzy recall; combining them is common.

## Keeping memory healthy

- **Summarize** old conversation turns instead of resending them.
- **Deduplicate and merge** near-identical facts.
- **Expire or forget** stale or low-value entries, and allow users to delete theirs.
- **Never store secrets or unnecessary personal data**; apply the same access rules as the source.

## Failure modes

| Symptom | Likely cause |
|---|---|
| Confident wrong answers | Poor retrieval or no grounding check |
| Missing obvious facts | Chunks too small or filters too strict |
| Cross-user leaks | Missing tenant filter on the index |
| Poisoned answers | Untrusted documents indexed without review ([security](../quality/02-security-and-governance.md)) |

Evaluate retrieval separately from generation: first check that the right passage was fetched, then check that the answer used it. See [Evaluating agents](../quality/01-evaluating-agents.md).
