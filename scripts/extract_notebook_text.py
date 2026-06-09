#!/usr/bin/env python3
"""Convert every notebook to a lean text representation under .raw/text/.

Strips cell outputs and base64 image blobs, fences code, and caps oversized
cells so each notebook becomes compact, model-friendly text. This is what the
codex synthesis jobs read instead of the raw multi-MB .ipynb JSON.
"""

from __future__ import annotations

import sys
from pathlib import Path

import nbformat

sys.path.insert(0, str(Path(__file__).resolve().parent / "lib"))
from brain_lib import RAW_ROOT, REPO_ROOT, load_inventory  # noqa: E402

TEXT_DIR = RAW_ROOT / "text"
MAX_CODE_LINES = 120
MAX_MD_LINES = 80
MAX_TOTAL_CHARS = 42000


def cap_lines(text: str, max_lines: int) -> str:
    lines = text.splitlines()
    if len(lines) <= max_lines:
        return text
    head = lines[: max_lines - 12]
    tail = lines[-10:]
    return "\n".join(head + [f"# … ({len(lines) - max_lines + 2} lines elided) …"] + tail)


def notebook_to_text(path: Path, title: str) -> str:
    nb = nbformat.read(path, as_version=4)
    out = [f"# {title}", ""]
    for cell in nb.cells:
        src = (cell.source or "").rstrip()
        if not src:
            continue
        if cell.cell_type == "markdown":
            out.append(cap_lines(src, MAX_MD_LINES))
            out.append("")
        elif cell.cell_type == "code":
            out.append("```python")
            out.append(cap_lines(src, MAX_CODE_LINES))
            out.append("```")
            out.append("")
    text = "\n".join(out)
    if len(text) > MAX_TOTAL_CHARS:
        text = text[:MAX_TOTAL_CHARS] + "\n\n# … (notebook truncated for length) …\n"
    return text


def main() -> int:
    inv = load_inventory()
    TEXT_DIR.mkdir(parents=True, exist_ok=True)
    written = 0
    for nb in inv["notebooks"]:
        src = REPO_ROOT / nb["rel_path"]
        if not src.exists():
            continue
        try:
            text = notebook_to_text(src, nb["title"])
        except Exception as exc:
            text = f"# {nb['title']}\n\n(could not parse notebook: {exc})\n"
        (TEXT_DIR / f"{nb['slug']}.txt").write_text(text, encoding="utf-8")
        written += 1
    print(f"lean text -> {TEXT_DIR}  ({written} notebooks)")
    # Size sanity
    sizes = sorted((p.stat().st_size for p in TEXT_DIR.glob("*.txt")))
    if sizes:
        import statistics
        print(f"  chars: min={sizes[0]} median={int(statistics.median(sizes))} max={sizes[-1]}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
