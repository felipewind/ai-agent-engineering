# Tip 2: AI agent reasoning and planning patterns

Four reasoning patterns to structure how agents think, act, explore alternatives and improve results, plus the Sequential Thinking MCP as a complementary planning memory. **Pick the simplest one that solves the task.**

![Agent reasoning patterns](../assets/img/tip-02-reasoning-patterns.en.jpg)

| Pattern | In one line | Cost |
|---|---|---|
| [Chain-of-Thought](../reasoning/01-chain-of-thought.md) | Write intermediate steps before the answer | Low |
| [ReAct](../reasoning/02-react.md) | Thought → Action (tool) → Observation, in a loop | Medium |
| [Tree-of-Thoughts](../reasoning/03-tree-of-thoughts.md) | Branch, score, prune, backtrack | High |
| [Reflexion](../reasoning/04-reflexion.md) | Try, critique, retry with the critique | Medium–High |
| [Sequential thinking (MCP, complementary)](../reasoning/05-sequential-thinking.md) | Numbered, revisable thoughts in an MCP scratchpad | Medium |

<div class="keypoint" markdown>
**Key takeaway:** these patterns and the MCP are complementary and can be combined. Choose by task complexity, need for tools, exploring alternatives, iteration and the need to keep state. They shape how the model thinks; they do not control it. Start with CoT or ReAct, and add Tree-of-Thoughts, Reflexion or sequential thinking only when you can measure the gain against the extra tokens and latency.
</div>

More: [Reasoning patterns](../reasoning/index.md) · [Slide deck](../slides/reasoning-patterns.html).
