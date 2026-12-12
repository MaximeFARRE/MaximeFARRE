# Profile visuals

Original, self-contained SVGs use an institutional obsidian/amber (dark) and
alabaster/slate (light) palette, with explicit light and dark variants. The
identity banner also includes a compact mobile composition. Regenerate all
SVGs with `python3 scripts/generate_visuals.py` (Python standard library only).
Edit the generator rather than the generated SVGs.

## Screenshot provenance

- `projects/portfolio-engine.png`: captured on 2026-12-13 from the actual
  Portfolio Engine V2.1 Terminal (`Overview`) running locally against public
  macro and market indices in Financial Data Engine and an isolated copy of
  the experiment registry.
- `projects/portfolio-engine-fixed-income.png`: captured on 2026-12-13 from
  Portfolio Engine V2.1 (`Markets → Fixed Income`), showing US Treasury nominal
  and real TIPS yield curves, bootstrapped 1Y implied forwards, and curve
  deformation regimes from public market data.
- `projects/portfolio-engine-optimizer.png`: captured from Portfolio Engine V2
  (`Strategy Optimizer`), showing an out-of-sample comparison of 8 Skfolio
  optimization methods on public ETF indices. Research output only, not
  investment performance.
- `projects/patrimoine-app.png`: captured on 2026-12-13 from the actual
  Patrimoine App (`Portefeuille Bourse`) running against a temporary, isolated
  SQLite database seeded with `npm run db:seed` (`Famille Demo`). No personal
  financial data was accessed or shown.
- `projects/agent-lab.png`: captured on 2026-12-13 from the actual Agent Lab
  V0.3 interface (`Live`) in synthetic mode, showing an isolated documentation
  fixture run, independent verification diff, React Flow workflow graph, and
  run inspector.

All images were visually inspected before inclusion. They contain no client
records, credentials, personal account balances, personal filesystem paths, or
confidential company documents. Screenshots are linked at full resolution from
the profile.

## Diagrams and compatibility

The Financial Data Engine and Numerus visuals describe real architecture and
business workflows. They are explicitly identified as diagrams and do not
imitate application interfaces. Private repositories (Patrimoine App, Agent
Lab, Numerus, CFA Learning Engine) are labeled private and intentionally carry
no GitHub repository link to avoid broken 404 targets.

The README uses GitHub's native Markdown, HTML tables, `picture` / `source`
theme selection, and collapsible `details`. All artwork lives in this
repository; no external image service, webfont, animation, script, or GitHub
Action is required. Essential descriptions remain native text for mobile
reading and accessibility.
