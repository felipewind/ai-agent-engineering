# Lab 2: laboratório A2A local sem LLM

Aprenda todo o fluxo do A2A (descoberta, ciclo de vida da task, streaming, falha, cancelamento) **sem LLM e sem nuvem**. Código: [`labs/a2a-local-lab`](https://github.com/felipewind/ai-agent-engineering/tree/main/labs/a2a-local-lab). Baseado no `a2a-sdk` 1.4 (protocolo v1.0, binding JSON-RPC).

!!! tip "Execução guiada"
    [Abra a apresentação guiada](../slides/a2a-lab.html?lang=pt){ target=_blank } em outra aba: ela conduz cada passo abaixo e explica o que acontece.

## O que você recebe

```mermaid
flowchart LR
    B[UI no browser] -->|/tap/orchestrator| K[lab-console :8000]
    K -->|repassa + registra| O[agent-orchestrator :9000]
    O -->|cliente A2A, /tap/calc| K
    K -->|repassa + registra| C[agent-calc :9001]
    O -.eventos de passo.-> K
    C -.eventos de passo.-> K
```

| Projeto | Porta | Papel |
|---|---|---|
| `agent-calc` | 9001 | Servidor A2A. Skills `calculate` (`2+3*4`) e `convert` (taxas fixas: USD, BRL, EUR, JPY). `sleep N` é um passo lento para testar cancelamento. |
| `agent-orchestrator` | 9000 | Servidor **e** cliente A2A. Interpreta `convert 100 USD to BRL and add 5` com regex e chama o `agent-calc` duas vezes. |
| `lab-console` | 8000 | UI, barramento de eventos (SSE) e os **taps**: proxies reversos em `/tap/calc` e `/tap/orchestrator` que repassam cada chamada sem alterar e a registram. |

Cada agente é um `app.py` (cerca de 90 linhas). Os Agent Cards anunciam a URL do tap como endereço, então todo o tráfego, inclusive entre agentes, passa pelo console.

## Como rodar

```bash
cd labs/a2a-local-lab
(cd agent-calc && uv run uvicorn app:app --port 9001) &
(cd agent-orchestrator && uv run uvicorn app:app --port 9000) &
(cd lab-console && uv run uvicorn console:app --port 8000)
```

Abra <http://localhost:8000>. Sem `uv`: em cada pasta rode `python -m venv .venv && . .venv/bin/activate && pip install -e . && uvicorn ...`. Para parar tudo: `pkill -f uvicorn`.

## Roteiro

1. **Discover**: escolha `orchestrator` e clique em *Discover*. Você vê o Agent Card (skills, capacidades, URL da interface).
2. **SendMessage** com `convert 100 USD to BRL and add 5`. O diagrama de sequência mostra: browser para orquestrador, o orquestrador buscando o card do calc, duas chamadas `SendMessage` ao calc e a task final `COMPLETED` com artifact `505.0`. As notas amarelas são eventos de passo de dentro dos agentes.
3. **Streaming**: clique em *SendStreamingMessage*. A resposta é um fluxo de eventos: `task` (SUBMITTED), `statusUpdate` (WORKING), `artifactUpdate`, `statusUpdate` (COMPLETED). Cada chunk SSE vira uma seta.
4. **Falha**: `convert 5 XXX to BRL and add 1` resulta em `FAILED` com a mensagem do calc.
5. **Input required**: envie `add 5`. A task termina em `INPUT_REQUIRED`. Envie uma frase correta com o mesmo `taskId` e `contextId` (a UI preenche) para continuar.
6. **Cancelar**: escolha o agente `calc`, envie `sleep 20` com streaming e clique em *CancelTask* (usa o último `taskId`): o estado vira `CANCELED`.
7. **Quebre de propósito**: edite o corpo JSON (método errado, sem `messageId`) e leia o erro JSON-RPC.

Clique em qualquer seta para abrir uma janela com os dados completos (← → navegam entre eventos). Arraste a divisória para redimensionar o painel esquerdo ou use ☰ para recolhê-lo.

## O que vale observar

- As requisições precisam do header `A2A-Version: 1.0`; sem ele o servidor responde com erro de versão. A UI e o cliente do SDK já o enviam.
- Na v1.0 os métodos são `SendMessage`, `SendStreamingMessage`, `GetTask`, `CancelTask` e os estados têm o formato `TASK_STATE_COMPLETED`.
- Resultados ficam em **artifacts**; mensagens de status carregam progresso ou erros.
- Formato do executor: criar a `Task` no primeiro turno e depois usar o `TaskUpdater` (`start_work`, `add_artifact`, `complete`, `failed`, `requires_input`).
- A função `trace()` de cada agente é opcional; sem ela a visão de rede continua funcionando.

## Limites

Task store em memória (reiniciar apaga as tasks), sem autenticação, só JSON-RPC (sem REST ou gRPC), histórico do console em memória. É uma ferramenta de estudo, não um modelo para produção.
