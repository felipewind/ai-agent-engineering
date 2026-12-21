# Tree-of-Thoughts (ToT)

**Em uma linha:** gere vários caminhos de raciocínio candidatos, pontue-os, pode os fracos e expanda os promissores, voltando atrás quando um caminho falha.

## Como funciona

O ToT é um **procedimento de busca** sobre caminhos de raciocínio, não um prompt único:

1. **Gerar** vários primeiros pensamentos (passos candidatos): o primeiro nível da árvore.
2. **Expandir** cada candidato com um próximo passo, formando ramos.
3. **Avaliar** cada solução parcial (ex.: um modelo juiz responde "promissor" ou "improvável").
4. **Podar** os ramos de baixo potencial e continuar expandindo os melhores.
5. **Parar** quando um ramo chega a uma boa solução ou a uma profundidade máxima; devolver o de maior pontuação.

O ciclo dos passos 2–4 se repete nível a nível (um diagrama de um nível só é uma simplificação).

```mermaid
flowchart TD
  P[Problema] --> A[Pensamento A]
  P --> B[Pensamento B]
  P --> C[Pensamento C]
  A --> A1["A → próximo (nota 0,8)"]
  B --> B1["B → próximo (nota 0,2) ✂ podado"]
  C --> C1["C → próximo (nota 0,6)"]
  A1 --> S[Melhor solução]
```

## Na prática

- Ramificar e pontuar pode ser aproximado com prompts, mas **podar e voltar atrás exige código de orquestração** (ex.: LangGraph ou um loop próprio).
- Uma montagem comum usa dois agentes: um **gerador** que propõe próximos passos e um **avaliador** que os pontua.
- Modelos de raciocínio já cobrem parte disso nativamente; o ToT explícito ainda vence quando o problema tem ramos claros e um jeito claro de pontuá-los.

## Pontos fortes e limites

- ✅ Explora **amplitude**: bom quando há muitas estratégias possíveis e a primeira costuma estar errada.
- ⚠️ Custo alto: cada nível multiplica as chamadas ao modelo (gerar + avaliar por ramo).
- ⚠️ Precisa de um sinal de avaliação confiável; um avaliador ruim poda o caminho certo.

**Use para:** planejamento complexo, quebra-cabeças, jogos com várias jogadas. **Evite em:** aplicações sensíveis a tempo.

Próximo: [Reflexion](04-reflexion.md)
