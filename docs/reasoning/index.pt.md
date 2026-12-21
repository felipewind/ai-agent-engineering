# Padrões de raciocínio e planejamento

Um **padrão de raciocínio** (reasoning pattern) é uma estrutura que você constrói em volta de um LLM para que ele resolva o problema em etapas, em vez de pular para uma resposta rasa. O padrão orienta como o modelo raciocina, mas não o controla: o mesmo agente ainda pode produzir raciocínios diferentes em execuções diferentes.

Esta seção cobre quatro padrões de raciocínio (CoT, ReAct, Tree-of-Thoughts, Reflexion) e um mecanismo complementar, o Sequential Thinking MCP, que funciona como memória externa de planejamento. Eles podem ser combinados. Cada um adiciona tokens e latência, então escolha o mais simples que resolve sua tarefa.

| Padrão | Ideia central | Melhor para | Custo | Evite quando |
|---|---|---|---|---|
| [Chain-of-Thought](01-chain-of-thought.md) | Uma passada linear de passos intermediários antes da resposta | Problemas de lógica e matemática, decisões com várias restrições | Baixo | Perguntas factuais simples |
| [ReAct](02-react.md) | Loop de Pensamento → Ação (ferramenta) → Observação | Tarefas que precisam de dados atuais ou ferramentas (ex.: Q&A com RAG) | Médio | Não há ferramentas externas |
| [Tree-of-Thoughts](03-tree-of-thoughts.md) | Ramificar em vários caminhos, pontuar, podar e voltar atrás | Planejamento complexo, quebra-cabeças, jogos | Alto | Aplicações sensíveis a tempo |
| [Reflexion](04-reflexion.md) | Tentar, criticar o resultado, tentar de novo com a crítica no contexto | Melhoria iterativa (ex.: depuração com dicas) | Médio–Alto | Perguntas de uma só resposta |
| [Sequential thinking](05-sequential-thinking.md) | Guardar pensamentos numerados e revisáveis num rascunho externo (ferramenta MCP) | Planejamento longo, com várias etapas e revisões | Médio | Tarefas curtas que uma passada resolve |

```mermaid
flowchart LR
  Q{A tarefa precisa de ferramentas ou dados atuais?} -- Não --> C[Chain-of-Thought]
  Q -- Sim --> R[ReAct]
  R --> D{Ainda pouco confiável?}
  C --> D
  D -- "Muitos caminhos possíveis, objetivo verificável" --> T[Tree-of-Thoughts]
  D -- "1ª tentativa falha, mas o erro é informativo" --> X[Reflexion]
  D -- "Plano longo que precisa ser revisado" --> S[Sequential thinking]
```

## Como os padrões se relacionam

- **CoT** raciocina numa única passada, sem feedback do mundo externo.
- **ReAct** fecha o loop: cada observação alimenta o próximo pensamento. É a base da maioria dos agentes em produção.
- **Tree-of-Thoughts** explora **amplitude** (muitos caminhos em paralelo); **Reflexion** explora **profundidade** (um caminho, revisado).
- **Sequential thinking (MCP)** não é um padrão de raciocínio em si, e sim um **mecanismo complementar (memória de planejamento)**: dá a qualquer um deles uma memória externa para o plano, para o agente revisar ou ramificar seus próprios pensamentos.
- Os padrões avançados se apoiam nos simples: ramos do ToT costumam ser cadeias CoT, e as tentativas do Reflexion costumam usar CoT ou ReAct.

!!! note "Modelos de raciocínio"
    Modelos com fase de pensamento embutida (extended thinking, modos de raciocínio) já produzem passos intermediários sem prompt de CoT. Você ainda projeta a estrutura em volta deles: ferramentas, loops, limites, críticos e avaliação continuam necessários.

**Fonte:** baseado em *AI Agents in Action, 2ª ed.* (Micheal Lanham, Manning, 2026), capítulo 5. Veja também [Raciocínio e planejamento](../architecture/02-reasoning-and-planning.md) e a [Dica 2](../tips/02-reasoning-patterns.md).
