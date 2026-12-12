# Lab 2: A2A local lab without an LLM

Learn the whole A2A flow (discovery, task lifecycle, streaming, failure, cancellation) with **no LLM and no cloud**. Source: [`labs/a2a-local-lab`](https://github.com/felipewind/ai-agent-engineering/tree/main/labs/a2a-local-lab). Built on `a2a-sdk` 1.4 (protocol v1.0, JSON-RPC binding).

!!! tip "Guided run"
    [Open the guided slide deck](../slides/a2a-lab.html){ target=_blank } in another tab: it walks you through each step below and explains what happens.

## What you get

```mermaid
flowchart LR
    B[Browser UI] -->|/tap/orchestrator| K[lab-console :8000]
    K -->|forward + record| O[agent-orchestrator :9000]
    O -->|A2A client, /tap/calc| K
    K -->|forward + record| C[agent-calc :9001]
    O -.step events.-> K
    C -.step events.-> K
```

| Project | Port | Role |
|---|---|---|
| `agent-calc` | 9001 | A2A server. Skills `calculate` (`2+3*4`) and `convert` (fixed rates: USD, BRL, EUR, JPY). `sleep N` is a slow step to try cancellation. |
| `agent-orchestrator` | 9000 | A2A server **and** client. Parses `convert 100 USD to BRL and add 5` with a regex and calls `agent-calc` twice. |
| `lab-console` | 8000 | UI, event bus (SSE) and the **taps**: reverse proxies at `/tap/calc` and `/tap/orchestrator` that forward every call unchanged and record it. |

Each agent is one `app.py` (about 90 lines). The Agent Cards advertise the tap URL as their address, so all traffic, including agent-to-agent, crosses the console.

## Run it

```bash
cd labs/a2a-local-lab
(cd agent-calc && uv run uvicorn app:app --port 9001) &
(cd agent-orchestrator && uv run uvicorn app:app --port 9000) &
(cd lab-console && uv run uvicorn console:app --port 8000)
```

Open <http://localhost:8000>. Without `uv`: in each folder run `python -m venv .venv && . .venv/bin/activate && pip install -e . && uvicorn ...`. Stop everything with `pkill -f uvicorn`.

## Walkthrough

1. **Discover**: pick `orchestrator`, press *Discover*. You see the Agent Card (skills, capabilities, interface URL).
2. **SendMessage** with `convert 100 USD to BRL and add 5`. The sequence diagram shows: browser to orchestrator, the orchestrator fetching the calc card, two `SendMessage` calls to calc, and the final `COMPLETED` task with artifact `505.0`. Yellow notes are step events from inside the agents.
3. **Streaming**: press *SendStreamingMessage*. The response is a stream of events: `task` (SUBMITTED), `statusUpdate` (WORKING), `artifactUpdate`, `statusUpdate` (COMPLETED). Each SSE chunk is its own arrow.
4. **Failure**: `convert 5 XXX to BRL and add 1` gives `FAILED` with the calc message.
5. **Input required**: send `add 5`. The task ends `INPUT_REQUIRED`. Send a correct sentence with the same `taskId` and `contextId` (the UI fills them) to continue it.
6. **Cancel**: choose agent `calc`, send `sleep 20` with streaming, then press *CancelTask* (uses the last `taskId`): state becomes `CANCELED`.
7. **Break it**: edit the JSON body (wrong method, missing `messageId`) and read the JSON-RPC error.

Click any arrow to open a window with the full raw data (← → move between events). Drag the divider to resize the left panel, or use ☰ to collapse it.

## Things worth noticing

- Requests must carry the header `A2A-Version: 1.0`; without it the server replies with a version error. The UI and the SDK client add it.
- In v1.0 the method names are `SendMessage`, `SendStreamingMessage`, `GetTask`, `CancelTask` and states look like `TASK_STATE_COMPLETED`.
- Results live in **artifacts**; status messages carry progress or errors.
- The executor shape: create the `Task` on the first turn, then `TaskUpdater` (`start_work`, `add_artifact`, `complete`, `failed`, `requires_input`).
- The `trace()` function in each agent is optional; delete it and the wire view still works.

## Limits

In-memory task store (restart clears tasks), no auth, JSON-RPC only (no REST or gRPC), the console keeps history in memory. It is a learning tool, not a template for production.
