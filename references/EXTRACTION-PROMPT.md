# Extraction & Distillation Contract

The exact contract codex fills. Documented for transparency and so the brain can
be rebuilt or audited deterministically. Source of truth: `scripts/codex_synthesize.py`
(per-notebook) and `scripts/codex_concepts.py` (per-concept).

## Per-notebook extraction (Phase 2)

Driver: one `codex exec` call per notebook, `read-only` sandbox, lean notebook
text embedded in the prompt, **JSON-only** to stdout. Model `gpt-5.5`, effort
`xhigh`, `service_tier=fast`.

Required JSON keys:

| Key | Type | Meaning |
| --- | --- | --- |
| `one_liner` | str | ≤120 chars, what the notebook does |
| `summary` | str | 2–4 sentences, the end-to-end workflow |
| `models` | list | exact model ids actually used |
| `apis` | list | Google Cloud APIs/services used |
| `sdks` | list | libraries/SDKs used |
| `key_code_patterns` | list | `{label, snippet ≤15 lines, note}` |
| `when_to_use` | str | when to reach for this pattern |
| `gotchas` | list | source-grounded caveats |
| `best_practices` | list | source-grounded best practices |
| `concepts` | list | 1–3 from the controlled concept vocab |
| `entities` | list | 0–8 from the controlled entity vocab |
| `difficulty` | str | intro / intermediate / advanced |
| `domain` | str | industry for use-cases, else "" |

Controlled vocabulary: `scripts/lib/vocab.json`. The model picks tags only from
these exact strings, which is what makes wikilinks resolve.

**Provenance is overwritten deterministically** after extraction
(`normalize()`): `rel_path`, `title`, `area`, `url`, `slug`, `source_sha1`.
The model is never trusted for these.

## Per-concept distillation (Phase 4)

Driver: one `codex exec` call per concept. Input is the **aggregated** material
already extracted (notebook titles, one-liners, best practices, gotchas) — the
model summarizes provided text, it does not recall facts.

Required JSON keys: `definition`, `overview`, `canonical_workflow` (list),
`best_practices` (list, deduped), `common_pitfalls` (list), `key_models_apis`
(list), `start_here` (str).

## Grounding rules baked into the prompts
- Output only JSON, no prose or fences.
- Ground every claim in the provided content; never invent APIs or model names.
- Empty arrays instead of null.
