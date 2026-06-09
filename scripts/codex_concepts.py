#!/usr/bin/env python3
"""Phase 4: codex distills each concept theme into a polished, source-grounded
narrative + deduplicated best practices.

For every concept it aggregates the notebook one-liners, best_practices, and
gotchas tagged with that concept, hands them to codex (gpt-5.5 / xhigh), and
captures a JSON distillation into .raw/concepts/<slug>.json. codex only
summarizes provided material — it is never asked to recall facts.

Usage: python scripts/codex_concepts.py [--workers 6] [--only "RAG & Grounding"]
"""

from __future__ import annotations

import argparse
import concurrent.futures as cf
import json
import subprocess
import sys
import time
from pathlib import Path

LIB = Path(__file__).resolve().parent / "lib"
sys.path.insert(0, str(LIB))
from brain_lib import RAW_ROOT, VAULT_ROOT, build_maps, load_records, slugify  # noqa: E402
from codex_synthesize import extract_json  # noqa: E402  (reuse parser)

CONCEPTS_DIR = RAW_ROOT / "concepts"
VOCAB = json.loads((LIB / "vocab.json").read_text())

REQUIRED = {"definition", "overview", "canonical_workflow",
            "best_practices", "common_pitfalls", "start_here"}

PROMPT = """You are a principal Google Cloud Generative AI engineer writing the authoritative
guide for ONE concept area of a knowledge base built from GoogleCloudPlatform/generative-ai.

Below is aggregated material extracted from the {n} notebooks tagged "{concept}":
their titles, one-line descriptions, and the best-practices and gotchas each one surfaced.

Synthesize this into a STRICT JSON object. Summarize and deduplicate the PROVIDED material.
Do not invent notebooks, APIs, or claims beyond what is given.

OUTPUT RULES: output ONLY one JSON object, double quotes, no markdown fences, no commentary.

SCHEMA (all keys required):
{{
  "definition": "1-2 sentence definition of {concept} on Google Cloud",
  "overview": "2-3 short paragraphs (use \\n\\n between them) orienting an engineer to this area",
  "canonical_workflow": ["4-8 ordered steps for the typical end-to-end workflow"],
  "best_practices": ["8-15 distilled, deduplicated, actionable best practices grounded in the material"],
  "common_pitfalls": ["5-8 common mistakes / gotchas to avoid, grounded in the material"],
  "key_models_apis": ["the most relevant models, APIs, and SDKs for this area"],
  "start_here": "one sentence naming the best entry-point notebook title for a beginner"
}}

--- AGGREGATED MATERIAL ---
{material}
--- END MATERIAL ---
"""


def material_text(recs: list[dict]) -> str:
    lines = []
    for r in recs:
        lines.append(f"### {r['title']}  ({r['rel_path']})")
        if r.get("one_liner"):
            lines.append(f"- summary: {r['one_liner']}")
        bps = [b for b in r.get("best_practices", []) if str(b).strip()]
        if bps:
            lines.append("- best_practices: " + " | ".join(str(b) for b in bps))
        gs = [g for g in r.get("gotchas", []) if str(g).strip()]
        if gs:
            lines.append("- gotchas: " + " | ".join(str(g) for g in gs))
        models = r.get("models", [])
        if models:
            lines.append("- models: " + ", ".join(models))
        lines.append("")
    return "\n".join(lines)


def run_concept(concept: str, recs: list[dict]) -> tuple[str, str]:
    slug = slugify(concept)
    out = CONCEPTS_DIR / f"{slug}.json"
    if out.exists():
        try:
            d = json.loads(out.read_text())
            if REQUIRED <= set(d):
                return (concept, "cached")
        except Exception:
            pass
    material = material_text(recs)
    # Cap material to keep the prompt bounded for very large concepts.
    if len(material) > 60000:
        material = material[:60000] + "\n… (truncated)"
    prompt = PROMPT.format(concept=concept, n=len(recs), material=material)
    cmd = ["codex", "exec", "-s", "read-only", "-c", 'approval_policy="never"', "-"]
    t0 = time.time()
    try:
        p = subprocess.run(cmd, input=prompt, capture_output=True,
                           text=True, timeout=900, cwd=str(VAULT_ROOT))
    except Exception as exc:
        return (concept, f"err:{exc}")
    dt = time.time() - t0
    data = extract_json(p.stdout)
    if not data or not (REQUIRED & set(data)):
        (RAW_ROOT / "jobs" / f"concept-{slug}.log").write_text(
            f"STDOUT\n{p.stdout}\nSTDERR\n{p.stderr}", encoding="utf-8")
        return (concept, "no-json")
    for k in ["canonical_workflow", "best_practices", "common_pitfalls", "key_models_apis"]:
        if not isinstance(data.get(k), list):
            data[k] = []
    for k in ["definition", "overview", "start_here"]:
        if not isinstance(data.get(k), str):
            data[k] = ""
    data["concept"] = concept
    data["notebook_count"] = len(recs)
    out.write_text(json.dumps(data, indent=2), encoding="utf-8")
    return (concept, f"ok {dt:.0f}s")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--workers", type=int, default=6)
    ap.add_argument("--only", default=None)
    args = ap.parse_args()

    CONCEPTS_DIR.mkdir(parents=True, exist_ok=True)
    (RAW_ROOT / "jobs").mkdir(parents=True, exist_ok=True)
    records = load_records()
    maps = build_maps(records)
    concept_map = maps["concepts"]

    targets = [c for c in VOCAB["concepts"] if concept_map.get(c)]
    if args.only:
        targets = [c for c in targets if c == args.only]
    print(f"distilling {len(targets)} concepts from {len(records)} notebooks")

    with cf.ThreadPoolExecutor(max_workers=args.workers) as ex:
        futs = {ex.submit(run_concept, c, concept_map[c]): c for c in targets}
        for fut in cf.as_completed(futs):
            concept, status = fut.result()
            print(f"  {status:10s} {concept}")
    done = sum(1 for c in targets if (CONCEPTS_DIR / f"{slugify(c)}.json").exists())
    print(f"concept distillations: {done}/{len(targets)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
