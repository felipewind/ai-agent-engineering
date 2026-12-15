# Fundamentos de LLMs para engenheiros de agentes

**Novo: apresentação para iniciantes.** <a href="../../../slides/llm-basics.html?lang=pt" target="_blank">Como uma LLM funciona</a>: prompt → tokens → previsão do próximo token → loop de retroalimentação, com controle de temperatura.

**Nível:** Iniciante · **Etapa:** 1. Fundamentos

Todo agente é construído sobre um modelo de linguagem. Você não precisa da matemática, mas precisa de um modelo mental do que o modelo enxerga, quanto custa e onde falha.

## Tokens e janelas de contexto

Um modelo lê e escreve **tokens** (pedaços de palavras), não caracteres ou palavras. Tudo o que você envia, mais a resposta, precisa caber na **janela de contexto**. Tokens definem custo, latência e o limite do que o agente "lembra" em uma execução.

!!! tip "Regra prática"
    Trate a janela de contexto como um orçamento. Instruções, descrições de ferramentas, documentos recuperados, histórico e a resposta competem por ela.

## Prompting

- Seja explícito sobre papel, tarefa, restrições e formato de saída.
- Mostre um ou dois exemplos quando o formato importa.
- Mantenha instruções estáveis e coloque dados variáveis em seções bem delimitadas.

## Saídas estruturadas

Agentes precisam de respostas legíveis por máquina. Peça JSON conforme um schema e **valide no código**; tente de novo ou corrija quando a validação falhar. Nunca assuma que o modelo seguiu o formato.

```python
import json

def parse_decision(text: str) -> dict:
    data = json.loads(text)                      # pode falhar: trate
    assert data["action"] in {"search", "answer"}  # valide o contrato
    return data
```

## Embeddings

Um embedding transforma texto em vetor, de modo que significados parecidos fiquem próximos. Eles viabilizam busca semântica e retrieval, uma forma comum de dar ao agente conhecimento que não está no prompt.

## Engenharia de contexto

Engenharia de contexto é decidir **o que entra na janela de contexto a cada passo**: quais instruções, ferramentas, memórias e documentos. A maioria dos problemas de qualidade em agentes é problema de contexto.

??? question "Checklist: meu contexto está saudável?"
    - Cada item é relevante para o passo atual?
    - Há algo obsoleto, duplicado ou contraditório?
    - Sobra espaço para a resposta?
    - Um contexto menor e mais específico resolveria?

## Onde modelos falham

Fatos inventados, instruções ignoradas em contextos longos e sensibilidade à redação. Projete para isso: valide saídas, ancore respostas em fontes recuperadas e avalie (veja [Avaliando agentes](../quality/01-evaluating-agents.md)).

**Próximo:** [Arquitetura de agentes: o loop do agente](../architecture/01-agent-loop.md)
