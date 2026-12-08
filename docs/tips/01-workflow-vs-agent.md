# Tip 1: AI Workflow vs. AI Agent

Both use LLMs and tools. The difference is **behavior**: fixed execution or agentic behavior.

![AI Workflow vs. AI Agent](../assets/img/tip-01-workflow-vs-agent.en.jpg)

<div class="grid2" markdown>
<div class="card workflow" markdown>
**AI Workflow: fixed execution**

A predefined flow where the LLM processes information and runs steps in a set order. Predictable, easy to test and cheap.
</div>
<div class="card agent" markdown>
**AI Agent: agentic behavior**

The LLM decides what to do, which tools to use, evaluates results and adjusts next steps until the goal is met (e.g. ReAct loop: Thought → Action → Observation).
</div>
</div>

<div class="keypoint" markdown>
**Key takeaway:** using an LLM does not make something an agent. What defines an agent is *agentic behavior*: deciding, selecting tools, evaluating results and adjusting toward a goal.
</div>

## When to use

- **Workflow:** the steps are known in advance and rarely change.
- **Agent:** the path depends on intermediate results and cannot be fixed up front.
