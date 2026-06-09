# Changelog

All notable changes to the Generative AI Google Brain.
Format: [Keep a Changelog](https://keepachangelog.com/). Versioning: SemVer.

## [0.1.0] — 2026-06-09

Initial build.

### Added
- Immutable clone of `GoogleCloudPlatform/generative-ai` under `.raw/`.
- Inventory engine (`build_inventory.py`): 318 notebooks, 136 docs, 73 sample
  apps, 186 SVG + 283 PNG catalogued.
- Lean-text extractor (`extract_notebook_text.py`): outputs stripped,
  model-friendly notebook text.
- Codex synthesis (`codex_synthesize.py`): per-notebook structured JSON via
  `gpt-5.5` / xhigh — summary, models, APIs, SDKs, code patterns, gotchas,
  best practices, controlled-vocab concept/entity tags.
- Codex concept distillation (`codex_concepts.py`): per-theme narrative,
  canonical workflow, and deduplicated best practices.
- Deterministic assembler (`render_source_pages.py`, `build_brain.py`): source
  pages, concept MOCs, best-practice guides, entity + model pages, area
  indexes, apps/docs catalogs, index/overview/hot/log/dashboard.
- Lint gate (`lint_vault.py`): code-fence-aware dead-link, orphan, and
  frontmatter checks.
- Deterministic demo vault (`build_demo_vault.py`) and test suite
  (`tests/test_pipeline.py`).
- Colorful `.obsidian/graph.json`, note templates, `SKILL.md` operating layer.

### Coverage
- 318 notebooks → 317 source pages (+ template excluded); 136 docs → 136 pages;
  73 apps → 73 pages; 494 images → `_attachments/`; 20 concept MOCs + 20
  best-practice guides; 22 entities; 67 models. **686 wiki pages.**
- Hero banner (`_attachments/banner.png`) on README, Start Here, and index.

### Verified
- Adversarial verification (66-agent Claude Workflow): source pages **95/100
  trust, no hallucinations**; concept distillations grounded (apparent flags were
  verification-sampling artifacts, confirmed by full-corpus grep). See
  `references/VERIFICATION.md`.
- LINT CLEAN (0 dead links/embeds, 0 orphans, 0 frontmatter gaps); 19 tests green.

### Invariants
- Concept and entity namespaces are disjoint (asserted + tested).
- Provenance (paths, URLs, hashes) and wikilinks are deterministic, never
  model-generated.
