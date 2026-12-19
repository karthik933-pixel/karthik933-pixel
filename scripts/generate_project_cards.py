#!/usr/bin/env python3
"""Generate Midnight Navy + Soft Coral/Peach clickable SVG project cards."""

from __future__ import annotations

import html
from pathlib import Path

OUT_DIR = Path("assets/projects")

THEMES = {
    "dark": {
        "bg": "#0F172A",
        "bg_op": "0.72",
        "border": "#334155",
        "title": "#F1F5F9",
        "desc": "#94A3B8",
        "pill_bg": "#1E293B",
        "pill_border": "#334155",
        "pill_text": "#E2E8F0",
        "accent": "#FB7185",
        "accent2": "#FDBA74",
        "muted": "#64748B",
        "arrow": "#94A3B8",
    },
    "light": {
        "bg": "#F8FAFC",
        "bg_op": "0.86",
        "border": "#CBD5E1",
        "title": "#0F172A",
        "desc": "#475569",
        "pill_bg": "#F1F5F9",
        "pill_border": "#CBD5E1",
        "pill_text": "#1E293B",
        "accent": "#E15A64",
        "accent2": "#EA8C55",
        "muted": "#64748B",
        "arrow": "#64748B",
    },
}

PROJECTS = [
    {
        "slug": "syslens",
        "title": "SysLens",
        "line1": "Lightweight system inspection and",
        "line2": "diagnostics utility built in Rust.",
        "tags": ["Rust"],
        "icon": "gauge",
    },
    {
        "slug": "respiratory-sound",
        "title": "respiratory-sound-classification",
        "line1": "Audio classification pipeline for",
        "line2": "lung sound recordings.",
        "tags": ["Python", "ML"],
        "icon": "wave",
    },
    {
        "slug": "conway-sim",
        "title": "conway_sim",
        "line1": "Visual, interactive implementation",
        "line2": "of Conway's Game of Life.",
        "tags": ["Python", "Pygame"],
        "icon": "glider",
    },
    {
        "slug": "expense-tracker",
        "title": "Expense-tracker",
        "line1": "AI-powered personalized expense",
        "line2": "tracker for spending insights.",
        "tags": ["HTML", "AI"],
        "icon": "spark",
    },
    {
        "slug": "bird-analytics",
        "title": "BirdAnalyticsProject",
        "line1": "Data analysis and visualization",
        "line2": "project for avian datasets.",
        "tags": ["Analytics"],
        "icon": "scatter",
    },
]


def render_icon(kind: str, t: dict[str, str]) -> str:
    a, a2, m = t["accent"], t["accent2"], t["muted"]
    if kind == "gauge":
        return (
            f'<rect x="0" y="0" width="38" height="38" rx="9" fill="{t["pill_bg"]}" stroke="{t["pill_border"]}" stroke-width="1"/>'
            f'<path d="M10 24 A10 10 0 0 1 28 24" stroke="{m}" stroke-width="2" stroke-linecap="round" fill="none"/>'
            f'<path d="M10 24 A10 10 0 0 1 22 14.5" stroke="{a}" stroke-width="2" stroke-linecap="round" fill="none"/>'
            f'<line x1="19" y1="24" x2="24" y2="17" stroke="{a2}" stroke-width="2" stroke-linecap="round"/>'
            f'<circle cx="19" cy="24" r="2.2" fill="{a}"/>'
        )
    if kind == "wave":
        return (
            f'<rect x="0" y="0" width="38" height="38" rx="9" fill="{t["pill_bg"]}" stroke="{t["pill_border"]}" stroke-width="1"/>'
            f'<rect x="9" y="16" width="3" height="7" rx="1.5" fill="{m}"/>'
            f'<rect x="14" y="11" width="3" height="17" rx="1.5" fill="{a}"/>'
            f'<rect x="19" y="8" width="3" height="23" rx="1.5" fill="{a2}"/>'
            f'<rect x="24" y="13" width="3" height="13" rx="1.5" fill="{a}"/>'
            f'<rect x="29" y="17" width="3" height="5" rx="1.5" fill="{m}"/>'
        )
    if kind == "glider":
        return (
            f'<rect x="0" y="0" width="38" height="38" rx="9" fill="{t["pill_bg"]}" stroke="{t["pill_border"]}" stroke-width="1"/>'
            f'<rect x="16" y="8" width="6" height="6" rx="1.5" fill="{a}"/>'
            f'<rect x="23" y="15" width="6" height="6" rx="1.5" fill="{a2}"/>'
            f'<rect x="9" y="22" width="6" height="6" rx="1.5" fill="{m}"/>'
            f'<rect x="16" y="22" width="6" height="6" rx="1.5" fill="{a}"/>'
            f'<rect x="23" y="22" width="6" height="6" rx="1.5" fill="{a}"/>'
        )
    if kind == "spark":
        return (
            f'<rect x="0" y="0" width="38" height="38" rx="9" fill="{t["pill_bg"]}" stroke="{t["pill_border"]}" stroke-width="1"/>'
            f'<polyline points="8,26 15,20 21,23 29,12" stroke="{a}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" fill="none"/>'
            f'<circle cx="29" cy="12" r="2.6" fill="{a2}"/>'
            f'<circle cx="15" cy="20" r="1.8" fill="{m}"/>'
        )
    # scatter
    return (
        f'<rect x="0" y="0" width="38" height="38" rx="9" fill="{t["pill_bg"]}" stroke="{t["pill_border"]}" stroke-width="1"/>'
        f'<line x1="9" y1="28" x2="29" y2="28" stroke="{m}" stroke-width="1.2" opacity="0.6"/>'
        f'<line x1="9" y1="10" x2="9" y2="28" stroke="{m}" stroke-width="1.2" opacity="0.6"/>'
        f'<circle cx="14" cy="22" r="2.5" fill="{m}"/>'
        f'<circle cx="19" cy="17" r="3" fill="{a}"/>'
        f'<circle cx="25" cy="13" r="2.8" fill="{a2}"/>'
        f'<circle cx="24" cy="21" r="2" fill="{a}" opacity="0.7"/>'
    )


def render_card(proj: dict, mode: str) -> str:
    t = THEMES[mode]
    w, h = 418, 152
    title = proj["title"]
    font_size = 14.5 if len(title) > 22 else 17

    tag_parts = []
    tx = 22
    for i, tag in enumerate(proj["tags"]):
        pw = max(56, len(tag) * 8 + 26)
        dot_color = t["accent"] if i == 0 else t["accent2"]
        tag_parts.append(
            f'<rect x="{tx}" y="109" width="{pw}" height="24" rx="12" '
            f'fill="{t["pill_bg"]}" stroke="{t["pill_border"]}" stroke-width="1"/>'
            f'<circle cx="{tx + 12}" cy="121" r="3" fill="{dot_color}"/>'
            f'<text x="{tx + 21}" y="125" class="tag">{html.escape(tag)}</text>'
        )
        tx += pw + 8

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" fill="none">
  <defs>
    <style>
      .title {{ font: 700 {font_size}px/1.2 -apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif; fill: {t["title"]}; }}
      .desc {{ font: 400 13px/1.45 -apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif; fill: {t["desc"]}; }}
      .tag {{ font: 500 11px/1 'SFMono-Regular', Consolas, 'Liberation Mono', Menlo, monospace; fill: {t["pill_text"]}; }}
      .arrow {{ font: 500 15px/1 -apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif; fill: {t["arrow"]}; }}
    </style>
  </defs>

  <rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="12" fill="{t["bg"]}" fill-opacity="{t["bg_op"]}" stroke="{t["border"]}" stroke-width="1.1"/>
  <rect x="22" y="0" width="44" height="2.5" rx="1.25" fill="{t["accent"]}" opacity="0.85"/>

  <g transform="translate(22, 20)">
    {render_icon(proj["icon"], t)}
  </g>

  <text x="72" y="44" class="title">{html.escape(title)}</text>
  <text x="{w - 28}" y="38" class="arrow" text-anchor="end">↗</text>

  <text x="22" y="76" class="desc">{html.escape(proj["line1"])}</text>
  <text x="22" y="94" class="desc">{html.escape(proj["line2"])}</text>

  {"".join(tag_parts)}
</svg>
"""


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    for proj in PROJECTS:
        for mode in ("dark", "light"):
            path = OUT_DIR / f"{proj['slug']}-{mode}.svg"
            path.write_text(render_card(proj, mode), encoding="utf-8")
    print(f"Generated {len(PROJECTS) * 2} project card SVGs in {OUT_DIR}")


if __name__ == "__main__":
    main()
