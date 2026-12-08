# LLM-as-judge e tracing em profundidade

**Nível:** Avançado · **Etapa:** 4. Qualidade e avaliação

[Avaliando agentes](01-evaluating-agents.md) apresentou conjuntos de teste e tracing. Esta página aprofunda duas ferramentas que fazem a avaliação escalar: juízes baseados em modelo e traces.

## LLM-as-judge

Um juiz é um modelo que pontua a saída de outro modelo segundo critérios. Use onde checagens de correspondência exata são impossíveis (tom, utilidade, fidelidade às fontes).

### Como torná-lo confiável

- **Escreva uma rubrica.** Divida "qualidade" em critérios específicos, com escala pequena e descrição de cada nota.
- **Julgue uma coisa por vez.** Checagens separadas de correção, fundamentação e estilo superam uma nota vaga.
- **Peça o raciocínio e depois a nota,** e extraia a nota de um campo fixo.
- **Prefira comparação em pares ou com referência** quando notas absolutas variam.
- **Use um modelo diferente** do avaliado, quando possível, para reduzir autopreferência.
- **Aleatorize a ordem** nas comparações para evitar viés de posição.

### Calibre

Peça a pessoas que rotulem uma amostra (50–100 itens é um começo), compare com as notas do juiz e refine a rubrica até a concordância ser aceitável. Reverifique periodicamente e ao trocar o modelo juiz. Vieses conhecidos incluem favorecer respostas mais longas e respostas da mesma família de modelos.

### Tipos de juiz

| Tipo | Pergunta | Uso típico |
|---|---|---|
| Fundamentação | Toda afirmação é sustentada pelas fontes recuperadas? | Respostas de RAG |
| Crítico de rubrica | Atende a cada critério listado? | Relatórios, resumos |
| Trajetória | As chamadas de ferramentas foram sensatas e necessárias? | Execuções de agente |
| Segurança/política | Viola alguma regra? | Guardrails |

## Tracing

Um **trace** é o registro completo de uma execução: cada chamada de modelo e de ferramenta, entrada, saída, latência, tokens e custo, ligados em uma árvore de **spans**.

### Instrumente

- Dê a cada execução um id de trace e a cada passo um span; propague o id entre serviços e agentes.
- Anexe metadados: usuário ou sessão, versão do prompt, modelo, ambiente.
- Remova segredos e dados pessoais antes de armazenar.
- Registre feedback humano e notas automáticas no trace para poder filtrar por eles.

### Use traces para melhorar

1. Filtre falhas, execuções lentas e caras.
2. Abra um trace ruim e ache o primeiro passo errado.
3. Adicione esse caso ao conjunto de avaliação.
4. Corrija, rode o conjunto de novo e compare com a versão anterior.

Padrões como as convenções de IA generativa do OpenTelemetry ajudam a manter traces portáteis entre ferramentas. Combine com as práticas de monitoramento em [Deploy e AgentOps](../deployment/01-agentops.md).
