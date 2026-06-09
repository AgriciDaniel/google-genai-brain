#!/usr/bin/env python3
"""Copy every repository image into _attachments/ with stable unique names,
write .raw/media_map.json (repo path -> attachment basename), and build a
diagram catalog (one page per area + an index) that embeds them.

This is what makes the brain visual: architecture diagrams, flows, and
screenshots become embeddable Obsidian attachments. Deterministic, stdlib only.
"""

from __future__ import annotations

import collections
import json
import shutil
import sys
from pathlib import Path

LIB = Path(__file__).resolve().parent / "lib"
sys.path.insert(0, str(LIB))
from brain_lib import (  # noqa: E402
    RAW_ROOT, REPO_ROOT, VAULT_ROOT, WIKI_ROOT, area_label, humanize,
    slugify, wikilink, write_text,
)

ATTACH = VAULT_ROOT / "_attachments"
MEDIA_MAP = RAW_ROOT / "media_map.json"
DIAGRAMS = WIKI_ROOT / "diagrams"
EXTS = {".png", ".svg", ".gif", ".jpg", ".jpeg", ".webp"}
SKIP_PARTS = {"node_modules", "dist", "build", ".venv", "__pycache__"}
# Embeds the catalog should NOT inline (huge files render slowly); still copied.
MAX_INLINE_BYTES = 4_000_000


def media_files() -> list[Path]:
    out = []
    for p in REPO_ROOT.rglob("*"):
        if p.suffix.lower() not in EXTS or not p.is_file():
            continue
        if any(part in SKIP_PARTS for part in p.relative_to(REPO_ROOT).parts):
            continue
        out.append(p)
    return sorted(out)


def attachment_name(rel: str, used: set[str]) -> str:
    ext = rel.rsplit(".", 1)[-1].lower()
    base = slugify(rel.rsplit(".", 1)[0])
    name = f"{base}.{ext}"
    i = 2
    while name in used:
        name = f"{base}-{i}.{ext}"
        i += 1
    used.add(name)
    return name


def main() -> int:
    ATTACH.mkdir(parents=True, exist_ok=True)
    files = media_files()
    used: set[str] = set()
    media_map: dict[str, str] = {}
    for p in files:
        rel = p.relative_to(REPO_ROOT).as_posix()
        name = attachment_name(rel, used)
        shutil.copyfile(p, ATTACH / name)
        media_map[rel] = name
    MEDIA_MAP.write_text(json.dumps(media_map, indent=2), encoding="utf-8")

    # Catalog: group by area (first path component).
    by_area: dict[str, list[str]] = collections.OrderedDict()
    for rel in sorted(media_map):
        area = rel.split("/", 1)[0]
        by_area.setdefault(area, []).append(rel)

    DIAGRAMS.mkdir(parents=True, exist_ok=True)
    for area, rels in by_area.items():
        out = [f"---\ntype: media-index\narea: {area}\ntags: [media, diagrams]\n"
               f"count: {len(rels)}\n---", "", f"# {area_label(area)} Diagrams", "",
               f"> [!image] {len(rels)} images from the `{area}/` area. "
               "Click any image to open; embeds below.", ""]
        # sub-group by directory for readability
        by_dir: dict[str, list[str]] = collections.OrderedDict()
        for rel in rels:
            by_dir.setdefault(str(Path(rel).parent), []).append(rel)
        for d, drels in by_dir.items():
            out.append(f"## `{d}`")
            for rel in drels:
                name = media_map[rel]
                size = (ATTACH / name).stat().st_size
                cap = Path(rel).name
                if size <= MAX_INLINE_BYTES:
                    out.append(f"**{cap}**")
                    out.append(f"![[{name}]]")
                else:
                    out.append(f"**{cap}** — [open]({wikilink_attach(name)}) "
                               f"({size // 1024} KB, not inlined)")
                out.append("")
        out += ["---", f"_{wikilink('Diagram Catalog')} · {wikilink('index', 'Home')}_"]
        write_text(DIAGRAMS / f"{area_label(area)} Diagrams.md", "\n".join(out))

    # Catalog index
    idx = [f"---\ntype: moc\ntags: [media, moc]\ncount: {len(media_map)}\n---", "",
           "# Diagram Catalog", "",
           f"> [!image] {len(media_map)} architecture diagrams, flows, and screenshots "
           "from the repository, grouped by area.", ""]
    for area, rels in sorted(by_area.items(), key=lambda kv: -len(kv[1])):
        idx.append(f"- {wikilink(area_label(area) + ' Diagrams')} ({len(rels)})")
    idx += ["", "---", f"_{wikilink('index', 'Home')}_"]
    write_text(DIAGRAMS / "Diagram Catalog.md", "\n".join(idx))

    print(f"ingested {len(media_map)} images -> {ATTACH}")
    print(f"  media_map -> {MEDIA_MAP}")
    print(f"  diagram catalog: {len(by_area)} area pages + index")
    return 0


def wikilink_attach(name: str) -> str:
    # Markdown-style link to an attachment (for non-inlined large files).
    return f"_attachments/{name}"


if __name__ == "__main__":
    raise SystemExit(main())
