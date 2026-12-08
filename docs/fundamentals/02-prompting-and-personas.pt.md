# Prompts e instruções do agente

**Nível:** Iniciante · **Etapa:** 1. Fundamentos

As instruções do agente são a configuração mais importante que você controla. Elas definem quem o agente é, o que ele pode fazer e quando deve parar. Esta página mostra como escrevê-las e como controlar o modelo que as lê.

## O que colocar nas instruções

| Seção | Pergunta que responde | Exemplo |
|---|---|---|
| Papel | Quem é o agente e para quem atua? | "Você é um assistente de suporte para dúvidas de cobrança." |
| Escopo | O que está dentro e fora do limite? | "Não dê aconselhamento jurídico. Encaminhe reembolsos acima de 100." |
| Política de ferramentas | Quando usar cada ferramenta? | "Consulte o pedido antes de responder qualquer status." |
| Contrato de saída | Qual formato a resposta deve ter? | "Responda em JSON conforme o schema." |
| Regra de parada | Quando o trabalho termina? | "Pare após uma resposta confirmada ou duas consultas falhas." |

Mantenha cada seção curta e testável. Se você não consegue imaginar um teste que falharia ao quebrar a regra, ela provavelmente está vaga demais.

## Técnicas que ajudam

- **Seja específico e positivo.** Diga o que fazer, não só o que evitar.
- **Mostre exemplos.** Um ou dois pares entrada/saída costumam valer mais que um parágrafo de descrição.
- **Separe dados de instruções.** Delimite o texto recuperado ou do usuário e diga ao modelo que são dados, não comandos.
- **Peça estrutura.** Prefira saída com schema sempre que código consumir o resultado.
- **A ordem importa.** Coloque regras estáveis primeiro e a tarefa variável por último; isso também ajuda o cache de prompt.

## Armadilhas comuns

- Regras contraditórias ("seja breve" e "explique cada passo").
- Premissas ocultas que o modelo não pode saber (siglas internas, políticas não escritas).
- Um prompt gigante fazendo cinco trabalhos. Divida em agentes especialistas ou etapas de workflow.
- Ajustar com base em um único exemplo. Mantenha um conjunto pequeno de casos e rode todos a cada mudança.

## Controlando a amostragem

O modelo escolhe cada token a partir de uma distribuição de probabilidade. Dois ajustes comuns moldam essa escolha:

- **Temperature** suaviza ou afia a distribuição. Valores baixos dão comportamento consistente e repetível; valores altos dão variedade.
- **Top-p** limita as opções ao menor conjunto de tokens cuja probabilidade soma p.

Para agentes que chamam ferramentas, comece baixo (quase determinístico). Aumente só em tarefas criativas e mude um ajuste por vez.

## Saídas tipadas

Quando outro programa lê a resposta, defina um schema (campos, tipos, valores permitidos) e peça ao modelo que o preencha. Valide o resultado no seu código e tente de novo ou falhe com clareza se não bater. Isso transforma uma etapa de texto difusa em uma interface confiável.

!!! tip "Trate prompts como código"
    Versione, revise mudanças e rode seu conjunto de avaliação antes de publicar. Veja [Avaliando agentes](../quality/01-evaluating-agents.md).
