"""Lab 1: a tool-using agent with guards.

Provider-neutral: the model is any callable behind `call_model`.
A scripted demo model is included so the lab runs with no LLM and
no dependencies:  python agent.py
"""
import datetime
import json


def get_time() -> str:
    """Current UTC time as an ISO-8601 string."""
    return datetime.datetime.now(datetime.timezone.utc).isoformat()


def add(a: float, b: float) -> float:
    """Add two numbers."""
    return a + b


def send_message(to: str, text: str) -> str:
    """Simulated side-effect tool (sends nothing)."""
    return f"message queued for {to}: {text!r}"


# name -> (function, requires_approval)
TOOLS = {
    "get_time": (get_time, False),
    "add": (add, False),
    "send_message": (send_message, True),
}


def call_model(messages, tool_names):
    """Plug your model client here.

    Return {"type": "answer", "content": str} or
    {"type": "tool", "name": str, "args": dict}.
    """
    raise NotImplementedError("adapt your model client here, or use demo_model")


def demo_model(messages, tool_names):
    """Deterministic stand-in for an LLM, for the offline demo and tests."""
    done = {m["name"]: m["content"] for m in messages if m.get("role") == "tool"}
    if "add" not in done:
        return {"type": "tool", "name": "add", "args": {"a": 17.5, "b": 24.25}}
    if "get_time" not in done:
        return {"type": "tool", "name": "get_time", "args": {}}
    return {
        "type": "answer",
        "content": f"17.5 + 24.25 = {done['add']}. Current UTC time: {done['get_time']}.",
    }


def run(goal, model=demo_model, max_steps=6, approve=None, log=print):
    """Run the agent loop with a step limit, validation and approval gate.

    approve(name, args) -> bool decides side-effect tools; default denies.
    Tool errors are fed back to the model as data, not raised.
    """
    approve = approve or (lambda name, args: False)
    messages = [{"role": "user", "content": goal}]
    for i in range(max_steps):
        step = model(messages, list(TOOLS))
        log(f"step {i}: {json.dumps(step)[:160]}")
        if step["type"] == "answer":
            return step["content"]
        name, args = step.get("name"), step.get("args", {})
        if name not in TOOLS:
            result = f"error: unknown tool {name!r}; available: {sorted(TOOLS)}"
        else:
            fn, needs_approval = TOOLS[name]
            if needs_approval and not approve(name, args):
                result = f"error: {name} was not approved; do not retry it"
            else:
                try:
                    result = str(fn(**args))
                except Exception as e:  # report errors to the model
                    result = f"error: {type(e).__name__}: {e}"
        messages.append({"role": "tool", "name": name, "content": result})
    return "Stopped: step limit reached"


if __name__ == "__main__":
    print(run("What is 17.5 + 24.25, and what time is it in UTC?"))
