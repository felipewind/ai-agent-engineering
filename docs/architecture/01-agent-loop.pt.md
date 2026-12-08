# O loop do agente

**Nível:** Iniciante–Intermediário · **Etapa:** 2. Desenvolvimento de Agentes

Um agente é um modelo rodando em loop: decide, age por meio de ferramentas, observa o resultado e repete até poder responder ou precisar parar. (Se não tem certeza de que precisa de um agente, leia antes [Workflow com IA vs. Agente de IA](../tips/01-workflow-vs-agent.md).)

```mermaid
flowchart LR
  G[Objetivo] --> D{Decidir}
  D -->|chamar ferramenta| T[Ferramenta]
  T --> O[Observar resultado]
  O --> S[(Estado e memória)]
  S --> D
  D -->|pronto ou limite| A[Resposta]
```

## As partes

| Parte | Papel |
|---|---|
| Modelo | Escolhe o próximo passo a partir do contexto atual |
| Ferramentas | Funções e APIs que o agente pode chamar, descritas por nome, finalidade e schema de entrada |
| Estado | O que aconteceu nesta execução (mensagens, resultados, plano) |
| Memória | Informação mantida entre execuções: resumos, preferências, conhecimento recuperado |
| Controlador | Seu código: roda o loop, valida chamadas e impõe limites |

## Um loop mínimo

```python
def run(goal, model, tools, max_steps=8):
    state = [{"role": "user", "content": goal}]
    for _ in range(max_steps):                      # limite rígido: sempre
        step = model(state, tools=list(tools))      # devolve chamada de ferramenta ou resposta
        if step["type"] == "answer":
            return step["content"]
        result = tools[step["name"]](**step["args"])  # valide os args antes
        state.append({"role": "tool", "name": step["name"], "content": str(result)})
    return "Parou: limite de passos atingido"
```

## Decisões de design que importam

- **Limites:** limite passos, tempo e gasto; decida o que fazer ao atingi-los.
- **Design de ferramentas:** poucas ferramentas bem nomeadas e com entradas estreitas vencem muitas vagas.
- **Planejamento:** deixe o modelo planejar só quando a tarefa exigir; passos fixos são mais baratos e previsíveis.
- **Estado vs. memória:** mantenha o estado da execução pequeno; guarde memória de longo prazo fora do contexto e recupere sob demanda.
- **Humano no loop:** exija aprovação para ações irreversíveis.

!!! warning "Modos de falha"
    Loops infinitos, repetir a mesma chamada que falha, chamar ferramentas com argumentos inválidos e contexto crescendo até a qualidade cair. Cada um precisa de uma proteção no controlador.

**Próximo:** [Laboratório: um agente com ferramentas](../labs/01-tool-using-agent.md)
