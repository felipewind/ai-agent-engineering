# Plan: A2A Tester Client (front end)

> Status: **v1 implemented**, see [Lab 3](../labs/03-a2a-tester.md).

A standalone web app that acts as a **generic test client for any agent exposed over A2A**: connect by URL, discover the Agent Card, send every A2A operation, and **see exactly what was sent and what came back**.

## 1. Goals

- Point at **any** A2A agent (local or remote), not only the lab agents.
- Exercise all core operations: `SendMessage`, `SendStreamingMessage`, `GetTask`, `ListTasks`, `CancelTask`, `SubscribeToTask` (resubscribe) and push-notification config calls.
- Show the communication flow as a **live sequence diagram** plus a **raw wire log** (HTTP request/response, headers, JSON-RPC bodies, each SSE event).
- Zero server state: exports a session as JSON/HAR so a run can be shared or replayed.

Non-goals (v1): acting as an A2A *server*, load testing, multi-user accounts.

## 2. How it differs from the Lab 2 console

The [Lab 2 console](../labs/02-a2a-local-lab.md) (`labs/a2a-local-lab/lab-console`, port 8000) already has a live sequence diagram and an event modal. We reuse those ideas, but:

| Lab console | Tester client |
|---|---|
| Wired to the lab's orchestrator + calc agents | Any agent, URL typed by the user |
| Observes traffic the lab agents report | Is itself the A2A client, so it captures the real wire traffic |
| Python backend serves the page | Static SPA (can live on GitHub Pages) + optional tiny proxy |
| Fixed scenario | Free-form requests, saved presets, replay |

## 3. Architecture

```
Browser SPA ──(direct, if CORS allows)──────────────► A2A agent
     │
     └──(else)──► local proxy (localhost:8787) ──────► A2A agent
                  forwards + streams SSE, adds CORS
```

- **SPA**: Vite + TypeScript + a light UI lib (or plain Web Components to stay close to the lab). Uses the official `@a2a-js/sdk` client types where useful, but sends requests through its own `fetch` wrapper so every byte is captured.
- **Transport interceptor**: one function wraps `fetch`; logs method, URL, headers (secrets masked), body, status, timing; for streams, parses SSE and logs each event separately.
- **Optional proxy**: ~50-line Node or Python script (`npx a2a-tester-proxy`) for agents without CORS headers. It is a pass-through; the SPA still owns the logging.
- **Bindings**: JSON-RPC first; HTTP+JSON (REST) second; gRPC out of scope for the browser (note only).

## 4. Screens

1. **Connect**: URL field → fetch `/.well-known/agent-card.json` → render card (name, skills, capabilities, security schemes, supported interfaces). Validate against the A2A schema and flag errors. Auth inputs (API key, bearer token) kept in memory only.
2. **Compose**: pick operation; message editor with text / file / data parts; `contextId` and `taskId` auto-filled from the last response; toggle streaming when the card advertises it.
3. **Flow view**: sequence diagram (Client ↔ Agent) built from the log; each arrow clickable; task state timeline (`submitted → working → input-required → completed/failed/canceled`).
4. **Wire log**: table of exchanges; detail pane with raw request and raw response side by side, pretty JSON, copy as cURL.
5. **Tasks**: list of known tasks with quick `GetTask` / `CancelTask` / resubscribe buttons.

## 5. Data model (in the browser)

```ts
type Exchange = {
  id: string; startedAt: number; durationMs?: number;
  op: string;              // e.g. "SendMessage"
  request: { url: string; method: string; headers: Record<string,string>; body?: unknown };
  response?: { status: number; headers: Record<string,string>; body?: unknown };
  events?: { at: number; data: unknown }[]; // SSE frames
  error?: string;
};
```

Sessions persist in IndexedDB; export/import as JSON.

## 6. Milestones

1. **M1 – Card + SendMessage**: connect, render card, send a message, raw log.
2. **M2 – Streaming + tasks**: SSE capture, GetTask, CancelTask, resubscribe, task timeline.
3. **M3 – Flow diagram**: sequence diagram reusing the lab's rendering ideas; click-through to raw exchange.
4. **M4 – Proxy + auth**: CORS proxy script, API key / bearer support, secret masking.
5. **M5 – Polish**: presets, replay, export, schema validation, docs page + lab exercise using the Lab 2 agents as targets.

## 7. Risks and decisions

- **CORS**: most agents won't send CORS headers; the proxy is the default path for remote agents.
- **Spec drift**: A2A versions renamed methods (`message/send` → `SendMessage`). Support both via a small method-name map chosen from the card's `protocolVersion`.
- **Secrets**: never persist tokens; mask them in the log and exports.
- **Hosting**: SPA can be published under this site's GitHub Pages; the proxy always runs on the user's machine.

## 8. Where code will live

`labs/a2a-tester/` (SPA + `proxy/`), with a guide page under Labs once M1 ships.
