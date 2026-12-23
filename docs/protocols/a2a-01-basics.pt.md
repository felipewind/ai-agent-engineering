# Básico de A2A: como agentes conversam com agentes

<div class="keypoint" markdown>
**Novo: apresentação passo a passo.** <a href="../../../slides/a2a.html?lang=pt" target="_blank">Abrir a apresentação de A2A</a> e use as setas do teclado para ir dos primeiros princípios ao fluxo completo de mensagens.
</div>

**A2A (Agent2Agent)** é um protocolo aberto, hoje na Linux Foundation, que permite a agentes de IA criados por times ou frameworks diferentes se descobrirem e trabalharem juntos.

![A2A vs. MCP](../assets/img/a2a-basic.pt.svg)

<div class="grid2" markdown>
<div class="card agent" markdown>
**A2A: agente ↔ agente**

Delega um objetivo a outro agente, que decide como fazer. Os agentes continuam opacos: você troca resultados, não internos.
</div>
<div class="card workflow" markdown>
**MCP: agente ↔ ferramenta**

Dá a um agente acesso a ferramentas e dados por uma interface fixa. Chamadas determinísticas, sem autonomia do outro lado.
</div>
</div>

## As peças

- **Agente cliente:** pede o trabalho.
- **Agente remoto:** faz o trabalho e devolve resultados.
- **Agent Card:** um "cartão de visita" JSON que descreve quem é o agente remoto, o que ele faz e como acessá-lo.
- **Task:** uma unidade de trabalho com estado, do pedido ao resultado.

## Preciso disso?

Só se você tem agentes de verdade (veja a [Dica 1](../tips/01-workflow-vs-agent.pt.md)). Um workflow fixo chamando seus próprios passos não precisa de A2A. Use quando agentes de times ou fornecedores diferentes precisam colaborar.

<div class="keypoint" markdown>
**Ponto-chave:** MCP dá mãos ao agente (ferramentas). A2A dá colegas aos agentes.
</div>

Próximo: [Intermediário](a2a-02-intermediate.pt.md).

**Fontes:** [Protocolo Agent2Agent (A2A)](https://a2a-protocol.org) — especificação e documentação.
