# Start here: the learning path

Follow the five stages in order. Each one builds on the previous. Slide decks are quick visual introductions; the pages go deeper. Tips and decks are also collected under **Reference** for review.

![Learning stages](assets/img/learning-path.svg)

| Stage | Read | Watch (slides) |
|---|---|---|
| 1. Foundations | [LLM fundamentals](fundamentals/01-llm-basics.md), [Prompting and agent instructions](fundamentals/02-prompting-and-personas.md), [Workflow vs. AI Agent](tips/01-workflow-vs-agent.md) | [How an LLM works](slides/llm-basics.html), [AI workflow vs. agent](slides/workflow-vs-agent.html) |
| 2. Build | [The agent loop](architecture/01-agent-loop.md), [Tools and function calling](architecture/06-tools-and-function-calling.md), [Context engineering](architecture/07-context-engineering.md), [Structured outputs](architecture/08-structured-outputs.md), [Reasoning and planning](architecture/02-reasoning-and-planning.md), [Reasoning patterns](reasoning/index.md), [Memory and retrieval (RAG)](architecture/03-memory-and-rag.md), [Frameworks overview](frameworks/01-overview.md), [Comparing frameworks](frameworks/02-comparing-frameworks.md) | [Reasoning patterns](slides/reasoning-patterns.html), [How RAG works](slides/rag.html), [AI microservice anatomy](slides/microservice.html), [LangChain and LangGraph](slides/langchain-langgraph.html) |
| 3. Architecture and protocols | [Multi-agent patterns](architecture/04-multi-agent-patterns.md), [Human-in-the-loop](architecture/05-human-in-the-loop.md), [MCP: Basics](protocols/mcp-01-basics.md), [MCP: Building servers](protocols/mcp-02-building-servers.md), [A2A: Basics](protocols/a2a-01-basics.md), [Intermediate](protocols/a2a-02-intermediate.md), [Advanced](protocols/a2a-03-advanced.md) | [A2A deck](slides/a2a.html) |
| 4. Quality and production | [Evaluating agents](quality/01-evaluating-agents.md), [Security and governance](quality/02-security-and-governance.md), [LLM-as-judge and tracing](quality/03-judges-and-tracing.md), [Deployment and AgentOps](deployment/01-agentops.md), [Cost control and routing](deployment/02-cost-and-routing.md) | |
| 5. Labs | [Lab 1: Tool-using agent](labs/01-tool-using-agent.md), [Lab 2: A2A local lab](labs/02-a2a-local-lab.md), [Lab 3: A2A tester client](labs/03-a2a-tester.md) | [Lab 2 guided deck](slides/a2a-lab.html) |

Do Lab 1 right after stage 2 if you learn by doing; labs 2 and 3 pair with the A2A pages in stage 3.

## Planned topics

Embeddings in depth, workflow orchestration, advanced MCP (auth, remote hosting), tracing tool guides, Kubernetes and scaling, a full production lab.

!!! info "Contribute"
    Want to fill a gap? Open an issue or pull request on [GitHub](https://github.com/felipewind/ai-agent-engineering).
