# A2A advanced: security and production

<div class="keypoint" markdown>
**New: step-by-step slide deck.** [Open the A2A presentation](../slides/a2a.html){ target=_blank } and use the arrow keys to walk from first principles to the full message flow.
</div>

![Secure multi-agent setup](../assets/img/a2a-secure.en.svg)

## Security

- **Authentication:** use OAuth 2.0/OIDC or API keys declared in the Agent Card; use TLS always.
- **Signed Agent Cards:** verify who published the card before trusting its claims.
- **Least privilege:** scope tokens per skill and per client.
- **Prompt injection across agents:** treat remote agent output as untrusted input, like web content. Never let it become instructions for your agent or tools.
- **Human approval** for sensitive or irreversible actions (use `input-required`).

## Production concerns

- **Long-running tasks:** push notifications, idempotent retries, task timeouts and cancellation.
- **Observability:** propagate trace IDs across agents; log task state transitions.
- **Versioning:** pin the spec version and test against Agent Card changes.
- **Cost and loops:** cap delegation depth to avoid agents calling each other endlessly.

## Architecture patterns

- **Orchestrator + specialists:** one agent delegates to many remote agents.
- **A2A + MCP:** each agent uses MCP for its tools and A2A to talk to peers.
- **Gateway:** a central proxy handles auth, rate limits and audit.

## When not to use A2A

Single team, single framework, or fixed steps: a plain function call, a workflow ([Tip 1](../tips/01-workflow-vs-agent.md)) or MCP is simpler and cheaper.

<div class="keypoint" markdown>
**Key takeaway:** never trust a remote agent by default. Authenticate, verify, limit and keep a human in the loop.
</div>

Previous: [Intermediate](a2a-02-intermediate.md).
