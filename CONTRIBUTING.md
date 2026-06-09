# Contributing

Thanks for helping improve the Generative AI Google Brain.

## Local setup

```bash
python3 -m pip install nbformat pyyaml        # only deps
python3 tests/test_pipeline.py                 # 19 tests
python3 scripts/lint_vault.py                  # must print LINT CLEAN
```

## Rebuilding

The committed `.raw/extracted/` + `.raw/concepts/` let you regenerate the
deterministic layer offline:

```bash
python3 scripts/render_source_pages.py && python3 scripts/build_brain.py
python3 scripts/lint_vault.py
```

A full re-scrape (new Google notebooks) needs the `codex` CLI with `gpt-5.5`:

```bash
bash scripts/build_all.sh
```

See `SKILL.md` and `references/BUILD-STATUS.md` for the pipeline and the
incremental refresh path.

## Invariants (do not break)

- **Concept and entity names must be disjoint** (a shared basename makes a
  wikilink ambiguous). Enforced by an assertion in `build_brain.py` and a test.
- Source-page basenames are slugs (globally unique) so every link resolves.
- The controlled vocabulary lives in `scripts/lib/vocab.json`.
- Provenance (`repo_path`, `notebook_url`, `source_sha1`) and wikilinks are
  deterministic, never model-generated.
- `.raw/generative-ai/` is immutable source; regenerate, never edit it.

## Pull requests

1. Keep changes focused; run tests + lint before opening a PR.
2. No credentials in code, fixtures, or commits.
3. User-facing copy uses no em-dashes (project style).
4. CI (tests + lint) must be green.
