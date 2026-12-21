"""Draws every image in the profile README: the banner, the stack and the four diagrams, each in light and dark.

  python tools/draw.py            # rewrite assets/*.svg
  python tools/draw.py --check    # exit 1 if assets/ is out of date (CI)

Nothing in assets/ is drawn by hand. To change a diagram, edit its boxes below and run this again. Text is drawn as
outlines of Schibsted Grotesk (SIL Open Font Licence, tools/fonts), so it looks the same wherever GitHub shows it.
Needs fonttools and brotli.
"""
from __future__ import annotations

import sys
from functools import lru_cache
from html import escape
from pathlib import Path

from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "assets"
FONT = ROOT / "tools" / "fonts" / "schibsted-grotesk.woff2"
W = 960                      # every image is this wide, so they line up in the README

LIGHT = {"bg": "#F3F6F5", "card": "#FFFFFF", "line": "#D6DFDC", "ink": "#142326", "muted": "#55676A", "pine": "#173F44",
         "arrow": "#2C6A6F", "tint": "#E3EFED", "mark": "#E6F36B", "on_mark": "#173F44", "chip": "#FFFFFF"}
DARK = {"bg": "#10282C", "card": "#173F44", "line": "#2F5B5F", "ink": "#F3F6F5", "muted": "#A9C4C0", "pine": "#F3F6F5",
        "arrow": "#9FC0BB", "tint": "#1D4A50", "mark": "#E6F36B", "on_mark": "#173F44", "chip": "#173F44"}


@lru_cache
def _font(weight: int):
    font = instantiateVariableFont(TTFont(FONT), {"wght": weight})
    return font, font.getGlyphSet(), font.getBestCmap(), font["head"].unitsPerEm


def width(text: str, size: float, weight: int = 400) -> float:
    _, glyphs, cmap, upm = _font(weight)
    return sum(glyphs[cmap.get(ord(c), ".notdef")].width for c in text) * size / upm


def text(x: float, y: float, s: str, size: float, fill: str, weight: int = 400, anchor: str = "start") -> str:
    """One <path> with the outlines of s. y is the baseline."""
    _, glyphs, cmap, upm = _font(weight)
    k = size / upm
    x -= {"start": 0, "middle": width(s, size, weight) / 2, "end": width(s, size, weight)}[anchor]
    pen = SVGPathPen(glyphs, ntos=lambda v: f"{v:.1f}".rstrip("0").rstrip("."))
    for c in s:
        g = glyphs[cmap.get(ord(c), ".notdef")]
        g.draw(TransformPen(pen, (k, 0, 0, -k, x, y)))
        x += g.width * k
    return f'<path fill="{fill}" d="{pen.getCommands()}"/>'


def wrap(s: str, size: float, weight: int, max_width: float) -> list[str]:
    lines, line = [], ""
    for word in s.split():
        trial = f"{line} {word}".strip()
        if line and width(trial, size, weight) > max_width:
            lines.append(line)
            line = word
        else:
            line = trial
    return lines + [line]


def svg(height: int, body: list[str], title: str, c: dict) -> str:
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {height}" width="{W}" height="{height}" role="img" '
            f'aria-label="{escape(title)}"><title>{escape(title)}</title>'
            f'<rect width="{W}" height="{height}" rx="14" fill="{c["bg"]}"/>' + "".join(body) + "</svg>\n")


# ---------------------------------------------------------------- banner

def banner(c: dict) -> str:
    pine = "#173F44"          # the banner is pine in both themes
    body = [f'<rect width="{W}" height="250" rx="14" fill="{pine}"/>',
            f'<rect x="56" y="62" width="56" height="8" rx="4" fill="{c["mark"]}"/>',
            text(56, 128, "Ferdinando ZCC", 54, "#FFFFFF", 800),
            text(56, 170, "Delivery systems where status comes from data", 23, "#C9DCD8", 400),
            text(56, 200, "and a person decides.", 23, "#C9DCD8", 400)]
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} 250" width="{W}" height="250" role="img" '
            f'aria-label="Ferdinando ZCC. Delivery systems where status comes from data and a person decides.">'
            f'<title>Ferdinando ZCC. Delivery systems where status comes from data and a person decides.</title>'
            + "".join(body) + "</svg>\n")


# ---------------------------------------------------------------- stack

STACK = [
    ("Delivery and governance", ["Jira", "Confluence", "ServiceNow", "Smartsheet", "Power BI", "SAFe and Scrum", "Monte Carlo forecasting"]),
    ("AI", ["Claude Code", "Anthropic API", "MCP", "Evals with code graders", "RAG", "n8n"]),
    ("Engineering", ["Python", "GitHub Actions", "SQL", "Git"]),
]


def stack(c: dict) -> str:
    body, y = [], 30
    for label, chips in STACK:
        body.append(text(32, y + 14, label.upper(), 12.5, c["muted"], 700))
        x, y = 32, y + 28
        for chip in chips:
            w = width(chip, 16, 600) + 28
            if x + w > W - 32:
                x, y = 32, y + 44
            body += [f'<rect x="{x:.0f}" y="{y}" width="{w:.0f}" height="34" rx="17" fill="{c["chip"]}" stroke="{c["line"]}"/>',
                     text(x + 14, y + 22.5, chip, 16, c["ink"], 600)]
            x += w + 10
        y += 34 + 22
    title = "Stack. " + ". ".join(f"{label}: {', '.join(chips)}" for label, chips in STACK) + "."
    return svg(y - 2, body, title, c)


# ---------------------------------------------------------------- diagrams

DIAGRAMS = {
    "pmo": {
        "title": "The PMO system",
        "boxes": [("Jira and GitHub", "where the work already is"), ("Data foundation", "forecasts with odds"),
                  ("Weekly forum", "decisions with owners"), ("Customers", "told before they find out")],
        "side": (1, "Agents draft the pack", "code checks every number in it"),
        "badge": (2, "A person approves by merging"),
    },
    "pilot": {
        "title": "AI pilots, judged against a target set first",
        "boxes": [("Bar set first", "before any run"), ("Unseen cases", "held out from tuning"), ("Code decides", "the model only reads"),
                  ("Scale, fix or stop", "by the bar, not by feel"), ("Shadow mode", "nothing is sent")],
        "badge": (0, "The bar doesn't move afterwards"),
    },
    "adoption": {
        "title": "AI adoption, team by team",
        "boxes": [("First conversation", "with each team"), ("Use case scored", "value and risk"),
                  ("Pilot", "against a bar set first"), ("Automate or augment", "measured apart"), ("Extend", "to the next team")],
        "badge": (3, "Hours saved is only half of it"),
    },
    "contract": {
        "title": "From a signed contract to go-live",
        "boxes": [("Signed contract", "scope, dates, fee"), ("Plan", "owners and dates"), ("Change control", "by who can decide"),
                  ("UAT, go or no-go", "gates agreed first"), ("Hypercare", "then handover")],
        "badge": (3, "A named person signs off"),
    },
}


def diagram(spec: dict, c: dict) -> str:
    boxes, n = spec["boxes"], len(spec["boxes"])
    pad, gap = 28, 30
    bw = (W - 2 * pad - gap * (n - 1)) / n
    top, bh = 66, 108          # the README's own heading names the diagram, so the image carries only its rule
    body = []
    badge = spec.get("badge")
    if badge:
        label = badge[1]
        w = width(label, 14.5, 700) + 28
        body += [f'<rect x="{pad}" y="20" width="{w:.0f}" height="30" rx="15" fill="{c["mark"]}"/>',
                 text(pad + 14, 40.5, label, 14.5, c["on_mark"], 700)]
    for i, (name, sub) in enumerate(boxes):
        x = pad + i * (bw + gap)
        marked = bool(badge) and badge[0] == i
        body.append(f'<rect x="{x:.1f}" y="{top}" width="{bw:.1f}" height="{bh}" rx="12" fill="{c["card"]}" '
                    f'stroke="{c["mark"] if marked else c["line"]}" stroke-width="{2.5 if marked else 1}"/>')
        names, subs = wrap(name, 17.5, 700, bw - 24), wrap(sub, 13.5, 400, bw - 20)
        y = top + (bh - (len(names) * 21 + 4 + len(subs) * 17)) / 2 + 16
        for ln in names:
            body.append(text(x + bw / 2, y, ln, 17.5, c["ink"], 700, "middle"))
            y += 21
        y += 2
        for ln in subs:
            body.append(text(x + bw / 2, y, ln, 13.5, c["muted"], 400, "middle"))
            y += 17
        if i < n - 1:
            ax, ay = x + bw + 5, top + bh / 2
            body.append(f'<path d="M{ax:.1f} {ay}h{gap - 14}" stroke="{c["arrow"]}" stroke-width="2.2" fill="none" stroke-linecap="round"/>'
                        f'<path d="M{ax + gap - 16:.1f} {ay - 5.5}l7 5.5l-7 5.5" stroke="{c["arrow"]}" stroke-width="2.2" fill="none" '
                        f'stroke-linecap="round" stroke-linejoin="round"/>')
    height = top + bh + 26
    side = spec.get("side")
    if side:
        i, name, sub = side
        x = pad + i * (bw + gap)
        sy = top + bh + 34
        sw = bw + gap + bw
        cx = x + bw / 2
        body += [f'<path d="M{cx:.1f} {sy - 4}v-26" stroke="{c["arrow"]}" stroke-width="2.2" fill="none" stroke-linecap="round" stroke-dasharray="1 6"/>',
                 f'<rect x="{x:.1f}" y="{sy}" width="{sw:.1f}" height="58" rx="12" fill="{c["tint"]}" stroke="{c["line"]}"/>',
                 text(x + 18, sy + 25, name, 16, c["ink"], 700), text(x + 18, sy + 45, sub, 13.5, c["muted"], 400)]
        height = sy + 58 + 26
    words = spec["title"] + ". " + ", then ".join(f"{a} ({b})" for a, b in boxes) + "."
    if side:
        words += f" {side[1]}, and {side[2]}."
    if badge:
        words += f" {badge[1]}."
    return svg(int(height), body, words, c)


def build() -> dict[str, str]:
    files = {}
    for theme, c in (("light", LIGHT), ("dark", DARK)):
        files[f"stack-{theme}.svg"] = stack(c)
        for name, spec in DIAGRAMS.items():
            files[f"{name}-{theme}.svg"] = diagram(spec, c)
    files["banner.svg"] = banner(LIGHT)
    return files


def main() -> int:
    files = build()
    if "--check" in sys.argv:
        stale = [n for n, s in files.items() if not (OUT / n).exists() or (OUT / n).read_text(encoding="utf-8") != s]
        print(f"assets/ is out of date ({', '.join(stale)}): run python tools/draw.py" if stale else "assets/ is up to date")
        return 1 if stale else 0
    OUT.mkdir(exist_ok=True)
    for name, s in files.items():
        (OUT / name).write_text(s, encoding="utf-8")
    print(f"wrote {len(files)} images to assets/")
    return 0


if __name__ == "__main__":
    sys.exit(main())
