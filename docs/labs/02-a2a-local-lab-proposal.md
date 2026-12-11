# Lab 2 (proposal): A2A local lab without an LLM

!!! info "Status"
    Proposal only. Nothing here is implemented yet. Versions checked on 2026-12-11: `a2a-sdk` 1.4.1 (Python 3.10+, protobuf-based types, spec v1.0) and [A2A Inspector](https://github.com/a2aproject/a2a-inspector) 0.2.0.

## Goal

Learn the whole A2A flow (discovery, task lifecycle, streaming, errors) with **no LLM and no cloud**: two tiny agents with deterministic logic, a live trace of everything that happens between them, and a browser screen to send A2A requests by hand.

## Architecture

```mermaid
flowchart LR
    B[Browser: console UI] -->|A2A JSON-RPC via tap| T1[tap :9100]
    T1 --> O[agent-orchestrator :9000]
    O -->|A2A client via tap| T2[tap :9101]
    T2 --> C[agent-calc :9001]
    T1 -.wire events.-> K[lab-console :8000]
    T2 -.wire events.-> K
    O -.step events.-> K
    C -.step events.-> K
    K -->|SSE| B
```

Three small, independent projects, each with its own `pyproject.toml` and README:

| Project | Port | Role |
|---|---|---|
| `agent-calc` | 9001 | A2A **server** only. Skills: `calculate` (`2+3*4`) and `convert` (fixed rate table, e.g. `100 USD to BRL`). Pure Python, no I/O. |
| `agent-orchestrator` | 9000 | A2A **server and client**. Parses a sentence such as `convert 100 USD to BRL and add 5`, calls `agent-calc` twice, combines the answers. Parsing is plain regex, not AI. |
| `lab-console` | 8000 | Observability backend plus the browser UI (one static HTML file, vanilla JS, no build step). Also hosts the two taps. |

The agents know nothing about the console. The only coupling is an optional `LAB_TRACE_URL` environment variable.

## Scenario

1. You send `convert 100 USD to BRL and add 5` to the orchestrator.
2. It creates a task and moves it to `WORKING`, then calls `agent-calc` (`convert`), then `agent-calc` (`calculate`: `result + 5`).
3. It publishes the final **artifact** and moves the task to `COMPLETED`.
4. Variants to teach more: an unknown currency makes `agent-calc` return `FAILED`; a message such as `add 5` (no left operand) makes the orchestrator go to `INPUT_REQUIRED`, and you answer in a second message on the same `contextId`; the streaming call shows each status update as an SSE event; `CancelTask` on a slow step (a `sleep 5` command) shows cancellation.

## Source layout (as small as possible)

```text
a2a-local-lab/
  agent-calc/
    pyproject.toml          # a2a-sdk[http-server], uvicorn
    app.py                  # AgentCard + AgentExecutor + Starlette routes (~80 lines)
  agent-orchestrator/
    pyproject.toml          # a2a-sdk[http-server], uvicorn, httpx
    app.py                  # same shape, plus an A2A client call (~100 lines)
  lab-console/
    pyproject.toml          # starlette, uvicorn, httpx
    console.py              # /events (SSE), /ingest, taps (~120 lines)
    index.html              # UI (~250 lines)
  README.md                 # run steps
```

Each agent is one file with three parts, following the SDK shape:

```python
class CalcExecutor(AgentExecutor):
    async def execute(self, context, event_queue):
        # read text from context.message, compute, publish status/artifact events
        # TaskUpdater helpers: start_work(), add_artifact(...), complete(), failed()
        ...

card = AgentCard(name="calc", skills=[...], supported_interfaces=[...])
routes = create_agent_card_routes(card) + create_jsonrpc_routes(handler, "/")
app = Starlette(routes=routes)   # run with: uvicorn app:app --port 9001
```

The SDK pieces used: `AgentExecutor`, `TaskUpdater`, `DefaultRequestHandler` with `InMemoryTaskStore`, `create_agent_card_routes` (serves `/.well-known/agent-card.json`), `create_jsonrpc_routes`, and on the client side `ClientFactory` / `create_client`. Exact constructor arguments will be confirmed while implementing, since 1.x changed several of them from the 0.3 API.

## Observability: two layers

1. **Wire view (zero code in the agents).** A *tap* is a tiny reverse proxy inside `lab-console`: it forwards every HTTP call unchanged and records request line, headers, JSON body, status, timing and, for streaming, every SSE chunk. The browser and the orchestrator talk to the agents *through* the taps, so you see the real A2A messages (`SendMessage`, `GetTask`, Agent Card fetches) exactly as they cross the network.
2. **Step view (about 5 lines in each agent).** A helper `trace("calc", "parsed", {...})` posts a small JSON event to `LAB_TRACE_URL` (ignored if unset). Events mark what the wire cannot show: parsed input, which skill was chosen, state transitions, computed result.

The UI shows a **sequence diagram** (Browser, Orchestrator, Calc as lanes, arrows appended live over SSE), a **timeline** list with per-event timing, and a **detail pane** with the raw JSON for any arrow. Click an arrow and you see the exact payload, with short annotations ("this is the Task object", "`contextId` stays the same across turns").

## Browser screen to send A2A requests

A "request builder" in the same page, aimed at any agent URL:

- **Discover**: fetches `/.well-known/agent-card.json` and renders skills, capabilities and interfaces.
- **Send**: a form for `SendMessage` and `SendStreamingMessage` (text, optional `contextId` / `taskId`), with the generated JSON-RPC body shown in an editable box before sending, so you learn the schema and can break it on purpose.
- **Follow-ups**: buttons for `GetTask`, `CancelTask` and `SubscribeToTask`, pre-filled with the last task id.
- **Response view**: raw JSON next to a readable state badge (`SUBMITTED`, `WORKING`, `INPUT_REQUIRED`, `COMPLETED`, `FAILED`), plus the artifacts.

The browser calls the console's taps (same origin), which avoids CORS. This is the same idea as [A2A Inspector](https://github.com/a2aproject/a2a-inspector) (card validation and a chat with a debug console), but ours also shows the agent-to-agent hop. Inspector stays a good optional extra: run it against `:9001` to validate the card.

## Run steps (target)

```bash
cd a2a-local-lab
(cd agent-calc && uv run uvicorn app:app --port 9001) &
(cd agent-orchestrator && uv run uvicorn app:app --port 9000) &
(cd lab-console && uv run uvicorn console:app --port 8000)
# open http://localhost:8000
```

## Decisions and open questions

1. **Python and `a2a-sdk` 1.4.x.** Recommended: the official SDK keeps the code honest and teaches the real API. A hand-rolled JSON-RPC server would be even simpler but would not teach the SDK. OK to go with the SDK?
2. **Repo location.** Put the three projects under `labs/a2a-local-lab/` in this repo, or in a separate repo linked from the site?
3. **Transport.** JSON-RPC over HTTP only (recommended; easiest to read in the browser). REST and gRPC left out.
4. **Orchestrator calling `calc`.** Direct client call (recommended) or discovery by Agent Card URL typed in the UI?
5. **Scope of variants.** Start with the happy path plus `FAILED` and `INPUT_REQUIRED`; add streaming and cancel in a second step?
6. **Docs.** After implementing, add a tutorial page per piece (card, executor, client, console) and a PT-BR version of each.
