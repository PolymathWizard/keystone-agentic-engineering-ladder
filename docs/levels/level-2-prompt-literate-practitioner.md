---
title: "Level 2 · The Prompt-Literate Practitioner"
source: source/keystone-agentic-engineering-ladder.md
series: KEYSTONE Field Guide · Vol. 06
ref: KEY-006/V1
date: 2026-08
---

# Level 2 · The Prompt-Literate Practitioner

> **★ KEY INSIGHT** — *Level 2's defining realization is that managing context beats clever wording. Context engineering — curating exactly which information fills the window at each step — is the hinge between amateur and professional practice.* **[C]**

**Who you are:** You engineer inputs deliberately and understand what the model can and cannot see. **What you can do:** Design reusable prompts, ground a model in your own documents, and reason about cost and token budgets. **Transition marker:** You move to Level 3 when you stop hand-feeding the model and start giving it *tools*.

The most load-bearing concept of 2025–2026 practice lives on this rung. Anthropic's Applied AI team defines *context engineering* as the set of strategies for curating and maintaining the optimal set of tokens during LLM inference — everything that lands in the window, not just your prompt. **[V]** Prompt engineering was the skill of 2023; context engineering is the skill now, and it is the reason "just paste in more" fails. Chroma Research's July 2025 study measured accuracy declining as input grew in all eighteen frontier models tested — often well before the rated context limit. **[V]** The field named that finding *context rot*, and it converts window management from a nicety into an engineering constraint.

| # | Term | Currency | Plain English | Why it matters / the trap |
|---|---|---|---|---|
| 11 | Context engineering | Established | Curating exactly which information fills the context window at each step. | The defining skill of modern practice — the amateur/professional hinge. |
| 12 | System prompt | Established | The persistent behind-the-scenes instruction setting an assistant's role, rules, and tone. | Explains "mysterious" model behavior; the first place to look when output style is wrong. |
| 13 | Few-shot prompting | Established | Including a handful of worked examples so the model imitates the pattern. | A cheap, powerful accuracy lever — often beats elaborate instructions. |
| 14 | Chain-of-thought | Established | Prompting the model to reason step-by-step before answering. | Improves complex-task performance; the ancestor of reasoning models. |
| 15 | Retrieval-Augmented Generation (RAG) | Established | Fetching relevant documents from your own knowledge base into the prompt so the model answers from grounded facts, not memory. | The standard cure for hallucination on private or current knowledge. |
| 16 | Embeddings | Established | Numerical representations of meaning that let software find text by concept, not keyword. | The engine behind semantic search and RAG. |
| 17 | Vector database | Established | A store optimized for embeddings — fast "find the most similar content" at scale. | The infrastructure piece that makes RAG production-real. |
| 18 | Context rot | Emerging | The measured decline in accuracy as the context window fills. | Why "just use a bigger window" fails; demands active context curation. **[V]** |
| 19 | Inference cost | Established | What you pay per run — tokens in plus tokens out. | The economic constraint shaping every production decision. |
| 20 | Agent instruction / context file | Emerging | A version-controlled file giving an agent persistent project rules and memory (generalized from CLAUDE.md / AGENTS.md). | The tool-agnostic name for a fast-standardizing practice; treat it as code. |

> **📊 STAT** — Every one of 18 frontier models tested degraded in accuracy as input length grew, often well before the rated context limit. — Chroma Research, July 2025. **[V]**

> **⚠️ COMMON PITFALL** — Stuffing the window. Level 2 practitioners discover big context windows and paste in everything "to be safe." Context rot punishes exactly this. Instead: retrieve narrowly, summarize aggressively, and treat every token in the window as something you chose.

> **🔧 UNDER THE HOOD** — RAG in one breath: chunk your documents, embed the chunks, store vectors, embed the query, retrieve nearest neighbors, insert them into the prompt. Each stage is a quality dial — chunking strategy and retrieval count usually matter more than the model choice. **[U]**

## Key Takeaways
- Context engineering, not prompt cleverness, is the Level 2 graduation skill.
- Context rot is measured, universal across tested frontier models, and design-relevant. **[V]**
- Exit signal: you want the model to *act*, not just answer.

> **Retrieval prompt:** *Explain why adding more context can make answers worse, and name the study-backed term for it.*

---

**Next:** [Level 3 · The Agent Builder](level-3-agent-builder.md)
