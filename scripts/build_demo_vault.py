#!/usr/bin/env python3
"""Build a small, self-contained, deterministic demo vault under
examples/sample-vault/ by running the real render+assemble scripts against a
fixed subset of extractions.

Because it reuses the production scripts (via BRAIN_* env overrides), the demo
is internally consistent: concept MOCs and area indexes list only the subset, so
the demo lints clean with zero dead links.
"""

from __future__ import annotations

import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

LIB = Path(__file__).resolve().parent / "lib"
sys.path.insert(0, str(LIB))
from brain_lib import VAULT_ROOT, area_label, load_inventory, load_records  # noqa: E402

SCRIPTS = Path(__file__).resolve().parent
DEMO = VAULT_ROOT / "examples" / "sample-vault"
DEMO_RAW = VAULT_ROOT / ".raw" / "demo"
DEMO_EXTRACTED = DEMO_RAW / "extracted"
DEMO_INVENTORY = DEMO_RAW / "inventory.json"
DEMO_WIKI = DEMO / "wiki"
TARGET_COUNT = 12


def pick_subset(records: list[dict]) -> list[dict]:
    """Deterministically pick a representative subset covering several concepts."""
    chosen: list[dict] = []
    seen_concepts: set[str] = set()
    # First pass: one notebook per fresh concept (sorted for determinism).
    for rec in sorted(records, key=lambda r: r["rel_path"]):
        new = [c for c in rec.get("concepts", []) if c not in seen_concepts]
        if new and len(chosen) < TARGET_COUNT:
            chosen.append(rec)
            seen_concepts.update(rec.get("concepts", []))
    # Top up to TARGET_COUNT with the next notebooks by path.
    for rec in sorted(records, key=lambda r: r["rel_path"]):
        if len(chosen) >= TARGET_COUNT:
            break
        if rec not in chosen:
            chosen.append(rec)
    return chosen[:TARGET_COUNT]


def write_demo_inventory(subset: list[dict]) -> None:
    inv = load_inventory()
    nb_by_slug = {nb["slug"]: nb for nb in inv["notebooks"]}
    notebooks = [nb_by_slug[r["slug"]] for r in subset if r["slug"] in nb_by_slug]
    areas: dict[str, dict] = {}
    for nb in notebooks:
        a = areas.setdefault(nb["area"], {"area": nb["area"], "label": area_label(nb["area"]),
                                          "notebooks": 0})
        a["notebooks"] += 1
    demo_inv = {
        "repo": inv["repo"],
        "counts": {"notebooks": len(notebooks), "docs": 0, "apps": 0, "svg": 0, "png": 0},
        "areas": sorted(areas.values(), key=lambda a: -a["notebooks"]),
        "notebooks": notebooks, "docs": [], "apps": [],
        "images": {"svg_count": 0, "png_count": 0, "svg": [], "png": []},
    }
    DEMO_INVENTORY.write_text(json.dumps(demo_inv, indent=2), encoding="utf-8")


def write_demo_start_here() -> None:
    src = VAULT_ROOT / "wiki" / "meta" / "Start Here.md"
    dest = DEMO_WIKI / "meta" / "Start Here.md"
    dest.parent.mkdir(parents=True, exist_ok=True)
    if src.exists():
        shutil.copyfile(src, dest)


EMBED_RE = re.compile(r"!\[\[([^\]]+)\]\]")


def copy_demo_attachments() -> int:
    """Make the demo self-contained: copy every embedded attachment referenced
    in the demo wiki from the main _attachments into the demo's _attachments."""
    src_dir = VAULT_ROOT / "_attachments"
    dst_dir = DEMO / "_attachments"
    dst_dir.mkdir(parents=True, exist_ok=True)
    needed: set[str] = set()
    for md in DEMO_WIKI.rglob("*.md"):
        for m in EMBED_RE.finditer(md.read_text(encoding="utf-8")):
            needed.add(m.group(1).split("|", 1)[0].strip())
    copied = 0
    for name in needed:
        src = src_dir / name
        if src.exists():
            shutil.copyfile(src, dst_dir / name)
            copied += 1
    return copied


def run(script: str, env: dict) -> None:
    p = subprocess.run([sys.executable, str(SCRIPTS / script)],
                       env=env, capture_output=True, text=True)
    print(f"  {script}: {p.stdout.strip().splitlines()[-1] if p.stdout.strip() else p.returncode}")
    if p.returncode != 0:
        print(p.stderr[-800:])


def main() -> int:
    records = load_records()
    if len(records) < TARGET_COUNT:
        print(f"need >= {TARGET_COUNT} extractions, have {len(records)}", file=sys.stderr)
        return 1
    if DEMO.exists():
        shutil.rmtree(DEMO)
    DEMO_EXTRACTED.mkdir(parents=True, exist_ok=True)
    DEMO_WIKI.mkdir(parents=True, exist_ok=True)

    subset = pick_subset(records)
    for rec in subset:
        src = VAULT_ROOT / ".raw" / "extracted" / f"{rec['slug']}.json"
        shutil.copyfile(src, DEMO_EXTRACTED / f"{rec['slug']}.json")
    write_demo_inventory(subset)
    write_demo_start_here()

    env = dict(os.environ)
    env.update({
        "BRAIN_EXTRACTED": str(DEMO_EXTRACTED),
        "BRAIN_INVENTORY": str(DEMO_INVENTORY),
        "BRAIN_WIKI": str(DEMO_WIKI),
    })
    print(f"demo subset: {len(subset)} notebooks")
    run("render_source_pages.py", env)
    run("build_brain.py", env)
    print(f"  copied {copy_demo_attachments()} attachments into demo")

    # Lint the demo with the same env so WIKI_ROOT points at the demo.
    lint = subprocess.run([sys.executable, str(SCRIPTS / "lint_vault.py")],
                          env=env, capture_output=True, text=True)
    tail = [ln for ln in lint.stdout.splitlines()
            if any(k in ln for k in ("pages:", "dead", "orphan", "frontmatter", "LINT"))]
    print("  demo lint: " + " | ".join(tail))
    print(f"demo vault -> {DEMO}")
    return 0 if "LINT CLEAN" in lint.stdout else 2


if __name__ == "__main__":
    raise SystemExit(main())
