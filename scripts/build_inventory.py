#!/usr/bin/env python3
"""Walk the immutable repo clone and emit .raw/inventory.json.

The inventory is the single source of truth for every downstream phase:
codex synthesis batches, source-page rendering, interlinking, and lint all
read it. Deterministic, stdlib + nbformat only.
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

import nbformat

sys.path.insert(0, str(Path(__file__).resolve().parent / "lib"))
from brain_lib import (  # noqa: E402
    EXTRACTED_DIR,
    INVENTORY_PATH,
    REPO_ROOT,
    area_label,
    file_sha1,
    humanize,
    repo_url,
    slugify,
)

IMPORT_RE = re.compile(r"^\s*(?:from\s+([a-zA-Z0-9_.]+)\s+import|import\s+([a-zA-Z0-9_.]+))", re.M)
# Tokens that hint at which Google GenAI surface a notebook exercises.
SIGNAL_TOKENS = [
    "google.genai", "google.generativeai", "vertexai", "google.cloud.aiplatform",
    "langchain", "llama_index", "langgraph", "google.adk", "adk",
    "discoveryengine", "matching_engine", "vector_search", "bigquery",
    "imagen", "veo", "chirp", "gemini", "embedding", "rag", "grounding",
    "function_call", "tool", "agent", "evaluation", "rapid_eval",
]


def first_h1(nb) -> str | None:
    for cell in nb.cells:
        if cell.cell_type == "markdown":
            for line in cell.source.splitlines():
                line = line.strip()
                if line.startswith("# "):
                    return re.sub(r"[`*_]", "", line[2:]).strip()
            # No H1 in first md cell, keep scanning a couple cells.
    return None


def notebook_record(path: Path) -> dict:
    rel = path.relative_to(REPO_ROOT).as_posix()
    area = rel.split("/", 1)[0]
    try:
        nb = nbformat.read(path, as_version=4)
    except Exception as exc:  # corrupt/unreadable notebook -> still index it
        return {
            "rel_path": rel, "area": area, "area_label": area_label(area),
            "title": humanize(path.stem), "slug": slugify(rel.replace("/", "-")),
            "url": repo_url(rel), "error": f"unreadable: {exc}",
            "sha1": file_sha1(path), "cells": {"code": 0, "markdown": 0},
            "imports": [], "signals": [],
        }

    code_cells = [c for c in nb.cells if c.cell_type == "code"]
    md_cells = [c for c in nb.cells if c.cell_type == "markdown"]
    all_code = "\n".join(c.source for c in code_cells)
    all_md = "\n".join(c.source for c in md_cells)

    imports = sorted({
        (m.group(1) or m.group(2)).split(".")[0]
        for m in IMPORT_RE.finditer(all_code)
        if (m.group(1) or m.group(2))
    })
    haystack = (all_code + "\n" + all_md).lower()
    signals = sorted({t for t in SIGNAL_TOKENS if t in haystack})

    title = first_h1(nb) or humanize(path.stem)
    return {
        "rel_path": rel,
        "area": area,
        "area_label": area_label(area),
        "subpath": rel.split("/", 2)[1] if rel.count("/") >= 2 else "",
        "title": title,
        "slug": slugify(rel.replace("/", "-").rsplit(".", 1)[0]),
        "url": repo_url(rel),
        "sha1": file_sha1(path),
        "cells": {"code": len(code_cells), "markdown": len(md_cells)},
        "loc": all_code.count("\n") + 1 if all_code else 0,
        "imports": imports,
        "signals": signals,
    }


def collect_docs() -> list[dict]:
    docs = []
    for path in sorted(REPO_ROOT.rglob("*.md")):
        rel = path.relative_to(REPO_ROOT).as_posix()
        if rel.startswith(".github/"):
            continue
        text = path.read_text(encoding="utf-8", errors="ignore")
        h1 = next((ln[2:].strip() for ln in text.splitlines() if ln.startswith("# ")), None)
        area = rel.split("/", 1)[0] if "/" in rel else "(root)"
        docs.append({
            "rel_path": rel, "area": area, "title": h1 or humanize(path.stem),
            "slug": slugify(rel.replace("/", "-").rsplit(".", 1)[0]),
            "url": repo_url(rel), "words": len(text.split()),
        })
    return docs


def collect_apps() -> list[dict]:
    """A sample app = a dir holding a project manifest (not the repo root)."""
    manifests = {"package.json", "requirements.txt", "pyproject.toml", "go.mod", "pom.xml"}
    seen: dict[str, dict] = {}
    for name in manifests:
        for path in REPO_ROOT.rglob(name):
            rel_dir = path.parent.relative_to(REPO_ROOT).as_posix()
            if rel_dir in ("", "."):
                continue
            # Skip nested node_modules / build dirs.
            if any(part in {"node_modules", "dist", "build", ".venv"} for part in rel_dir.split("/")):
                continue
            entry = seen.setdefault(rel_dir, {
                "rel_path": rel_dir, "area": rel_dir.split("/", 1)[0],
                "title": humanize(Path(rel_dir).name), "slug": slugify(rel_dir.replace("/", "-")),
                "url": repo_url(rel_dir), "manifests": [],
            })
            entry["manifests"].append(name)
    # Only keep dirs whose parent isn't already an app (top-most manifest wins).
    apps = []
    paths = sorted(seen)
    for rel_dir in paths:
        parent = "/".join(rel_dir.split("/")[:-1])
        if parent in seen and any(p == parent or rel_dir.startswith(p + "/") for p in seen if p != rel_dir and rel_dir.startswith(p + "/")):
            # has an ancestor app -> treat as part of it
            ancestor = next((p for p in seen if p != rel_dir and rel_dir.startswith(p + "/")), None)
            if ancestor:
                continue
        apps.append(seen[rel_dir])
    return apps


def collect_images() -> dict:
    svgs = [p.relative_to(REPO_ROOT).as_posix() for p in REPO_ROOT.rglob("*.svg")]
    pngs = [p.relative_to(REPO_ROOT).as_posix() for p in REPO_ROOT.rglob("*.png")]
    return {"svg_count": len(svgs), "png_count": len(pngs),
            "svg": sorted(svgs), "png": sorted(pngs)}


def main() -> int:
    if not REPO_ROOT.exists():
        print(f"Repo clone missing at {REPO_ROOT}", file=sys.stderr)
        return 1

    notebooks = [notebook_record(p) for p in sorted(REPO_ROOT.rglob("*.ipynb"))
                 if ".ipynb_checkpoints" not in p.as_posix()]
    docs = collect_docs()
    apps = collect_apps()
    images = collect_images()

    # Per-area rollup for MOC planning.
    areas: dict[str, dict] = {}
    for nb in notebooks:
        a = areas.setdefault(nb["area"], {"area": nb["area"], "label": nb["area_label"],
                                          "notebooks": 0, "signals": {}})
        a["notebooks"] += 1
        for sig in nb["signals"]:
            a["signals"][sig] = a["signals"].get(sig, 0) + 1

    inventory = {
        "repo": "GoogleCloudPlatform/generative-ai",
        "counts": {
            "notebooks": len(notebooks), "docs": len(docs),
            "apps": len(apps), "svg": images["svg_count"], "png": images["png_count"],
        },
        "areas": sorted(areas.values(), key=lambda a: -a["notebooks"]),
        "notebooks": notebooks,
        "docs": docs,
        "apps": apps,
        "images": images,
    }

    EXTRACTED_DIR.mkdir(parents=True, exist_ok=True)
    INVENTORY_PATH.write_text(json.dumps(inventory, indent=2), encoding="utf-8")

    print(f"inventory -> {INVENTORY_PATH}")
    print(f"  notebooks={len(notebooks)} docs={len(docs)} apps={len(apps)} "
          f"svg={images['svg_count']} png={images['png_count']}")
    print("  areas:")
    for a in inventory["areas"]:
        print(f"    {a['area']:16s} notebooks={a['notebooks']:3d}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
