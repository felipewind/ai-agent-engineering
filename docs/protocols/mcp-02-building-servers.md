# MCP: Building servers

**Level:** Intermediate · **Stage:** 3. Advanced Agents

[MCP basics](mcp-01-basics.md) showed how a client discovers and calls tools. This page covers the server side: deciding what to expose, how to expose it, and how to run it safely.

## What a server exposes

| Primitive | Controlled by | Use it for |
|---|---|---|
| Tools | The model | Actions and queries the agent may call |
| Resources | The application | Readable data such as files, records, or documents |
| Prompts | The user | Reusable, parameterized instruction templates |

Most servers start with tools only. Add resources when the content is better attached as context than fetched by a call.

## Designing good tools

- **Few and focused.** One clear purpose per tool; a long list of overlapping tools confuses the model.
- **Task-shaped, not API-shaped.** Wrap several low-level calls into one tool that matches what the user wants done.
- **Descriptive names and descriptions.** The description is the prompt the model reads; state when to use the tool and when not to.
- **Strict input schema.** Types, enums, ranges, and required fields; reject anything else with a clear error.
- **Compact output.** Return only what the next step needs, plus ids for follow-up calls. Large payloads waste context.
- **Actionable errors.** Say what was wrong and how to fix it so the agent can recover.
- **Mark risk.** Flag read-only versus destructive tools so clients can ask for approval.

## Transports

| Transport | Where it runs | Notes |
|---|---|---|
| Standard input/output | Local subprocess started by the client | Simplest; one client; great for local tools |
| HTTP (streamable) | Remote service | Multiple clients; needs authentication, TLS, and rate limits |

Pick local for personal or developer tooling, and remote when many users or agents share one capability.

## Build and test loop

1. Define the tools and their schemas first.
2. Implement them with an official SDK for your language.
3. Try the server with an inspector tool that lists capabilities and lets you call each one by hand.
4. Connect an agent and run realistic tasks; watch which tools it picks and where it fails.
5. Turn the failures into regression cases ([Evaluating agents](../quality/01-evaluating-agents.md)).

## Operating a server

- Authenticate every remote caller and scope what each can do (least privilege; see [Security and governance](../quality/02-security-and-governance.md)).
- Validate inputs again on the server; never trust the client or the model.
- Log each call with caller, tool, arguments (redacted), and outcome.
- Add timeouts, rate limits, and idempotency keys for actions with side effects.
- Version your tool schemas; changing a name or field breaks agents silently.
- Treat third-party servers like dependencies: review the source, pin versions, and sandbox them.

!!! tip "Convert, don't rewrite"
    Existing functions in your agent code are the easiest candidates. Wrap them as server tools to share them across agents and clients.
