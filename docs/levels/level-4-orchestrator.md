---
title: "Level 4 · The Orchestrator"
source: source/keystone-agentic-engineering-ladder.md
series: KEYSTONE Field Guide · Vol. 06
ref: KEY-006/V1
date: 2026-08
---

# Level 4 · The Orchestrator

<figure markdown>
  ![Fig 5 — Orchestrator-worker. Decompose, delegate, synthesize; budget the multiplier.](../assets/fig-05-orchestrator-worker.svg)
  <figcaption>Fig 5 — Orchestrator-worker. Decompose, delegate, synthesize; budget the multiplier.</figcaption>
</figure>

> **★ KEY INSIGHT** — *Orchestration multiplies both capability and bill. The canonical topology is orchestrator-worker; the canonical constraint is token economics — multi-agent systems can consume roughly 15× the tokens of a chat, so the architecture must earn its multiplier or die.* **[U]**

**Who you are:** You coordinate multiple agents and design how work is decomposed, delegated, and recombined. You think in systems. **What you can do:** Build orchestrator-worker systems, run agents in parallel, design inter-agent communication, and manage the cost multipliers. **Transition marker:** You move to Level 5 when the question shifts from "does it work?" to "can I *prove* it works, safely, at scale?"

The canonical topology comes from Anthropic's "Building Effective Agents" (December 2024): a lead agent decomposes a task, delegates to specialized workers with their own context windows and tools, then synthesizes results — workers typically do not talk to each other. **[V]** The speed unlock is *parallel agents* running truly independent subtasks; the design work is guaranteeing that independence. Standards are forming above the tool layer too: where MCP connects agents to tools, the A2A protocol (Google, April 2025; now Linux Foundation) aims to connect agents to agents across vendors. **[V]** It is young — grade it Emerging and design for interoperability without betting the architecture on any one standard. **[I]**

Then the bill arrives. Per Anthropic's "How we built our multi-agent research system," multi-agent setups used about 15× more tokens than chats (single agents roughly 4×), and on the BrowseComp evaluation token usage by itself explained 80% of performance variance. **[U]** These are Anthropic's self-reported internal figures — we tag them accordingly — but the direction is unambiguous: orchestration is a spend decision, not just an architecture decision.

| # | Term | Currency | Plain English | Why it matters / the trap |
|---|---|---|---|---|
| 31 | Multi-agent orchestration | Established | Coordinating several agents on a shared goal under a controller that sequences work and handles failures. | The systems discipline of Level 4. |
| 32 | Orchestrator-worker pattern | Established | A lead agent decomposes, delegates to specialized workers, synthesizes results. | The canonical topology; workers usually don't talk to each other. **[V]** |
| 33 | Sub-agent | Established | A specialized agent spawned for one slice of a task, with its own context window and tools. | The "worker" — isolation is the point. |
| 34 | Prompt chaining | Established | Sequencing LLM calls so each output feeds the next, with validation gates between. | The simplest multi-step pattern; often all you need. |
| 35 | Routing | Established | A classifier directing each input to the right specialized handler. | The traffic-cop pattern for mixed workloads. |
| 36 | Evaluator-optimizer | Established | One agent generates, another critiques, iterating to a quality bar. | Machine-in-the-loop refinement — the spectrum's right edge in miniature. |
| 37 | A2A (Agent-to-Agent) protocol | Emerging | An open standard letting agents from different vendors discover each other and delegate. | MCP connects agents to tools; A2A connects agents to agents. **[V]** |
| 38 | Agent interoperability | Emerging | Agents on different frameworks and vendors working together. | The goal; A2A is one attempt at the standard. |
| 39 | Parallel agents | Emerging | Multiple agents running simultaneously on independent subtasks. | The real speed unlock — if independence is truly designed in. |
| 40 | Token economics of multi-agent | Emerging | The cost reality that multi-agent systems consume dramatically more tokens. | ~15× vs. chat per Anthropic's internal evals **[U]** — justify it or kill it. |

> **📁 CASE VIGNETTE — Anthropic's multi-agent bill.** *Situation:* Anthropic built a production multi-agent research system and published the engineering retrospective. *Move:* They measured token consumption and performance drivers across architectures. *Result:* Multi-agent setups used about 15× the tokens of chats, and token usage alone explained 80% of performance variance on the BrowseComp eval — self-reported internal figures. **[U]** The lesson for Level 4: the orchestrator's first design document is a budget. Capability and cost climb the same curve, and the architecture must justify its multiplier against a single-agent baseline.

> **⚠️ COMMON PITFALL** — Multi-agent as a status symbol. Builders reach for orchestration because it sounds advanced, on problems prompt chaining solves at a fraction of the cost. Instead: build the single-agent baseline first, measure it, and let the delta — not the aesthetics — approve the orchestra.

## Key Takeaways
- Orchestrator-worker is the canonical topology; independence enables parallelism.
- Token economics is a first-class design input, not an afterthought.
- Interoperability standards (A2A) are real but young — design loosely coupled.

> **Retrieval prompt:** *Before approving a multi-agent architecture, what baseline do you build and what number must the orchestra beat?*

---

**Next:** [Level 5 · The Governed Production Engineer](level-5-governed-production-engineer.md)
