# Dica 2: Padrões de raciocínio de agentes

Cinco estruturas que fazem um LLM pensar em etapas em vez de pular para uma resposta rasa. **Escolha o mais simples que resolve a tarefa.**

![Padrões de raciocínio de agentes](../assets/img/tip-02-reasoning-patterns.pt.jpg)

| Padrão | Em uma linha | Custo |
|---|---|---|
| [Chain-of-Thought](../reasoning/01-chain-of-thought.md) | Escrever passos intermediários antes da resposta | Baixo |
| [ReAct](../reasoning/02-react.md) | Pensamento → Ação (ferramenta) → Observação, em loop | Médio |
| [Tree-of-Thoughts](../reasoning/03-tree-of-thoughts.md) | Ramificar, pontuar, podar, voltar atrás | Alto |
| [Reflexion](../reasoning/04-reflexion.md) | Tentar, criticar, tentar de novo com a crítica | Médio–Alto |
| [Sequential thinking](../reasoning/05-sequential-thinking.md) | Pensamentos numerados e revisáveis num rascunho MCP | Médio |

<div class="keypoint" markdown>
**Ideia-chave:** padrões de raciocínio orientam como o modelo pensa; não o controlam. Comece com CoT ou ReAct e adicione Tree-of-Thoughts, Reflexion ou sequential thinking só quando puder medir o ganho contra os tokens e a latência extras.
</div>

Mais: [Padrões de raciocínio](../reasoning/index.md) · [Apresentação](../slides/reasoning-patterns.html).
