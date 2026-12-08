# AI Agent Engineer learning path

A suggested sequence, not a certification. It maps the existing guides to five stages and lists the gaps that are planned. Topics without a link do not exist yet.

![Five stages: Foundations, Development, Advanced Agents, Quality, Production](assets/img/learning-path.svg)

| Stage | Available now | Planned (gaps) |
|---|---|---|
| 1. Foundations | [LLM fundamentals](fundamentals/01-llm-basics.md), [Prompting and agent instructions](fundamentals/02-prompting-and-personas.md), [Tip 1: Workflow vs. Agent](tips/01-workflow-vs-agent.md) | Embeddings in depth, context engineering |
| 2. Agent Development | [The agent loop](architecture/01-agent-loop.md), [Reasoning and planning](architecture/02-reasoning-and-planning.md), [Memory and retrieval (RAG)](architecture/03-memory-and-rag.md), [Frameworks overview](frameworks/01-overview.md), [Lab 1: Tool-using agent](labs/01-tool-using-agent.md) | Workflow orchestration, framework-independent patterns, framework comparisons |
| 3. Advanced Agents | [MCP: Basics](protocols/mcp-01-basics.md), [MCP: Building servers](protocols/mcp-02-building-servers.md), [A2A: Basics](protocols/a2a-01-basics.md), [Intermediate](protocols/a2a-02-intermediate.md), [Advanced](protocols/a2a-03-advanced.md), [Multi-agent patterns](architecture/04-multi-agent-patterns.md), [Human-in-the-loop](architecture/05-human-in-the-loop.md) | MCP advanced (auth, remote hosting) |
| 4. Quality & Evaluation | [Evaluating agents](quality/01-evaluating-agents.md), [Security and governance](quality/02-security-and-governance.md), [LLM-as-judge and tracing](quality/03-judges-and-tracing.md) | Hands-on tracing tool guides |
| 5. Production | [Deployment and AgentOps](deployment/01-agentops.md), [Cost control and routing](deployment/02-cost-and-routing.md) | Kubernetes and scaling guides, a full production lab |

!!! info "Contribute"
    Want to fill a gap? Open an issue or pull request on [GitHub](https://github.com/felipewind/ai-agent-engineering).
