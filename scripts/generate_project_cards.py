#!/usr/bin/env python3
"""Generate Soft Slate + Muted Sage & Steel Blue animated clickable SVG project cards."""

from __future__ import annotations

import html
from pathlib import Path

OUT_DIR = Path("assets/projects")

THEMES = {
    "dark": {
        "bg": "#120D0E",
        "bg_op": "0.78",
        "border": "#3B1D20",
        "title": "#F3EFEF",
        "desc": "#B8B0B2",
        "pill_bg": "#1B1315",
        "pill_border": "#3B1D20",
        "pill_text": "#E5DCDC",
        "accent": "#DC2626",
        "accent2": "#991B1B",
        "muted": "#7F6D70",
        "arrow": "#A19093",
    },
    "light": {
        "bg": "#FAF7F7",
        "bg_op": "0.88",
        "border": "#DFD3D4",
        "title": "#1C1415",
        "desc": "#4B3E40",
        "pill_bg": "#F2EAEA",
        "pill_border": "#DFD3D4",
        "pill_text": "#2E2224",
        "accent": "#991B1B",
        "accent2": "#B91C1C",
        "muted": "#7F6D70",
        "arrow": "#6E5D60",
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


def render_icon_and_css(kind: str, t: dict[str, str]) -> tuple[str, str]:
    a, a2, m = t["accent"], t["accent2"], t["muted"]
    bg_box = (
        f'<rect x="0" y="0" width="38" height="38" rx="9" '
        f'fill="{t["pill_bg"]}" stroke="{t["pill_border"]}" stroke-width="1"/>'
    )

    if kind == "gauge":
        css = """
      @keyframes sweepNeedle {
        0%, 100% { transform: rotate(-42deg); }
        45% { transform: rotate(38deg); }
        72% { transform: rotate(10deg); }
      }
      @keyframes pivotGlow {
        0%, 100% { opacity: 1; }
        50% { opacity: 0.45; }
      }
      .needle { transform-origin: 19px 24px; animation: sweepNeedle 3.6s ease-in-out infinite; }
      .pivot { animation: pivotGlow 2.4s ease-in-out infinite; }"""
        svg = (
            bg_box
            + f'<path d="M10 24 A10 10 0 0 1 28 24" stroke="{m}" stroke-width="2" stroke-linecap="round" fill="none" opacity="0.5"/>'
            + f'<path d="M10 24 A10 10 0 0 1 24.5 15.6" stroke="{a}" stroke-width="2" stroke-linecap="round" fill="none"/>'
            + f'<line x1="19" y1="24" x2="19" y2="14.5" stroke="{a2}" stroke-width="2" stroke-linecap="round" class="needle"/>'
            + f'<circle cx="19" cy="24" r="2.4" fill="{a}" class="pivot"/>'
        )
        return svg, css

    if kind == "wave":
        css = """
      @keyframes barBreathe {
        0%, 100% { transform: scaleY(0.45); }
        50% { transform: scaleY(1); }
      }
      .b1 { transform-origin: 10.5px 19.5px; animation: barBreathe 1.6s ease-in-out infinite 0.0s; }
      .b2 { transform-origin: 15.5px 19.5px; animation: barBreathe 1.3s ease-in-out infinite 0.25s; }
      .b3 { transform-origin: 20.5px 19.5px; animation: barBreathe 1.5s ease-in-out infinite 0.45s; }
      .b4 { transform-origin: 25.5px 19.5px; animation: barBreathe 1.2s ease-in-out infinite 0.15s; }
      .b5 { transform-origin: 30.5px 19.5px; animation: barBreathe 1.7s ease-in-out infinite 0.35s; }"""
        svg = (
            bg_box
            + f'<rect x="9" y="13" width="3" height="13" rx="1.5" fill="{m}" class="b1"/>'
            + f'<rect x="14" y="10" width="3" height="19" rx="1.5" fill="{a}" class="b2"/>'
            + f'<rect x="19" y="8" width="3" height="23" rx="1.5" fill="{a2}" class="b3"/>'
            + f'<rect x="24" y="11" width="3" height="17" rx="1.5" fill="{a}" class="b4"/>'
            + f'<rect x="29" y="14" width="3" height="11" rx="1.5" fill="{m}" class="b5"/>'
        )
        return svg, css

    if kind == "glider":
        css = """
      @keyframes lifeA { 0%, 45% { opacity: 0.95; } 55%, 95% { opacity: 0.18; } 100% { opacity: 0.95; } }
      @keyframes lifeB { 0%, 45% { opacity: 0.18; } 55%, 95% { opacity: 0.95; } 100% { opacity: 0.18; } }
      @keyframes lifeC { 0%, 25% { opacity: 0.9; } 50% { opacity: 0.25; } 75% { opacity: 0.9; } 100% { opacity: 0.9; } }
      .ga { animation: lifeA 2.8s ease-in-out infinite; }
      .gb { animation: lifeB 2.8s ease-in-out infinite; }
      .gc { animation: lifeC 3.2s ease-in-out infinite; }"""
        svg = (
            bg_box
            + f'<rect x="9" y="8" width="6" height="6" rx="1.5" fill="{a2}" class="gb"/>'
            + f'<rect x="16" y="8" width="6" height="6" rx="1.5" fill="{a}" class="ga"/>'
            + f'<rect x="23" y="8" width="6" height="6" rx="1.5" fill="{a2}" class="gb"/>'
            + f'<rect x="9" y="15" width="6" height="6" rx="1.5" fill="{m}" class="gb"/>'
            + f'<rect x="16" y="15" width="6" height="6" rx="1.5" fill="{a}" class="gc"/>'
            + f'<rect x="23" y="15" width="6" height="6" rx="1.5" fill="{a2}" class="ga"/>'
            + f'<rect x="9" y="22" width="6" height="6" rx="1.5" fill="{a}" class="ga"/>'
            + f'<rect x="16" y="22" width="6" height="6" rx="1.5" fill="{a}" class="gc"/>'
            + f'<rect x="23" y="22" width="6" height="6" rx="1.5" fill="{a}" class="ga"/>'
        )
        return svg, css

    if kind == "spark":
        css = """
      @keyframes drawLine {
        0% { stroke-dashoffset: 38; }
        55%, 85% { stroke-dashoffset: 0; }
        100% { stroke-dashoffset: 38; }
      }
      @keyframes tipPulse {
        0%, 40% { opacity: 0.15; r: 2; }
        65%, 85% { opacity: 1; r: 3.1; }
        100% { opacity: 0.15; r: 2; }
      }
      .sparkline { stroke-dasharray: 38; animation: drawLine 3.8s ease-in-out infinite; }
      .sparktip { animation: tipPulse 3.8s ease-in-out infinite; }"""
        svg = (
            bg_box
            + f'<polyline points="8,26 15,20 21,23 29,12" stroke="{m}" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" fill="none" opacity="0.28"/>'
            + f'<polyline points="8,26 15,20 21,23 29,12" stroke="{a}" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round" fill="none" class="sparkline"/>'
            + f'<circle cx="29" cy="12" r="2.8" fill="{a2}" class="sparktip"/>'
        )
        return svg, css

    # scatter / radar ping
    css = """
      @keyframes pingRing {
        0% { r: 2.5; opacity: 0.85; }
        100% { r: 11; opacity: 0; }
      }
      @keyframes dotSoft {
        0%, 100% { opacity: 0.45; }
        50% { opacity: 1; }
      }
      .ring { animation: pingRing 3.2s ease-out infinite; }
      .d1 { animation: dotSoft 2.6s ease-in-out infinite 0.0s; }
      .d2 { animation: dotSoft 2.6s ease-in-out infinite 0.7s; }
      .d3 { animation: dotSoft 2.6s ease-in-out infinite 1.3s; }"""
    svg = (
        bg_box
        + f'<line x1="9" y1="28" x2="29" y2="28" stroke="{m}" stroke-width="1.2" opacity="0.55"/>'
        + f'<line x1="9" y1="10" x2="9" y2="28" stroke="{m}" stroke-width="1.2" opacity="0.55"/>'
        + f'<circle cx="21" cy="17" r="2.5" stroke="{a}" stroke-width="1.2" fill="none" class="ring"/>'
        + f'<circle cx="14" cy="22" r="2.4" fill="{m}" class="d1"/>'
        + f'<circle cx="21" cy="17" r="2.8" fill="{a}" class="d2"/>'
        + f'<circle cx="25" cy="12" r="2.4" fill="{a2}" class="d3"/>'
        + f'<circle cx="24" cy="23" r="1.9" fill="{a}" class="d1"/>'
    )
    return svg, css


def render_card(proj: dict, mode: str) -> str:
    t = THEMES[mode]
    w, h = 418, 152
    title = proj["title"]
    font_size = 14.5 if len(title) > 22 else 17

    icon_svg, icon_css = render_icon_and_css(proj["icon"], t)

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
      {icon_css}
    </style>
  </defs>

  <rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="12" fill="{t["bg"]}" fill-opacity="{t["bg_op"]}" stroke="{t["border"]}" stroke-width="1.1"/>
  <rect x="22" y="0" width="48" height="2.5" rx="1.25" fill="{t["accent"]}" opacity="0.85"/>

  <g transform="translate(22, 20)">
    {icon_svg}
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
    print(f"Generated {len(PROJECTS) * 2} animated project card SVGs in {OUT_DIR}")


if __name__ == "__main__":
    main()
