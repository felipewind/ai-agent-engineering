# Comece aqui: a trilha de aprendizado

Siga as cinco etapas na ordem. Cada uma se apoia na anterior. Os slides são introduções visuais rápidas; as páginas aprofundam. Dicas e apresentações também estão reunidas em **Referência**, para revisão.

![Etapas de aprendizado](assets/img/learning-path.pt.svg)

| Etapa | Leia | Assista (slides) |
|---|---|---|
| 1. Fundamentos | [Fundamentos de LLMs](fundamentals/01-llm-basics.md), [Prompts e instruções do agente](fundamentals/02-prompting-and-personas.md), [Workflow vs. Agente de IA](tips/01-workflow-vs-agent.md) | [Como uma LLM funciona](slides/llm-basics.html), [Workflow com IA vs. agente](slides/workflow-vs-agent.html) |
| 2. Construir | [O loop do agente](architecture/01-agent-loop.md), [Ferramentas e function calling](architecture/06-tools-and-function-calling.md), [Engenharia de contexto](architecture/07-context-engineering.md), [Saídas estruturadas](architecture/08-structured-outputs.md), [Raciocínio e planejamento](architecture/02-reasoning-and-planning.md), [Padrões de raciocínio](reasoning/index.md), [Memória e recuperação (RAG)](architecture/03-memory-and-rag.md), [Visão geral de frameworks](frameworks/01-overview.md), [Comparando frameworks](frameworks/02-comparing-frameworks.md) | [Padrões de raciocínio](slides/reasoning-patterns.html), [Como o RAG funciona](slides/rag.html), [Anatomia de um microserviço de IA](slides/microservice.html), [LangChain e LangGraph](slides/langchain-langgraph.html) |
| 3. Arquitetura e protocolos | [Padrões multiagente](architecture/04-multi-agent-patterns.md), [Humano no loop](architecture/05-human-in-the-loop.md), [MCP: Básico](protocols/mcp-01-basics.md), [MCP: Construindo servidores](protocols/mcp-02-building-servers.md), [A2A: Básico](protocols/a2a-01-basics.md), [Intermediário](protocols/a2a-02-intermediate.md), [Avançado](protocols/a2a-03-advanced.md) | [Apresentação A2A](slides/a2a.html) |
| 4. Qualidade e produção | [Avaliando agentes](quality/01-evaluating-agents.md), [Segurança e governança](quality/02-security-and-governance.md), [LLM-as-judge e tracing](quality/03-judges-and-tracing.md), [Deploy e AgentOps](deployment/01-agentops.md), [Controle de custo e roteamento](deployment/02-cost-and-routing.md) | |
| 5. Laboratórios | [Lab 1: Agente com ferramentas](labs/01-tool-using-agent.md), [Lab 2: Laboratório A2A local](labs/02-a2a-local-lab.md), [Lab 3: Cliente testador A2A](labs/03-a2a-tester.md) | [Apresentação guiada do Lab 2](slides/a2a-lab.html) |

Faça o Lab 1 logo depois da etapa 2 se você aprende praticando; os labs 2 e 3 combinam com as páginas de A2A da etapa 3.

## Tópicos planejados

Embeddings em profundidade, orquestração de workflows, MCP avançado (autenticação, hospedagem remota), guias de ferramentas de tracing, Kubernetes e escala, um lab completo de produção.

!!! info "Contribua"
    Quer preencher uma lacuna? Abra uma issue ou pull request no [GitHub](https://github.com/felipewind/ai-agent-engineering).
