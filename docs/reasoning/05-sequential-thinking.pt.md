# Sequential thinking (MCP)

!!! info "Mecanismo complementar (memória de planejamento)"
    Diferente de CoT, ReAct, ToT e Reflexion, este não é um padrão de raciocínio. É uma ferramenta que guarda pensamentos e planos para que qualquer um desses padrões mantenha estado entre os passos.

**Em uma linha:** dê ao agente um rascunho externo (uma ferramenta MCP) onde ele escreve pensamentos numerados que pode revisar, ramificar e estender enquanto trabalha.

## Como funciona

O **servidor MCP Sequential Thinking** de referência da Anthropic (`@modelcontextprotocol/server-sequential-thinking`) expõe uma única ferramenta. O nome engana um pouco: o servidor **não pensa**. Ele guarda as saídas do raciocínio do agente, que o agente relê a cada passo para manter a continuidade entre chamadas.

Cada chamada da ferramenta leva um pensamento e metadados:

| Campo | Significado |
|---|---|
| `thought` | O passo atual: análise, hipótese, verificação, mudança de abordagem |
| `thought_number` / `total_thoughts` | Posição e estimativa atual (pode subir ou descer) |
| `next_thought_needed` | `true` até o agente realmente terminar |
| `is_revision` / `revises_thought` | Marca um pensamento que corrige outro anterior |
| `branch_from_thought` / `branch_id` | Inicia uma linha alternativa de raciocínio |

```mermaid
flowchart LR
  A[Agente] -- "pensamento #1..n" --> ST[(MCP Sequential Thinking)]
  ST -- "histórico de pensamentos" --> A
  A --> D{next_thought_needed?}
  D -- Sim --> A
  D -- Não --> F[Resposta / plano final]
```

## Configuração mínima (OpenAI Agents SDK, Python)

```python
from agents import Agent
from agents.mcp import MCPServerStdio

thinking = MCPServerStdio(
    name="sequential-thinking",
    params={"command": "npx",
            "args": ["-y", "@modelcontextprotocol/server-sequential-thinking"]},
)
agent = Agent(name="Planner",
              instructions="Plan step by step with the sequential thinking tool.",
              mcp_servers=[thinking])
```

## Por que ajuda

- Transforma o plano em **dados fora do modelo** (o LLM não guarda estado entre chamadas).
- Junta ideias dos outros padrões: passos no estilo CoT, revisões no estilo Reflexion e ramos no estilo ToT.
- Torna o raciocínio longo **inspecionável**: dá para rastrear cada pensamento.

## Limites

- ⚠️ Mais chamadas de ferramenta significam mais tokens e latência.
- ⚠️ O agente decide quando usá-la; a descrição da ferramenta e as instruções importam.

**Use para:** planejamento longo, com várias etapas e possíveis revisões. **Evite em:** tarefas curtas que uma passada resolve.

Voltar para: [Visão geral dos padrões de raciocínio](index.md)
