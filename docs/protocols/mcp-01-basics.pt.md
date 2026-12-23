# MCP: Básico

**Nível:** Intermediário · **Etapa:** 3. Arquitetura e protocolos

O **Model Context Protocol (MCP)** é um protocolo aberto que padroniza como uma aplicação de IA se conecta a ferramentas e dados externos. Em vez de escrever uma integração para cada ferramenta e cada aplicação, a ferramenta é exposta uma vez como **servidor** MCP e qualquer **cliente** compatível pode usá-la.

## MCP vs. A2A

| | MCP | A2A |
|---|---|---|
| Conecta | Um agente/app a **ferramentas e dados** | Um agente a **outro agente** |
| Uso típico | Consultar um banco, ler arquivos, chamar uma API | Delegar uma tarefa a um agente especialista |
| Veja | Esta página | [A2A: Básico](a2a-01-basics.md) |

São complementares: um agente pode usar MCP para suas ferramentas e A2A para colaborar com outros agentes.

## Papéis

- **Host:** a aplicação que roda o modelo (uma IDE, um chat, seu agente).
- **Cliente:** o conector dentro do host que fala com um servidor.
- **Servidor:** expõe capacidades.

## O que um servidor pode expor

| Capacidade | Significado |
|---|---|
| Tools | Ações que o modelo pode chamar, com schemas de entrada |
| Resources | Dados que a aplicação pode ler (arquivos, registros) |
| Prompts | Templates de prompt reutilizáveis |

## Fluxo

```mermaid
sequenceDiagram
  participant H as Host (agente)
  participant C as Cliente MCP
  participant S as Servidor MCP
  H->>C: iniciar
  C->>S: initialize + listar tools
  S-->>C: nomes e schemas
  H->>C: modelo escolheu "search_docs"
  C->>S: chamar tool com argumentos
  S-->>C: resultado
  C-->>H: resultado entra no contexto
```

## Conselhos práticos

- Trate todo servidor como código ou dado não confiável: revise o que ele pode fazer antes de conectar.
- Dê permissões estreitas às ferramentas e exija aprovação para efeitos colaterais.
- Descrições de ferramentas fazem parte do seu contexto: mantenha-as curtas e precisas.
- Prefira poucas ferramentas bem projetadas a espelhar uma API inteira.

!!! warning "Segurança"
    Resultados de ferramentas podem conter instruções escritas por um atacante (prompt injection). Veja [Avaliando agentes](../quality/01-evaluating-agents.md#verificacoes-de-seguranca).

Consulte a especificação oficial para transportes e detalhes de autorização atuais, pois o protocolo evolui.

**Fontes:** [Model Context Protocol](https://modelcontextprotocol.io/) — especificação e documentação.
