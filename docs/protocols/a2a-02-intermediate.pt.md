# A2A intermediário: cards, tasks e mensagens

<div class="keypoint" markdown>
**Novo: apresentação passo a passo.** <a href="../../../slides/a2a.html?lang=pt" target="_blank">Abrir a apresentação de A2A</a> e use as setas do teclado para ir dos primeiros princípios ao fluxo completo de mensagens.
</div>

!!! note
    O A2A evolui (a v1.0 já saiu). Os nomes de campos abaixo são ilustrativos; confirme sempre na [especificação oficial](https://a2a-protocol.org).

## Agent Card

Publicado em uma URL conhecida, declara nome, descrição, endpoint, transportes suportados, capacidades (streaming, push notifications), esquemas de autenticação e **skills**. O cliente lê o card para decidir se e como chamar o agente.

![Agent Card](../assets/img/a2a-card.pt.svg)

## Ciclo de vida da Task

![Ciclo de vida da Task](../assets/img/a2a-task.pt.svg)

Uma task passa por estados como submitted, working, input-required, completed, failed ou canceled. `input-required` é como o agente remoto pede mais informação ao cliente (ou a um humano).

## Mensagens, parts e artifacts

- **Message:** um turno de comunicação, formado por **parts** (texto, arquivo, dados estruturados).
- **Artifact:** a saída de uma task (relatório, arquivo, resultado JSON).

## Modos de execução

| Modo | Como o cliente recebe o resultado | Use quando |
|---|---|---|
| Síncrono | Na resposta do `SendMessage` (o padrão) | A resposta leva segundos |
| Assíncrono | `returnImmediately: true` e depois polling com `GetTask` | As atualizações não são urgentes |
| Streaming (SSE) | Eventos pela conexão aberta com `SendStreamingMessage` | Quer progresso ao vivo |
| Push notification | O agente envia um `POST` ao webhook do cliente | Tarefas de minutos, horas ou dias |

A <a href="../../../slides/a2a.html?lang=pt#15" target="_blank">apresentação</a> mostra cada modo com diagrama e mensagens. Detalhes: [Streaming & Asynchronous Operations](https://a2a-protocol.org/latest/topics/streaming-and-async/).

## Fluxo mínimo

![Streaming](../assets/img/a2a-stream.pt.svg)

1. O cliente busca o Agent Card.
2. O cliente envia uma mensagem, criando uma task.
3. O agente remoto trabalha, enviando o status.
4. O agente remoto devolve um artifact e um estado final.

Os transportes incluem JSON-RPC sobre HTTP, gRPC e REST.

<div class="keypoint" markdown>
**Ponto-chave:** descubra pelo Agent Card, colabore por tasks, receba resultados como artifacts.
</div>

Anterior: [Básico](a2a-01-basics.pt.md) · Próximo: [Avançado](a2a-03-advanced.pt.md).
