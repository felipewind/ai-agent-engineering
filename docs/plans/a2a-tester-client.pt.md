# Plano: Cliente Testador A2A (front end)

> Status: **v1 implementada**, veja o [Lab 3](../labs/03-a2a-tester.md).

Um app web independente que funciona como **cliente de teste genérico para qualquer agente exposto via A2A**: conecta por URL, descobre o Agent Card, envia todas as operações A2A e **mostra exatamente o que foi enviado e o que voltou**.

## 1. Objetivos

- Apontar para **qualquer** agente A2A (local ou remoto), não só os agentes do lab.
- Exercitar as operações principais: `SendMessage`, `SendStreamingMessage`, `GetTask`, `ListTasks`, `CancelTask`, `SubscribeToTask` e as chamadas de push notification.
- Mostrar o fluxo como **diagrama de sequência ao vivo** e **log bruto** (requisição/resposta HTTP, headers, corpos JSON-RPC, cada evento SSE).
- Sem estado no servidor: exporta a sessão em JSON/HAR para compartilhar ou reexecutar.

Fora do escopo (v1): atuar como *servidor* A2A, teste de carga, contas de usuário.

## 2. Diferença para o console do Lab 2

O [console do Lab 2](../labs/02-a2a-local-lab.md) (`labs/a2a-local-lab/lab-console`, porta 8000) já tem diagrama de sequência ao vivo e modal de eventos. Reaproveitamos as ideias, mas:

| Console do lab | Cliente testador |
|---|---|
| Ligado ao orquestrador + agente calc do lab | Qualquer agente, URL digitada pelo usuário |
| Observa o tráfego que os agentes reportam | É o próprio cliente A2A, captura o tráfego real |
| Backend Python serve a página | SPA estática (pode ir no GitHub Pages) + proxy opcional |
| Cenário fixo | Requisições livres, presets salvos, replay |

## 3. Arquitetura

```
SPA no navegador ──(direto, se o CORS permitir)──────► agente A2A
     │
     └──(senão)──► proxy local (localhost:8787) ──────► agente A2A
                   repassa + faz streaming SSE, adiciona CORS
```

- **SPA**: Vite + TypeScript + UI leve (ou Web Components, como no lab). Usa os tipos do `@a2a-js/sdk`, mas envia via um wrapper próprio de `fetch` para capturar tudo.
- **Interceptador**: uma função envolve o `fetch` e registra método, URL, headers (segredos mascarados), corpo, status e tempo; em streams, faz parse do SSE e registra cada evento.
- **Proxy opcional**: script de ~50 linhas em Node ou Python para agentes sem CORS. Só repassa; o log continua na SPA.
- **Bindings**: JSON-RPC primeiro; HTTP+JSON (REST) depois; gRPC fora do navegador (só nota).

## 4. Telas

1. **Conectar**: URL → busca `/.well-known/agent-card.json` → mostra o card (nome, skills, capabilities, esquemas de segurança, interfaces). Valida contra o schema A2A. Credenciais (API key, bearer) só em memória.
2. **Compor**: escolhe a operação; editor de mensagem com partes texto / arquivo / dados; `contextId` e `taskId` preenchidos a partir da última resposta; streaming quando o card anuncia.
3. **Fluxo**: diagrama de sequência (Cliente ↔ Agente) gerado do log; cada seta clicável; linha do tempo do estado da task (`submitted → working → input-required → completed/failed/canceled`).
4. **Log bruto**: tabela de trocas; painel com requisição e resposta lado a lado, JSON formatado, copiar como cURL.
5. **Tasks**: lista de tasks com botões rápidos de `GetTask` / `CancelTask` / reinscrever.

## 5. Modelo de dados (no navegador)

```ts
type Exchange = {
  id: string; startedAt: number; durationMs?: number;
  op: string;              // ex.: "SendMessage"
  request: { url: string; method: string; headers: Record<string,string>; body?: unknown };
  response?: { status: number; headers: Record<string,string>; body?: unknown };
  events?: { at: number; data: unknown }[]; // frames SSE
  error?: string;
};
```

Sessões ficam no IndexedDB; exportar/importar em JSON.

## 6. Marcos

1. **M1 – Card + SendMessage**: conectar, mostrar card, enviar mensagem, log bruto.
2. **M2 – Streaming + tasks**: captura SSE, GetTask, CancelTask, reinscrição, linha do tempo.
3. **M3 – Diagrama de fluxo**: diagrama de sequência reaproveitando ideias do lab; clique leva à troca bruta.
4. **M4 – Proxy + auth**: script de proxy CORS, API key / bearer, mascaramento de segredos.
5. **M5 – Acabamento**: presets, replay, exportação, validação de schema, página de guia + exercício usando os agentes do Lab 2.

## 7. Riscos e decisões

- **CORS**: a maioria dos agentes não envia headers CORS; o proxy é o caminho padrão para agentes remotos.
- **Mudanças na spec**: versões do A2A renomearam métodos (`message/send` → `SendMessage`). Suportar ambos via um mapa escolhido pelo `protocolVersion` do card.
- **Segredos**: nunca persistir tokens; mascarar no log e nas exportações.
- **Hospedagem**: a SPA pode ser publicada no GitHub Pages deste site; o proxy sempre roda na máquina do usuário.

## 8. Onde o código vai ficar

`labs/a2a-tester/` (SPA + `proxy/`), com uma página de guia em Labs quando o M1 sair.
