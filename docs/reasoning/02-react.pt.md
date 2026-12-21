# ReAct (Raciocinar + Agir)

**Em uma linha:** alterne um pensamento curto, uma ação com ferramenta e a observação do resultado, em loop, até atingir o objetivo.

## Como funciona

O ReAct intercala passos de **pensamento** (o que fazer a seguir, em linguagem natural) com passos de **ação** (chamada de ferramenta, consulta a API, chamada MCP). Depois de cada ação, o agente **observa** o resultado e raciocina de novo com essa informação.

```mermaid
flowchart LR
  Q[Objetivo do usuário] --> T[Pensamento]
  T --> A["Ação (chamada de ferramenta)"]
  A --> O[Observação]
  O --> D{Objetivo atingido?}
  D -- Não --> T
  D -- Sim --> F[Resposta final]
```

## O que o diferencia do CoT

- A diferença é o **loop de feedback**, não a chamada de ferramenta. Uma passada de CoT com uma ferramenta no meio continua sendo uma passada.
- O ReAct é **reativo**: cada próxima ação depende da última observação, não de um plano global feito antes.
- O loop (chamar o modelo → executar a ferramenta → devolver a observação → chamar o modelo de novo) fica no **framework do agente**, não dentro do modelo.

## Pontos fortes e limites

- ✅ Recupera-se de passos errados, usa dados atuais, adapta o plano no meio da tarefa.
- ✅ É a base estrutural da maioria dos agentes e sistemas multiagente em produção.
- ⚠️ Custo médio: cada iteração é mais uma chamada ao modelo. Limite iterações e tokens.
- ⚠️ Sem visão de longo prazo: em tarefas longas, mantenha um plano explícito no estado (veja [Sequential thinking](05-sequential-thinking.md)).

**Use para:** tarefas que exigem conhecimento externo, Q&A com recuperação (RAG), tudo que precisa de ferramentas. **Evite em:** tarefas sem ferramentas externas.

Próximo: [Tree-of-Thoughts](03-tree-of-thoughts.md)
