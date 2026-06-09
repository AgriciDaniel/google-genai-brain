# Release Checklist

Do not tag a release until every box is checked.

## Content
- [ ] All 318 notebooks have a valid extraction in `.raw/extracted/`.
- [ ] All source pages render (`render_source_pages.py`).
- [ ] All concepts distilled (`codex_concepts.py`) — every present concept has a
      `.raw/concepts/<slug>.json`.
- [ ] Brain assembled (`build_brain.py`): concept MOCs, best-practice guides,
      entity + model pages, area indexes, apps/docs catalogs, nav, dashboard.

## Quality gates
- [ ] `lint_vault.py` → **LINT CLEAN** (0 dead links, 0 orphans, 0 frontmatter gaps).
- [ ] `tests/test_pipeline.py` → all green.
- [ ] Demo vault builds and lints clean (`build_demo_vault.py`).
- [ ] Adversarial verification pass complete; trust score recorded; flagged
      pages fixed or annotated.
- [ ] Spot-check 10 random source pages against their GitHub notebooks: models,
      APIs, and best practices are accurate (no hallucinated APIs).

## Hygiene
- [ ] No credentials anywhere (`git grep -iE 'api[_-]?key|secret|password|bearer'`).
- [ ] `.raw/generative-ai`, `.raw/extracted`, `.raw/jobs` git-ignored.
- [ ] `THIRD_PARTY_NOTICES.md` accurate; upstream Apache-2.0 attributed.
- [ ] `wiki/log.md` and `references/BUILD-STATUS.md` updated with snapshot date
      and coverage counts.
- [ ] README coverage numbers match the actual build.

## Release
- [ ] `CHANGELOG.md` updated.
- [ ] Tag `vX.Y.Z`. Record commit, tests run, residual risks, next slice.
- [ ] (If publishing) confirm license stance and push to the intended remote.
