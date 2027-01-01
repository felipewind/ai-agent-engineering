# A2A intermediate: cards, tasks and messages

<div class="keypoint" markdown>
**New: step-by-step slide deck.** [Open the A2A presentation](../slides/a2a.html){ target=_blank } and use the arrow keys to walk from first principles to the full message flow.
</div>

!!! note
    A2A evolves (v1.0 is out). Field names below are illustrative; always confirm against the [official spec](https://a2a-protocol.org).

## Agent Card

Published at a well-known URL, it declares the agent's name, description, endpoint, supported transports, capabilities (streaming, push notifications), authentication schemes and **skills**. Clients read it to decide whether and how to call the agent.

![Agent Card](../assets/img/a2a-card.en.svg)

## Task lifecycle

![Task lifecycle](../assets/img/a2a-task.en.svg)

A task moves through states such as submitted, working, input-required, completed, failed or canceled. `input-required` is how a remote agent asks the client (or a human) for more information.

## Messages, parts and artifacts

- **Message:** one turn of communication, made of **parts** (text, file, structured data).
- **Artifact:** the output of a task (a report, a file, a JSON result).

## Execution modes

| Mode | How the client gets the result | Use when |
|---|---|---|
| Synchronous | In the response to `SendMessage` (the default) | The answer takes seconds |
| Asynchronous | `returnImmediately: true`, then polling with `GetTask` | Updates are not urgent |
| Streaming (SSE) | Events over the connection opened by `SendStreamingMessage` | You want progress updates live |
| Push notification | The agent sends a `POST` to the client's webhook | Tasks run for minutes, hours or days |

The [slide deck](../slides/a2a.html#15){ target=_blank } shows each mode with its diagram and messages. Details: [Streaming & Asynchronous Operations](https://a2a-protocol.org/latest/topics/streaming-and-async/).

## Minimal flow

![Streaming](../assets/img/a2a-stream.en.svg)

1. Client fetches the Agent Card.
2. Client sends a message, creating a task.
3. Remote agent works, streaming status.
4. Remote agent returns an artifact and a final state.

Transports include JSON-RPC over HTTP, gRPC and REST bindings.

<div class="keypoint" markdown>
**Key takeaway:** discover with the Agent Card, collaborate through tasks, receive results as artifacts.
</div>

Previous: [Basics](a2a-01-basics.md) · Next: [Advanced](a2a-03-advanced.md).
