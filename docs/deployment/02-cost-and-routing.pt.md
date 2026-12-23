# Controle de custo e roteamento de modelos

**Nível:** Intermediário–Avançado · **Etapa:** 4. Qualidade e produção

Agentes multiplicam chamadas ao modelo, então custo e latência crescem rápido. Trate-os como restrições de design desde o início, junto com a qualidade.

## Para onde vai o dinheiro

O custo por execução é aproximadamente: (tokens de entrada × preço de entrada) + (tokens de saída × preço de saída) em cada passo, mais custos de ferramentas e infraestrutura. Loops longos, contextos grandes reenviados a cada passo e saídas grandes de ferramentas são os vilões usuais.

## Alavancas, em ordem aproximada de retorno

1. **Use um workflow onde um agente não é necessário** ([Workflow vs. Agente](../tips/01-workflow-vs-agent.md)).
2. **Reduza o contexto.** Resuma o histórico, devolva saídas compactas das ferramentas, recupere só os melhores trechos.
3. **Use cache.** Reaproveite resultados de chamadas repetidas e coloque o conteúdo estável do prompt primeiro para o cache de prompt do provedor funcionar.
4. **Roteie por dificuldade.** Envie passos fáceis ou de alto volume a um modelo pequeno e rápido, e os difíceis a um modelo mais forte.
5. **Limite o loop.** Máximo de passos, tokens, tempo e gasto por execução e por usuário.
6. **Processe em lote** trabalho não urgente por opções assíncronas mais baratas, quando existirem.
7. **Paralelize** chamadas independentes para reduzir latência (não custo).

## Roteamento de modelos

| Estratégia | Como | Risco |
|---|---|---|
| Estática por passo | Modelo fixo por papel (classificador pequeno, planejador grande) | Exige boa divisão |
| Cascata | Tenta o modelo barato; escala se uma checagem ou teste de confiança falhar | Latência extra nas escaladas |
| Modelo roteador | Um modelo pequeno ou regras escolhem o destino por requisição | Erros do roteador; manutenção |
| Fallback | Troca de modelo ou provedor em erro ou timeout | Diferenças de comportamento |

Sempre valide o roteamento com seu conjunto de avaliação: registre qualidade, custo e latência por rota e mova tráfego só quando a qualidade se mantiver.

## Padrões de confiabilidade

- **Timeouts** em toda chamada, com retentativas usando backoff exponencial e jitter.
- **Chaves de idempotência** para que uma retentativa nunca repita um efeito colateral.
- **Fallbacks** para outro modelo ou uma resposta degradada.
- **Orçamentos** que interrompem a execução e explicam o motivo, em vez de gastar demais em silêncio.
- **Alertas** de gasto por usuário, por agente e por dia.

## Meça

Acompanhe custo por tarefa bem-sucedida (não por chamada), latência p50 e p95, passos por execução e taxa de acerto de cache. Exiba junto das notas de qualidade para deixar os trade-offs explícitos. Veja [Deploy e AgentOps](01-agentops.md).
