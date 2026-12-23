# Engenharia de Agentes de IA

🇧🇷 Português · 🇺🇸 [**Read in English →**](README.md)

📖 **Site:** https://felipewind.github.io/ai-agent-engineering/pt/ · 🇺🇸 [English version](https://felipewind.github.io/ai-agent-engineering/)

Um guia prático, open source e neutro quanto a fornecedores, para engenheiros de software que querem projetar, construir, avaliar, proteger e operar agentes de IA. Usado para estudo e para dar aulas.

## A trilha de aprendizado

Siga as cinco etapas na ordem — cada uma se apoia na anterior:

1. **Fundamentos** — como LLMs funcionam, prompts, workflow vs. agente
2. **Construir** — o loop do agente, ferramentas e function calling, engenharia de contexto, saídas estruturadas, padrões de raciocínio, memória e RAG, frameworks
3. **Arquitetura e protocolos** — padrões multiagente, humano no loop, MCP, A2A
4. **Qualidade e produção** — avaliação, segurança, LLM-as-judge e tracing, deploy, controle de custo
5. **Laboratórios** — um agente com ferramentas, um lab A2A local e um cliente testador A2A

Comece por [Comece aqui](docs/learning-path.pt.md). As **dicas** (cards visuais curtos) e os **slides** ficam reunidos em Referência no site, para revisão rápida.

## Estrutura do repositório

| Caminho | O que fica lá |
|---|---|
| `docs/` | O guia (MkDocs Material + i18n estático). Páginas em inglês são `page.md`; as irmãs em português são `page.pt.md`. |
| `docs/slides/` | Apresentações HTML independentes (bilíngues) |
| `docs/tools/` | O app web testador A2A |
| `labs/` | Código executável dos labs (agente com ferramentas, lab A2A local, proxy do testador A2A) |
| `scripts/check_docs.py` | Verifica pares EN/PT, destinos do menu e links internos |

## Rodar localmente

```bash
pip install -r requirements.txt
python scripts/check_docs.py
mkdocs serve
mkdocs build --strict
```

## Idiomas

O inglês é o idioma principal. Toda página tem um arquivo irmão em português (PT-BR) terminando em `.pt.md`.

## Contribuindo

Veja [Contribuindo](docs/contributing.pt.md). Código e texto são distribuídos sob a [Licença MIT](LICENSE).
