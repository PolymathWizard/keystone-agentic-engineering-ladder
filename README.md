# The Agentic Engineering Ladder

**KEYSTONE Field Guide · Vol. 06 · REF KEY-006/V1** — Six levels and sixty terms for builders moving from AI-curious to ecosystem architect.

![The Agentic Engineering Ladder](docs/assets/fig-03-agentic-engineering-ladder.png)

Barry Hurd Intelligence Lab · *Human-Directed. AI-Enabled. Commercially Tested.* · [barryhurd.com](https://barryhurd.com)

---

## What this is

A competency map for the profession forming around AI agents. Six levels: Operator, Prompt-Literate Practitioner, Agent Builder, Orchestrator, Governed Production Engineer, Ecosystem Architect. Ten must-know terms per level, sixty total, each graded for currency (Established / Emerging / Contested) and every factual claim tagged with an evidence tier ([V] verified · [C] corroborated · [U] uncorroborated · [I] inference).

Your working level is the highest rung where you can define all ten terms cold and ship the level's proof artifact. The level above it is your next ninety days.

## Start here

| You are | Read first | Then |
|---|---|---|
| A builder locating your level | [Chapter 3 · Self-Locate](docs/part-1/03-self-locate.md) | [The Cheat Sheet](docs/cheat-sheet.md), your level's chapter |
| Ready to climb one rung | [The 90-Day Climb Plan](docs/climb/90-day-plan.md) | [Prompt Library](docs/prompts/index.md) (Prompts 1, 2, 8) |
| Shipping an agent to production | [Level 5 · Governed Production Engineer](docs/levels/level-5-governed-production-engineer.md) | [Ten Questions Before Shipping](docs/tens/ship-questions.md) |
| A hiring manager or engineering leader | [Chapter 2 · The Spectrum](docs/part-1/02-the-spectrum.md) | [Level 5](docs/levels/level-5-governed-production-engineer.md), [Currency Flags](docs/reference/currency-flags.md) |
| Skeptical of the vocabulary | [Currency Flags](docs/reference/currency-flags.md) | [Evidence Tier Taxonomy](docs/reference/evidence-tiers.md) |

## The ladder

`1 OPERATE → 2 STRUCTURE → 3 BUILD → 4 ORCHESTRATE → 5 GOVERN → 6 LEAD`

| Level | Chapter | Ten-term theme |
|---|---|---|
| 1 · The Operator | [Level 1](docs/levels/level-1-operator.md) | prompt · token · context window |
| 2 · The Prompt-Literate Practitioner | [Level 2](docs/levels/level-2-prompt-literate-practitioner.md) | context engineering · RAG · context rot |
| 3 · The Agent Builder | [Level 3](docs/levels/level-3-agent-builder.md) | agent loop · MCP · sandboxing |
| 4 · The Orchestrator | [Level 4](docs/levels/level-4-orchestrator.md) | orchestrator-worker · A2A · token economics |
| 5 · The Governed Production Engineer | [Level 5](docs/levels/level-5-governed-production-engineer.md) | evals · tracing · tool poisoning · NIST AI RMF |
| 6 · The Ecosystem Architect | [Level 6](docs/levels/level-6-ecosystem-architect.md) | agent CI/CD · decomposition · agent-native infra |

## Key positions this guide takes

1. **The divide is process, not tools.** Vibe coding and agentic engineering are ends of one dial; stakes, scale, and irreversibility pick the mode.
2. **Context engineering is the hinge skill.** Context rot is measured in every frontier model tested [V]; curate the window, do not stuff it.
3. **The governance floor is non-negotiable.** Any agent touching production users or regulated data gets evals, traces, human-in-the-loop, and a threat model.
4. **Multiplier or kill.** Multi-agent architectures must beat a measured single-agent baseline; the ~15× token figure is vendor-self-reported [U] and treated as such.
5. **The vocabulary itself gets audited.** 39 Established, 19 Emerging, 2 Contested as of August 2026; the unverified PATHFINDER model is named and excluded.

## Repository map

| Path | Contents |
|---|---|
| [`docs/introduction.md`](docs/introduction.md) | How the guide works, conventions, evidence tiers |
| [`docs/cheat-sheet.md`](docs/cheat-sheet.md) | The one-page decision sheet |
| [`docs/part-1/`](docs/part-1/) | The Divide: professionalization, spectrum, self-location |
| [`docs/levels/`](docs/levels/) | Levels 1 through 6, ten terms each |
| [`docs/climb/`](docs/climb/) | 90-Day Climb Plan, stress test, portfolio catalog |
| [`docs/prompts/`](docs/prompts/) | Eight builder-grade prompts (CO-STAR + XML + Guardrails, CC BY 4.0) |
| [`docs/tens/`](docs/tens/) | Ten mistakes, ten shipping questions, ten resources |
| [`docs/reference/`](docs/reference/) | Currency flags, glossary, evidence tiers, FAQ |
| [`source/`](source/) | Canonical manuscript. Single source of truth; docs pages derive from it |
| [`scripts/build_docs.py`](scripts/build_docs.py) | Derivation script. Edit the source, re-run, never hand-edit derived pages |

## Contributing and licensing

Corrections, currency-grade challenges, and term proposals are welcome through the [issue forms](.github/ISSUE_TEMPLATE). See [CONTRIBUTING.md](CONTRIBUTING.md). Code and configuration are MIT ([LICENSE](LICENSE)); written content and the prompt library are CC BY 4.0 ([LICENSE-CONTENT.md](LICENSE-CONTENT.md)).

---

Part of the BHIL KEYSTONE series of evidence-tagged field guides. Cohorts and advisory inquiries: [barryhurd.com](https://barryhurd.com).
