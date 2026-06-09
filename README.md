<p align="center">
  <img src="_attachments/banner.png" alt="Generative AI Google Brain — transform prompts into text, images, code, audio, and video" width="100%">
</p>

# Generative AI Google Brain

> A fully interlinked Obsidian knowledge base compiled from
> [`GoogleCloudPlatform/generative-ai`](https://github.com/GoogleCloudPlatform/generative-ai)
> — Google Cloud's official Generative AI sample repository.

It turns **318 notebooks**, the repo's markdown docs, and its sample apps into a
navigable second brain: concept maps, one page per notebook, entity pages for
every model/API/SDK, and distilled, source-cited **best-practice guides** — all
cross-linked so Obsidian's graph view connects the entire Google GenAI surface.

## Why

The upstream repo is a goldmine, but it's 400 MB of notebooks you can't browse by
concept, can't see relationships in, and can't extract best practices from
without opening each file. This brain:

- **Compiles** every notebook into a skimmable page: what it does, the key code
  patterns, models/APIs used, when to use it, gotchas, and best practices.
- **Connects** them — each notebook links up to concept maps and to entity pages
  (Gemini, Vertex AI, ADK, BigQuery, Imagen, …) that list every consumer.
- **Distills** best practices per theme, grounded in the source notebooks.
- **Stays current** — re-run the pipeline when Google pushes new notebooks.

## Coverage (snapshot 2026-06-09)

| Pages | Count |
| --- | --- |
| Source pages (1 per notebook) | 317 |
| Concept maps | 21 |
| Best-practice guides | 21 |
| Entity pages (models/APIs/SDKs) | 23 |
| Model pages | 67 |
| Repository doc pages | 137 |
| Sample-app pages | 74 |
| Area indexes | 12 |
| **Total wiki pages** | **686** |
| Images in `_attachments/` | 494 |

Quality gate: **0 dead links · 0 dead embeds · 0 orphan pages** (enforced by `lint_vault.py`).

## What's inside

```
wiki/
├── meta/Start Here.md      ← open this first
├── index.md  overview.md  hot.md  Best Practices.md  meta/dashboard.md
├── concepts/    ~16 thematic Maps of Content (Gemini, Agents & ADK, RAG, Eval, …)
├── best-practices/  one distilled guide per theme + a master map
├── source/      one page per notebook, mirroring the repo tree
├── entities/    models, APIs, SDKs — each links to every notebook that uses it
│   └── models/  one page per model id (gemini-2.5-flash, imagen-…, text-embedding-…)
├── apps/        sample-app catalog + per-app pages
└── docs/        catalog of the repo's markdown docs
.raw/            immutable clone of the source repo (the provenance anchor)
```

## How it was built

```mermaid
flowchart LR
  A[clone repo .raw] --> B[inventory 318 nb]
  B --> C[lean text]
  C --> D[codex gpt-5.5 xhigh\nper-notebook JSON]
  D --> E[render source pages]
  D --> F[codex concept distillation]
  E --> G[assemble MOCs / entities / models / nav]
  F --> G
  G --> H[lint: 0 dead links / 0 orphans]
  H --> I[adversarial verify]
```

**Division of labor:** codex (`gpt-5.5` / xhigh) does *judgment* — reading each
notebook and distilling summaries, gotchas, and best practices. Deterministic
Python does *structure* — provenance, wikilinks, the graph, and a lint gate that
guarantees zero dead links and zero orphan pages. The model is never trusted for
file paths, URLs, hashes, or links.

## Use it

1. Open this folder as a vault in [Obsidian](https://obsidian.md).
2. Start at `wiki/meta/Start Here.md`.
3. Open the **graph view** to see everything connected. Use backlinks on any
   entity page to find every notebook that uses it.

For programmatic/agent use and rebuild commands, see [`SKILL.md`](./SKILL.md).

## Rebuild / refresh

```bash
bash scripts/build_all.sh        # full rebuild (needs codex CLI + gpt-5.5)
python3 scripts/lint_vault.py    # the release gate
python3 tests/test_pipeline.py   # invariants
```

Deterministic steps need only Python + `nbformat`. See `SKILL.md` for the
incremental refresh path.

## Provenance & licensing

- Source content is © Google LLC, licensed Apache-2.0 (see
  [`THIRD_PARTY_NOTICES.md`](./THIRD_PARTY_NOTICES.md)). This brain stores a
  clone under `.raw/` and links back to every source notebook on GitHub.
- The pipeline, vault structure, and distilled pages in this repository are
  released under the terms in [`LICENSE`](./LICENSE).
- Snapshot date and exact coverage counts are recorded in
  `wiki/log.md` and `references/BUILD-STATUS.md`.

## What it does not do

- It does not run Google Cloud workloads or incur cloud cost.
- It does not store credentials (none are needed to build or read it).
- It is reference/advisory: always verify against the linked upstream notebook
  and the official [Vertex AI docs](https://cloud.google.com/vertex-ai/generative-ai/docs)
  before shipping production code.
