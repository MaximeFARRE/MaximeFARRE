# Profile visuals

Original, self-contained SVGs use an ink / jade palette, with explicit light and
dark variants. The identity banner has a compact mobile composition. Regenerate
them with `python3 scripts/generate_visuals.py` (Python standard library only).
Edit the generator rather than the generated SVGs.

## Screenshot provenance

- `projects/portfolio-engine.png`: captured on 2026-11-29 from the actual Portfolio
  Engine V2 frontend. Its existing browser-test server supplied synthetic AUDITX
  and AUDITY series and an isolated temporary experiment registry. The backtest
  was calculated by the application. These are test results, not investment
  performance. No personal portfolio or professional dataset was used.
- `projects/agent-lab.png`: existing screenshot of the real Agent Lab interface,
  showing a synthetic documentation fixture and its execution inspector. The
  screenshot predates V0.3; it illustrates the workflow UI, not current metrics.

Both images were visually inspected before inclusion. They contain no client
records, credentials, account balances, personal filesystem paths or professional
documents. Screenshots are linked at full resolution from the profile.

## Diagrams and compatibility

The Financial Data Engine, Patrimoine App and Numerus visuals describe known
architecture or workflows. They are explicitly identified as diagrams, contain
no invented metrics and do not imitate application screens. Numerus and CFA
Learning Engine are labeled private in the profile and have no repository link.

The README uses GitHub's native Markdown, HTML tables, `picture` / `source` theme
selection and collapsible `details`. All artwork lives in this repository; no
external image service, webfont, animation, script or GitHub Action is required.
Essential descriptions remain native text for mobile reading and accessibility.
Theme selection depends on GitHub's renderer and the browser's color preference;
both palettes are self-contained and readable against either surrounding theme.
