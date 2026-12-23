# Humano no loop (human-in-the-loop)

**Nível:** Intermediário · **Etapa:** 3. Arquitetura e protocolos

Autonomia é um dial, não um interruptor. O design human-in-the-loop (HITL) decide onde uma pessoa aprova, corrige ou assume, para que passos arriscados nunca rodem totalmente sem supervisão.

## Onde colocar um humano

| Padrão | Papel humano | Exemplo |
|---|---|---|
| Portão de aprovação | Aprovar ou rejeitar antes da ação | Confirmar um pagamento ou e-mail externo |
| Revisar e editar | Modificar um rascunho antes do uso | Editar um relatório gerado |
| Esclarecimento | Responder o que o agente não resolve | "Qual conta você quis dizer?" |
| Escalonamento | Assumir quando a confiança é baixa ou limites são atingidos | Passar um caso difícil ao suporte |
| Monitoramento | Observar e intervir de forma assíncrona | Painel com botão de pausa |

## Decidindo o que precisa de aprovação

Avalie cada ação por **impacto** (custo, dano, visibilidade) e **reversibilidade**. Execute automaticamente passos reversíveis de baixo impacto; coloque portão nos de alto impacto ou irreversíveis. Comece restrito e relaxe as regras para ações que se mostrarem seguras nos traces.

## Notas de implementação

- **Pausar e retomar.** Persista o estado completo da execução no portão, para que a aprovação chegue minutos ou dias depois e a execução continue do mesmo ponto.
- **Mostre o suficiente para decidir.** Apresente a ação exata, os argumentos e o motivo, não um resumo vago.
- **Limite a espera.** Defina timeouts e um padrão seguro (geralmente "não fazer nada").
- **Registre decisões.** Guarde quem aprovou o quê e quando, para auditoria.
- **Evite fadiga de aprovação.** Prompts demais ensinam as pessoas a clicar "sim". Agrupe itens de baixo risco e reserve portões ao que importa.
- **Aprenda com as edições.** Correções são dados valiosos de avaliação ([Avaliando agentes](../quality/01-evaluating-agents.md)).

!!! warning "Aprovação sozinha não é fronteira de segurança"
    Uma pessoa pode ser enganada por uma saída convincente do agente. Combine HITL com menor privilégio e sandbox ([Segurança e governança](../quality/02-security-and-governance.md)).
