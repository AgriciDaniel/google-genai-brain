# Build Status

Resumable status for the Generative AI Google Brain. Read this first on resume.

## Snapshot
- Source: `GoogleCloudPlatform/generative-ai` (cloned `2026-06-09`).
- Corpus: 318 notebooks · 136 docs · 73 sample apps · 186 SVG + 283 PNG.
- Pipeline: codex `gpt-5.5` / xhigh / fast for synthesis; deterministic Python
  for structure + lint.

## Phase state
- [x] 0 Acquire — repo cloned to `.raw/generative-ai`.
- [x] 1 Scaffold — `wiki/` skeleton, `.obsidian/graph.json`, templates.
- [~] 2 Synthesis — `codex_synthesize.py` → `.raw/extracted/<slug>.json`.
      Resumable: skips notebooks with a valid JSON. Re-run the same command to
      finish or repair: `python3 scripts/codex_synthesize.py --workers 8`.
- [x] 3 Render — `render_source_pages.py` (validated on partial data).
- [ ] 4 Concept distillation — `codex_concepts.py` (run after synthesis).
- [x] 5 Assemble — `build_brain.py` (validated on partial data).
- [x] 7 Lint/test/demo — gate + tests + demo all green on partial data.
- [ ] 6 Adversarial verification — Claude Workflow over concept/BP pages.

## To resume / finish
```bash
python3 scripts/codex_synthesize.py --workers 8          # finish any pending
python3 scripts/render_source_pages.py
python3 scripts/codex_concepts.py --workers 6            # distill concepts
python3 scripts/build_brain.py
python3 scripts/lint_vault.py                            # expect LINT CLEAN
python3 scripts/build_demo_vault.py && python3 tests/test_pipeline.py
```

## How to check progress
```bash
ls .raw/extracted/*.json | wc -l        # of 318
tail .raw/jobs/_synth_run.log
```

## Gotchas (this build)
- **Disjoint namespaces**: a name cannot be both a concept and an entity, or its
  `[[wikilink]]` is ambiguous and orphans a page. `Agent Engine` and
  `Vertex AI Search` were removed from the entity vocab for this reason; an
  assertion in `build_brain.py` + a test now lock the invariant.
- **Code-fence wikilinks**: notebook code contains `[[...]]` (nested Python
  lists). `lint_vault.py` strips fenced/inline code before scanning so those are
  not flagged as dead links.
- **Partial-data dead links**: `[[<Area> Notebooks]]` from app pages are dead
  only until that area's notebooks are extracted; they resolve at full data.
- **Codex**: one notebook per call, `read-only` sandbox, JSON to stdout. The
  `signals` field in extractions is a noisy regex hint — never used for links.
- `.raw/generative-ai`, `.raw/extracted`, `.raw/jobs` are git-ignored
  (large/regenerable); commit `scripts/`, `wiki/`, docs.
