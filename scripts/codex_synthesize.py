#!/usr/bin/env python3
"""Phase 2: codex (gpt-5.5 / xhigh / fast) reads each lean notebook and emits a
strict JSON extraction into .raw/extracted/<slug>.json.

One notebook per codex call: cleanest JSON capture, per-notebook focus, fully
resumable (a notebook with a valid JSON is skipped). codex only reasons + emits
JSON — no file I/O, so we run it read-only and parse stdout.

Usage:
  python scripts/codex_synthesize.py [--workers 8] [--area gemini]
                                     [--only <slug>] [--limit N] [--retry-failed]
"""

from __future__ import annotations

import argparse
import concurrent.futures as cf
import json
import re
import subprocess
import sys
import threading
import time
from pathlib import Path

LIB = Path(__file__).resolve().parent / "lib"
sys.path.insert(0, str(LIB))
from brain_lib import EXTRACTED_DIR, RAW_ROOT, VAULT_ROOT, load_inventory  # noqa: E402

TEXT_DIR = RAW_ROOT / "text"
JOBS_DIR = RAW_ROOT / "jobs"
VOCAB = json.loads((LIB / "vocab.json").read_text())

LIST_KEYS = {"models", "apis", "sdks", "key_code_patterns", "gotchas",
             "best_practices", "concepts", "entities"}
STR_KEYS = {"one_liner", "summary", "when_to_use", "difficulty", "domain"}
REQUIRED_KEYS = LIST_KEYS | STR_KEYS

PROMPT_TEMPLATE = """You are a senior Google Cloud Generative AI engineer building a precise knowledge base.
Analyze ONE Jupyter notebook (given below as lean text, outputs stripped) from the
GoogleCloudPlatform/generative-ai repository and extract a STRICT JSON object.

OUTPUT RULES:
- Output ONLY a single JSON object. No prose, no markdown fences, no commentary before or after.
- Use double quotes. Keep strings concise and factual.
- Ground EVERY claim in the actual notebook content. Never invent APIs, model names, or features.
- For arrays, return [] when nothing applies. Never use null.

SCHEMA (every key REQUIRED):
{{
  "one_liner": "<=120 chars: what this notebook does",
  "summary": "2-4 sentences: what it teaches and the end-to-end workflow it demonstrates",
  "models": ["exact model ids actually used, e.g. gemini-2.5-flash, imagen-4.0-generate-001, text-embedding-005"],
  "apis": ["Google Cloud APIs/services used, e.g. Vertex AI, BigQuery, Cloud Storage, Discovery Engine"],
  "sdks": ["libraries used, e.g. google-genai, vertexai, langchain, langgraph, google-adk, llama-index"],
  "key_code_patterns": [{{"label": "short name", "snippet": "<=15 lines distilled code", "note": "why it matters"}}],
  "when_to_use": "one sentence: when an engineer should reach for this pattern",
  "gotchas": ["practical caveats: auth, quotas, region limits, version quirks present or implied"],
  "best_practices": ["source-grounded best practices this notebook demonstrates or explicitly states"],
  "concepts": ["1-3 values taken EXACTLY from the CONCEPTS list below"],
  "entities": ["0-8 values taken EXACTLY from the ENTITIES list below; only those actually used"],
  "difficulty": "one of: intro, intermediate, advanced",
  "domain": "for applied use-cases, the industry/domain (retail, healthcare, finance, media, ...); else empty string"
}}

CONCEPTS (use exact strings only): {concepts}
ENTITIES (use exact strings only): {entities}

NOTEBOOK repo path: {rel_path}

--- LEAN NOTEBOOK TEXT START ---
{text}
--- LEAN NOTEBOOK TEXT END ---
"""

_print_lock = threading.Lock()


def log(msg: str) -> None:
    with _print_lock:
        print(msg, flush=True)


def extract_json(text: str) -> dict | None:
    if not text:
        return None
    s = text.strip()
    # Strip surrounding code fences if any.
    s = re.sub(r"^```(?:json)?\s*", "", s)
    s = re.sub(r"\s*```$", "", s)
    start, end = s.find("{"), s.rfind("}")
    if start == -1 or end == -1 or end <= start:
        return None
    blob = s[start:end + 1]
    try:
        return json.loads(blob)
    except json.JSONDecodeError:
        # Last resort: trim trailing commas.
        cleaned = re.sub(r",(\s*[}\]])", r"\1", blob)
        try:
            return json.loads(cleaned)
        except json.JSONDecodeError:
            return None


def is_valid(path: Path) -> bool:
    try:
        d = json.loads(path.read_text())
    except Exception:
        return False
    return REQUIRED_KEYS <= set(d)


def normalize(data: dict, nb: dict) -> dict:
    for k in LIST_KEYS:
        if not isinstance(data.get(k), list):
            data[k] = []
    for k in STR_KEYS:
        if not isinstance(data.get(k), str):
            data[k] = str(data.get(k, "")) if data.get(k) is not None else ""
    # Constrain controlled vocab to the canonical sets.
    data["concepts"] = [c for c in data["concepts"] if c in VOCAB["concepts"]]
    data["entities"] = [e for e in data["entities"] if e in VOCAB["entities"]]
    # Deterministic provenance — never trust the model for these.
    data["rel_path"] = nb["rel_path"]
    data["title"] = nb["title"]
    data["area"] = nb["area"]
    data["area_label"] = nb["area_label"]
    data["url"] = nb["url"]
    data["slug"] = nb["slug"]
    data["source_sha1"] = nb["sha1"]
    data["signals"] = nb.get("signals", [])
    return data


def run_one(nb: dict, retries: int = 1) -> tuple[str, str]:
    slug = nb["slug"]
    out = EXTRACTED_DIR / f"{slug}.json"
    if out.exists() and is_valid(out):
        return (slug, "cached")
    text_path = TEXT_DIR / f"{slug}.txt"
    if not text_path.exists():
        return (slug, "no-text")
    prompt = PROMPT_TEMPLATE.format(
        concepts=json.dumps(VOCAB["concepts"]),
        entities=json.dumps(VOCAB["entities"]),
        rel_path=nb["rel_path"],
        text=text_path.read_text(encoding="utf-8"),
    )
    cmd = ["codex", "exec", "-s", "read-only", "-c", 'approval_policy="never"', "-"]
    last = "fail"
    for attempt in range(retries + 1):
        t0 = time.time()
        try:
            p = subprocess.run(cmd, input=prompt, capture_output=True, text=True,
                               timeout=900, cwd=str(VAULT_ROOT))
        except subprocess.TimeoutExpired:
            last = "timeout"
            continue
        dt = time.time() - t0
        (JOBS_DIR / f"{slug}.log").write_text(
            f"# attempt {attempt} dt={dt:.0f}s rc={p.returncode}\n"
            f"## STDOUT\n{p.stdout}\n## STDERR\n{p.stderr}\n", encoding="utf-8")
        data = extract_json(p.stdout)
        if data and REQUIRED_KEYS & set(data):
            data = normalize(data, nb)
            out.write_text(json.dumps(data, indent=2), encoding="utf-8")
            return (slug, f"ok {dt:.0f}s")
        last = "no-json"
    return (slug, last)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--workers", type=int, default=8)
    ap.add_argument("--area", default=None)
    ap.add_argument("--only", default=None, help="single slug")
    ap.add_argument("--limit", type=int, default=None)
    ap.add_argument("--retry-failed", action="store_true",
                    help="also re-run notebooks whose JSON is missing/invalid")
    ap.add_argument("--retries", type=int, default=1)
    args = ap.parse_args()

    EXTRACTED_DIR.mkdir(parents=True, exist_ok=True)
    JOBS_DIR.mkdir(parents=True, exist_ok=True)
    inv = load_inventory()
    nbs = inv["notebooks"]
    if args.area:
        nbs = [n for n in nbs if n["area"] == args.area]
    if args.only:
        nbs = [n for n in nbs if n["slug"] == args.only]

    pending = []
    cached = 0
    for nb in nbs:
        out = EXTRACTED_DIR / f"{nb['slug']}.json"
        if out.exists() and is_valid(out):
            cached += 1
            continue
        pending.append(nb)
    if args.limit:
        pending = pending[: args.limit]

    log(f"notebooks={len(nbs)} cached={cached} pending={len(pending)} workers={args.workers}")
    if not pending:
        log("nothing to do")
        return 0

    done = {"ok": 0, "fail": 0}
    t_start = time.time()
    with cf.ThreadPoolExecutor(max_workers=args.workers) as ex:
        futs = {ex.submit(run_one, nb, args.retries): nb for nb in pending}
        n = 0
        for fut in cf.as_completed(futs):
            slug, status = fut.result()
            n += 1
            ok = status.startswith("ok") or status == "cached"
            done["ok" if ok else "fail"] += 1
            log(f"[{n}/{len(pending)}] {status:10s} {slug}")

    dt = time.time() - t_start
    log(f"\nDONE in {dt:.0f}s  ok={done['ok']} fail={done['fail']}")
    # Final tally across all targeted notebooks.
    valid = sum(1 for nb in nbs if is_valid(EXTRACTED_DIR / f"{nb['slug']}.json"))
    log(f"valid extractions: {valid}/{len(nbs)}")
    return 0 if done["fail"] == 0 else 2


if __name__ == "__main__":
    raise SystemExit(main())
