"""Tests for Lab 1. Stdlib only: python -m unittest -v"""
import unittest

from agent import TOOLS, add, demo_model, get_time, run


def scripted(steps):
    it = iter(steps)
    return lambda messages, tools: next(it)


class TestTools(unittest.TestCase):
    def test_add(self):
        self.assertEqual(add(17.5, 24.25), 41.75)

    def test_get_time_is_iso_utc(self):
        self.assertTrue(get_time().endswith("+00:00"))


class TestLoop(unittest.TestCase):
    def test_demo_end_to_end(self):
        out = run("demo", model=demo_model, log=lambda *_: None)
        self.assertIn("41.75", out)

    def test_unknown_tool_is_fed_back_not_raised(self):
        model = scripted([
            {"type": "tool", "name": "nope", "args": {}},
            {"type": "answer", "content": "recovered"},
        ])
        self.assertEqual(run("x", model=model, log=lambda *_: None), "recovered")

    def test_invalid_args_are_fed_back(self):
        seen = {}

        def model(messages, tools):
            for m in messages:
                if m.get("role") == "tool":
                    seen["result"] = m["content"]
                    return {"type": "answer", "content": "ok"}
            return {"type": "tool", "name": "add", "args": {"a": "x", "b": 1}}

        run("x", model=model, log=lambda *_: None)
        self.assertIn("error", seen["result"])

    def test_step_limit(self):
        model = lambda m, t: {"type": "tool", "name": "get_time", "args": {}}
        out = run("x", model=model, max_steps=3, log=lambda *_: None)
        self.assertEqual(out, "Stopped: step limit reached")

    def test_side_effect_tool_denied_by_default(self):
        seen = {}

        def model(messages, tools):
            for m in messages:
                if m.get("role") == "tool":
                    seen["result"] = m["content"]
                    return {"type": "answer", "content": "ok"}
            return {"type": "tool", "name": "send_message",
                    "args": {"to": "ana", "text": "hi"}}

        run("x", model=model, log=lambda *_: None)
        self.assertIn("not approved", seen["result"])

    def test_side_effect_tool_runs_when_approved(self):
        model = scripted([
            {"type": "tool", "name": "send_message",
             "args": {"to": "ana", "text": "hi"}},
            {"type": "answer", "content": "sent"},
        ])
        out = run("x", model=model, approve=lambda n, a: True,
                  log=lambda *_: None)
        self.assertEqual(out, "sent")
        self.assertIn("send_message", TOOLS)


if __name__ == "__main__":
    unittest.main()
