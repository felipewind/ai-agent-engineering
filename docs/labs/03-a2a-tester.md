# Lab 3: A2A Tester Client

A standalone, single-page **test client for any A2A agent**. It connects by URL, reads the Agent Card, sends A2A calls and shows every byte that went over the wire.

[Open the A2A Tester](../tools/a2a-tester.html){ .md-button .md-button--primary }

Design rationale: [plan](../plans/a2a-tester-client.md).

## What it does

- **Connect**: fetches `/.well-known/agent-card.json` (falls back to `agent.json`), shows name, skills, capabilities and the JSON-RPC endpoint (editable).
- **Operations**: `SendMessage`, `SendStreamingMessage`, `GetTask`, `ListTasks`, `CancelTask`, `SubscribeToTask`, or any **raw JSON-RPC** body.
- **Dialects**: A2A v1.0 (`SendMessage`, `ROLE_USER`) or v0.3 (`message/send`, `kind: text`); picked from the card when possible.
- **Flow**: live sequence diagram. Blue = request, green = response, dashed orange = SSE event. Click any arrow.
- **Wire log + detail**: raw request/response headers and bodies, every SSE event with timing, copy as cURL.
- **Tasks**: state history per task; click an id to reuse it. `contextId` is carried over automatically.
- **Export** the session as JSON. Bearer tokens stay in memory and are masked in the log.

## Run it against Lab 2

```bash
# terminal 1: an A2A agent
cd labs/a2a-local-lab/agent-calc && uv run uvicorn app:app --port 9001
# terminal 2: CORS proxy (most agents don't send CORS headers)
cd labs/a2a-tester && python proxy.py
```

1. Open the tester, set **URL** `http://localhost:9001` and **Proxy** `http://localhost:8787`, click **Connect**.
2. The calc card advertises the Lab console tap (`:8000/tap/calc`). Run the console too, or change the endpoint to `http://localhost:9001/`.
3. Send `2+3*4` with **SendMessage**, then with **SendStreamingMessage** and watch `submitted → working → artifact → completed` arrive as SSE events.
4. Run **GetTask** with the filled `taskId`.

## How it differs from the Lab 2 console

The Lab 2 console observes traffic that the lab agents report to it. The tester **is** the A2A client, so it captures real wire traffic and works with any agent, local or remote.

## Notes

- **CORS**: without the proxy, the browser blocks agents that don't allow your origin. The proxy forwards any URL: run it only locally.
- gRPC is not supported (browser limitation); REST binding is a future step.
