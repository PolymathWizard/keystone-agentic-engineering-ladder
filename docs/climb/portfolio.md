---
title: "The Portfolio Catalog: Proof Artifacts by Level"
source: source/keystone-agentic-engineering-ladder.md
series: KEYSTONE Field Guide · Vol. 06
ref: KEY-006/V1
date: 2026-08
---

# The Portfolio Catalog: Proof Artifacts by Level

> **★ KEY INSIGHT** — *A level you cannot demonstrate is a level you do not hold. Each rung has one canonical proof artifact — small, inspectable, and honest about its own costs.* **[I]**

Vocabulary places you; artifacts prove you. One per level, deliberately minimal:

| Level | Proof artifact | Passing bar |
|---|---|---|
| 1 → 2 | A reusable, structured prompt set for one real recurring task, with placeholders and a usage note. | A colleague runs it unmodified and gets your quality. |
| 2 → 3 | A RAG system over your own documents. | You can explain why stuffing more text into the prompt can make answers *worse* — and show it. |
| 3 → 4 | One sandboxed agent calling two real tools in a loop, fully traced. | You can trace exactly why it took each action. |
| 4 → 5 | An orchestrator-worker system measured against a single-agent baseline. | You can justify the multi-agent cost multiplier with your own numbers — or you killed it, with the numbers. |
| 5 → 6 | One agent behind an eval suite and tracing layer before it touched a user, mapped to NIST AI RMF functions. | No change ships without passing evals; the mapping fits on one whiteboard. |
| 6 | A pattern, tool, or standard someone else adopted. | Your vocabulary became your team's. |

Every artifact ships with a one-page build note: what it does, what it cost (tokens and hours), what broke, evidence-tagged. The build note is often more persuasive to a hiring manager than the artifact — it demonstrates the discipline, not just the output. **[I]**

> **💡 PRO-TIP** — Keep the whole portfolio in one repository with your agent instruction files versioned alongside the code. The instruction files *are* portfolio pieces: they show how you think about context, permissions, and guardrails — the exact things interviews at Level 4+ probe.

## Key Takeaways
- One canonical artifact per rung; minimal and inspectable beats sprawling.
- The build note carries the evidence discipline; write it every time.

> **Retrieval prompt:** *What is the Level 4 proof artifact, and what number must accompany it?*

---

**Next:** [Stress-Testing Your Level](stress-test.md)
