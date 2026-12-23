# LLM-as-judge and tracing in depth

**Level:** Advanced · **Stage:** 4. Quality and production

[Evaluating agents](01-evaluating-agents.md) introduced test sets and tracing. This page goes deeper on two tools that make evaluation scale: model-based judges and traces.

## LLM-as-judge

A judge is a model that scores another model's output against criteria. Use it where exact-match checks are impossible (tone, helpfulness, faithfulness to sources).

### Make it reliable

- **Write a rubric.** Break "quality" into specific criteria with a small scale and a description of each score.
- **Judge one thing at a time.** Separate checks for correctness, grounding, and style beat one vague score.
- **Ask for reasoning, then a score,** and parse the score from a fixed field.
- **Prefer pairwise or reference-based comparison** when absolute scores drift.
- **Use a different model** than the one being judged where possible, to reduce self-preference.
- **Randomize order** in comparisons to avoid position bias.

### Calibrate

Have people label a sample (50–100 items is a start), compare the judge's scores with theirs, and refine the rubric until agreement is acceptable. Re-check periodically and when you change the judge model. Known biases include favoring longer answers and favoring answers from the same model family.

### Judge types

| Type | Question | Typical use |
|---|---|---|
| Grounding | Is every claim supported by the retrieved sources? | RAG answers |
| Rubric critic | Does it meet each listed criterion? | Reports, summaries |
| Trajectory | Were the tool calls sensible and necessary? | Agent runs |
| Safety/policy | Does it violate a rule? | Guardrails |

## Tracing

A **trace** is the full record of one run: every model call, tool call, input, output, latency, token count, and cost, linked in a tree of **spans**.

### Instrument

- Give each run a trace id and each step a span; propagate the id across services and agents.
- Attach metadata: user or session id, prompt version, model, environment.
- Redact secrets and personal data before storing.
- Capture human feedback and automatic scores on the trace so you can filter by them.

### Use traces to improve

1. Filter for failures, slow runs, and expensive runs.
2. Open a bad trace and find the first wrong step.
3. Add that case to your evaluation set.
4. Fix, then re-run the set and compare against the previous version.

Standards such as OpenTelemetry's generative AI conventions help keep traces portable across tools. Pair this with the monitoring practices in [Deployment and AgentOps](../deployment/01-agentops.md).
