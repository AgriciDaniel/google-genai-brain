#!/usr/bin/env python3
"""Generate the Skool classroom hub diagram for the Generative AI Google Brain.

Cream OS-window frame, a central brand node, and seven concept-area spokes with
icons + labels, matching the AI Marketing Hub classroom-card style. Emits SVG and
(via cairosvg) a 2x PNG for Skool.
"""

from __future__ import annotations

import math
from pathlib import Path

OUT = Path(__file__).resolve().parents[1] / "assets"
BG, INK, BRAND, MUTED = "#F5F4ED", "#262624", "#D97757", "#73726C"
CARD, BORDER = "#FFFFFF", "#E3E1D7"
MONO = "'JetBrains Mono','SF Mono',ui-monospace,monospace"
SANS = "Inter,-apple-system,'Segoe UI',sans-serif"

W, H = 760, 520
CX, CY = W // 2, 292
RING = 172          # node ring radius
NR = 31             # node circle radius
HUB = 52            # center circle radius

# Seven concept areas: label, accent, icon key.
AREAS = [
    ("Gemini", "#4285F4", "sparkle"),
    ("Agents & ADK", "#8B5CF6", "robot"),
    ("RAG & Grounding", "#4F7B52", "doc"),
    ("Vertex AI Search", "#1AA39A", "search"),
    ("Embeddings", "#D9568C", "vectors"),
    ("Multimodal", "#E0A458", "layers"),
    ("Evaluation", "#D97757", "check"),
]


def esc(s: str) -> str:
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def icon(key: str, x: float, y: float, c: str) -> str:
    """Return an SVG icon (~26px) centered at (x, y) in color c."""
    sw = 2.1
    if key == "sparkle":
        return (f'<path d="M{x},{y-12} C{x+1.5},{y-3} {x+3},{y-1.5} {x+12},{y} '
                f'C{x+3},{y+1.5} {x+1.5},{y+3} {x},{y+12} '
                f'C{x-1.5},{y+3} {x-3},{y+1.5} {x-12},{y} '
                f'C{x-3},{y-1.5} {x-1.5},{y-3} {x},{y-12} Z" fill="{c}"/>')
    if key == "robot":
        return (f'<g fill="none" stroke="{c}" stroke-width="{sw}" stroke-linecap="round">'
                f'<rect x="{x-11}" y="{y-7}" width="22" height="17" rx="4" fill="{c}" stroke="none"/>'
                f'<line x1="{x}" y1="{y-7}" x2="{x}" y2="{y-13}"/>'
                f'<circle cx="{x}" cy="{y-14}" r="2" fill="{c}" stroke="none"/>'
                f'<circle cx="{x-5}" cy="{y+1}" r="2.1" fill="{BG}" stroke="none"/>'
                f'<circle cx="{x+5}" cy="{y+1}" r="2.1" fill="{BG}" stroke="none"/></g>')
    if key == "doc":
        return (f'<g fill="none" stroke="{c}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round">'
                f'<path d="M{x-9},{y-12} h11 l6,6 v18 h-17 Z" fill="{c}" stroke="none" opacity="0.92"/>'
                f'<line x1="{x-5}" y1="{y-3}" x2="{x+4}" y2="{y-3}" stroke="{BG}"/>'
                f'<line x1="{x-5}" y1="{y+2}" x2="{x+4}" y2="{y+2}" stroke="{BG}"/>'
                f'<line x1="{x-5}" y1="{y+7}" x2="{x}" y2="{y+7}" stroke="{BG}"/></g>')
    if key == "search":
        return (f'<g fill="none" stroke="{c}" stroke-width="{sw+0.4}" stroke-linecap="round">'
                f'<circle cx="{x-2}" cy="{y-2}" r="8"/>'
                f'<line x1="{x+4}" y1="{y+4}" x2="{x+11}" y2="{y+11}"/></g>')
    if key == "vectors":
        dots = [(-9, -7), (8, -9), (10, 6), (-7, 9), (-1, 0)]
        s = f'<g stroke="{c}" stroke-width="1.6">'
        for dx, dy in dots[:-1]:
            s += f'<line x1="{x}" y1="{y}" x2="{x+dx}" y2="{y+dy}" opacity="0.5"/>'
        s += "</g>"
        for dx, dy in dots:
            s += f'<circle cx="{x+dx}" cy="{y+dy}" r="2.6" fill="{c}"/>'
        return s
    if key == "layers":
        return (f'<g fill="none" stroke="{c}" stroke-width="{sw}" stroke-linejoin="round">'
                f'<path d="M{x},{y-11} l11,6 l-11,6 l-11,-6 Z" fill="{c}" stroke="none"/>'
                f'<path d="M{x-11},{y+1} l11,6 l11,-6" stroke="{c}"/>'
                f'<path d="M{x-11},{y+7} l11,6 l11,-6" stroke="{c}" opacity="0.55"/></g>')
    if key == "check":
        return (f'<g fill="none" stroke="{c}" stroke-width="{sw+0.6}" stroke-linecap="round" stroke-linejoin="round">'
                f'<circle cx="{x}" cy="{y}" r="11" stroke="{c}" stroke-width="{sw}"/>'
                f'<path d="M{x-5},{y} l3.5,4 l6.5,-7.5"/></g>')
    return ""


def main() -> int:
    svg = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" '
           f'viewBox="0 0 {W} {H}" role="img" aria-label="Generative AI Google Brain hub">',
           '<defs><filter id="sh" x="-30%" y="-30%" width="160%" height="160%">'
           '<feDropShadow dx="0" dy="2" stdDeviation="3" flood-color="#000" flood-opacity="0.10"/>'
           '</filter></defs>',
           f'<rect width="{W}" height="{H}" rx="16" fill="{BG}"/>',
           f'<rect x="0.5" y="0.5" width="{W-1}" height="{H-1}" rx="15.5" fill="none" stroke="{BORDER}"/>',
           # title bar
           f'<path d="M0,16 a16,16 0 0 1 16,-16 h{W-32} a16,16 0 0 1 16,16 v22 h-{W} Z" fill="{CARD}"/>',
           f'<line x1="0" y1="38" x2="{W}" y2="38" stroke="{BORDER}"/>',
           f'<circle cx="22" cy="19" r="5.5" fill="#E05A3A"/>',
           f'<circle cx="42" cy="19" r="5.5" fill="#E0A458"/>',
           f'<circle cx="62" cy="19" r="5.5" fill="#4F7B52"/>',
           f'<text x="{W//2}" y="23" text-anchor="middle" font-family="{MONO}" '
           f'font-size="12" letter-spacing="1.5" fill="{MUTED}">twenty concepts, one brain</text>']

    # spokes
    nodes = []
    for i, (label, accent, ic) in enumerate(AREAS):
        ang = math.radians(-90 + i * (360 / len(AREAS)))
        nx, ny = CX + RING * math.cos(ang), CY + RING * math.sin(ang)
        # connector from hub edge to node edge
        ex, ey = CX + HUB * math.cos(ang), CY + HUB * math.sin(ang)
        sx, sy = nx - NR * math.cos(ang), ny - NR * math.sin(ang)
        svg.append(f'<line x1="{ex:.1f}" y1="{ey:.1f}" x2="{sx:.1f}" y2="{sy:.1f}" '
                   f'stroke="{MUTED}" stroke-width="1" opacity="0.45"/>')
        nodes.append((nx, ny, label, accent, ic))

    # nodes on top of connectors
    for nx, ny, label, accent, ic in nodes:
        svg.append(f'<circle cx="{nx:.1f}" cy="{ny:.1f}" r="{NR}" fill="{CARD}" '
                   f'stroke="{BORDER}" filter="url(#sh)"/>')
        svg.append(icon(ic, nx, ny, accent))
        ly = ny + NR + 15
        svg.append(f'<text x="{nx:.1f}" y="{ly:.1f}" text-anchor="middle" '
                   f'font-family="{MONO}" font-size="11" fill="{INK}">{esc(label)}</text>')

    # center hub
    svg.append(f'<circle cx="{CX}" cy="{CY}" r="{HUB}" fill="{CARD}" stroke="{BRAND}" '
               f'stroke-width="2" filter="url(#sh)"/>')
    svg.append(f'<text x="{CX}" y="{CY-8}" text-anchor="middle" font-family="{SANS}" '
               f'font-size="13" font-weight="700" fill="{BRAND}">Generative AI</text>')
    svg.append(f'<text x="{CX}" y="{CY+8}" text-anchor="middle" font-family="{SANS}" '
               f'font-size="13" font-weight="700" fill="{BRAND}">Google Brain</text>')
    svg.append(f'<text x="{CX}" y="{CY+24}" text-anchor="middle" font-family="{MONO}" '
               f'font-size="8.5" fill="{MUTED}">686 pages</text>')
    svg.append("</svg>")

    OUT.mkdir(parents=True, exist_ok=True)
    svg_text = "\n".join(svg)
    (OUT / "classroom-hub.svg").write_text(svg_text, encoding="utf-8")
    print(f"  classroom-hub.svg: {len(svg_text)} bytes")
    try:
        import cairosvg
        cairosvg.svg2png(bytestring=svg_text.encode(), write_to=str(OUT / "classroom-hub.png"),
                         output_width=W * 2, output_height=H * 2)
        print(f"  classroom-hub.png: {(OUT / 'classroom-hub.png').stat().st_size} bytes (2x)")
    except Exception as exc:
        print(f"  PNG export skipped: {exc}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
