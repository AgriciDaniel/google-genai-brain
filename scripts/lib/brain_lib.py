"""Shared helpers for the Generative AI Google Brain pipeline.

Stdlib-only. Every other script imports from here so slug rules, frontmatter
formatting, and wikilink construction stay consistent across the whole vault.
"""

from __future__ import annotations

import hashlib
import json
import os
import re
from pathlib import Path

# Repo lives immutably under .raw/; everything derived is regenerated.
VAULT_ROOT = Path(__file__).resolve().parents[2]
RAW_ROOT = VAULT_ROOT / ".raw"
REPO_ROOT = RAW_ROOT / "generative-ai"

# Output/input paths are env-overridable so the same render/assemble scripts can
# target a demo subset (BRAIN_EXTRACTED / BRAIN_WIKI / BRAIN_INVENTORY).
EXTRACTED_DIR = Path(os.environ.get("BRAIN_EXTRACTED", RAW_ROOT / "extracted"))
INVENTORY_PATH = Path(os.environ.get("BRAIN_INVENTORY", RAW_ROOT / "inventory.json"))
WIKI_ROOT = Path(os.environ.get("BRAIN_WIKI", VAULT_ROOT / "wiki"))

REPO_HTTP = "https://github.com/GoogleCloudPlatform/generative-ai/blob/main"

# Human-readable names for the repo's top-level content areas.
AREA_LABELS = {
    "gemini": "Gemini",
    "agents": "Agents & ADK",
    "search": "Vertex AI Search",
    "embeddings": "Embeddings & Vector Search",
    "vision": "Vision",
    "audio": "Audio",
    "open-models": "Open Models",
    "partner-models": "Partner Models",
    "rag-grounding": "RAG & Grounding",
    "translation": "Translation",
    "tools": "Tools",
    "sdk": "SDK",
    "workshops": "Workshops",
    "setup-env": "Setup & Environment",
    "scripts": "Repo Scripts",
}

_SLUG_RE = re.compile(r"[^a-z0-9]+")
_WS_RE = re.compile(r"\s+")


def slugify(text: str) -> str:
    """Lowercase kebab slug safe for filenames and anchors."""
    text = text.strip().lower()
    text = _SLUG_RE.sub("-", text)
    return text.strip("-") or "untitled"


def humanize(name: str) -> str:
    """Turn a file/dir stem into a readable title."""
    name = name.replace("_", " ").replace("-", " ").strip()
    name = _WS_RE.sub(" ", name)
    # Title-case but keep common acronyms upper.
    out = []
    for word in name.split(" "):
        if word.lower() in {"ai", "api", "sdk", "rag", "llm", "url", "gcp", "ui", "id"}:
            out.append(word.upper())
        elif word.lower() in {"genai", "vertexai"}:
            out.append(word)
        else:
            out.append(word[:1].upper() + word[1:])
    return " ".join(out) or name


def area_label(area: str) -> str:
    return AREA_LABELS.get(area, humanize(area))


def file_sha1(path: Path) -> str:
    h = hashlib.sha1()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def text_sha1(text: str) -> str:
    return hashlib.sha1(text.encode("utf-8")).hexdigest()


def repo_url(rel_path: str) -> str:
    return f"{REPO_HTTP}/{rel_path}"


_MODEL_RE = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._-]{1,60}$")


def linkable_model(model: str) -> bool:
    """True if a model id is clean enough to be its own page / wikilink target."""
    m = (model or "").strip()
    return bool(_MODEL_RE.match(m))


def _safe_alias(alias: str) -> str:
    """Aliases can come from notebook titles; strip characters that would break
    the [[target|alias]] syntax (brackets, pipe)."""
    return alias.replace("[", "").replace("]", "").replace("|", " ").strip()


def wikilink(target: str, alias: str | None = None) -> str:
    """Build an Obsidian wikilink. `target` is a page name without extension."""
    if alias:
        alias = _safe_alias(alias)
        if alias and alias != target:
            return f"[[{target}|{alias}]]"
    return f"[[{target}]]"


def yaml_scalar(value) -> str:
    """Minimal YAML scalar emitter (avoids a pyyaml dep for writing)."""
    if value is None:
        return '""'
    if isinstance(value, bool):
        return "true" if value else "false"
    if isinstance(value, (int, float)):
        return str(value)
    s = str(value)
    if s == "":
        return '""'
    if re.search(r'[:#\[\]{}",&*!|>%@`]', s) or s != s.strip() or s.lower() in {"null", "true", "false", "yes", "no"}:
        return '"' + s.replace('"', '\\"') + '"'
    return s


def frontmatter(meta: dict) -> str:
    """Serialize a frontmatter dict to a YAML block. Lists become block lists."""
    lines = ["---"]
    for key, val in meta.items():
        if isinstance(val, (list, tuple)):
            if not val:
                lines.append(f"{key}: []")
            else:
                lines.append(f"{key}:")
                for item in val:
                    lines.append(f"  - {yaml_scalar(item)}")
        else:
            lines.append(f"{key}: {yaml_scalar(val)}")
    lines.append("---")
    return "\n".join(lines)


def load_inventory() -> dict:
    return json.loads(INVENTORY_PATH.read_text(encoding="utf-8"))


# Root-level scaffolding files that are not real content.
EXCLUDE_REL = {"notebook_template.ipynb"}


def load_records() -> list[dict]:
    """All valid extracted notebook records, sorted by repo path. Excludes
    repo scaffolding templates that aren't real content."""
    records = []
    for jf in sorted(EXTRACTED_DIR.glob("*.json")):
        try:
            rec = json.loads(jf.read_text(encoding="utf-8"))
        except Exception:
            continue
        rel = rec.get("rel_path")
        if rel and rel not in EXCLUDE_REL:
            records.append(rec)
    records.sort(key=lambda r: r["rel_path"])
    return records


def build_maps(records: list[dict]) -> dict:
    """Invert records into concept->recs, entity->recs, area->recs maps."""
    concepts: dict[str, list] = {}
    entities: dict[str, list] = {}
    areas: dict[str, list] = {}
    models: dict[str, list] = {}
    for rec in records:
        for c in rec.get("concepts", []):
            concepts.setdefault(c, []).append(rec)
        for e in rec.get("entities", []):
            entities.setdefault(e, []).append(rec)
        for m in rec.get("models", []):
            models.setdefault(m, []).append(rec)
        areas.setdefault(rec["area"], []).append(rec)
    return {"concepts": concepts, "entities": entities,
            "areas": areas, "models": models}


def write_text(path: Path, content: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    if not content.endswith("\n"):
        content += "\n"
    path.write_text(content, encoding="utf-8")
