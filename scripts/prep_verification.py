#!/usr/bin/env python3
"""Compute the adversarial-verification input set and write it as JSON for the
Phase 6 Claude Workflow to consume via `args`.

Selects a deterministic stratified sample of source notebooks (per-area) plus
every distilled concept, with absolute paths to the lean text, extraction JSON,
rendered page, and concept distillation so the verifier agents can Read them.
"""

from __future__ import annotations

import json
import math
import sys
from pathlib import Path

LIB = Path(__file__).resolve().parent / "lib"
sys.path.insert(0, str(LIB))
from brain_lib import (  # noqa: E402
    RAW_ROOT, VAULT_ROOT, WIKI_ROOT, build_maps, load_records, slugify,
)

SAMPLE_RATE = 0.12       # ~12% of notebooks, stratified by area
MIN_PER_AREA = 1
TEXT_DIR = RAW_ROOT / "text"
EXTRACTED = RAW_ROOT / "extracted"
CONCEPTS_DIR = RAW_ROOT / "concepts"
OUT = RAW_ROOT / "verification_input.json"


def source_page_path(rec: dict) -> Path:
    parts = rec["rel_path"].split("/")
    area = parts[0]
    sub = parts[1] if len(parts) > 2 else ""
    d = WIKI_ROOT / "source" / area
    if sub:
        d = d / sub
    return d / f"{rec['slug']}.md"


def stratified_sample(records: list[dict], maps: dict) -> list[dict]:
    sample = []
    for area, recs in sorted(maps["areas"].items()):
        recs = sorted(recs, key=lambda r: r["rel_path"])
        k = max(MIN_PER_AREA, math.ceil(len(recs) * SAMPLE_RATE))
        if k >= len(recs):
            chosen = recs
        else:
            step = len(recs) / k
            chosen = [recs[min(len(recs) - 1, int(i * step))] for i in range(k)]
        for rec in chosen:
            sample.append({
                "slug": rec["slug"], "title": rec["title"], "area": rec["area"],
                "rel_path": rec["rel_path"],
                "text_path": str(TEXT_DIR / f"{rec['slug']}.txt"),
                "json_path": str(EXTRACTED / f"{rec['slug']}.json"),
                "page_path": str(source_page_path(rec)),
            })
    # de-dup
    seen, uniq = set(), []
    for s in sample:
        if s["slug"] not in seen:
            seen.add(s["slug"]); uniq.append(s)
    return uniq


def concept_items(maps: dict) -> list[dict]:
    items = []
    for concept, recs in maps["concepts"].items():
        distill = CONCEPTS_DIR / f"{slugify(concept)}.json"
        if not distill.exists():
            continue
        # Give the concept-verifier a representative slice. Too small (5) produced
        # false "unsupported" flags because concepts span up to 67 notebooks while
        # the distillation draws on all of them.
        sample_slugs = [r["slug"] for r in sorted(recs, key=lambda r: r["rel_path"])[:16]]
        items.append({
            "concept": concept,
            "distill_path": str(distill),
            "notebook_text_paths": [str(TEXT_DIR / f"{s}.txt") for s in sample_slugs],
            "notebook_count": len(recs),
        })
    return items


def main() -> int:
    records = load_records()
    maps = build_maps(records)
    sample = stratified_sample(records, maps)
    concepts = concept_items(maps)
    payload = {
        "vault_root": str(VAULT_ROOT),
        "sample": sample,
        "concepts": concepts,
        "totals": {"notebooks": len(records), "sampled": len(sample),
                   "concepts": len(concepts)},
    }
    OUT.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    print(f"verification input -> {OUT}")
    print(f"  sampled {len(sample)} notebooks across {len(maps['areas'])} areas; "
          f"{len(concepts)} concepts")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
