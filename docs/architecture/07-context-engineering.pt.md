# Engenharia de contexto

**Nível:** Intermediário · **Etapa:** 2. Construir

Prompting escreve uma mensagem. **Engenharia de contexto** desenha tudo o que o modelo vê em cada turno: instruções, histórico da conversa, definições e resultados de ferramentas, documentos recuperados, estado e exemplos — e decide o que deixar de fora. A maioria dos bugs de "o modelo ficou burro" é bug de contexto.

## O que compete pela janela

| Camada | Conteúdo | Falha típica |
|---|---|---|
| Instruções de sistema | Papel, regras, formato de saída | Vira um manual que ninguém consegue seguir; regras se contradizem |
| Definições de ferramentas | Nomes, descrições, schemas | Dezenas de ferramentas comem o orçamento antes de a tarefa começar |
| Histórico | Turnos anteriores, chamadas e resultados | Turnos antigos e irrelevantes afogam o objetivo atual |
| Dados recuperados | Trechos de RAG, arquivos, registros | Demais, de menos, ou desatualizados — veja [Memória e recuperação](03-memory-and-rag.md) |
| Estado de trabalho | Plano, checklist, resultados intermediários | Guardado só em prosa, e o modelo perde o fio do que já foi feito |
| Exemplos | Demonstrações few-shot | Exemplos que contradizem as instruções ensinam a lição errada |

## Princípios

1. **Orce deliberadamente.** Saiba aproximadamente quantos tokens cada camada pode usar, e meça. Contexto é um recurso com preço e curva de qualidade: mais não é melhor depois do ponto de relevância.
2. **Coloque o objetivo onde ele sobrevive.** Repita a tarefa e o passo atual perto do fim do contexto, não só na primeira mensagem de um histórico longo.
3. **Estado como dado.** Mantenha plano, decisões e passos concluídos em estado estruturado que o seu código gerencia, e injete uma renderização compacta a cada turno. Histórico em prosa é um banco de dados com perda.
4. **Resuma, não apenas trunque.** Quando o histórico crescer, comprima turnos antigos em decisões, fatos e perguntas abertas. Apagar o meio em silêncio apaga restrições.
5. **Recupere na hora certa.** Busque documentos e registros quando o passo precisa deles, em vez de pré-carregar tudo "por precaução".
6. **Isole subtarefas.** Um subagente ou uma chamada nova com contexto limpo e mínimo costuma vencer um contexto gigante carregando todos os detalhes — veja [Padrões multiagente](04-multi-agent-patterns.md).
7. **Marque níveis de confiança.** Instruções suas, dados de ferramentas e texto de usuários são tipos diferentes de conteúdo. Delimite-os com clareza para o modelo — e os seus filtros — conseguirem distingui-los.

## Depurando contexto

Quando um agente se comporta mal, leia o contexto exato que ele recebeu antes de mudar o prompt. Registre-o por turno (com segredos mascarados) e confira: o fato necessário estava presente? Era contradito por algo mais novo ou mais antigo? Estava enterrado sob saída de ferramenta? O tracing disso está em [LLM-as-judge e tracing](../quality/03-judges-and-tracing.md).

!!! note "Apodrecimento de contexto"
    Contextos longos degradam a atenção: fatos no meio são usados com menos confiabilidade que fatos no início ou no fim. Contexto mais curto e curado costuma vencer uma janela maior cheia de tudo o que você tem.

**Fontes:** [Effective context engineering for AI agents](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents) (Anthropic).

Próxima: [Raciocínio e planejamento](02-reasoning-and-planning.md).
