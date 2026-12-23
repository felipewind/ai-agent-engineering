# Padrões multiagente

**Nível:** Intermediário–Avançado · **Etapa:** 3. Arquitetura e protocolos

Comece com um agente. Divida em vários só quando um único prompt ou conjunto de ferramentas ficar amplo demais para se comportar bem, ou quando partes do trabalho exigirem permissões, modelos ou responsáveis diferentes.

## Três formatos

```mermaid
flowchart LR
  subgraph Pipeline
    A1[Agente A] --> A2[Agente B] --> A3[Agente C]
  end
  subgraph Orquestrador
    O[Orquestrador] --> W1[Worker 1]
    O --> W2[Worker 2]
    O --> W3[Worker 3]
  end
  subgraph Time
    P1[Par 1] <--> P2[Par 2]
    P2 <--> P3[Par 3]
    P1 <--> P3
  end
```

| Formato | Como funciona | Bom para | Cuidado com |
|---|---|---|---|
| Pipeline | Ordem fixa; cada agente passa sua saída ao próximo | Fluxos rascunho, revisão, publicação | Erros se propagam adiante |
| Orquestrador (hub e spokes) | Um coordenador delega e consolida | Tarefas divisíveis em partes independentes | Coordenador vira gargalo |
| Time (pares) | Agentes negociam ou debatem diretamente | Problemas abertos ou criativos | Difícil prever, caro, pode entrar em loop |

Prefira o formato mais restrito que resolva o problema.

## Handoffs

Um **handoff** transfere o controle (e o contexto relevante) de um agente para outro, por exemplo de um agente de triagem para um especialista em cobrança. Bons handoffs:

- passam só o contexto que o próximo agente precisa, não todo o histórico;
- informam o motivo e o resultado esperado;
- aparecem nos traces, para ver quem decidiu o quê;
- têm caminho de volta ou escalonamento quando o especialista não consegue concluir.

## Como agentes compartilham informação

| Mecanismo | Ideia | Trade-off |
|---|---|---|
| Troca de mensagens | Enviar mensagens ou objetos de tarefa explícitos | Claro e auditável; mais tokens |
| Estado compartilhado / blackboard | Ler e escrever em um repositório comum | Simples; precisa de regras de conflito |
| Protocolos | Interfaces padrão de ferramentas e agentes ([MCP](../protocols/mcp-01-basics.md), [A2A](../protocols/a2a-01-basics.md)) | Interoperável entre fornecedores; esforço de setup |

## Guardrails entre agentes

Valide nas fronteiras: verifique entradas antes de um agente começar e saídas antes de repassá-las. Um guardrail pode ser código simples (checagem de schema, regex, allow-list) ou um pequeno agente verificador que avalia relevância, segurança ou conformidade. Rode as checagens baratas primeiro e bloqueie ou escale em caso de falha.

## Checklist de design

- Cada agente tem um trabalho claro, conjunto mínimo de ferramentas e limites próprios.
- Um agente é dono da resposta final ao usuário.
- Passos, tokens e tempo totais têm teto para o sistema inteiro, não só por agente.
- Todo handoff e chamada de ferramenta é rastreado.
- Dá para rodar cada agente isoladamente nos testes.

Veja também [Segurança e governança](../quality/02-security-and-governance.md).
