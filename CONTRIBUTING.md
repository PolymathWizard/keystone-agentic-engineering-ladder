# Contributing

This repository publishes KEYSTONE Field Guide Vol. 06. The manuscript under
`source/` is the canonical single source of truth. Every chapter page under
`docs/` is derived from it by `scripts/build_docs.py`. Do not hand-edit derived
pages; edit the source and re-run the script.

## What contributions are welcome

1. **Corrections** — factual errors, broken links, typos, mis-tagged evidence.
2. **Currency-grade challenges** — argue a term should move between Established,
   Emerging, and Contested, with sources.
3. **Term proposals** — argue a term belongs on a level's ten-term list, and
   which incumbent it displaces.
4. **Tooling** — improvements to the build script, workflows, or site config.

Use the matching issue form under `.github/ISSUE_TEMPLATE/`. Free-form issues
without evidence tiers will be asked to restate.

## Evidence discipline

Claims in this guide carry inline tiers: [V] verified primary source,
[C] corroborated by independent sources, [U] uncorroborated or vendor
self-reported, [I] reasoned inference. Contributions must play by the same
rules: tag your claim, name your source, and expect lower tiers to lose when
premises conflict. Tiers cannot be promoted by repetition.

## Workflow

1. Fork and branch from `main`.
2. For content changes: edit `source/keystone-agentic-engineering-ladder.md`,
   run `python3 scripts/build_docs.py`, and commit both the source and the
   regenerated pages.
3. For tooling changes: edit the relevant file directly.
4. Use conventional commits scoped to the framework, e.g.
   `keystone: correct MCP release date in level 3`.
5. Open a PR using the template. CI runs markdownlint and a link check; both
   must pass.

## Licensing of contributions

Content contributions are accepted under CC BY 4.0; code and configuration
under MIT. Submitting a PR certifies you have the right to license your
contribution under those terms.

## Scope boundaries

- Currency grades are point-in-time (August 2026). Wholesale re-grades belong
  in a versioned revision (KEY-006/V2), not a PR against V1.
- The `engagements/` directory is gitignored except `.gitkeep`. Client content
  is never committed.
