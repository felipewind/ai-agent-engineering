# Lab 2 (proposta): laboratório A2A local sem LLM

!!! info "Status"
    Apenas proposta. Nada foi implementado ainda. Versões verificadas em 11/12/2026: `a2a-sdk` 1.4.1 (Python 3.10+, tipos baseados em protobuf, spec v1.0) e [A2A Inspector](https://github.com/a2aproject/a2a-inspector) 0.2.0.

## Objetivo

Aprender todo o fluxo do A2A (descoberta, ciclo de vida da task, streaming, erros) **sem LLM e sem nuvem**: dois agentes pequenos com lógica determinística, um rastro ao vivo de tudo o que acontece entre eles e uma tela no browser para enviar requisições A2A manualmente.

## Arquitetura

```mermaid
flowchart LR
    B[Browser: console UI] -->|A2A JSON-RPC via tap| T1[tap :9100]
    T1 --> O[agent-orchestrator :9000]
    O -->|cliente A2A via tap| T2[tap :9101]
    T2 --> C[agent-calc :9001]
    T1 -.eventos de rede.-> K[lab-console :8000]
    T2 -.eventos de rede.-> K
    O -.eventos de passo.-> K
    C -.eventos de passo.-> K
    K -->|SSE| B
```

Três projetos pequenos e independentes, cada um com seu `pyproject.toml` e README:

| Projeto | Porta | Papel |
|---|---|---|
| `agent-calc` | 9001 | Somente **servidor** A2A. Skills: `calculate` (`2+3*4`) e `convert` (tabela de câmbio fixa, ex.: `100 USD to BRL`). Python puro, sem I/O. |
| `agent-orchestrator` | 9000 | **Servidor e cliente** A2A. Interpreta uma frase como `convert 100 USD to BRL and add 5`, chama o `agent-calc` duas vezes e combina as respostas. O parsing é regex, não IA. |
| `lab-console` | 8000 | Backend de observabilidade e a UI do browser (um HTML estático, JS puro, sem build). Também hospeda os dois taps. |

Os agentes não conhecem o console. O único acoplamento é uma variável de ambiente opcional `LAB_TRACE_URL`.

## Cenário

1. Você envia `convert 100 USD to BRL and add 5` ao orquestrador.
2. Ele cria uma task e a move para `WORKING`, chama o `agent-calc` (`convert`) e depois de novo (`calculate`: `resultado + 5`).
3. Publica o **artifact** final e move a task para `COMPLETED`.
4. Variações didáticas: moeda desconhecida faz o `agent-calc` retornar `FAILED`; uma mensagem como `add 5` (sem operando à esquerda) leva o orquestrador a `INPUT_REQUIRED`, e você responde em uma segunda mensagem no mesmo `contextId`; a chamada com streaming mostra cada atualização de status como evento SSE; `CancelTask` em um passo lento (comando `sleep 5`) mostra o cancelamento.

## Estrutura do código (o mais simples possível)

```text
a2a-local-lab/
  agent-calc/
    pyproject.toml          # a2a-sdk[http-server], uvicorn
    app.py                  # AgentCard + AgentExecutor + rotas Starlette (~80 linhas)
  agent-orchestrator/
    pyproject.toml          # a2a-sdk[http-server], uvicorn, httpx
    app.py                  # mesmo formato, mais uma chamada de cliente A2A (~100 linhas)
  lab-console/
    pyproject.toml          # starlette, uvicorn, httpx
    console.py              # /events (SSE), /ingest, taps (~120 linhas)
    index.html              # UI (~250 linhas)
  README.md                 # passos para rodar
```

Cada agente é um arquivo com três partes, seguindo o formato do SDK:

```python
class CalcExecutor(AgentExecutor):
    async def execute(self, context, event_queue):
        # lê o texto de context.message, calcula, publica eventos de status/artifact
        # helpers do TaskUpdater: start_work(), add_artifact(...), complete(), failed()
        ...

card = AgentCard(name="calc", skills=[...], supported_interfaces=[...])
routes = create_agent_card_routes(card) + create_jsonrpc_routes(handler, "/")
app = Starlette(routes=routes)   # rodar com: uvicorn app:app --port 9001
```

Peças do SDK usadas: `AgentExecutor`, `TaskUpdater`, `DefaultRequestHandler` com `InMemoryTaskStore`, `create_agent_card_routes` (serve `/.well-known/agent-card.json`), `create_jsonrpc_routes` e, no cliente, `ClientFactory` / `create_client`. Os argumentos exatos serão confirmados na implementação, pois a 1.x mudou vários da API 0.3.

## Observabilidade: duas camadas

1. **Visão de rede (zero código nos agentes).** Um *tap* é um proxy reverso minúsculo dentro do `lab-console`: repassa cada chamada HTTP sem alterá-la e registra linha de requisição, headers, corpo JSON, status, tempo e, no streaming, cada chunk SSE. O browser e o orquestrador falam com os agentes *através* dos taps, então você vê as mensagens A2A reais (`SendMessage`, `GetTask`, busca do Agent Card) exatamente como cruzam a rede.
2. **Visão de passos (cerca de 5 linhas em cada agente).** Um helper `trace("calc", "parsed", {...})` envia um pequeno evento JSON para `LAB_TRACE_URL` (ignorado se não definido). Os eventos marcam o que a rede não mostra: entrada interpretada, skill escolhida, transições de estado, resultado calculado.

A UI mostra um **diagrama de sequência** (raias Browser, Orchestrator, Calc, setas adicionadas ao vivo via SSE), uma **linha do tempo** com tempos por evento e um **painel de detalhe** com o JSON bruto de cada seta. Ao clicar numa seta você vê o payload exato, com anotações curtas ("este é o objeto Task", "o `contextId` se mantém entre turnos").

## Tela do browser para enviar requisições A2A

Um "construtor de requisições" na mesma página, apontável para qualquer URL de agente:

- **Discover**: busca `/.well-known/agent-card.json` e mostra skills, capacidades e interfaces.
- **Send**: formulário para `SendMessage` e `SendStreamingMessage` (texto, `contextId` / `taskId` opcionais), mostrando o corpo JSON-RPC gerado numa caixa editável antes de enviar, para você aprender o schema e quebrá-lo de propósito.
- **Acompanhamento**: botões `GetTask`, `CancelTask` e `SubscribeToTask`, pré-preenchidos com o último task id.
- **Resposta**: JSON bruto ao lado de um selo de estado legível (`SUBMITTED`, `WORKING`, `INPUT_REQUIRED`, `COMPLETED`, `FAILED`), mais os artifacts.

O browser chama os taps do console (mesma origem), o que evita CORS. É a mesma ideia do [A2A Inspector](https://github.com/a2aproject/a2a-inspector) (validação do card e chat com console de debug), mas a nossa também mostra o salto agente-para-agente. O Inspector continua sendo um extra opcional: rode contra `:9001` para validar o card.

## Passos para rodar (alvo)

```bash
cd a2a-local-lab
(cd agent-calc && uv run uvicorn app:app --port 9001) &
(cd agent-orchestrator && uv run uvicorn app:app --port 9000) &
(cd lab-console && uv run uvicorn console:app --port 8000)
# abra http://localhost:8000
```

## Decisões e perguntas em aberto

1. **Python e `a2a-sdk` 1.4.x.** Recomendado: o SDK oficial mantém o código honesto e ensina a API real. Um servidor JSON-RPC feito à mão seria ainda mais simples, mas não ensinaria o SDK. Pode seguir com o SDK?
2. **Local no repositório.** Colocar os três projetos em `labs/a2a-local-lab/` neste repo, ou em um repo separado linkado no site?
3. **Transporte.** Só JSON-RPC sobre HTTP (recomendado; mais fácil de ler no browser). REST e gRPC ficam de fora.
4. **Orquestrador chamando o `calc`.** Chamada direta de cliente (recomendado) ou descoberta pela URL do Agent Card digitada na UI?
5. **Escopo das variações.** Começar com o caminho feliz mais `FAILED` e `INPUT_REQUIRED`; streaming e cancelamento num segundo passo?
6. **Docs.** Após implementar, adicionar uma página de tutorial por peça (card, executor, cliente, console) e a versão PT-BR de cada.
