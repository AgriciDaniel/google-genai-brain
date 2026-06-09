#!/usr/bin/env python3
"""Ingest the repository's markdown docs as readable in-vault pages.

Each doc's content is preserved, with local image references rewritten to
Obsidian embeds (![[attachment]]) and relative links rewritten to absolute
GitHub URLs so nothing dangles. A source-attribution callout and frontmatter
are prepended. Output: wiki/docs/<area>/<slug>.md. Deterministic.
"""

from __future__ import annotations

import json
import posixpath
import re
import sys
from pathlib import Path

LIB = Path(__file__).resolve().parent / "lib"
sys.path.insert(0, str(LIB))
from brain_lib import (  # noqa: E402
    RAW_ROOT, REPO_ROOT, WIKI_ROOT, area_label, build_maps, frontmatter,
    load_inventory, load_records, repo_url, wikilink, write_text,
)

DOCS_ROOT = WIKI_ROOT / "docs"
MEDIA_MAP = json.loads((RAW_ROOT / "media_map.json").read_text()) \
    if (RAW_ROOT / "media_map.json").exists() else {}
GH_BLOB = "https://github.com/GoogleCloudPlatform/generative-ai/blob/main/"

MD_IMG = re.compile(r"!\[([^\]]*)\]\(([^)\s]+)(\s+\"[^\"]*\")?\)")
HTML_IMG = re.compile(r"<img([^>]*?)src=[\"']([^\"']+)[\"']([^>]*)>", re.I)
MD_LINK = re.compile(r"(?<!!)\[([^\]]+)\]\(([^)\s]+)(\s+\"[^\"]*\")?\)")


def resolve_repo_path(url: str, doc_dir: str) -> str | None:
    u = url.split("#", 1)[0].split("?", 1)[0].strip()
    if not u:
        return None
    if u.startswith(GH_BLOB):
        return u[len(GH_BLOB):]
    if u.startswith(("http://", "https://", "data:", "mailto:", "#")):
        return None
    return posixpath.normpath(posixpath.join(doc_dir, u))


def rewrite(body: str, doc_dir: str) -> str:
    def img_md(m):
        alt, url = m.group(1), m.group(2)
        rel = resolve_repo_path(url, doc_dir)
        name = MEDIA_MAP.get(rel) if rel else None
        return f"![[{name}]]" if name else m.group(0)

    def img_html(m):
        url = m.group(2)
        rel = resolve_repo_path(url, doc_dir)
        name = MEDIA_MAP.get(rel) if rel else None
        return f"![[{name}]]" if name else m.group(0)

    def link(m):
        text, url = m.group(1), m.group(2)
        if url.startswith(("http://", "https://", "#", "mailto:")):
            return m.group(0)
        rel = resolve_repo_path(url, doc_dir)
        return f"[{text}]({GH_BLOB}{rel})" if rel else m.group(0)

    body = MD_IMG.sub(img_md, body)
    body = HTML_IMG.sub(img_html, body)
    body = MD_LINK.sub(link, body)
    return body


def main() -> int:
    inv = load_inventory()
    # Areas that actually have notebook pages (so the area index exists to link).
    notebook_areas = set(build_maps(load_records())["areas"])
    DOCS_ROOT.mkdir(parents=True, exist_ok=True)
    n = 0
    for doc in inv["docs"]:
        src = REPO_ROOT / doc["rel_path"]
        if not src.exists():
            continue
        raw = src.read_text(encoding="utf-8", errors="ignore")
        doc_dir = doc["rel_path"].rsplit("/", 1)[0] if "/" in doc["rel_path"] else ""
        body = rewrite(raw, doc_dir)
        area = doc["area"]
        area_link = (wikilink(area_label(area) + " Notebooks")
                     if area in notebook_areas else wikilink("Repository Docs"))
        meta = {"type": "doc", "area": area, "repo_path": doc["rel_path"],
                "url": doc["url"], "tags": ["doc", area if area != "(root)" else "root"]}
        head = [frontmatter(meta), "",
                f"> [!quote] Repository doc · `{doc['rel_path']}` · "
                f"[Open on GitHub]({doc['url']})  ·  Part of {area_link}", ""]
        footer = ["", "---", f"_{wikilink('Repository Docs')} · {wikilink('index', 'Home')}_"]
        page = "\n".join(head) + body.rstrip() + "\n" + "\n".join(footer)
        dest_area = area if area not in ("(root)", "") else "root"
        write_text(DOCS_ROOT / dest_area / f"{doc['slug']}.md", page)
        n += 1
    print(f"ingested {n} docs -> {DOCS_ROOT}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
