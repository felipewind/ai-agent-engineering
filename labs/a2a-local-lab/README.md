# A2A local lab (no LLM)

Two tiny A2A agents with deterministic logic, plus a console to watch and drive the integration.
Full guide: https://felipewind.github.io/ai-agent-engineering/labs/02-a2a-local-lab/

```bash
# needs Python 3.10+ and uv (or: pip install -r per project pyproject)
(cd agent-calc && uv run uvicorn app:app --port 9001) &
(cd agent-orchestrator && uv run uvicorn app:app --port 9000) &
(cd lab-console && uv run uvicorn console:app --port 8000)
# open http://localhost:8000
```
