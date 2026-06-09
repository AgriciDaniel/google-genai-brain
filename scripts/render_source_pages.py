#!/usr/bin/env python3
"""Phase 3: turn each .raw/extracted/<slug>.json into a wiki source page.

Pure deterministic rendering — no model. One page per notebook under
wiki/source/<area>/<subpath>/<slug>.md, with frontmatter, distilled code
patterns, and a Related block that wikilinks up to concept MOCs and entities.
Page basenames are slugs (globally unique) so every wikilink resolves.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

LIB = Path(__file__).resolve().parent / "lib"
sys.path.insert(0, str(LIB))
from brain_lib import (  # noqa: E402
    EXTRACTED_DIR, WIKI_ROOT, area_label, frontmatter, linkable_model,
    wikilink, write_text,
)

INGESTED = "2026-06-09"
SOURCE_ROOT = WIKI_ROOT / "source"

_VOCAB = json.loads((LIB / "vocab.json").read_text())
# Entities and concepts must be disjoint namespaces (shared basename = ambiguous
# wikilink). Drop any entity that collides with a concept name.
ENTITY_VOCAB = set(_VOCAB["entities"]) - set(_VOCAB["concepts"])
CONCEPT_VOCAB = set(_VOCAB["concepts"])


def clean_entities(rec: dict) -> list[str]:
    return [e for e in rec.get("entities", []) if e in ENTITY_VOCAB]


def clean_concepts(rec: dict) -> list[str]:
    return [c for c in rec.get("concepts", []) if c in CONCEPT_VOCAB]


def source_dir(rec: dict) -> Path:
    parts = rec["rel_path"].split("/")
    area = parts[0]
    sub = parts[1] if len(parts) > 2 else ""
    d = SOURCE_ROOT / area
    if sub:
        d = d / sub
    return d


def render(rec: dict) -> str:
    title = rec["title"]
    concepts = clean_concepts(rec)
    entities = clean_entities(rec)
    meta = {
        "type": "source",
        "area": rec["area"],
        "repo_path": rec["rel_path"],
        "notebook_url": rec["url"],
        "models": rec.get("models", []),
        "apis": rec.get("apis", []),
        "sdks": rec.get("sdks", []),
        "concepts": concepts,
        "entities": entities,
        "difficulty": rec.get("difficulty", ""),
        "domain": rec.get("domain", ""),
        "tags": ["source", rec["area"]] + [s for s in [rec.get("difficulty")] if s],
        "ingested": INGESTED,
        "source_sha1": rec["source_sha1"],
    }
    out = [frontmatter(meta), "", f"# {title}", ""]
    out.append("> [!info] Source notebook")
    out.append(f"> Repo path: `{rec['rel_path']}`  ·  [Open on GitHub]({rec['url']})")
    if rec.get("difficulty"):
        out[-1] += f"  ·  **{rec['difficulty']}**"
    out.append("")
    if rec.get("one_liner"):
        out.append(f"**{rec['one_liner'].strip()}**")
        out.append("")

    out.append("## Summary")
    out.append(rec.get("summary", "").strip() or "_No summary extracted._")
    out.append("")

    patterns = rec.get("key_code_patterns", [])
    if patterns:
        out.append("## Key code patterns")
        out.append("")
        for p in patterns:
            if not isinstance(p, dict):
                continue
            label = (p.get("label") or "Pattern").strip()
            out.append(f"### {label}")
            snippet = (p.get("snippet") or "").rstrip()
            if snippet:
                out.append("```python")
                out.append(snippet)
                out.append("```")
            note = (p.get("note") or "").strip()
            if note:
                out.append(f"> {note}")
            out.append("")

    models = rec.get("models", [])
    apis = rec.get("apis", [])
    sdks = rec.get("sdks", [])
    if models or apis or sdks:
        out.append("## Models & APIs used")
        if models:
            rendered_models = [
                wikilink(m) if linkable_model(m) else f"`{m}`" for m in models
            ]
            out.append("- **Models:** " + ", ".join(rendered_models))
        if apis:
            out.append("- **APIs / services:** " + ", ".join(apis))
        if sdks:
            out.append("- **SDKs / libraries:** " + ", ".join(f"`{s}`" for s in sdks))
        out.append("")

    if rec.get("when_to_use"):
        out.append("## When to use this")
        out.append(rec["when_to_use"].strip())
        out.append("")

    gotchas = [g for g in rec.get("gotchas", []) if str(g).strip()]
    if gotchas:
        out.append("## Gotchas & caveats")
        for g in gotchas:
            out.append(f"- {str(g).strip()}")
        out.append("")

    bps = [b for b in rec.get("best_practices", []) if str(b).strip()]
    if bps:
        out.append("## Best practices")
        for b in bps:
            out.append(f"- {str(b).strip()}")
        out.append("")

    # Related: concept MOCs, entities, area index.
    out.append("## Related")
    if concepts:
        out.append("- **Concepts:** " + " · ".join(wikilink(c) for c in concepts))
    if entities:
        out.append("- **Entities:** " + " · ".join(wikilink(e) for e in entities))
    out.append(f"- **Area:** {wikilink(area_label(rec['area']) + ' Notebooks')}")
    if concepts:
        out.append("- **Best practices:** "
                   + " · ".join(wikilink(f"{c} - Best Practices") for c in concepts))
    out.append("")
    return "\n".join(out)


def main() -> int:
    files = sorted(EXTRACTED_DIR.glob("*.json"))
    if not files:
        print("no extracted JSON yet", file=sys.stderr)
        return 1
    n = 0
    for jf in files:
        try:
            rec = json.loads(jf.read_text())
        except Exception:
            continue
        if "rel_path" not in rec:
            continue
        page = render(rec)
        dest = source_dir(rec) / f"{rec['slug']}.md"
        write_text(dest, page)
        n += 1
    print(f"rendered {n} source pages under {SOURCE_ROOT}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
