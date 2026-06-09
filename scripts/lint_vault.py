#!/usr/bin/env python3
"""Phase 7 gate: lint the wiki for dead wikilinks, orphan pages, and missing
frontmatter. Exit non-zero if any hard failure is found.

A page resolves a wikilink if the target matches another page's basename
(Obsidian "shortest" format) or its vault-relative path. Orphans are pages with
zero inbound wikilinks (a couple of intentional roots are whitelisted).
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

LIB = Path(__file__).resolve().parent / "lib"
sys.path.insert(0, str(LIB))
from brain_lib import WIKI_ROOT  # noqa: E402

WIKILINK_RE = re.compile(r"(!?)\[\[([^\]]+)\]\]")
FENCE_RE = re.compile(r"```.*?```", re.S)
INLINE_CODE_RE = re.compile(r"`[^`]*`")
ROOTS = {"index", "Start Here"}  # allowed to have no inbound links


def strip_code(text: str) -> str:
    """Remove fenced and inline code so code literals like np.array([[...]])
    are not mistaken for wikilinks (Obsidian does not link inside code)."""
    text = FENCE_RE.sub("", text)
    text = INLINE_CODE_RE.sub("", text)
    return text


def page_keys(path: Path) -> tuple[str, str]:
    rel = path.relative_to(WIKI_ROOT).as_posix()[:-3]  # strip .md
    return path.stem, rel


def link_target(raw: str) -> str:
    # [[target|alias]] -> target ; strip #heading and ^block
    target = raw.split("|", 1)[0].strip()
    target = target.split("#", 1)[0].split("^", 1)[0].strip()
    return target


def main() -> int:
    pages = sorted(WIKI_ROOT.rglob("*.md"))
    if not pages:
        print("no pages", file=sys.stderr)
        return 1

    by_stem: dict[str, list[str]] = {}
    by_rel: set[str] = set()
    for p in pages:
        stem, rel = page_keys(p)
        by_stem.setdefault(stem, []).append(rel)
        by_rel.add(rel)

    attach_dir = WIKI_ROOT.parent / "_attachments"
    attachments = {p.name for p in attach_dir.iterdir()} if attach_dir.exists() else set()

    dead: list[tuple[str, str]] = []
    dead_embeds: list[tuple[str, str]] = []
    inbound: dict[str, int] = {page_keys(p)[1]: 0 for p in pages}
    no_frontmatter: list[str] = []

    for p in pages:
        _, rel = page_keys(p)
        text = p.read_text(encoding="utf-8")
        if not text.startswith("---"):
            no_frontmatter.append(rel)
        scan = strip_code(text)
        seen_targets = set()
        for m in WIKILINK_RE.finditer(scan):
            is_embed = m.group(1) == "!"
            target = link_target(m.group(2))
            if not target:
                continue
            if is_embed:
                # Embeds point at attachments (images) or, rarely, a page.
                if target in attachments or target in by_stem or target in by_rel:
                    continue
                dead_embeds.append((rel, target))
                continue
            # Page wikilink resolution.
            resolved_rel = None
            if target in by_rel:
                resolved_rel = target
            elif target in by_stem:
                resolved_rel = by_stem[target][0]
            if resolved_rel is None:
                dead.append((rel, target))
            elif resolved_rel != rel and target not in seen_targets:
                inbound[resolved_rel] = inbound.get(resolved_rel, 0) + 1
                seen_targets.add(target)

    orphans = [rel for rel, n in inbound.items()
               if n == 0 and Path(rel).name not in ROOTS]

    print(f"pages: {len(pages)}")
    print(f"dead wikilinks: {len(dead)}")
    print(f"dead embeds (missing attachments): {len(dead_embeds)}")
    print(f"orphan pages: {len(orphans)}")
    print(f"pages missing frontmatter: {len(no_frontmatter)}")

    if dead:
        print("\n-- dead wikilinks (first 30) --")
        for src, tgt in dead[:30]:
            print(f"  [{src}] -> [[{tgt}]]")
    if dead_embeds:
        print("\n-- dead embeds (first 20) --")
        for src, tgt in dead_embeds[:20]:
            print(f"  [{src}] -> ![[{tgt}]]")
    if orphans:
        print("\n-- orphans (first 30) --")
        for o in orphans[:30]:
            print(f"  {o}")
    if no_frontmatter:
        print("\n-- missing frontmatter (first 20) --")
        for o in no_frontmatter[:20]:
            print(f"  {o}")

    hard_fail = bool(dead or dead_embeds or orphans or no_frontmatter)
    print("\n" + ("LINT FAIL" if hard_fail else "LINT CLEAN"))
    return 2 if hard_fail else 0


if __name__ == "__main__":
    raise SystemExit(main())
