# Trilha de aprendizado do Engenheiro de Agentes de IA

Uma sequência sugerida, não uma certificação. Ela mapeia os guias existentes em cinco etapas e lista as lacunas planejadas. Tópicos sem link ainda não existem.

![Cinco etapas: Fundamentos, Desenvolvimento, Agentes Avançados, Qualidade, Produção](assets/img/learning-path.pt.svg)

| Etapa | Disponível agora | Planejado (lacunas) |
|---|---|---|
| 1. Fundamentos | [Fundamentos de LLMs](fundamentals/01-llm-basics.md), [Prompts e instruções do agente](fundamentals/02-prompting-and-personas.md), [Dica 1: Workflow vs. Agente](tips/01-workflow-vs-agent.md) | Embeddings em profundidade, engenharia de contexto |
| 2. Desenvolvimento | [O loop do agente](architecture/01-agent-loop.md), [Raciocínio e planejamento](architecture/02-reasoning-and-planning.md), [Memória e recuperação (RAG)](architecture/03-memory-and-rag.md), [Visão geral de frameworks](frameworks/01-overview.md), [Lab 1: Agente com ferramentas](labs/01-tool-using-agent.md) | Orquestração de workflows, padrões independentes de framework, comparação de frameworks |
| 3. Agentes Avançados | [MCP: Básico](protocols/mcp-01-basics.md), [MCP: Construindo servidores](protocols/mcp-02-building-servers.md), [A2A: Básico](protocols/a2a-01-basics.md), [Intermediário](protocols/a2a-02-intermediate.md), [Avançado](protocols/a2a-03-advanced.md), [Padrões multiagente](architecture/04-multi-agent-patterns.md), [Humano no loop](architecture/05-human-in-the-loop.md) | MCP avançado (autenticação, hospedagem remota) |
| 4. Qualidade e Avaliação | [Avaliando agentes](quality/01-evaluating-agents.md), [Segurança e governança](quality/02-security-and-governance.md), [LLM-as-judge e tracing](quality/03-judges-and-tracing.md) | Guias práticos de ferramentas de tracing |
| 5. Produção | [Deploy e AgentOps](deployment/01-agentops.md), [Controle de custo e roteamento](deployment/02-cost-and-routing.md) | Guias de Kubernetes e escala, um lab completo de produção |

!!! info "Contribua"
    Quer preencher uma lacuna? Abra uma issue ou pull request no [GitHub](https://github.com/felipewind/ai-agent-engineering).
