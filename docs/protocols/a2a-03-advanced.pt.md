# A2A avançado: segurança e produção

<div class="keypoint" markdown>
**Novo: apresentação passo a passo.** <a href="../../../slides/a2a.html?lang=pt" target="_blank">Abrir a apresentação de A2A</a> e use as setas do teclado para ir dos primeiros princípios ao fluxo completo de mensagens.
</div>

![Setup multiagente seguro](../assets/img/a2a-secure.pt.svg)

## Segurança

- **Autenticação:** use OAuth 2.0/OIDC ou API keys declarados no Agent Card; sempre TLS.
- **Agent Cards assinados:** verifique quem publicou o card antes de confiar nele.
- **Menor privilégio:** tokens com escopo por skill e por cliente.
- **Prompt injection entre agentes:** trate a saída de um agente remoto como entrada não confiável, como conteúdo da web. Nunca deixe virar instrução para seu agente ou ferramentas.
- **Aprovação humana** para ações sensíveis ou irreversíveis (use `input-required`).

## Pontos de produção

- **Tarefas longas:** push notifications, retries idempotentes, timeouts e cancelamento.
- **Observabilidade:** propague trace IDs entre agentes; registre as transições de estado.
- **Versionamento:** fixe a versão da spec e teste mudanças nos Agent Cards.
- **Custo e loops:** limite a profundidade de delegação para agentes não se chamarem sem fim.

## Padrões de arquitetura

- **Orquestrador + especialistas:** um agente delega a vários agentes remotos.
- **A2A + MCP:** cada agente usa MCP para ferramentas e A2A para falar com pares.
- **Gateway:** um proxy central cuida de auth, rate limit e auditoria.

## Quando não usar A2A

Um só time, um só framework ou passos fixos: uma chamada de função, um workflow ([Dica 1](../tips/01-workflow-vs-agent.pt.md)) ou MCP é mais simples e barato.

<div class="keypoint" markdown>
**Ponto-chave:** nunca confie em um agente remoto por padrão. Autentique, verifique, limite e mantenha um humano no loop.
</div>

Anterior: [Intermediário](a2a-02-intermediate.pt.md).
