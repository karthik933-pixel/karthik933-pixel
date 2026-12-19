#!/usr/bin/env python3
"""Generate solid matte-black & blood-red animated clickable SVG project cards."""

from __future__ import annotations

import html
from pathlib import Path

OUT_DIR = Path("assets/projects")

THEMES = {
    "dark": {
        "bg": "#0A0708",
        "border": "#7F1D1D",
        "title": "#F5F0F0",
        "desc": "#C8BFC1",
        "pill_bg": "#140C0D",
        "pill_border": "#7F1D1D",
        "pill_text": "#ECE5E5",
        "accent": "#EF4444",
        "accent2": "#DC2626",
        "accent3": "#991B1B",
        "muted": "#6E4A4E",
        "arrow": "#EF4444",
    },
    "light": {
        "bg": "#FAF7F7",
        "border": "#991B1B",
        "title": "#1C1415",
        "desc": "#4B3E40",
        "pill_bg": "#F2EAEA",
        "pill_border": "#C5A3A6",
        "pill_text": "#2E2224",
        "accent": "#DC2626",
        "accent2": "#B91C1C",
        "accent3": "#7F1D1D",
        "muted": "#8A6D70",
        "arrow": "#991B1B",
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
        "delay": 0.0,
    },
    {
        "slug": "respiratory-sound",
        "title": "respiratory-sound-classification",
        "line1": "Audio classification pipeline for",
        "line2": "lung sound recordings.",
        "tags": ["Python", "ML"],
        "icon": "wave",
        "delay": 0.12,
    },
    {
        "slug": "conway-sim",
        "title": "conway_sim",
        "line1": "Visual, interactive implementation",
        "line2": "of Conway's Game of Life.",
        "tags": ["Python", "Pygame"],
        "icon": "glider",
        "delay": 0.24,
    },
    {
        "slug": "expense-tracker",
        "title": "Expense-tracker",
        "line1": "AI-powered personalized expense",
        "line2": "tracker for spending insights.",
        "tags": ["HTML", "AI"],
        "icon": "spark",
        "delay": 0.36,
    },
    {
        "slug": "bird-analytics",
        "title": "BirdAnalyticsProject",
        "line1": "Data analysis and visualization",
        "line2": "project for avian datasets.",
        "tags": ["Analytics"],
        "icon": "scatter",
        "delay": 0.48,
    },
]


def render_icon_and_css(kind: str, t: dict[str, str]) -> tuple[str, str]:
    a, a2, a3, m = t["accent"], t["accent2"], t["accent3"], t["muted"]
    bg_box = (
        f'<rect x="0" y="0" width="52" height="52" rx="11" '
        f'fill="{t["pill_bg"]}" stroke="{t["pill_border"]}" stroke-width="1.2"/>'
    )

    if kind == "gauge":
        css = """
      @keyframes sweepNeedle {
        0%, 100% { transform: rotate(-68deg); }
        42% { transform: rotate(62deg); }
        72% { transform: rotate(18deg); }
      }
      @keyframes arcPulse {
        0%, 100% { opacity: 1; }
        50% { opacity: 0.4; }
      }
      .needle { transform-origin: 26px 34px; animation: sweepNeedle 2.4s ease-in-out infinite; }
      .arc-live { animation: arcPulse 1.8s ease-in-out infinite; }"""
        svg = (
            bg_box
            + f'<path d="M11 34 A15 15 0 0 1 41 34" stroke="{m}" stroke-width="3" stroke-linecap="round" fill="none" opacity="0.45"/>'
            + f'<path d="M11 34 A15 15 0 0 1 36 22" stroke="{a}" stroke-width="3" stroke-linecap="round" fill="none" class="arc-live"/>'
            + f'<line x1="26" y1="34" x2="26" y2="17" stroke="{a}" stroke-width="2.6" stroke-linecap="round" class="needle"/>'
            + f'<circle cx="26" cy="34" r="3.4" fill="{a}"/>'
        )
        return svg, css

    if kind == "wave":
        css = """
      @keyframes barBreathe {
        0%, 100% { transform: scaleY(0.28); opacity: 0.65; }
        50% { transform: scaleY(1); opacity: 1; }
      }
      .b1 { transform-origin: 12px 26px; animation: barBreathe 1.1s ease-in-out infinite 0.00s; }
      .b2 { transform-origin: 19px 26px; animation: barBreathe 0.9s ease-in-out infinite 0.18s; }
      .b3 { transform-origin: 26px 26px; animation: barBreathe 1.0s ease-in-out infinite 0.35s; }
      .b4 { transform-origin: 33px 26px; animation: barBreathe 0.85s ease-in-out infinite 0.12s; }
      .b5 { transform-origin: 40px 26px; animation: barBreathe 1.15s ease-in-out infinite 0.28s; }"""
        svg = (
            bg_box
            + f'<rect x="10" y="14" width="4" height="24" rx="2" fill="{a3}" class="b1"/>'
            + f'<rect x="17" y="10" width="4" height="32" rx="2" fill="{a2}" class="b2"/>'
            + f'<rect x="24" y="7" width="4" height="38" rx="2" fill="{a}" class="b3"/>'
            + f'<rect x="31" y="11" width="4" height="30" rx="2" fill="{a2}" class="b4"/>'
            + f'<rect x="38" y="15" width="4" height="22" rx="2" fill="{a3}" class="b5"/>'
        )
        return svg, css

    if kind == "glider":
        css = f"""
      @keyframes lifeA {{ 0%, 40% {{ opacity: 1; fill: {a}; }} 55%, 95% {{ opacity: 0.12; fill: {a3}; }} 100% {{ opacity: 1; fill: {a}; }} }}
      @keyframes lifeB {{ 0%, 40% {{ opacity: 0.12; fill: {a3}; }} 55%, 95% {{ opacity: 1; fill: {a2}; }} 100% {{ opacity: 0.12; fill: {a3}; }} }}
      @keyframes lifeC {{ 0%, 30% {{ opacity: 1; fill: {a}; }} 50% {{ opacity: 0.15; fill: {a3}; }} 75% {{ opacity: 1; fill: {a2}; }} 100% {{ opacity: 1; fill: {a}; }} }}
      .ga {{ animation: lifeA 1.8s ease-in-out infinite; }}
      .gb {{ animation: lifeB 1.8s ease-in-out infinite; }}
      .gc {{ animation: lifeC 2.2s ease-in-out infinite; }}"""
        svg = (
            bg_box
            + f'<rect x="10" y="10" width="9" height="9" rx="2" fill="{a2}" class="gb"/>'
            + f'<rect x="21.5" y="10" width="9" height="9" rx="2" fill="{a}" class="ga"/>'
            + f'<rect x="33" y="10" width="9" height="9" rx="2" fill="{a2}" class="gb"/>'
            + f'<rect x="10" y="21.5" width="9" height="9" rx="2" fill="{a3}" class="gb"/>'
            + f'<rect x="21.5" y="21.5" width="9" height="9" rx="2" fill="{a}" class="gc"/>'
            + f'<rect x="33" y="21.5" width="9" height="9" rx="2" fill="{a2}" class="ga"/>'
            + f'<rect x="10" y="33" width="9" height="9" rx="2" fill="{a}" class="ga"/>'
            + f'<rect x="21.5" y="33" width="9" height="9" rx="2" fill="{a}" class="gc"/>'
            + f'<rect x="33" y="33" width="9" height="9" rx="2" fill="{a}" class="ga"/>'
        )
        return svg, css

    if kind == "spark":
        css = """
      @keyframes drawLine {
        0% { stroke-dashoffset: 62; }
        50%, 82% { stroke-dashoffset: 0; }
        100% { stroke-dashoffset: 62; }
      }
      @keyframes tipPulse {
        0%, 35% { opacity: 0.1; r: 2.5; }
        60%, 85% { opacity: 1; r: 4.2; }
        100% { opacity: 0.1; r: 2.5; }
      }
      .sparkline { stroke-dasharray: 62; animation: drawLine 2.6s ease-in-out infinite; }
      .sparktip { animation: tipPulse 2.6s ease-in-out infinite; }"""
        svg = (
            bg_box
            + f'<polyline points="9,37 19,27 28,32 42,14" stroke="{m}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" fill="none" opacity="0.35"/>'
            + f'<polyline points="9,37 19,27 28,32 42,14" stroke="{a}" stroke-width="2.8" stroke-linecap="round" stroke-linejoin="round" fill="none" class="sparkline"/>'
            + f'<circle cx="42" cy="14" r="3.6" fill="{a}" class="sparktip"/>'
        )
        return svg, css

    # scatter / double radar ping
    css = """
      @keyframes pingRing {
        0% { r: 3; opacity: 1; }
        100% { r: 17; opacity: 0; }
      }
      @keyframes dotSoft {
        0%, 100% { opacity: 0.3; r: 2.6; }
        50% { opacity: 1; r: 3.8; }
      }
      .ring1 { animation: pingRing 2.2s ease-out infinite; }
      .ring2 { animation: pingRing 2.2s ease-out infinite 1.1s; }
      .d1 { animation: dotSoft 1.8s ease-in-out infinite 0.0s; }
      .d2 { animation: dotSoft 1.8s ease-in-out infinite 0.45s; }
      .d3 { animation: dotSoft 1.8s ease-in-out infinite 0.9s; }"""
    svg = (
        bg_box
        + f'<line x1="10" y1="40" x2="42" y2="40" stroke="{m}" stroke-width="1.4" opacity="0.6"/>'
        + f'<line x1="10" y1="11" x2="10" y2="40" stroke="{m}" stroke-width="1.4" opacity="0.6"/>'
        + f'<circle cx="27" cy="24" r="3" stroke="{a}" stroke-width="1.6" fill="none" class="ring1"/>'
        + f'<circle cx="27" cy="24" r="3" stroke="{a2}" stroke-width="1.4" fill="none" class="ring2"/>'
        + f'<circle cx="17" cy="31" r="3" fill="{a3}" class="d1"/>'
        + f'<circle cx="27" cy="24" r="3.4" fill="{a}" class="d2"/>'
        + f'<circle cx="35" cy="15" r="3" fill="{a2}" class="d3"/>'
        + f'<circle cx="34" cy="32" r="2.5" fill="{a}" class="d1"/>'
    )
    return svg, css


def render_card(proj: dict, mode: str) -> str:
    t = THEMES[mode]
    w, h = 418, 162
    title = proj["title"]
    font_size = 14 if len(title) > 22 else 17.5
    delay = proj["delay"]
    clip_id = f"clip-{proj['slug']}-{mode}"
    grad_id = f"grad-{proj['slug']}-{mode}"

    icon_svg, icon_css = render_icon_and_css(proj["icon"], t)

    tag_parts = []
    tx = 22
    for i, tag in enumerate(proj["tags"]):
        pw = max(58, len(tag) * 8 + 26)
        dot_color = t["accent"] if i == 0 else t["accent2"]
        tag_parts.append(
            f'<rect x="{tx}" y="120" width="{pw}" height="24" rx="12" '
            f'fill="{t["pill_bg"]}" stroke="{t["pill_border"]}" stroke-width="1.1"/>'
            f'<circle cx="{tx + 12}" cy="132" r="3.2" fill="{dot_color}"/>'
            f'<text x="{tx + 21}" y="136" class="tag">{html.escape(tag)}</text>'
        )
        tx += pw + 8

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" fill="none">
  <defs>
    <linearGradient id="{grad_id}" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="{t["accent3"]}" stop-opacity="0"/>
      <stop offset="50%" stop-color="{t["accent"]}"/>
      <stop offset="100%" stop-color="{t["accent3"]}" stop-opacity="0"/>
    </linearGradient>
    <clipPath id="{clip_id}">
      <rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="12"/>
    </clipPath>
    <style>
      .card-enter {{
        opacity: 0;
        animation: fadeSlide 0.75s ease-out {delay:.2f}s forwards;
      }}
      @keyframes fadeSlide {{
        from {{ opacity: 0; transform: translateY(8px); }}
        to {{ opacity: 1; transform: translateY(0); }}
      }}
      @keyframes topSweep {{
        0% {{ transform: translateX(-110px); }}
        100% {{ transform: translateX({w + 20}px); }}
      }}
      .sweep {{ animation: topSweep 3.8s linear infinite {delay:.2f}s; }}
      .title {{ font: 700 {font_size}px/1.2 -apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif; fill: {t["title"]}; }}
      .desc {{ font: 400 13px/1.45 -apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif; fill: {t["desc"]}; }}
      .tag {{ font: 500 11px/1 'SFMono-Regular', Consolas, 'Liberation Mono', Menlo, monospace; fill: {t["pill_text"]}; }}
      .arrow {{ font: 600 16px/1 -apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif; fill: {t["arrow"]}; }}
      {icon_css}
    </style>
  </defs>

  <g class="card-enter">
    <rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="12" fill="{t["bg"]}" stroke="{t["border"]}" stroke-width="1.5"/>

    <g clip-path="url(#{clip_id})">
      <rect x="0" y="0" width="110" height="3" fill="url(#{grad_id})" class="sweep"/>
    </g>

    <g transform="translate(22, 20)">
      {icon_svg}
    </g>

    <text x="86" y="42" class="title">{html.escape(title)}</text>
    <text x="{w - 24}" y="38" class="arrow" text-anchor="end">↗</text>

    <text x="86" y="64" class="desc">{html.escape(proj["line1"])}</text>
    <text x="86" y="82" class="desc">{html.escape(proj["line2"])}</text>

    {"".join(tag_parts)}
  </g>
</svg>
"""


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    for proj in PROJECTS:
        for mode in ("dark", "light"):
            path = OUT_DIR / f"{proj['slug']}-{mode}.svg"
            path.write_text(render_card(proj, mode), encoding="utf-8")
    print(f"Generated {len(PROJECTS) * 2} bold animated project card SVGs in {OUT_DIR}")


if __name__ == "__main__":
    main()
