# Reflexion

**Em uma linha:** tente, critique a tentativa e tente de novo com a crítica no contexto, até passar numa verificação ou atingir o limite de tentativas.

## Como funciona

```mermaid
flowchart LR
  P[Problema] --> S["Solver tenta (muitas vezes com CoT)"]
  S --> C{Passou na verificação?}
  C -- Sim --> F[Aceita a resposta]
  C -- Não --> R["Crítico escreve feedback / dica"]
  R --> M{Ainda há tentativas?}
  M -- Sim --> S
  M -- Não --> X[Para: melhor esforço]
```

Uma implementação típica tem um agente **solver**, um agente **crítico** e algum **código determinístico** para os limites rígidos (máximo de tentativas, validadores, testes). A crítica pode ser uma dica, uma análise do erro ou uma sugestão concreta, e é injetada no próximo prompt do solver (por exemplo, via instruções dinâmicas).

## Não é aprendizado

Nenhum peso muda. A melhora vem do modelo lendo um contexto mais rico (a tentativa anterior mais a crítica). Sem armazenamento explícito, nada é lembrado entre sessões. Para reaproveitar lições, salve as dicas em memória e carregue-as em problemas parecidos.

## Pontos fortes e limites

- ✅ Explora **profundidade**: refina um caminho, geralmente mais barato que o [Tree-of-Thoughts](03-tree-of-thoughts.md).
- ✅ Funciona bem quando as falhas são informativas (testes, erros de compilação, validadores).
- ⚠️ Precisa de um jeito de distinguir certo de errado: respostas conhecidas, testes ou uma rubrica. Um crítico sem referência pode aprovar erros.
- ⚠️ Custo médio–alto: cada nova tentativa custa chamadas ao solver e ao crítico.

**Use para:** melhoria iterativa, ex.: depurar código com dicas. **Evite em:** perguntas de uma só resposta.

Próximo: [Sequential thinking](05-sequential-thinking.md)
