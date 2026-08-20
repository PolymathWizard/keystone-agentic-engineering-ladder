#!/usr/bin/env python3
"""Derive docs/ chapter pages from the canonical source markdown.

The canonical file at source/keystone-agentic-engineering-ladder.md is the single
source of truth. This script slices it by heading anchors, adds MkDocs frontmatter,
injects figure assets, and appends navigation footers. Never edit derived pages by
hand; edit the source and re-run.
"""
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "source" / "keystone-agentic-engineering-ladder.md"
DOCS = ROOT / "docs"

lines = SRC.read_text(encoding="utf-8").splitlines()


def find(heading: str) -> int:
    for i, ln in enumerate(lines):
        if ln.strip() == heading:
            return i
    raise SystemExit(f"anchor not found: {heading!r}")


def slice_between(start_heading: str, end_heading: str | None) -> list[str]:
    a = find(start_heading)
    b = find(end_heading) if end_heading else len(lines)
    return lines[a:b]


# (path, page title, start anchor, end anchor, figures [(asset, caption)], next_page)
PAGES = [
    ("introduction.md", "Introduction",
     "# Introduction", "# The Cheat Sheet", [], ("cheat-sheet.md", "The Cheat Sheet")),
    ("cheat-sheet.md", "The Cheat Sheet",
     "# The Cheat Sheet", "# Part I · The Divide", [],
     ("part-1/01-professionalization.md", "Chapter 1 · The Professionalization of Agentic Work")),
    ("part-1/01-professionalization.md", "Chapter 1 · The Professionalization of Agentic Work",
     "## Chapter 1. The Professionalization of Agentic Work",
     "## Chapter 2. The Spectrum: Vibe Coding vs. Agentic Engineering", [],
     ("02-the-spectrum.md", "Chapter 2 · The Spectrum")),
    ("part-1/02-the-spectrum.md", "Chapter 2 · The Spectrum: Vibe Coding vs. Agentic Engineering",
     "## Chapter 2. The Spectrum: Vibe Coding vs. Agentic Engineering",
     "## Chapter 3. Reading the Ladder: How to Self-Locate",
     [("fig-02-agentic-spectrum.png", "Fig 2 — The Agentic Spectrum. One dial; stakes, scale, and irreversibility pick the mode.")],
     ("03-self-locate.md", "Chapter 3 · Reading the Ladder")),
    ("part-1/03-self-locate.md", "Chapter 3 · Reading the Ladder: How to Self-Locate",
     "## Chapter 3. Reading the Ladder: How to Self-Locate",
     "# Part II · The Foundation Rungs (Levels 1–3)",
     [("fig-03-agentic-engineering-ladder.png", "Fig 3 — The six-level ladder. Ten terms per rung; self-locate by cold definition.")],
     ("../levels/level-1-operator.md", "Level 1 · The Operator")),
    ("levels/level-1-operator.md", "Level 1 · The Operator",
     "## Chapter 4. Level 1 — The Operator",
     "## Chapter 5. Level 2 — The Prompt-Literate Practitioner", [],
     ("level-2-prompt-literate-practitioner.md", "Level 2 · The Prompt-Literate Practitioner")),
    ("levels/level-2-prompt-literate-practitioner.md", "Level 2 · The Prompt-Literate Practitioner",
     "## Chapter 5. Level 2 — The Prompt-Literate Practitioner",
     "## Chapter 6. Level 3 — The Agent Builder", [],
     ("level-3-agent-builder.md", "Level 3 · The Agent Builder")),
    ("levels/level-3-agent-builder.md", "Level 3 · The Agent Builder",
     "## Chapter 6. Level 3 — The Agent Builder",
     "# Part III · The Ascent (Levels 4–5)",
     [("fig-04-agent-model-harness.png", "Fig 4 — Agent = model + harness. What surrounds the model is yours to engineer.")],
     ("level-4-orchestrator.md", "Level 4 · The Orchestrator")),
    ("levels/level-4-orchestrator.md", "Level 4 · The Orchestrator",
     "## Chapter 7. Level 4 — The Orchestrator",
     "## Chapter 8. The 90-Day Climb Plan",
     [("fig-05-orchestrator-worker.svg", "Fig 5 — Orchestrator-worker. Decompose, delegate, synthesize; budget the multiplier.")],
     ("level-5-governed-production-engineer.md", "Level 5 · The Governed Production Engineer")),
    ("levels/level-5-governed-production-engineer.md", "Level 5 · The Governed Production Engineer",
     "## Chapter 9. Level 5 — The Governed Production Engineer",
     "# Part IV · The Summit and the Reality Check",
     [("fig-07-level5-production-floor.png", "Fig 7 — The Level 5 production floor. Evals, traces, HITL, threat model.")],
     ("level-6-ecosystem-architect.md", "Level 6 · The Ecosystem Architect")),
    ("levels/level-6-ecosystem-architect.md", "Level 6 · The Ecosystem Architect",
     "## Chapter 10. Level 6 — The Ecosystem Architect",
     "## Chapter 11. Currency Flags: What's Established, What's Emerging, What Won't Survive", [],
     ("../reference/currency-flags.md", "Currency Flags")),
    ("climb/90-day-plan.md", "The 90-Day Climb Plan",
     "## Chapter 8. The 90-Day Climb Plan",
     "## Chapter 9. Level 5 — The Governed Production Engineer",
     [("fig-06-90-day-climb-arc.svg", "Fig 6 — The 90-day climb arc. Twelve weeks, one rung, an artifact every week.")],
     ("stress-test.md", "Stress-Testing Your Level")),
    ("climb/portfolio.md", "The Portfolio Catalog: Proof Artifacts by Level",
     "## Chapter 12. The Portfolio Catalog: Proof Artifacts by Level",
     "## Chapter 13. Stress-Testing Your Level", [],
     ("stress-test.md", "Stress-Testing Your Level")),
    ("climb/stress-test.md", "Stress-Testing Your Level",
     "## Chapter 13. Stress-Testing Your Level",
     "## Chapter 14. The AI Prompt Library", [],
     ("../prompts/index.md", "The AI Prompt Library")),
    ("prompts/index.md", "The AI Prompt Library",
     "## Chapter 14. The AI Prompt Library",
     "# The Part of Tens", [],
     ("../tens/mistakes.md", "Ten Common Mistakes")),
    ("reference/currency-flags.md", "Currency Flags: Established, Emerging, Contested",
     "## Chapter 11. Currency Flags: What's Established, What's Emerging, What Won't Survive",
     "# Part V · Execution",
     [("fig-08-currency-flags.svg", "Fig 8 — Currency flags. 39 Established · 19 Emerging · 2 Contested, as of August 2026.")],
     ("glossary.md", "Glossary")),
    ("tens/mistakes.md", "Ten Common Mistakes Builders Make Climbing the Ladder",
     "## Ten Common Mistakes Builders Make Climbing the Ladder",
     "## Ten Questions to Ask Before Shipping an Agent to Production", [],
     ("ship-questions.md", "Ten Questions Before Shipping")),
    ("tens/ship-questions.md", "Ten Questions to Ask Before Shipping an Agent to Production",
     "## Ten Questions to Ask Before Shipping an Agent to Production",
     "## Ten Resources for Continued Learning", [],
     ("resources.md", "Ten Resources")),
    ("tens/resources.md", "Ten Resources for Continued Learning",
     "## Ten Resources for Continued Learning",
     "# Back Matter", [],
     ("../reference/glossary.md", "Glossary")),
    ("reference/glossary.md", "Glossary of Cross-Cutting Terms",
     "## Glossary of Cross-Cutting Terms",
     "## Where to Next — Three Ways to Engage", [],
     ("evidence-tiers.md", "Evidence Tier Taxonomy")),
    ("reference/evidence-tiers.md", "Evidence Tier Taxonomy",
     "## Evidence Tier Taxonomy", None, [],
     None),
    ("about/engage.md", "Where to Next: Three Ways to Engage",
     "## Where to Next — Three Ways to Engage",
     "## About BHIL", [],
     ("bhil.md", "About BHIL")),
    ("about/bhil.md", "About BHIL",
     "## About BHIL",
     "## Evidence Tier Taxonomy", [],
     None),
]

HEADING_RE = re.compile(r"^(#+)\s+(.*)$")


def transform(body: list[str], title: str) -> list[str]:
    """Promote the first heading to h1 with the page title; lift deeper headings one level."""
    out: list[str] = []
    first_done = False
    # Depth of the slice's first heading determines the promotion offset.
    offset = 0
    for ln in body:
        m = HEADING_RE.match(ln)
        if m and not first_done:
            offset = len(m.group(1)) - 1
            out.append(f"# {title}")
            first_done = True
            continue
        if m and offset:
            depth = max(2, len(m.group(1)) - offset)
            out.append(f"{'#' * depth} {m.group(2)}")
            continue
        out.append(ln)
    return out


def figure_block(asset: str, caption: str, rel_prefix: str) -> str:
    return (f"\n<figure markdown>\n"
            f"  ![{caption}]({rel_prefix}assets/{asset})\n"
            f"  <figcaption>{caption}</figcaption>\n"
            f"</figure>\n")


for path, title, start, end, figs, nxt in PAGES:
    body = slice_between(start, end)
    body = transform(body, title)
    # trim trailing separators
    while body and body[-1].strip() in {"---", ""}:
        body.pop()
    depth = path.count("/")
    rel_prefix = "../" * depth
    fm = ["---", f"title: \"{title}\"",
          "source: source/keystone-agentic-engineering-ladder.md",
          "series: KEYSTONE Field Guide · Vol. 06",
          "ref: KEY-006/V1", "date: 2026-08", "---", ""]
    content = fm + body
    text = "\n".join(content) + "\n"
    # inject figures after the h1 block (after first blank line following h1)
    for asset, caption in figs:
        h1 = f"# {title}\n"
        idx = text.index(h1) + len(h1)
        text = text[:idx] + figure_block(asset, caption, rel_prefix) + text[idx:]
    if nxt:
        nxt_path, nxt_title = nxt
        text += f"\n---\n\n**Next:** [{nxt_title}]({nxt_path})\n"
    out = DOCS / path
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8")
    print(f"wrote {path} ({len(text.splitlines())} lines)")

print("done")
