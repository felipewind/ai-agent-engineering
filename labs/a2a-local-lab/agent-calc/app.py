"""agent-calc: an A2A server with NO LLM. Pure deterministic Python."""
import ast, asyncio, operator, os, re
import httpx
from starlette.applications import Starlette
from a2a.helpers.proto_helpers import new_task_from_user_message, new_text_part
from a2a.server.agent_execution import AgentExecutor
from a2a.server.request_handlers import DefaultRequestHandler
from a2a.server.routes.agent_card_routes import create_agent_card_routes
from a2a.server.routes.jsonrpc_routes import create_jsonrpc_routes
from a2a.server.tasks import InMemoryTaskStore, TaskUpdater
from a2a.types.a2a_pb2 import AgentCapabilities, AgentCard, AgentInterface, AgentSkill

# Public URL = the console's tap, so every call is visible in the lab console.
PUBLIC_URL = os.getenv("PUBLIC_URL", "http://localhost:8000/tap/calc")
TRACE_URL = os.getenv("LAB_TRACE_URL", "http://localhost:8000/ingest")
RATES = {"USD": 1.0, "BRL": 5.0, "EUR": 0.9, "JPY": 150.0}  # fixed, per 1 USD
OPS = {ast.Add: operator.add, ast.Sub: operator.sub, ast.Mult: operator.mul, ast.Div: operator.truediv}


def trace(step: str, data: dict) -> None:
    """Optional observability: send a step event to the lab console (ignored if down)."""
    try:
        httpx.post(TRACE_URL, json={"agent": "calc", "step": step, "data": data}, timeout=0.5)
    except Exception:
        pass


def calc(expr: str) -> float:
    def ev(n):
        if isinstance(n, ast.Constant) and isinstance(n.value, (int, float)):
            return n.value
        if isinstance(n, ast.BinOp) and type(n.op) in OPS:
            return OPS[type(n.op)](ev(n.left), ev(n.right))
        raise ValueError("unsupported expression")
    return ev(ast.parse(expr, mode="eval").body)


def convert(m: re.Match) -> float:
    amount, src, dst = float(m[1]), m[2].upper(), m[3].upper()
    if src not in RATES or dst not in RATES:
        raise ValueError(f"unknown currency (known: {', '.join(RATES)})")
    return round(amount / RATES[src] * RATES[dst], 2)


class CalcExecutor(AgentExecutor):
    async def execute(self, context, event_queue):
        if not context.current_task:  # first turn: create the Task (state SUBMITTED)
            await event_queue.enqueue_event(new_task_from_user_message(context.message))
        up = TaskUpdater(event_queue, context.task_id, context.context_id)
        text = context.get_user_input().strip()
        trace("received", {"text": text, "task_id": context.task_id})
        await up.start_work()  # state WORKING
        try:
            if m := re.fullmatch(r"sleep (\d+)", text):  # slow step, to try CancelTask
                for _ in range(int(m[1]) * 2):
                    await asyncio.sleep(0.5)
                result, skill = "slept", "sleep"
            elif m := re.fullmatch(r"([\d.]+)\s*([A-Za-z]{3}) to ([A-Za-z]{3})", text):
                result, skill = convert(m), "convert"
            else:
                result, skill = calc(text), "calculate"
        except Exception as e:  # any error -> FAILED with a message
            trace("failed", {"error": str(e)})
            await up.failed(up.new_agent_message([new_text_part(f"Error: {e}")]))
            return
        trace("computed", {"skill": skill, "result": result})
        await up.add_artifact([new_text_part(str(result))], name="result")
        await up.complete()  # state COMPLETED

    async def cancel(self, context, event_queue):
        trace("cancelled", {"task_id": context.task_id})
        await TaskUpdater(event_queue, context.task_id, context.context_id).cancel()


card = AgentCard(
    name="calc",
    description="Deterministic calculator and currency converter (no LLM).",
    version="0.1.0",
    supported_interfaces=[AgentInterface(url=PUBLIC_URL, protocol_binding="JSONRPC", protocol_version="1.0")],
    capabilities=AgentCapabilities(streaming=True),
    default_input_modes=["text/plain"],
    default_output_modes=["text/plain"],
    skills=[
        AgentSkill(id="calculate", name="Calculate", description="Arithmetic: + - * /",
                   tags=["math"], examples=["2+3*4"]),
        AgentSkill(id="convert", name="Convert", description="Fixed-rate currency conversion",
                   tags=["currency"], examples=["100 USD to BRL"]),
    ],
)
handler = DefaultRequestHandler(agent_executor=CalcExecutor(), task_store=InMemoryTaskStore(), agent_card=card)
app = Starlette(routes=create_agent_card_routes(card) + create_jsonrpc_routes(handler, "/"))
# run: uvicorn app:app --port 9001
