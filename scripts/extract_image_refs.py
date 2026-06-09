#!/usr/bin/env python3
"""Capture each notebook's image references into .raw/imagerefs/<slug>.json.

Markdown ![](...) and <img src="..."> references are classified as local (a
file inside the cloned repo, resolved relative to the notebook or via a GitHub
URL) or remote (external). Source pages embed the local ones and link the
remote ones. Writes only to .raw/imagerefs/ — safe to run alongside synthesis.
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

import nbformat

LIB = Path(__file__).resolve().parent / "lib"
sys.path.insert(0, str(LIB))
from brain_lib import RAW_ROOT, REPO_ROOT, load_inventory  # noqa: E402

IMGREF_DIR = RAW_ROOT / "imagerefs"
MD_IMG = re.compile(r"!\[[^\]]*\]\(([^)\s]+)")
HTML_IMG = re.compile(r"<img[^>]+src=[\"']([^\"']+)[\"']", re.I)
GH_PREFIXES = (
    "https://github.com/GoogleCloudPlatform/generative-ai/blob/main/",
    "https://github.com/GoogleCloudPlatform/generative-ai/raw/main/",
    "https://raw.githubusercontent.com/GoogleCloudPlatform/generative-ai/main/",
)


def resolve_local(url: str, nb_dir: Path) -> str | None:
    """Return a repo-relative path if the ref points to a file in the clone."""
    u = url.split("#", 1)[0].split("?", 1)[0].strip()
    if not u:
        return None
    for pre in GH_PREFIXES:
        if u.startswith(pre):
            cand = REPO_ROOT / u[len(pre):]
            return cand.relative_to(REPO_ROOT).as_posix() if cand.exists() else None
    if u.startswith(("http://", "https://", "data:")):
        return None
    # Relative path resolved against the notebook directory.
    cand = (nb_dir / u).resolve()
    try:
        rel = cand.relative_to(REPO_ROOT).as_posix()
    except ValueError:
        return None
    return rel if cand.exists() else None


def refs_for(nb_path: Path) -> dict:
    nb = nbformat.read(nb_path, as_version=4)
    nb_dir = nb_path.parent
    local, remote = [], []
    for cell in nb.cells:
        if cell.cell_type != "markdown":
            continue
        for rx in (MD_IMG, HTML_IMG):
            for m in rx.finditer(cell.source or ""):
                url = m.group(1)
                rel = resolve_local(url, nb_dir)
                if rel:
                    if rel not in local:
                        local.append(rel)
                elif url.startswith(("http://", "https://")) and url not in remote:
                    remote.append(url)
    return {"local": local, "remote": remote}


def main() -> int:
    IMGREF_DIR.mkdir(parents=True, exist_ok=True)
    inv = load_inventory()
    n = 0
    for nb in inv["notebooks"]:
        src = REPO_ROOT / nb["rel_path"]
        if not src.exists():
            continue
        try:
            data = refs_for(src)
        except Exception:
            data = {"local": [], "remote": []}
        (IMGREF_DIR / f"{nb['slug']}.json").write_text(json.dumps(data), encoding="utf-8")
        n += 1
    local_total = sum(len(json.loads((IMGREF_DIR / f"{nb['slug']}.json").read_text())["local"])
                      for nb in inv["notebooks"] if (IMGREF_DIR / f"{nb['slug']}.json").exists())
    print(f"image refs -> {IMGREF_DIR} ({n} notebooks, {local_total} local refs)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
