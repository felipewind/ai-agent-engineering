# Raciocínio e planejamento

**Nível:** Intermediário · **Etapa:** 2. Desenvolvimento de agentes

Um modelo que responde de uma vez só costuma falhar em problemas de vários passos. Padrões de raciocínio e planejamento dão a ele espaço para pensar, verificar e revisar antes ou durante a ação.

## Padrões principais

| Padrão | Ideia | Use quando | Custo |
|---|---|---|---|
| Raciocínio passo a passo | Pedir passos intermediários antes da resposta | Matemática, lógica, decisões com várias restrições | Baixo |
| Raciocinar + agir (ReAct) | Alternar pensamento curto, chamada de ferramenta e observação | Tarefas que exigem fatos novos ou efeitos colaterais | Médio |
| Planejar e executar | Montar o plano completo e depois rodar cada passo | Tarefas longas com passos previsíveis | Médio |
| Ramificar e selecionar | Explorar vários caminhos, pontuar e manter o melhor | Quebra-cabeças e problemas de busca com objetivo verificável | Alto |
| Refletir e tentar de novo | Após falha ou rascunho, criticar e tentar novamente com a crítica no contexto | Tarefas com teste claro de sucesso | Médio–Alto |

```mermaid
flowchart LR
  T[Pensamento] --> A[Ação: chamada de ferramenta]
  A --> O[Observação]
  O --> T
  O --> F[Resposta final]
```

## Escolhendo um padrão

1. Comece pelo mais simples que possa funcionar (passo a passo, ou ReAct se houver ferramentas).
2. Adicione planejamento só quando as execuções divagarem ou repetirem trabalho.
3. Adicione ramificação ou reflexão só se houver uma checagem automática (testes, validador, rubrica) para decidir qual resultado é melhor.
4. Meça: cada padrão multiplica tokens e latência. Compare taxa de sucesso e custo nos seus casos.

## Planejamento na prática

- Guarde o plano como **dado** no estado (lista de passos com status), não escondido em prosa.
- Deixe o controlador **replanejar** quando um passo falhar ou surgirem fatos novos.
- Limite iterações e tokens para que um plano ruim não entre em loop infinito.
- Prefira passos pequenos e verificáveis; cada um deve produzir algo checável.

## Três loops aninhados

Ajuda enxergar o comportamento do agente em três escalas:

1. **Loop interno:** um ciclo de decisão (observar, decidir, agir, aprender com o resultado).
2. **Loop de tarefa:** repete o loop interno até um portão de término indicar que o objetivo foi atingido ou o orçamento acabar.
3. **Meta-loop:** um orquestrador que distribui tarefas a vários agentes e revisa o resultado combinado.

Um bom portão de término verifica evidências (a saída exigida existe e é válida?) em vez de confiar na afirmação do modelo de que terminou.

!!! note "Modelos de raciocínio dedicados"
    Alguns modelos raciocinam internamente antes de responder. Você ainda precisa de limites, ferramentas e avaliação ao redor deles; o loop não desaparece.

Aprofunde: [Padrões de raciocínio](../reasoning/index.md) (CoT, ReAct, Tree-of-Thoughts, Reflexion, sequential thinking).

Próximos: [O loop do agente](01-agent-loop.md), [Memória e recuperação](03-memory-and-rag.md).
