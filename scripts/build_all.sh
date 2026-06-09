#!/usr/bin/env bash
# Full rebuild of the Generative AI Google Brain, in order.
# Codex steps (synthesis, concept distillation) require the `codex` CLI
# authenticated with gpt-5.5 access. The deterministic steps need only Python +
# nbformat. Re-runnable: codex steps skip notebooks/concepts already done.
set -euo pipefail
cd "$(dirname "$0")/.."

echo "==> 0. clone source (skip if present)"
[ -d .raw/generative-ai ] || git clone --depth 1 \
  https://github.com/GoogleCloudPlatform/generative-ai.git .raw/generative-ai

echo "==> 1. inventory"
python3 scripts/build_inventory.py

echo "==> 2a. lean text"
python3 scripts/extract_notebook_text.py

echo "==> 2b. codex notebook synthesis (gpt-5.5 / xhigh)"
python3 scripts/codex_synthesize.py --workers "${WORKERS:-8}" --retries 1

echo "==> 2.5 media + image refs + docs (deterministic; independent of synthesis)"
python3 scripts/ingest_media.py
python3 scripts/extract_image_refs.py
python3 scripts/ingest_docs.py

echo "==> 3. render source pages (embeds diagrams)"
python3 scripts/render_source_pages.py

echo "==> 4. codex concept distillation"
python3 scripts/codex_concepts.py --workers "${CWORKERS:-6}"

echo "==> 5. assemble brain (MOCs, entities, models, nav, dashboards)"
python3 scripts/build_brain.py

echo "==> 6. lint gate"
python3 scripts/lint_vault.py

echo "==> 7. demo vault + tests"
python3 scripts/build_demo_vault.py
python3 tests/test_pipeline.py

echo "==> DONE"
