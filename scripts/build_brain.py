#!/usr/bin/env python3
"""Phase 5: assemble every aggregate + navigation page and wire the interlinks.

Deterministic. Consumes .raw/extracted/*.json (notebook records) and optional
.raw/concepts/*.json (codex distillations) and emits:
  - concept MOCs            wiki/concepts/<Concept>.md
  - best-practice guides    wiki/best-practices/<Concept> - Best Practices.md  (+ master map)
  - entity pages            wiki/entities/<Entity>.md
  - model pages             wiki/entities/models/<model>.md
  - area indexes            wiki/source/<area>/<Area> Notebooks.md
  - apps + docs catalogs    wiki/apps/, wiki/docs/
  - nav + dashboards        index, overview, hot, log, meta/dashboard, *_index hubs

Run AFTER render_source_pages.py. Re-runnable.
"""

from __future__ import annotations

import collections
import json
import re
import sys
from pathlib import Path

LIB = Path(__file__).resolve().parent / "lib"
sys.path.insert(0, str(LIB))
from brain_lib import (  # noqa: E402
    RAW_ROOT, WIKI_ROOT, area_label, build_maps, frontmatter, humanize,
    linkable_model, load_inventory, load_records, slugify, wikilink, write_text,
)

DATE = "2026-06-09"
VOCAB = json.loads((LIB / "vocab.json").read_text())
ENTITY_DEFS = json.loads((LIB / "entity_defs.json").read_text())
CONCEPTS_DIR = RAW_ROOT / "concepts"
_MEDIA_MAP_PATH = RAW_ROOT / "media_map.json"
MEDIA_MAP = json.loads(_MEDIA_MAP_PATH.read_text()) if _MEDIA_MAP_PATH.exists() else {}
_APP_IMG_HINT = ("architecture", "diagram", "screenshot", "overview", "welcome",
                 "home", "demo", "banner", "result", "flow", "login", "dashboard")
_APP_IMG_CAP = 12


def app_images(app_rel: str) -> list[tuple[str, str]]:
    """Representative images under an app's directory tree, de-duplicated by
    'family' (so 8 numbered loader frames collapse to one) and capped."""
    hits = [(rel, name) for rel, name in MEDIA_MAP.items()
            if rel.startswith(app_rel + "/")]
    families: dict[str, tuple[str, str]] = {}
    for rel, name in hits:
        stem = rel.rsplit("/", 1)[-1].rsplit(".", 1)[0]
        fam = re.sub(r"[-_ ]?\d+$", "", stem).lower()
        key = f"{rel.rsplit('/', 1)[0]}::{fam}"
        if key not in families:
            families[key] = (rel, name)
    uniq = list(families.values())
    uniq.sort(key=lambda rn: (0 if any(h in rn[0].lower() for h in _APP_IMG_HINT) else 1, rn[0]))
    return uniq[:_APP_IMG_CAP]

# Hard invariant: a name cannot be both a concept and an entity, or its
# wikilink target is ambiguous. Lock it so vocab.json can never regress.
_OVERLAP = set(VOCAB["entities"]) & set(VOCAB["concepts"])
assert not _OVERLAP, f"vocab entity/concept name collision: {_OVERLAP}"
ENTITY_VOCAB = set(VOCAB["entities"])

CONCEPTS = WIKI_ROOT / "concepts"
BP = WIKI_ROOT / "best-practices"
ENTITIES = WIKI_ROOT / "entities"
MODELS = ENTITIES / "models"
SOURCE = WIKI_ROOT / "source"
APPS = WIKI_ROOT / "apps"
DOCS = WIKI_ROOT / "docs"


# ---------- small helpers ----------

def nb_bullet(rec: dict) -> str:
    ol = (rec.get("one_liner") or "").strip()
    return f"- {wikilink(rec['slug'], rec['title'])}" + (f" — {ol}" if ol else "")


def group_by_area(recs: list[dict]) -> dict[str, list[dict]]:
    groups: dict[str, list[dict]] = collections.OrderedDict()
    for rec in sorted(recs, key=lambda r: (r["area"], r["rel_path"])):
        groups.setdefault(rec["area"], []).append(rec)
    return groups


def has_diagram_catalog() -> bool:
    return (WIKI_ROOT / "diagrams" / "Diagram Catalog.md").exists()


def load_distill(concept: str) -> dict | None:
    f = CONCEPTS_DIR / f"{slugify(concept)}.json"
    if f.exists():
        try:
            return json.loads(f.read_text())
        except Exception:
            return None
    return None


# ---------- page renderers ----------

def render_concept_moc(concept: str, recs: list[dict], cooccur: dict, d: dict | None) -> str:
    meta = {"type": "concept", "tags": ["concept", "moc"],
            "notebooks": len(recs), "updated": DATE}
    out = [frontmatter(meta), "", f"# {concept}", ""]
    definition = (d.get("definition").strip() if d and d.get("definition")
                  else ENTITY_DEFS.get(concept, {}).get("def", "").strip())
    if definition:
        line = f"> [!abstract] {definition}"
        doc_url = ENTITY_DEFS.get(concept, {}).get("url")
        if doc_url:
            line += f"  ·  [Official docs]({doc_url})"
        out += [line, ""]
    out += [f"_Synthesized across {len(recs)} notebooks. See the source pages under "
            f"**Notebooks** below for line-level grounding._", ""]
    if d and d.get("overview"):
        out += [d["overview"].strip(), ""]
    if d and d.get("canonical_workflow"):
        out += ["## Canonical workflow", ""]
        out += [f"{i}. {step}" for i, step in enumerate(d["canonical_workflow"], 1)]
        out += [""]
    out += ["## Best practices", ""]
    out += [f"See **{wikilink(concept + ' - Best Practices')}** for the full distilled guide.", ""]
    for b in (d.get("best_practices", [])[:6] if d else []):
        out.append(f"- {b}")
    out += [""]
    if d and d.get("key_models_apis"):
        out += ["## Key models & APIs", ""]
        out += ["- " + ", ".join(d["key_models_apis"]), ""]
    out += [f"## Notebooks ({len(recs)})", ""]
    for area, grp in group_by_area(recs).items():
        out.append(f"### {area_label(area)} ({len(grp)})")
        out += [nb_bullet(r) for r in grp]
        out.append("")
    siblings = [c for c, _ in cooccur.get(concept, [])][:8]
    if siblings:
        out += ["## Related concepts", "", "- " + " · ".join(wikilink(s) for s in siblings), ""]
    out += ["---", f"_Part of the [[index|Generative AI Google Brain]] · [[{concept} - Best Practices]]_"]
    return "\n".join(out)


def render_best_practices(concept: str, recs: list[dict], d: dict | None) -> str:
    meta = {"type": "best-practices", "concept": concept,
            "tags": ["best-practices"], "notebooks": len(recs), "updated": DATE}
    out = [frontmatter(meta), "", f"# {concept} — Best Practices", ""]
    out += [f"> [!tip] Distilled from {len(recs)} notebooks tagged {wikilink(concept)} "
            f"in the GoogleCloudPlatform/generative-ai repository. The **From the notebooks** "
            f"section below cites the per-notebook source for grounding.", ""]
    if d and d.get("best_practices"):
        out += ["## Do this", ""]
        out += [f"- {b}" for b in d["best_practices"]]
        out += [""]
    if d and d.get("common_pitfalls"):
        out += ["## Avoid this", ""]
        out += [f"- {p}" for p in d["common_pitfalls"]]
        out += [""]
    # Source-grounded raw best practices, collected per notebook.
    out += ["## From the notebooks", ""]
    any_bp = False
    for rec in sorted(recs, key=lambda r: r["rel_path"]):
        bps = [b for b in rec.get("best_practices", []) if str(b).strip()]
        if not bps:
            continue
        any_bp = True
        out.append(f"**{wikilink(rec['slug'], rec['title'])}**")
        out += [f"- {b}" for b in bps[:5]]
        out.append("")
    if not any_bp:
        out.append("_No per-notebook best practices recorded._")
    out += ["---", f"_Back to {wikilink(concept)} · {wikilink('Best Practices', 'Best Practices Map')}_"]
    return "\n".join(out)


def render_master_bp(present_concepts: list[str], cmap: dict) -> str:
    meta = {"type": "best-practices", "tags": ["best-practices", "moc"], "updated": DATE}
    out = [frontmatter(meta), "", "# Best Practices Map", ""]
    out += ["> [!star] Distilled, source-cited best practices for building Generative AI on "
            "Google Cloud, organized by theme. Each guide aggregates the practices surfaced "
            "across the relevant notebooks.", ""]
    out += ["## Guides by theme", ""]
    for c in present_concepts:
        n = len(cmap[c])
        out.append(f"- {wikilink(c + ' - Best Practices', c)} — {n} notebooks")
    out += ["", "---", f"_Home: {wikilink('index', 'Generative AI Google Brain')}_"]
    return "\n".join(out)


def render_entity(entity: str, recs: list[dict]) -> str:
    info = ENTITY_DEFS.get(entity, {})
    meta = {"type": "entity", "kind": info.get("kind", ""), "tags": ["entity"],
            "official_docs": info.get("url", ""), "used_by": len(recs), "updated": DATE}
    out = [frontmatter(meta), "", f"# {entity}", ""]
    line = f"> [!info] {info.get('def', '').strip()}"
    if info.get("url"):
        line += f"  ·  [Official docs]({info['url']})"
    out += [line, ""]
    concepts = sorted({c for r in recs for c in r.get("concepts", [])},
                      key=lambda c: VOCAB["concepts"].index(c) if c in VOCAB["concepts"] else 99)
    if concepts:
        out += ["## Related concepts", "", "- " + " · ".join(wikilink(c) for c in concepts), ""]
    out += [f"## Used in {len(recs)} notebooks", ""]
    for area, grp in group_by_area(recs).items():
        out.append(f"### {area_label(area)} ({len(grp)})")
        out += [nb_bullet(r) for r in grp]
        out.append("")
    out += ["---", f"_Entity · {wikilink('entities', 'All entities')} · {wikilink('index', 'Home')}_"]
    return "\n".join(out)


def render_model(model: str, recs: list[dict]) -> str:
    meta = {"type": "model", "tags": ["model"], "used_by": len(recs), "updated": DATE}
    out = [frontmatter(meta), "", f"# {model}", ""]
    out += [f"> [!info] Model `{model}` is used in {len(recs)} notebook(s) in this brain.", ""]
    concepts = sorted({c for r in recs for c in r.get("concepts", [])})
    if concepts:
        out += ["**Concepts:** " + " · ".join(wikilink(c) for c in concepts), ""]
    out += ["## Notebooks", ""]
    out += [nb_bullet(r) for r in sorted(recs, key=lambda r: r["rel_path"])]
    out += ["", "---", f"_Model · {wikilink('entities', 'All entities')} · {wikilink('index', 'Home')}_"]
    return "\n".join(out)


def render_area_index(area: str, recs: list[dict]) -> str:
    label = area_label(area)
    meta = {"type": "area-index", "area": area, "tags": ["moc", "area"],
            "notebooks": len(recs), "updated": DATE}
    out = [frontmatter(meta), "", f"# {label} Notebooks", ""]
    out += [f"> [!info] {len(recs)} notebooks from the `{area}/` area of "
            "GoogleCloudPlatform/generative-ai.", ""]
    # Sub-group by 2nd path component.
    subs: dict[str, list[dict]] = collections.OrderedDict()
    for rec in sorted(recs, key=lambda r: r["rel_path"]):
        parts = rec["rel_path"].split("/")
        sub = parts[1] if len(parts) > 2 else "(top level)"
        subs.setdefault(sub, []).append(rec)
    for sub, grp in subs.items():
        out.append(f"## {humanize(sub)} ({len(grp)})")
        out += [nb_bullet(r) for r in grp]
        out.append("")
    out += ["---", f"_Area index · {wikilink('overview', 'Overview')} · {wikilink('index', 'Home')}_"]
    return "\n".join(out)


def render_apps(inv: dict) -> None:
    apps = inv["apps"]
    by_area: dict[str, list] = collections.OrderedDict()
    for app in sorted(apps, key=lambda a: a["rel_path"]):
        by_area.setdefault(app["area"], []).append(app)
    # index
    out = [frontmatter({"type": "moc", "tags": ["apps", "moc"], "count": len(apps), "updated": DATE}),
           "", "# Sample Apps", "",
           f"> [!info] {len(apps)} deployable sample applications in the repository.", ""]
    for area, grp in by_area.items():
        out.append(f"## {area_label(area)} ({len(grp)})")
        for app in grp:
            out.append(f"- {wikilink('app-' + app['slug'], app['title'])} "
                       f"— `{app['rel_path']}`")
        out.append("")
    out += ["---", f"_{wikilink('index', 'Home')}_"]
    write_text(APPS / "Sample Apps.md", "\n".join(out))
    # per-app pages
    for app in apps:
        stack = ", ".join(sorted(set(app.get("manifests", [])))) or "n/a"
        page = [frontmatter({"type": "app", "area": app["area"], "tags": ["app", app["area"]],
                             "repo_path": app["rel_path"], "stack": app.get("manifests", []),
                             "updated": DATE}),
                "", f"# {app['title']}", "",
                f"> [!info] Sample app · `{app['rel_path']}` · [Open on GitHub]({app['url']})", "",
                "## Stack", f"- Manifests: {stack}", ""]
        imgs = app_images(app["rel_path"])
        if imgs:
            page += ["## Screenshots & assets", ""]
            for rel, name in imgs:
                page.append(f"![[{name}]]")
                page.append(f"*{rel.rsplit('/', 1)[-1]}*")
                page.append("")
        page += ["## Area", f"- {wikilink(area_label(app['area']) + ' Notebooks')}", "",
                 "---", f"_{wikilink('Sample Apps')} · {wikilink('index', 'Home')}_"]
        write_text(APPS / f"app-{app['slug']}.md", "\n".join(page))


def render_docs(inv: dict) -> None:
    docs = inv["docs"]
    by_area: dict[str, list] = collections.OrderedDict()
    for doc in sorted(docs, key=lambda d: d["rel_path"]):
        by_area.setdefault(doc["area"], []).append(doc)
    out = [frontmatter({"type": "moc", "tags": ["docs", "moc"], "count": len(docs), "updated": DATE}),
           "", "# Repository Docs", "",
           f"> [!info] {len(docs)} markdown documents from the repository, linked to source.", ""]
    for area, grp in by_area.items():
        out.append(f"## {area_label(area) if area != '(root)' else 'Root'} ({len(grp)})")
        for doc in grp:
            # Link the ingested in-vault page (created by ingest_docs.py).
            out.append(f"- {wikilink(doc['slug'], doc['title'])} — `{doc['rel_path']}`")
        out.append("")
    out += ["---", f"_{wikilink('index', 'Home')}_"]
    write_text(DOCS / "Repository Docs.md", "\n".join(out))


def render_index(records, maps, present_concepts, model_pages) -> str:
    inv = load_inventory()
    meta = {"type": "moc", "tags": ["moc", "index"], "updated": DATE}
    out = [frontmatter(meta), "", "![[banner.png]]", "",
           "# Generative AI Google Brain", "",
           "> [!abstract] A fully interlinked knowledge base built from "
           "[GoogleCloudPlatform/generative-ai](https://github.com/GoogleCloudPlatform/generative-ai), "
           f"Google Cloud's official Generative AI sample repository (snapshot {DATE}).", "",
           "## At a glance", "",
           f"- **{len(records)}** notebooks · **{len(present_concepts)}** concept maps · "
           f"**{len([e for e in maps['entities']])}** entities · **{len(model_pages)}** models",
           f"- **{inv['counts']['apps']}** sample apps · **{inv['counts']['docs']}** docs · "
           f"**{inv['counts']['svg'] + inv['counts']['png']}** diagrams", "",
           "## Start here", "",
           f"- {wikilink('meta/Start Here', 'Start Here')} — orientation",
           f"- {wikilink('overview', 'Overview')} — how this brain is organized",
           f"- {wikilink('Best Practices', 'Best Practices Map')} — distilled guidance",
           f"- {wikilink('hot', 'Hot cache')} — the most useful entry points",
           f"- {wikilink('dashboard', 'Dashboard')} — tables by area, model, API", "",
           "## Concept maps", ""]
    for c in present_concepts:
        out.append(f"- {wikilink(c)} ({len(maps['concepts'][c])})")
    out += ["", "## Areas", ""]
    for area, recs in sorted(maps["areas"].items(), key=lambda kv: -len(kv[1])):
        out.append(f"- {wikilink(area_label(area) + ' Notebooks')} ({len(recs)})")
    out += ["", "## More", ""]
    if has_diagram_catalog():
        out.append(f"- {wikilink('Diagram Catalog')} — "
                   f"{inv['counts']['svg'] + inv['counts']['png']} diagrams")
    out += [f"- {wikilink('Sample Apps')}",
            f"- {wikilink('Repository Docs')}",
            f"- {wikilink('entities', 'Entities index')}",
            f"- {wikilink('concepts', 'Concepts index')}",
            f"- {wikilink('log', 'Ingestion log')}", ""]
    return "\n".join(out)


def render_overview(present_concepts, maps) -> str:
    meta = {"type": "moc", "tags": ["moc"], "updated": DATE}
    out = [frontmatter(meta), "", "# Overview", "",
           "This brain compiles Google Cloud's Generative AI sample repository into four "
           "interlinked grammars. Use the graph view to see them connect.", "",
           "## 1. Concepts", "Thematic Maps of Content. Start here to learn an area.", ""]
    out += [f"- {wikilink(c)}" for c in present_concepts]
    out += ["", "## 2. Source pages",
            "One page per notebook, mirroring the repo tree, with distilled code patterns, "
            "models/APIs, gotchas, and best practices. Browse by area:", ""]
    for area in sorted(maps["areas"], key=lambda a: -len(maps["areas"][a])):
        out.append(f"- {wikilink(area_label(area) + ' Notebooks')} ({len(maps['areas'][area])})")
    out += ["", "## 3. Entities",
            "Models, APIs, and SDKs — each links to every notebook that uses it. "
            f"See {wikilink('entities', 'the entities index')}.", "",
            "## 4. Best practices",
            f"Distilled, source-cited guidance per theme. See {wikilink('Best Practices', 'the map')}.", "",
            "## Plus"]
    if has_diagram_catalog():
        out.append(f"- {wikilink('Diagram Catalog')} — architecture diagrams & screenshots, embedded in pages")
    out += [f"- {wikilink('Repository Docs')} — the repo's markdown docs, readable in-vault",
            f"- {wikilink('Sample Apps')} — deployable sample applications", "",
            "---", f"_{wikilink('index', 'Home')}_"]
    return "\n".join(out)


def render_hot(maps, present_concepts) -> str:
    meta = {"type": "moc", "tags": ["hot"], "updated": DATE}
    top_concepts = sorted(present_concepts, key=lambda c: -len(maps["concepts"][c]))[:8]
    top_models = sorted(maps["models"].items(), key=lambda kv: -len(kv[1]))[:10]
    out = [frontmatter(meta), "", "# Hot cache", "",
           "> [!flame] The highest-traffic entry points in this brain.", "",
           "## Most-covered concepts", ""]
    out += [f"- {wikilink(c)} ({len(maps['concepts'][c])})" for c in top_concepts]
    out += ["", "## Most-used models", ""]
    for m, recs in top_models:
        out.append(f"- {wikilink(m) if linkable_model(m) else m} ({len(recs)})")
    out += ["", "## Key guides", "",
            f"- {wikilink('Best Practices', 'Best Practices Map')}",
            f"- {wikilink('Getting Started')}",
            f"- {wikilink('Agents & ADK')}",
            f"- {wikilink('RAG & Grounding')}",
            f"- {wikilink('Evaluation')}", "",
            "---", f"_{wikilink('index', 'Home')}_"]
    return "\n".join(out)


def render_dashboard(maps, present_concepts, model_pages) -> str:
    meta = {"type": "dashboard", "tags": ["dashboard"], "updated": DATE}
    out = [frontmatter(meta), "", "# Dashboard", "",
           "> [!info] Static tables (work without plugins). Dataview blocks below activate "
           "if the Dataview community plugin is installed.", "",
           "## Notebooks by concept", "", "| Concept | Notebooks |", "| --- | --- |"]
    for c in present_concepts:
        out.append(f"| {wikilink(c)} | {len(maps['concepts'][c])} |")
    out += ["", "## Notebooks by area", "", "| Area | Notebooks |", "| --- | --- |"]
    for area, recs in sorted(maps["areas"].items(), key=lambda kv: -len(kv[1])):
        out.append(f"| {wikilink(area_label(area) + ' Notebooks')} | {len(recs)} |")
    out += ["", "## Top models", "", "| Model | Notebooks |", "| --- | --- |"]
    for m, recs in sorted(maps["models"].items(), key=lambda kv: -len(kv[1]))[:25]:
        cell = wikilink(m) if (m in model_pages) else f"`{m}`"
        out.append(f"| {cell} | {len(recs)} |")
    out += ["", "## Entities", "", "| Entity | Notebooks |", "| --- | --- |"]
    for e, recs in sorted(maps["entities"].items(), key=lambda kv: -len(kv[1])):
        out.append(f"| {wikilink(e)} | {len(recs)} |")
    out += ["", "## Dataview (optional)", "",
            "```dataview", "TABLE area, difficulty, length(file.outlinks) AS links",
            'FROM "wiki/source"', "SORT area ASC", "```", "",
            "---", f"_{wikilink('index', 'Home')}_"]
    return "\n".join(out)


def render_log(records) -> str:
    meta = {"type": "log", "tags": ["log"], "updated": DATE}
    by_area = collections.Counter(r["area"] for r in records)
    out = [frontmatter(meta), "", "# Ingestion log", "",
           f"## {DATE} — initial build", "",
           f"- Cloned `GoogleCloudPlatform/generative-ai` snapshot into `.raw/`.",
           f"- Synthesized {len(records)} notebooks via codex (gpt-5.5 / xhigh).",
           "- Areas: " + ", ".join(f"{area_label(a)} {n}" for a, n in by_area.most_common()), ""]
    return "\n".join(out)


def render_hub(title: str, kind: str, items: list[str]) -> str:
    meta = {"type": "moc", "tags": ["moc", kind], "updated": DATE}
    out = [frontmatter(meta), "", f"# {title}", ""]
    out += items
    out += ["", "---", f"_{wikilink('index', 'Home')}_"]
    return "\n".join(out)


# ---------- orchestration ----------

def main() -> int:
    records = load_records()
    if not records:
        print("no records — run synthesis + render first", file=sys.stderr)
        return 1
    maps = build_maps(records)
    # Keep only canonical entities (drops any that collide with concept names
    # or are stale from an earlier vocab).
    maps["entities"] = {e: recs for e, recs in maps["entities"].items()
                        if e in ENTITY_VOCAB}
    inv = load_inventory()

    present_concepts = [c for c in VOCAB["concepts"] if maps["concepts"].get(c)]

    # Concept co-occurrence for "related concepts".
    cooccur: dict[str, collections.Counter] = {c: collections.Counter() for c in present_concepts}
    for rec in records:
        cs = [c for c in rec.get("concepts", []) if c in cooccur]
        for a in cs:
            for b in cs:
                if a != b:
                    cooccur[a][b] += 1
    cooccur_sorted = {c: cnt.most_common() for c, cnt in cooccur.items()}

    # Concepts + best-practices.
    for c in present_concepts:
        recs = maps["concepts"][c]
        d = load_distill(c)
        write_text(CONCEPTS / f"{c}.md", render_concept_moc(c, recs, cooccur_sorted, d))
        write_text(BP / f"{c} - Best Practices.md", render_best_practices(c, recs, d))
    write_text(BP / "Best Practices.md", render_master_bp(present_concepts, maps["concepts"]))

    # Entities.
    for e, recs in maps["entities"].items():
        write_text(ENTITIES / f"{e}.md", render_entity(e, recs))

    # Models (linkable only).
    model_pages = set()
    for m, recs in maps["models"].items():
        if linkable_model(m):
            write_text(MODELS / f"{m}.md", render_model(m, recs))
            model_pages.add(m)

    # Area indexes.
    for area, recs in maps["areas"].items():
        write_text(SOURCE / area / f"{area_label(area)} Notebooks.md",
                   render_area_index(area, recs))

    # Apps + docs.
    render_apps(inv)
    render_docs(inv)

    # Nav + dashboards.
    write_text(WIKI_ROOT / "index.md", render_index(records, maps, present_concepts, model_pages))
    write_text(WIKI_ROOT / "overview.md", render_overview(present_concepts, maps))
    write_text(WIKI_ROOT / "hot.md", render_hot(maps, present_concepts))
    write_text(WIKI_ROOT / "log.md", render_log(records))
    write_text(WIKI_ROOT / "meta" / "dashboard.md", render_dashboard(maps, present_concepts, model_pages))

    # Hub indexes.
    write_text(CONCEPTS / "concepts.md", render_hub(
        "Concepts Index", "concepts",
        [f"- {wikilink(c)} ({len(maps['concepts'][c])})" for c in present_concepts]))
    ent_items = [f"- {wikilink(e)} ({len(maps['entities'][e])}) — {ENTITY_DEFS.get(e, {}).get('kind', '')}"
                 for e in sorted(maps["entities"], key=lambda e: -len(maps["entities"][e]))]
    if model_pages:
        ent_items += ["", "## Models", ""]
        ent_items += [f"- {wikilink(m)} ({len(maps['models'][m])})"
                      for m in sorted(model_pages, key=lambda m: -len(maps["models"][m]))]
    write_text(ENTITIES / "entities.md", render_hub("Entities Index", "entities", ent_items))

    n_pages = sum(1 for _ in WIKI_ROOT.rglob("*.md"))
    print(f"build_brain complete:")
    print(f"  concepts={len(present_concepts)} entities={len(maps['entities'])} "
          f"models={len(model_pages)} areas={len(maps['areas'])}")
    print(f"  total wiki pages: {n_pages}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
