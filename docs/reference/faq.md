---
title: "FAQ"
series: KEYSTONE Field Guide · Vol. 06
ref: KEY-006/V1
date: 2026-08
---

# Frequently Asked Questions

Answers below are compressed from the guide; each links to the chapter that carries the full argument and evidence tags.

## Locating yourself

**What is my "working level"?**
The highest level where you can define all ten of its terms cold: spoken, plain English, why-it-matters attached, no looking. Recognition is not recall. Most builders sit one rung below where they think they are [I]. See [Chapter 3](../part-1/03-self-locate.md).

**I span levels unevenly. Strong on building, thin on governance. Which am I?**
That is normal. Your working level is where all ten terms hold; use the gaps as your practice syllabus. See [Chapter 3](../part-1/03-self-locate.md).

**Is vibe coding bad?**
No. Both modes are legitimate; stakes, scale, and irreversibility pick the mode. The failure is vibe coding at the wrong stakes. See [Chapter 2](../part-1/02-the-spectrum.md).

**Do I get a badge or certification?**
No. This is a competency map, not a certification. The only verification that matters is the [stress test](../climb/stress-test.md) and the [proof artifacts](../climb/portfolio.md).

## Climbing

**How long does it take to move up one level?**
The guide's operating assumption is ninety days at three to five focused hours per week, with an artifact every week. See the [90-Day Climb Plan](../climb/90-day-plan.md).

**Which single skill should I learn first?**
Context engineering. It is the hinge between amateur and professional practice, and context rot is measured in every frontier model tested [V]. See [Level 2](../levels/level-2-prompt-literate-practitioner.md).

**Should I learn an agent framework first?**
No. Hand-roll one minimal loop (model, two tools, a while-loop, a budget), then adopt a framework knowing what it does for you. See [Level 3](../levels/level-3-agent-builder.md).

## Production and governance

**When does an agent need Level 5 discipline?**
The moment it touches production users, money, identity, health, or regulated data: eval suite before launch, tracing on every run, human-in-the-loop on irreversible actions, and a threat model covering prompt injection and tool poisoning. Non-negotiable. See [Level 5](../levels/level-5-governed-production-engineer.md) and the [ten shipping questions](../tens/ship-questions.md).

**Is the 15× multi-agent token figure reliable?**
It is Anthropic's self-reported internal figure and stays tagged [U] no matter how often it is repeated elsewhere. The direction is unambiguous: orchestration is a spend decision. Build the single-agent baseline first. See [Level 4](../levels/level-4-orchestrator.md).

**What is tool poisoning?**
Indirect injection hidden in a tool's description or metadata: the model sees the full description while the UI shows a simplified version. Real CVEs exist (CVE-2025-54136). The standing audit question is "what does the model actually see?" See [Level 5](../levels/level-5-governed-production-engineer.md).

## The vocabulary

**Why grade terms for currency?**
Because half of what is trending is under a year old and some of it will not survive. 39 Established, 19 Emerging, 2 Contested as of August 2026. Cite Emerging terms with their date attached. See [Currency Flags](../reference/currency-flags.md).

**What is PATHFINDER and why is it excluded?**
A widely-circulated six-stage model attributed to the Agentics Foundation that could not be verified in any public source [V]. This ladder is original BHIL work informed by two verified Agentics artifacts only: the Agentic Spectrum and SPARC. See [Currency Flags](../reference/currency-flags.md).

## Using this repository

**Can I reuse the prompts?**
Yes. The eight-prompt library is licensed CC BY 4.0; use, modify, and share with attribution. See the [Prompt Library](../prompts/index.md) and [LICENSE-CONTENT](https://github.com/PolymathWizard/keystone-agentic-engineering-ladder/blob/main/LICENSE-CONTENT.md).

**How do I propose a correction or challenge a currency grade?**
Open an issue with the matching form: correction, currency-grade challenge, or term proposal. Evidence tier your claim; lower tiers lose to higher tiers. See [CONTRIBUTING](https://github.com/PolymathWizard/keystone-agentic-engineering-ladder/blob/main/CONTRIBUTING.md).

---

**Related:** [Glossary](glossary.md) · [Evidence Tiers](evidence-tiers.md) · [Cheat Sheet](../cheat-sheet.md)
