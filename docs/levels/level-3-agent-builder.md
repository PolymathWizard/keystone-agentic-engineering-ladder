---
title: "Level 3 · The Agent Builder"
source: source/keystone-agentic-engineering-ladder.md
series: KEYSTONE Field Guide · Vol. 06
ref: KEY-006/V1
date: 2026-08
---

# Level 3 · The Agent Builder

<figure markdown>
  ![Fig 4 — Agent = model + harness. What surrounds the model is yours to engineer.](../assets/fig-04-agent-model-harness.png)
  <figcaption>Fig 4 — Agent = model + harness. What surrounds the model is yours to engineer.</figcaption>
</figure>

> **★ KEY INSIGHT** — *Level 3 is the largest single capability jump on the ladder: your model stops answering and starts acting — calling tools, running loops, holding memory — and safety hygiene (sandboxing) becomes mandatory the moment it can execute code.* **[I]**

**Who you are:** You build systems that *act*. Your model calls tools, runs in loops, and completes multi-step tasks. **What you can do:** Wire a model to external tools, connect it to live systems, give it memory, and design a basic agent loop. **Transition marker:** You move to Level 4 when one agent is not enough — when you start coordinating multiple agents and specializing them by role.

The core object of the discipline lives here: an *AI agent* — a system that uses an LLM to run tools in a loop toward a goal, deciding its own next steps. The industry shorthand is Agent = Model + Harness: everything around the model that is not the model — tools, memory, context management, control logic — is the *harness*, and harness quality frequently determines agent quality. **[C]** Connectivity standardized fast: the Model Context Protocol (MCP), released by Anthropic in November 2024 and now under the Linux Foundation, gives agents one consistent interface to tools and data — "USB-C for AI tools" — and has been broadly adopted. **[V]**

| # | Term | Currency | Plain English | Why it matters / the trap |
|---|---|---|---|---|
| 21 | AI agent | Established | A system using an LLM to run tools in a loop toward a goal, deciding its own next steps. | The core object of the discipline. |
| 22 | Function / tool calling | Established | The model outputs a structured request to run external code or an API. | Turns a text generator into an action-taker. |
| 23 | Agent loop | Established | The repeating act → observe → decide cycle driving an agent until done or a limit is hit. | Where budgets, limits, and stop conditions live — design them or regret them. |
| 24 | Model Context Protocol (MCP) | Established | An open standard connecting agents to tools and data through one interface. | Broadly adopted plumbing — and, at Level 5, an attack surface. **[V]** |
| 25 | Agent framework | Established | A library (LangGraph, CrewAI, and others) providing loops, tool-calling, and state. | Saves rebuilding plumbing; does not save you from design. |
| 26 | Agent memory | Established | Storage persisting beyond one context window — short-term working plus long-term episodic and semantic. | What makes multi-session agents possible; also a data-governance surface. |
| 27 | Agentic RAG | Emerging | RAG upgraded to a control loop: the agent decides when to retrieve, reformulates queries, retries weak passes. | The difference between a pipeline and a researcher. |
| 28 | ReAct pattern | Established | Interleaving reasoning and acting — think, call a tool, think again. | The foundational agent design pattern; most loops descend from it. |
| 29 | Harness (model + harness) | Emerging | Everything around the model that is not the model. | Same model, different harness, dramatically different results — the Level 6 decomposition starts here. |
| 30 | Sandboxing | Established | Running agent actions in an isolated environment so mistakes or attacks cannot touch production. | Basic hygiene once agents execute code. Non-optional. |

> **💡 PRO-TIP** — Build your first agent with exactly two tools and a hard loop budget, and log every step. The goal of agent number one is not capability — it is that you can trace exactly why it took each action. That habit is Level 5 observability, installed early and free.

> **⚠️ COMMON PITFALL** — Framework-first building. Newcomers adopt a heavyweight agent framework before understanding the loop it abstracts, then cannot debug what they cannot see. Instead: hand-roll one minimal agent loop once — model, two tools, a while-loop, a budget — then adopt a framework knowing what it is doing for you.

## Key Takeaways
- Agent = model + harness; the harness is yours to engineer.
- MCP standardized tool connectivity — learn it as plumbing now, threat surface later. **[V]**
- Sandboxing is table stakes the moment an agent can execute code.

> **Retrieval prompt:** *Draw the agent loop from memory and name the two safety controls a first agent must ship with.*

---

**Next:** [Level 4 · The Orchestrator](level-4-orchestrator.md)
