---
title: "Level 5 · The Governed Production Engineer"
source: source/keystone-agentic-engineering-ladder.md
series: KEYSTONE Field Guide · Vol. 06
ref: KEY-006/V1
date: 2026-08
---

# Level 5 · The Governed Production Engineer

<figure markdown>
  ![Fig 7 — The Level 5 production floor. Evals, traces, HITL, threat model.](../assets/fig-07-level5-production-floor.png)
  <figcaption>Fig 7 — The Level 5 production floor. Evals, traces, HITL, threat model.</figcaption>
</figure>

> **★ KEY INSIGHT** — *Level 5 turns "it works" into "I can prove it works, safely, observably, at scale." Evals gate every change, traces record every action, agent-specific attacks are threat-modeled, and governance frameworks stop being someone else's paperwork.* **[C]**

**Who you are:** You ship agents that run reliably, safely, and observably in production — and you can prove it. **What you can do:** Build eval suites, instrument tracing, defend against agent-specific attacks, keep humans in the loop, and map systems to governance frameworks. **Transition marker:** You move to Level 6 when you stop building single production systems and start building the platforms, standards, and communities others build on.

Security at this level is agent-specific, and the vocabulary has teeth. *Prompt injection* — malicious instructions smuggled into content the agent processes — is OWASP's number-one LLM risk; the agent cannot tell your commands from the attacker's. **[V]** Its specialized descendant, *tool poisoning*, hides instructions in an MCP tool's description or metadata — the model sees the complete tool description, including hidden instructions, while the user sees a simplified version in the UI (Invariant Labs, April 2025). **[V]** This is not theoretical: CVE-2025-54136 ("MCPoison") was a persistent code-execution flaw in Cursor via an MCP configuration swapped after approval, patched in Cursor 1.3. **[V]**

Governance likewise moved from optional to foundational. The NIST AI RMF (Govern / Map / Measure / Manage) is the voluntary reference architecture; the EU AI Act is binding, with high-risk obligations enforceable August 2026. **[V]** A Level 5 engineer can map a running system to those functions on a whiteboard.

| # | Term | Currency | Plain English | Why it matters / the trap |
|---|---|---|---|---|
| 41 | Eval-driven development (EDD) | Emerging | Define quality criteria as automated evaluations before building; ship only changes that pass. | The LLM analogue of TDD. Live debate: some practitioners start from error analysis on real outputs instead — a genuine open question. **[C]** |
| 42 | LLM-as-judge | Established | A model scoring another model's outputs against a rubric. | The workhorse of scalable evaluation — requires calibration against human judgment. |
| 43 | Observability / tracing | Established | A step-by-step record of everything an agent did — inputs, reasoning, tool calls, outputs. | You cannot fix what you cannot see; also your audit trail. |
| 44 | Guardrails | Established | Automated constraints validating inputs, outputs, and tool calls. | Keeps agents from dangerous, expensive, or off-policy actions. |
| 45 | Human-in-the-loop (HITL) | Established | Design that pauses the agent for human approval before high-risk or irreversible actions. | The essential control for consequential autonomy. |
| 46 | Prompt injection | Established | Malicious instructions smuggled into content the agent processes. | OWASP's #1 LLM risk. **[V]** |
| 47 | Tool poisoning | Emerging | Indirect injection hidden in a tool's description or metadata. | Real CVEs exist (CVE-2025-54136). Audit what the *model* sees, not what the UI shows. **[V]** |
| 48 | Data exfiltration | Established | The agent manipulated into leaking sensitive data through its tools. | The payoff behind many injection attacks — model it explicitly. |
| 49 | Harness engineering | Emerging | Designing the execution layer — tools, permissions, context, retries, evals — for reliability. | Named in early 2026; useful but young. Grade accordingly. |
| 50 | AI governance framework | Established | Structured risk-management programs — NIST AI RMF (voluntary), EU AI Act (binding). | High-risk EU obligations enforceable August 2026. **[V]** |

> **📁 CASE VIGNETTE — MCPoison.** *Situation:* MCP made tool connectivity trivial — and made tool metadata part of the attack surface, because models read full tool descriptions users never see. *Move:* Researchers demonstrated tool poisoning (Invariant Labs, April 2025), and CVE-2025-54136 showed a persistent code-execution path in Cursor via an MCP config swapped after the user approved it. **[V]** *Result:* Patched in Cursor 1.3 — and the lesson generalized: at Level 5, every convenience layer is a threat surface, approval is not a one-time event, and "what does the model actually see?" is a standing audit question.

> **💡 PRO-TIP** — Before writing your first eval, spend one hour reading your agent's real traces and hand-labeling twenty outputs. Whichever side of the EDD-versus-error-analysis debate you land on, twenty labeled real failures make your first rubric ten times more honest than criteria invented in the abstract. **[I]**

> **⚠️ COMMON PITFALL** — Treating governance frameworks as compliance theater to be handled later. "Later" arrives as an incident with no traces, no evals, and binding law in force. Instead: map your system to the four NIST functions the week it first touches a production user — the mapping takes an afternoon when done early and a lawsuit's worth of archaeology when done late. **[I]**

## Key Takeaways
- The Level 5 floor: evals gate changes, traces record everything, HITL guards irreversibility.
- Agent-specific attacks — injection, tool poisoning, exfiltration — have CVEs, not just papers. **[V]**
- Governance is now partly binding law; whiteboard-map your system to NIST functions.

> **Retrieval prompt:** *Explain tool poisoning to a colleague in two sentences, including why the UI hides it and the standing audit question it creates.*

---

**Next:** [Level 6 · The Ecosystem Architect](level-6-ecosystem-architect.md)
