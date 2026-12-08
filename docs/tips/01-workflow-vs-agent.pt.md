# Dica 1: Workflow com IA vs. Agente de IA

Ambos usam LLMs e ferramentas. A diferença está no **comportamento**: execução fixa ou comportamento agêntico.

![Workflow com IA vs. Agente de IA](../assets/img/tip-01-workflow-vs-agent.pt.jpg)

<div class="grid2" markdown>
<div class="card workflow" markdown>
**Workflow com IA: execução fixa**

Fluxo pré-definido em que o LLM processa informações e executa etapas na ordem definida. Previsível, fácil de testar e barato.
</div>
<div class="card agent" markdown>
**Agente de IA: comportamento agêntico**

O LLM decide o que fazer, quais ferramentas usar, avalia os resultados e ajusta os próximos passos até atingir o objetivo (ex.: loop ReAct: Pensamento → Ação → Observação).
</div>
</div>

<div class="keypoint" markdown>
**Ideia-chave:** usar um LLM não torna algo um agente. O que define um agente é o *comportamento agêntico*: decidir, selecionar ferramentas, avaliar resultados e ajustar o caminho rumo a um objetivo.
</div>

## Quando usar

- **Workflow:** os passos são conhecidos de antemão e mudam pouco.
- **Agente:** o caminho depende de resultados intermediários e não pode ser fixado antes.
