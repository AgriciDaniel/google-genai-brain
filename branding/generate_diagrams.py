#!/usr/bin/env python3
"""Generate the brand SVG diagrams for the README.

Brand palette (brand-tokens.json): canvas #F5F4ED, ink #191919, brand #D97757,
muted #73726C, border #E8E6DC, green #4F7B52, blue #4287C1, amber #E0A458.
OS-window chrome (title bar + traffic lights). JetBrains Mono labels, Inter body.
Outputs to assets/diagrams/. Small, deterministic, dependency-free.
"""

from __future__ import annotations

from pathlib import Path

OUT = Path(__file__).resolve().parents[1] / "assets" / "diagrams"
BG, INK, BRAND, MUTED, BORDER = "#F5F4ED", "#191919", "#D97757", "#73726C", "#E8E6DC"
CARD, GREEN, BLUE, AMBER, SLATE = "#FFFFFF", "#4F7B52", "#4287C1", "#E0A458", "#262624"
MONO = "'JetBrains Mono','SF Mono',ui-monospace,monospace"
SANS = "Inter,-apple-system,'Segoe UI',sans-serif"


def frame(w: int, h: int, title: str, body: str) -> str:
    """OS-window-framed canvas."""
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img">
  <rect width="{w}" height="{h}" rx="14" fill="{BG}"/>
  <rect x="0.5" y="0.5" width="{w-1}" height="{h-1}" rx="13.5" fill="none" stroke="{BORDER}"/>
  <rect width="{w}" height="38" rx="14" fill="{CARD}"/>
  <rect y="24" width="{w}" height="14" fill="{CARD}"/>
  <line x1="0" y1="38" x2="{w}" y2="38" stroke="{BORDER}"/>
  <circle cx="22" cy="19" r="5.5" fill="#E05A3A"/><circle cx="42" cy="19" r="5.5" fill="{AMBER}"/><circle cx="62" cy="19" r="5.5" fill="{GREEN}"/>
  <text x="{w//2}" y="23" text-anchor="middle" font-family="{MONO}" font-size="12" fill="{MUTED}">{title}</text>
  {body}
</svg>'''


def box(x, y, w, h, label, sub, fill, txt="#FFFFFF", subtxt=None, rx=10):
    subtxt = subtxt or txt
    s = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}"/>'
    s += f'<text x="{x+w//2}" y="{y+h//2 - (4 if sub else -4)}" text-anchor="middle" font-family="{SANS}" font-size="14" font-weight="600" fill="{txt}">{label}</text>'
    if sub:
        s += f'<text x="{x+w//2}" y="{y+h//2+14}" text-anchor="middle" font-family="{MONO}" font-size="10.5" fill="{subtxt}" opacity="0.85">{sub}</text>'
    return s


def arrow(x1, y1, x2, y2, color=MUTED):
    return (f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{color}" stroke-width="2" marker-end="url(#a)"/>')


DEFS = f'<defs><marker id="a" markerWidth="9" markerHeight="9" refX="7" refY="4.5" orient="auto"><path d="M0,0 L9,4.5 L0,9 z" fill="{MUTED}"/></marker></defs>'


def architecture() -> str:
    w, h = 880, 440
    cx, cy = w // 2, 250
    b = [DEFS]
    # hub
    b.append(f'<circle cx="{cx}" cy="{cy}" r="58" fill="{SLATE}"/>')
    b.append(f'<text x="{cx}" y="{cy-6}" text-anchor="middle" font-family="{SANS}" font-size="13" font-weight="700" fill="{BG}">686 pages</text>')
    b.append(f'<text x="{cx}" y="{cy+12}" text-anchor="middle" font-family="{MONO}" font-size="10" fill="{BRAND}">one vault</text>')
    nodes = [
        (cx - 300, 110, "Concepts", "20 MOCs", BLUE),
        (cx + 130, 110, "Best Practices", "20 guides", AMBER),
        (cx - 300, 320, "Source pages", "317 notebooks", BRAND),
        (cx + 130, 320, "Entities + Models", "22 + 67", GREEN),
    ]
    for x, y, label, sub, fill in nodes:
        b.append(arrow(x + 85, y + 27, cx + (-55 if x < cx else 55), cy + (-35 if y < cy else 35)))
        b.append(box(x, y, 170, 54, label, sub, fill))
    b.append(f'<text x="{cx}" y="410" text-anchor="middle" font-family="{SANS}" font-size="12.5" fill="{MUTED}">Concept maps and entities link into per-notebook source pages. No orphans, no dead links.</text>')
    return frame(w, h, "architecture - four interlinked grammars", "\n".join(b))


def pipeline() -> str:
    w, h = 980, 300
    b = [DEFS]
    y = 120
    steps = [
        ("Clone", "repo -> .raw", SLATE),
        ("Inventory", "318 notebooks", SLATE),
        ("Synthesize", "codex gpt-5.5", BRAND),
        ("Render +\nDistill", "pages + MOCs", BRAND),
        ("Assemble", "686 pages", SLATE),
        ("Lint", "0 dead / orphan", GREEN),
        ("Verify", "95/100", GREEN),
    ]
    bw, gap = 116, 16
    x = 30
    for i, (label, sub, fill) in enumerate(steps):
        lines = label.split("\n")
        b.append(f'<rect x="{x}" y="{y}" width="{bw}" height="58" rx="10" fill="{fill}"/>')
        ly = y + (24 if len(lines) > 1 else 28)
        for ln in lines:
            b.append(f'<text x="{x+bw//2}" y="{ly}" text-anchor="middle" font-family="{SANS}" font-size="13" font-weight="600" fill="#FFFFFF">{ln}</text>')
            ly += 15
        b.append(f'<text x="{x+bw//2}" y="{y+50}" text-anchor="middle" font-family="{MONO}" font-size="9" fill="#FFFFFF" opacity="0.85">{sub}</text>')
        if i < len(steps) - 1:
            b.append(arrow(x + bw, y + 29, x + bw + gap, y + 29))
        x += bw + gap
    b.append(f'<rect x="30" y="210" width="14" height="14" rx="3" fill="{BRAND}"/><text x="50" y="221" font-family="{MONO}" font-size="11" fill="{MUTED}">codex (judgment)</text>')
    b.append(f'<rect x="210" y="210" width="14" height="14" rx="3" fill="{SLATE}"/><text x="230" y="221" font-family="{MONO}" font-size="11" fill="{MUTED}">deterministic Python (structure)</text>')
    b.append(f'<rect x="520" y="210" width="14" height="14" rx="3" fill="{GREEN}"/><text x="540" y="221" font-family="{MONO}" font-size="11" fill="{MUTED}">Claude Workflow (verify)</text>')
    return frame(w, h, "pipeline - build the brain", "\n".join(b))


def coverage() -> str:
    w, h = 880, 250
    b = [DEFS]
    stats = [
        ("317", "source pages", BRAND), ("20", "concept maps", BLUE),
        ("20", "best-practice guides", AMBER), ("89", "entities + models", GREEN),
        ("137", "doc pages", SLATE), ("494", "images", MUTED),
    ]
    cw, gap = 128, 12
    x = (w - (cw * len(stats) + gap * (len(stats) - 1))) // 2
    y = 80
    for num, label, fill in stats:
        b.append(f'<rect x="{x}" y="{y}" width="{cw}" height="96" rx="12" fill="{CARD}" stroke="{BORDER}"/>')
        b.append(f'<rect x="{x}" y="{y}" width="6" height="96" rx="3" fill="{fill}"/>')
        b.append(f'<text x="{x+cw//2+3}" y="{y+46}" text-anchor="middle" font-family="{SANS}" font-size="30" font-weight="800" fill="{INK}">{num}</text>')
        b.append(f'<text x="{x+cw//2+3}" y="{y+72}" text-anchor="middle" font-family="{MONO}" font-size="10.5" fill="{MUTED}">{label}</text>')
        x += cw + gap
    b.append(f'<text x="{w//2}" y="210" text-anchor="middle" font-family="{SANS}" font-size="13" fill="{MUTED}">Compiled from GoogleCloudPlatform/generative-ai - 100% corpus coverage, verified 95/100.</text>')
    return frame(w, h, "coverage - what is inside", "\n".join(b))


def main() -> int:
    OUT.mkdir(parents=True, exist_ok=True)
    files = {"01-architecture.svg": architecture(), "02-pipeline.svg": pipeline(),
             "03-coverage.svg": coverage()}
    for name, svg in files.items():
        (OUT / name).write_text(svg, encoding="utf-8")
        print(f"  {name}: {len(svg)} bytes")
    print(f"diagrams -> {OUT}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
