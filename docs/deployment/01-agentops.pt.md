# Deploy e AgentOps

**Nível:** Avançado · **Etapa:** 4. Qualidade e produção

Colocar um agente em produção é publicar um serviço de longa duração, não determinístico e que usa ferramentas. Trate-o como qualquer sistema de produção, mais algumas preocupações específicas de agentes.

## Checklist de deploy

- **Empacote** o agente como serviço atrás de uma API; separe cliente do modelo, ferramentas e configuração.
- **Containerize** (por exemplo, com uma imagem de contêiner) para manter ambientes iguais; orquestre na plataforma que você já usa.
- **Configuração e segredos** vêm do ambiente, nunca do prompt ou do repositório.
- **Timeouts e limites:** tetos de passos, tempo e gasto por execução, mais rate limit por usuário.
- **Idempotência:** retentativas não podem repetir efeitos colaterais (pagamentos, e-mails).
- **Versione tudo:** prompts, schemas de ferramentas, identificadores de modelo e conjuntos de avaliação.

## Observabilidade

Colete, por execução: trace dos passos, chamadas de ferramenta, latência, uso de tokens, custo e resultado. Alerte sobre taxa de erro, picos de custo e execuções que atingem limites.

## Release seguro

```mermaid
flowchart LR
  C[Mudança] --> E[Rodar avaliação] --> S[Staging] --> K[Canary / pouco tráfego] --> P[Rollout total]
  K -->|métricas pioram| R[Rollback]
```

Mudanças de modelo ou prompt alteram o comportamento sem mudar código, então submeta-as à mesma avaliação do código.

## Custo e escala

- Faça cache do que é determinístico; direcione tarefas simples a modelos mais baratos.
- Reduza o contexto: resuma o histórico, recupere em vez de colar.
- Escale workers horizontalmente; use filas para execuções longas.

## O loop de AgentOps

Observar traces de produção → achar falhas → adicioná-las ao conjunto de avaliação → corrigir → lançar. Esse loop mantém o agente melhorando após o lançamento.

Veja também: [Avaliando agentes](../quality/01-evaluating-agents.md).
