# Frameworks: visão geral neutra

**Nível:** Intermediário · **Etapa:** 2. Desenvolvimento de agentes

Frameworks de agentes empacotam o loop, a chamada de ferramentas, o estado, o tracing e a ligação multiagente para você não reconstruir tudo. Eles são opcionais: o loop de [O loop do agente](../architecture/01-agent-loop.md) cabe em uma página de código.

## O que frameworks costumam oferecer

| Capacidade | O que procurar |
|---|---|
| Abstração de modelo | Trocar de provedor sem reescrever agentes |
| Definição de ferramentas | Schemas tipados gerados a partir de funções |
| Estado e memória | Checkpoint, persistência, retomada após falha |
| Orquestração | Grafos, handoffs ou times por papéis |
| Guardrails | Hooks de validação de entrada e saída |
| Tracing | Spans embutidos e exportação para backends padrão |
| Suporte a protocolos | Clientes ou servidores MCP e A2A |
| Deploy | Streaming, async e wrappers de servidor |

## Estilos de orquestração

- **Grafo ou máquina de estados:** você define nós e arestas; explícito e testável, bom para workflows de produção.
- **Baseado em handoff:** agentes passam o controle entre si; leve e conversacional.
- **Baseado em papéis ou "crew":** declare papéis e tarefas; rápido para prototipar, menos controle do fluxo.
- **Loops em código:** funções simples mais uma biblioteca pequena; controle máximo, mais para construir.

## Como escolher

1. Liste os requisitos obrigatórios (linguagens, hospedagem, compliance, persistência, aprovação humana).
2. Prototipe a mesma tarefa pequena em dois candidatos e em uma implementação simples.
3. Compare tamanho do código, facilidade de depuração, qualidade dos traces e facilidade de testar cada passo.
4. Verifique sinais de manutenção: ritmo de releases, documentação, comunidade, licença.
5. Mantenha prompts, ferramentas e conjunto de avaliação **fora** do framework para poder trocar.

## Evitando lock-in

- Coloque a lógica de negócio em funções simples; o framework apenas as chama.
- Exponha ferramentas via [MCP](../protocols/mcp-01-basics.md) para qualquer cliente usá-las.
- Guarde o estado no seu próprio armazenamento, com schema documentado.
- Envolva a chamada ao modelo em uma interface pequena.

!!! note "Sem ranking de produtos"
    O cenário muda rápido. Este guia é neutro e foca em critérios; consulte a documentação atual de cada projeto antes de decidir.
