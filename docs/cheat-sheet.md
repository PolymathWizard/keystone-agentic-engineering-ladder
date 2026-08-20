---
title: "The Cheat Sheet"
source: source/keystone-agentic-engineering-ladder.md
series: KEYSTONE Field Guide · Vol. 06
ref: KEY-006/V1
date: 2026-08
---

# The Cheat Sheet

Tape this to a wall. Reread before any major decision. Everything else in this guide is justification for these lines.

#### 1 · Core definition
- An *AI agent* is a system that uses an LLM to run tools in a loop toward a goal, deciding its own next steps. Agent = model + harness.
- *Vibe coding* optimizes for speed and exploration; *agentic engineering* optimizes for correctness and scale. The axis of professionalization is process, not tool mastery.

#### 2 · Starting reality
- Find the highest level where you can define all ten terms without looking. That is your working level. Most builders sit one rung below where they think they are. **[I]**
- The level above your working level is your next ninety days.

#### 3 · Foundation moves
- The hinge skill between amateur and professional practice is *context engineering* — curating exactly which tokens fill the context window at each step — not prompt cleverness.
- Give the model tools before you give it more words: the Level 2→3 jump (tool calling, agent loops, sandboxing) is the largest single capability unlock on the ladder.

#### 4 · Governance floor
- Any agent touching production users or regulated data gets Level 5 discipline: eval suite before launch, tracing on every run, human-in-the-loop on irreversible actions, and a threat model covering prompt injection and tool poisoning. Non-negotiable.

#### 5 · Commitment discipline
- Escalate levels only as stakes, scale, and irreversibility rise. Low-stakes exploratory work at Level 1–2 vibe speed is correct — do not over-engineer a prototype.
- Hire for level, not tools. A Level 2 prompt engineer and a Level 5 production engineer are different roles with a security-and-governance gulf between them.

#### 6 · Measurement
- Per level: terms defined cold (10/10), the level's proof artifact shipped (Chapter 12), and the level's stress-test benchmark passed (Chapter 13).
- Cost reality: multi-agent systems can consume roughly 15× the tokens of a chat, per Anthropic's own internal evaluations. **[U]** Justify the multiplier or kill the architecture.

#### 7 · Failure modes
- Mistaking tool fluency for level. Tools rotate; competencies compound.
- Stuffing the context window instead of engineering it — *context rot* degrades every frontier model tested. **[V]**
- Shipping agents with no evals, no traces, no threat model.
- Building multi-agent systems for problems a single agent solves cheaper.
- Adopting Contested vocabulary as if it were load-bearing.
- Staying at Level 3 because Level 5's governance work feels like someone else's job. It is the job.

> **🤖 AI PROMPT — The Level Locator** — the guide's signature diagnostic lives in Chapter 14, Prompt 1. Run it before reading Part II.

---

**Next:** [Chapter 1 · The Professionalization of Agentic Work](part-1/01-professionalization.md)
