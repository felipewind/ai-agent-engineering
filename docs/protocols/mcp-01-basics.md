# MCP: Basics

**Level:** Intermediate · **Stage:** 3. Architecture and protocols

The **Model Context Protocol (MCP)** is an open protocol that standardizes how an AI application connects to external tools and data. Instead of writing a custom integration for every tool and every application, a tool is exposed once as an MCP **server** and any MCP-capable **client** can use it.

## MCP vs. A2A

| | MCP | A2A |
|---|---|---|
| Connects | An agent/app to **tools and data** | An agent to **another agent** |
| Typical use | Search a database, read files, call an API | Delegate a task to a specialist agent |
| See | This page | [A2A: Basics](a2a-01-basics.md) |

They are complementary: an agent can use MCP for its tools and A2A to collaborate with other agents.

## Roles

- **Host:** the application that runs the model (an IDE, a chat app, your agent).
- **Client:** the connector inside the host that talks to one server.
- **Server:** exposes capabilities.

## What a server can expose

| Capability | Meaning |
|---|---|
| Tools | Actions the model can call, with input schemas |
| Resources | Data the application can read (files, records) |
| Prompts | Reusable prompt templates |

## Flow

```mermaid
sequenceDiagram
  participant H as Host (agent)
  participant C as MCP client
  participant S as MCP server
  H->>C: start
  C->>S: initialize + list tools
  S-->>C: tool names and schemas
  H->>C: model chose "search_docs"
  C->>S: call tool with arguments
  S-->>C: result
  C-->>H: result added to context
```

## Practical advice

- Treat every server as untrusted code or data: review what it can do before connecting it.
- Give tools narrow permissions and require approval for side effects.
- Tool descriptions are part of your context: keep them short and precise.
- Prefer a few well-designed tools over mirroring an entire API.

!!! warning "Security"
    Tool results can contain instructions written by an attacker (prompt injection). See [Evaluating agents](../quality/01-evaluating-agents.md#security-checks).

Check the official specification for the current transports and authorization details, as the protocol evolves.

**Sources:** [Model Context Protocol](https://modelcontextprotocol.io/) — specification and documentation.
