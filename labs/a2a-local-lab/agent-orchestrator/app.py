"""agent-orchestrator: A2A server that is also an A2A client of agent-calc. No LLM."""
import os, re
import httpx
from starlette.applications import Starlette
from a2a.client import ClientConfig, create_client
from a2a.helpers.proto_helpers import new_task_from_user_message, new_text_message, new_text_part
from a2a.server.agent_execution import AgentExecutor
from a2a.server.request_handlers import DefaultRequestHandler
from a2a.server.routes.agent_card_routes import create_agent_card_routes
from a2a.server.routes.jsonrpc_routes import create_jsonrpc_routes
from a2a.server.tasks import InMemoryTaskStore, TaskUpdater
from a2a.types.a2a_pb2 import (AgentCapabilities, AgentCard, AgentInterface, AgentSkill, Role,
                               SendMessageRequest, TaskState)

PUBLIC_URL = os.getenv("PUBLIC_URL", "http://localhost:8000/tap/orchestrator")
CALC_URL = os.getenv("CALC_URL", "http://localhost:8000/tap/calc")  # via the console tap
TRACE_URL = os.getenv("LAB_TRACE_URL", "http://localhost:8000/ingest")
HELP = "Try: convert 100 USD to BRL and add 5"


def trace(step: str, data: dict) -> None:
    try:
        httpx.post(TRACE_URL, json={"agent": "orchestrator", "step": step, "data": data}, timeout=0.5)
    except Exception:
        pass


async def ask_calc(text: str) -> str:
    """Act as an A2A client: discover calc (Agent Card), send a message, read the artifact."""
    client = await create_client(CALC_URL, client_config=ClientConfig(streaming=False))
    try:
        req = SendMessageRequest(message=new_text_message(text, role=Role.ROLE_USER))
        task = None
        async for resp in client.send_message(req):
            if resp.HasField("task"):
                task = resp.task
        if task is None or task.status.state != TaskState.TASK_STATE_COMPLETED:
            msg = task.status.message.parts[0].text if task and task.status.message.parts else "no result"
            raise RuntimeError(f"calc said: {msg}")
        return task.artifacts[0].parts[0].text
    finally:
        await client.close()


class OrchestratorExecutor(AgentExecutor):
    async def execute(self, context, event_queue):
        if not context.current_task:
            await event_queue.enqueue_event(new_task_from_user_message(context.message))
        up = TaskUpdater(event_queue, context.task_id, context.context_id)
        text = context.get_user_input().strip()
        trace("received", {"text": text, "task_id": context.task_id})
        await up.start_work()
        m = re.fullmatch(r"convert (.+?) and add ([\d.]+)", text, re.I)
        if not m:  # missing info -> INPUT_REQUIRED; the client answers with a new message
            trace("needs_input", {"reason": "could not parse the request"})
            await up.requires_input(up.new_agent_message([new_text_part(f"I did not understand. {HELP}")]))
            return
        try:
            trace("plan", {"step1": f"calc: {m[1]}", "step2": f"calc: <step1> + {m[2]}"})
            converted = await ask_calc(m[1])
            trace("step1_done", {"converted": converted})
            total = await ask_calc(f"{converted} + {m[2]}")
            trace("step2_done", {"total": total})
        except Exception as e:
            trace("failed", {"error": str(e)})
            await up.failed(up.new_agent_message([new_text_part(str(e))]))
            return
        await up.add_artifact([new_text_part(total)], name="total")
        await up.complete()

    async def cancel(self, context, event_queue):
        await TaskUpdater(event_queue, context.task_id, context.context_id).cancel()


card = AgentCard(
    name="orchestrator",
    description="Parses a sentence and delegates to agent-calc over A2A (no LLM).",
    version="0.1.0",
    supported_interfaces=[AgentInterface(url=PUBLIC_URL, protocol_binding="JSONRPC", protocol_version="1.0")],
    capabilities=AgentCapabilities(streaming=True),
    default_input_modes=["text/plain"],
    default_output_modes=["text/plain"],
    skills=[AgentSkill(id="convert_and_add", name="Convert and add",
                       description="Convert a currency amount, then add a number",
                       tags=["orchestration"], examples=["convert 100 USD to BRL and add 5"])],
)
handler = DefaultRequestHandler(agent_executor=OrchestratorExecutor(), task_store=InMemoryTaskStore(), agent_card=card)
app = Starlette(routes=create_agent_card_routes(card) + create_jsonrpc_routes(handler, "/"))
# run: uvicorn app:app --port 9000
