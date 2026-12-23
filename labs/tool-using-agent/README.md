# Lab 1: tool-using agent

Runnable code for [Lab 1](https://felipewind.github.io/ai-agent-engineering/labs/01-tool-using-agent/).
No dependencies, Python 3.10+.

```bash
python agent.py          # offline demo with a scripted model
python -m unittest -v    # tests
```

`agent.py` contains the tools, the guarded loop (step limit, unknown-tool
and invalid-argument recovery, approval gate for side-effect tools) and a
`call_model` stub where you plug in any LLM client. The demo model shows
the expected trace without needing an API key.
