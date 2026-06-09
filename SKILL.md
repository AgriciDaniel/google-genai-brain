---
name: generative-ai-google-brain
description: Operate the Generative AI Google Brain — a fully interlinked Obsidian knowledge base compiled from GoogleCloudPlatform/generative-ai. Use to rebuild, refresh, query, lint, or extend the brain. Triggers on "rebuild the genai brain", "refresh the google genai brain", "query the genai brain", "lint the brain", "add a notebook to the brain".
---

# Generative AI Google Brain — Operating Layer

A knowledge brain built from Google Cloud's official Generative AI sample
repository (`GoogleCloudPlatform/generative-ai`): 318 notebooks compiled into
concept maps, per-notebook source pages, entity pages, and distilled
best-practice guides — all cross-linked for Obsidian's graph.

This skill **operates** the brain. It is advisory/reference only: it does not run
Google Cloud workloads, store credentials, or mutate the source repository.

## Architecture

Two grammars in one vault:
- **Substrate** (deterministic Python under `scripts/`) — inventory, render,
  assemble, lint. Owns structure: frontmatter, wikilinks, graph, lint gate.
- **Synthesis** (codex `gpt-5.5` / xhigh) — reads notebooks and distills
  judgment: summaries, gotchas, best practices, concept narratives.

The model is never trusted for provenance (paths, URLs, hashes) or for
wikilink construction — those are deterministic. See `references/BUILD-STATUS.md`.

## Commands

Full rebuild (codex required):
```bash
bash scripts/build_all.sh
```

Re-scrape when Google updates the repo (refresh):
```bash
rm -rf .raw/generative-ai && git clone --depth 1 \
  https://github.com/GoogleCloudPlatform/generative-ai.git .raw/generative-ai
python3 scripts/build_inventory.py && python3 scripts/extract_notebook_text.py
python3 scripts/codex_synthesize.py --workers 8   # only new/changed notebooks
python3 scripts/render_source_pages.py
python3 scripts/codex_concepts.py --workers 6
python3 scripts/build_brain.py
python3 scripts/lint_vault.py
```

Deterministic-only rebuild (no codex; pages from existing extractions):
```bash
python3 scripts/render_source_pages.py && python3 scripts/build_brain.py
python3 scripts/lint_vault.py
```

Lint gate (must be clean before release):
```bash
python3 scripts/lint_vault.py     # 0 dead links, 0 orphans, 0 frontmatter gaps
```

Tests + demo:
```bash
python3 tests/test_pipeline.py
python3 scripts/build_demo_vault.py
```

## Querying the brain

Open the folder in Obsidian. Entry points: `wiki/meta/Start Here.md`,
`wiki/index.md`, `wiki/Best Practices.md`. Use the graph view and backlinks.
For agent queries, read `wiki/index.md` then the relevant `wiki/concepts/*.md`,
following wikilinks into `wiki/source/**` for notebook-level detail.

## Invariants (do not break)

- Concept names and entity names are **disjoint** (shared basename = ambiguous
  wikilink). Enforced by an assertion in `build_brain.py` and a test.
- Source-page basenames are slugs (globally unique) so every link resolves.
- Controlled vocabulary lives in `scripts/lib/vocab.json`; codex must tag from it.
- `.raw/generative-ai` is immutable source; never edit it, regenerate from it.
