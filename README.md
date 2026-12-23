# AI Agent Engineering

🇺🇸 English (default) · 🇧🇷 [**Ler em Português →**](README.pt-BR.md)

📖 **Site:** https://felipewind.github.io/ai-agent-engineering/ · 🇧🇷 [Versão em português](https://felipewind.github.io/ai-agent-engineering/pt/)

A practical, open-source, vendor-neutral guide for software engineers who want to design, build, evaluate, secure and operate AI agents. Used for study and teaching.

## The learning path

Follow the five stages in order — each builds on the previous:

1. **Foundations** — how LLMs work, prompting, workflow vs. agent
2. **Build** — the agent loop, tools and function calling, context engineering, structured outputs, reasoning patterns, memory and RAG, frameworks
3. **Architecture and protocols** — multi-agent patterns, human-in-the-loop, MCP, A2A
4. **Quality and production** — evaluation, security, LLM-as-judge and tracing, deployment, cost control
5. **Labs** — a tool-using agent, a local A2A lab, and an A2A tester client

Start at [Start here](docs/learning-path.md). **Tips** (short visual cards) and **slide decks** are collected under Reference on the site, for quick review.

## Repository layout

| Path | What lives there |
|---|---|
| `docs/` | The guide (MkDocs Material + static i18n). English pages are `page.md`; Portuguese siblings are `page.pt.md`. |
| `docs/slides/` | Standalone HTML slide decks (bilingual) |
| `docs/tools/` | The A2A tester web app |
| `labs/` | Runnable lab code (tool-using agent, A2A local lab, A2A tester proxy) |
| `scripts/check_docs.py` | Checks EN/PT page pairs, nav targets and internal links |

## Run locally

```bash
pip install -r requirements.txt
python scripts/check_docs.py
mkdocs serve
mkdocs build --strict
```

## Languages

English is the primary language. Every page has a Portuguese (PT-BR) sibling file ending in `.pt.md`.

## Contributing

See [Contributing](docs/contributing.md). Code samples and text are released under the [MIT License](LICENSE).
