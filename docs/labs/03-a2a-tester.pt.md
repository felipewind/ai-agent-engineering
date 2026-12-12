# Lab 3: Cliente Testador A2A

Um **cliente de teste para qualquer agente A2A**, em uma única página. Conecta por URL, lê o Agent Card, envia chamadas A2A e mostra cada byte que passou pela rede.

[Abrir o Testador A2A](../tools/a2a-tester.html){ .md-button .md-button--primary }

Racional do design: [plano](../plans/a2a-tester-client.md).

## O que ele faz

- **Conectar**: busca `/.well-known/agent-card.json` (ou `agent.json`), mostra nome, skills, capabilities e o endpoint JSON-RPC (editável).
- **Operações**: `SendMessage`, `SendStreamingMessage`, `GetTask`, `ListTasks`, `CancelTask`, `SubscribeToTask` ou qualquer corpo **JSON-RPC bruto**.
- **Dialetos**: A2A v1.0 (`SendMessage`, `ROLE_USER`) ou v0.3 (`message/send`, `kind: text`); escolhido pelo card quando possível.
- **Fluxo**: diagrama de sequência ao vivo. Azul = requisição, verde = resposta, laranja tracejado = evento SSE. Clique em qualquer seta.
- **Log bruto + detalhe**: headers e corpos de requisição/resposta, cada evento SSE com tempo, copiar como cURL.
- **Tasks**: histórico de estados por task; clique no id para reutilizar. O `contextId` é reaproveitado automaticamente.
- **Exportar** a sessão em JSON. Tokens Bearer ficam só em memória e são mascarados no log.

## Rodando contra o Lab 2

```bash
# terminal 1: um agente A2A
cd labs/a2a-local-lab/agent-calc && uv run uvicorn app:app --port 9001
# terminal 2: proxy CORS (a maioria dos agentes não envia headers CORS)
cd labs/a2a-tester && python proxy.py
```

1. Abra o testador, coloque **URL** `http://localhost:9001` e **Proxy** `http://localhost:8787`, clique em **Connect**.
2. O card do calc anuncia o tap do console do Lab (`:8000/tap/calc`). Rode o console também ou troque o endpoint para `http://localhost:9001/`.
3. Envie `2+3*4` com **SendMessage**, depois com **SendStreamingMessage** e veja `submitted → working → artifact → completed` chegarem como eventos SSE.
4. Rode **GetTask** com o `taskId` preenchido.

## Diferença para o console do Lab 2

O console do Lab 2 observa o tráfego que os agentes do lab reportam. O testador **é** o cliente A2A, então captura o tráfego real e funciona com qualquer agente, local ou remoto.

## Observações

- **CORS**: sem o proxy, o navegador bloqueia agentes que não liberam sua origem. O proxy repassa qualquer URL: rode só localmente.
- gRPC não é suportado (limitação do navegador); binding REST fica para depois.
