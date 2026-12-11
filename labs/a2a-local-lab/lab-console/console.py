"""lab-console: event bus (SSE), taps (reverse proxies that record A2A traffic) and the UI."""
import asyncio, json, time
from pathlib import Path
import httpx
from starlette.applications import Starlette
from starlette.requests import Request
from starlette.responses import FileResponse, JSONResponse, Response, StreamingResponse
from starlette.routing import Route

UPSTREAM = {"calc": "http://localhost:9001", "orchestrator": "http://localhost:9000"}
DEFAULT_CALLER = {"calc": "orchestrator", "orchestrator": "browser"}  # who normally calls whom
HISTORY: list[dict] = []
LISTENERS: set[asyncio.Queue] = set()
http = httpx.AsyncClient(timeout=None)


def publish(ev: dict) -> None:
    ev.update(id=len(HISTORY), ts=time.time())
    HISTORY.append(ev)
    for q in LISTENERS:
        q.put_nowait(ev)


def parse(raw: bytes):
    try:
        return json.loads(raw)
    except Exception:
        return raw.decode(errors="replace")


async def ingest(request: Request):  # step events posted by the agents
    publish({"kind": "step", **await request.json()})
    return Response(status_code=204)


async def events(request: Request):  # SSE: replay history, then live
    q: asyncio.Queue = asyncio.Queue()
    for ev in HISTORY:
        q.put_nowait(ev)
    LISTENERS.add(q)

    async def gen():
        try:
            while True:
                yield f"data: {json.dumps(await q.get())}\n\n"
        finally:
            LISTENERS.discard(q)
    return StreamingResponse(gen(), media_type="text/event-stream")


async def clear(request: Request):
    HISTORY.clear()
    return Response(status_code=204)


async def tap(request: Request):
    """Forward the call unchanged to the agent and record request, response and SSE chunks."""
    target = request.path_params["target"]
    path = request.path_params.get("path", "")
    src = request.headers.get("x-lab-from") or DEFAULT_CALLER[target]
    body = await request.body()
    req = parse(body) if body else None
    label = req.get("method") if isinstance(req, dict) else f"{request.method} /{path}"
    publish({"kind": "request", "from": src, "to": target, "label": label,
             "http": f"{request.method} /{path}", "headers": dict(request.headers), "body": req})
    t0 = time.time()
    headers = {k: v for k, v in request.headers.items() if k.lower() not in ("host", "content-length", "x-lab-from")}
    upstream = await http.send(http.build_request(request.method, f"{UPSTREAM[target]}/{path}", headers=headers,
                                                  content=body), stream=True)
    out_headers = {k: v for k, v in upstream.headers.items()
                   if k.lower() not in ("content-length", "content-encoding", "transfer-encoding")}
    streaming = "text/event-stream" in upstream.headers.get("content-type", "")

    async def relay():
        chunks = []
        async for chunk in upstream.aiter_raw():
            chunks.append(chunk)
            if streaming:
                for line in chunk.decode(errors="replace").splitlines():
                    if line.startswith("data:"):
                        publish({"kind": "sse", "from": target, "to": src, "label": "SSE event",
                                 "body": parse(line[5:].strip().encode())})
            yield chunk
        await upstream.aclose()
        if not streaming:
            publish({"kind": "response", "from": target, "to": src, "label": f"{upstream.status_code} {label}",
                     "status": upstream.status_code, "ms": round((time.time() - t0) * 1000),
                     "body": parse(b"".join(chunks))})
    return StreamingResponse(relay(), status_code=upstream.status_code, headers=out_headers)


async def index(request: Request):
    return FileResponse(Path(__file__).with_name("index.html"))

app = Starlette(routes=[
    Route("/", index), Route("/events", events), Route("/ingest", ingest, methods=["POST"]),
    Route("/clear", clear, methods=["POST"]),
    Route("/tap/{target}", tap, methods=["GET", "POST"]),
    Route("/tap/{target}/{path:path}", tap, methods=["GET", "POST"]),
])
# run: uvicorn console:app --port 8000
