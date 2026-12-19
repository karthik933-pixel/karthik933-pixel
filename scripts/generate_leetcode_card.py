#!/usr/bin/env python3
"""
Generate custom blood-red & matte-black LeetCode Stats SVGs.

Fetches live problem-solving stats for LEETCODE_USERNAME using public JSON
APIs (with fallback), and renders adaptive `assets/leetcode-dark.svg` and
`assets/leetcode-light.svg` cards with fade-in + looping animations.
"""

from __future__ import annotations

import html
import json
import math
import os
import sys
import urllib.request
from pathlib import Path

USERNAME = os.environ.get("LEETCODE_USERNAME", "hIbxv7k6oG")
OUT_DIR = Path(os.environ.get("OUTPUT_DIR", "assets"))

THEMES = {
    "dark": {
        "bg": "#0A0708",
        "border": "#7F1D1D",
        "track": "#261416",
        "title": "#EF4444",
        "text": "#F5F0F0",
        "muted": "#B39EA1",
        "sub": "#8A7376",
        "easy": "#EF4444",
        "med": "#DC2626",
        "hard": "#991B1B",
        "ring": "#EF4444",
        "ring_dim": "#7F1D1D",
    },
    "light": {
        "bg": "#FAF7F7",
        "border": "#991B1B",
        "track": "#E5D6D7",
        "title": "#991B1B",
        "text": "#1C1415",
        "muted": "#5C4B4E",
        "sub": "#7F6D70",
        "easy": "#DC2626",
        "med": "#B91C1C",
        "hard": "#7F1D1D",
        "ring": "#DC2626",
        "ring_dim": "#7F1D1D",
    },
}


def fetch_json(url: str) -> dict:
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=20) as resp:
        return json.loads(resp.read().decode("utf-8"))


def fetch_leetcode_stats(username: str) -> dict:
    try:
        d = fetch_json(f"https://leetcode-api-faisalshohag.vercel.app/{username}")
        if "totalSolved" in d:
            return {
                "solved": int(d.get("totalSolved", 0)),
                "total": int(d.get("totalQuestions", 1)),
                "easy": int(d.get("easySolved", 0)),
                "total_easy": int(d.get("totalEasy", 1)),
                "medium": int(d.get("mediumSolved", 0)),
                "total_medium": int(d.get("totalMedium", 1)),
                "hard": int(d.get("hardSolved", 0)),
                "total_hard": int(d.get("totalHard", 1)),
                "ranking": int(d.get("ranking", 0)),
            }
    except Exception:
        pass

    d = fetch_json(f"https://alfa-leetcode-api.onrender.com/{username}/solved")
    return {
        "solved": int(d.get("solvedProblem", 0)),
        "total": 4000,
        "easy": int(d.get("easySolved", 0)),
        "total_easy": 950,
        "medium": int(d.get("mediumSolved", 0)),
        "total_medium": 2100,
        "hard": int(d.get("hardSolved", 0)),
        "total_hard": 950,
        "ranking": 0,
    }


def render_svg(stats: dict, mode: str, username: str) -> str:
    t = THEMES[mode]
    w, h = 520, 200

    cx, cy, r = 96, 114, 50
    circ = 2 * math.pi * r
    pct = min(1.0, stats["solved"] / max(1, stats["total"]))
    visual_pct = max(0.10, pct)
    dash_offset = circ * (1 - visual_pct)

    bar_x = 194
    bar_w = 294

    def bar_row(label: str, solved: int, total: int, y: int, color: str, cls: str) -> str:
        ratio = min(1.0, solved / max(1, total))
        fill_w = max(8.0, bar_w * ratio)
        return (
            f'<text x="{bar_x}" y="{y}" class="label">{label}</text>'
            f'<text x="{bar_x + bar_w}" y="{y}" text-anchor="end" class="count">{solved} / {total}</text>'
            f'<rect x="{bar_x}" y="{y + 7}" width="{bar_w}" height="8.5" rx="4.25" fill="{t["track"]}"/>'
            f'<rect x="{bar_x}" y="{y + 7}" width="{fill_w:.1f}" height="8.5" rx="4.25" fill="{color}" class="{cls}"/>'
        )

    rank_text = f"Rank #{stats['ranking']:,}" if stats["ranking"] else "Live Stats"
    clip_id = f"lc-clip-{mode}"
    grad_id = f"lc-grad-{mode}"

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" fill="none">
  <defs>
    <linearGradient id="{grad_id}" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="{t["ring_dim"]}" stop-opacity="0"/>
      <stop offset="50%" stop-color="{t["ring"]}"/>
      <stop offset="100%" stop-color="{t["ring_dim"]}" stop-opacity="0"/>
    </linearGradient>
    <clipPath id="{clip_id}">
      <rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="12"/>
    </clipPath>
    <style>
      .card-enter {{
        opacity: 0;
        animation: fadeSlide 0.8s ease-out 0.15s forwards;
      }}
      @keyframes fadeSlide {{
        from {{ opacity: 0; transform: translateY(8px); }}
        to {{ opacity: 1; transform: translateY(0); }}
      }}
      @keyframes topSweep {{
        0% {{ transform: translateX(-140px); }}
        100% {{ transform: translateX({w + 20}px); }}
      }}
      @keyframes ringPulse {{
        0%, 100% {{ stroke: {t["ring"]}; stroke-dashoffset: {dash_offset:.1f}; opacity: 1; }}
        50% {{ stroke: {t["ring_dim"]}; stroke-dashoffset: {dash_offset + 14:.1f}; opacity: 0.72; }}
      }}
      @keyframes barPulse {{
        0%, 100% {{ opacity: 1; }}
        50% {{ opacity: 0.42; }}
      }}
      .sweep {{ animation: topSweep 4s linear infinite; }}
      .title {{ font: 700 13px/1 'SFMono-Regular', Consolas, 'Liberation Mono', Menlo, monospace; letter-spacing: 1.5px; fill: {t["title"]}; }}
      .meta {{ font: 500 11px/1 'SFMono-Regular', Consolas, 'Liberation Mono', Menlo, monospace; fill: {t["muted"]}; }}
      .big {{ font: 700 30px/1 -apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif; fill: {t["text"]}; }}
      .small {{ font: 600 10.5px/1 'SFMono-Regular', Consolas, 'Liberation Mono', Menlo, monospace; letter-spacing: 1px; fill: {t["sub"]}; }}
      .label {{ font: 600 12px/1 'SFMono-Regular', Consolas, 'Liberation Mono', Menlo, monospace; fill: {t["text"]}; }}
      .count {{ font: 500 11px/1 'SFMono-Regular', Consolas, 'Liberation Mono', Menlo, monospace; fill: {t["muted"]}; }}
      .ring-arc {{
        stroke-dasharray: {circ:.1f};
        transform: rotate(-90deg);
        transform-origin: {cx}px {cy}px;
        animation: ringPulse 2.8s ease-in-out infinite;
      }}
      .b1 {{ animation: barPulse 2.2s ease-in-out infinite 0.0s; }}
      .b2 {{ animation: barPulse 2.2s ease-in-out infinite 0.4s; }}
      .b3 {{ animation: barPulse 2.2s ease-in-out infinite 0.8s; }}
    </style>
  </defs>

  <g class="card-enter">
    <rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="12" fill="{t["bg"]}" stroke="{t["border"]}" stroke-width="1.5"/>

    <g clip-path="url(#{clip_id})">
      <rect x="0" y="0" width="140" height="3" fill="url(#{grad_id})" class="sweep"/>
    </g>

    <text x="24" y="32" class="title">LEETCODE · {html.escape(username)}</text>
    <text x="{w - 24}" y="32" text-anchor="end" class="meta">{html.escape(rank_text)}</text>

    <circle cx="{cx}" cy="{cy}" r="{r}" stroke="{t["track"]}" stroke-width="9" fill="none"/>
    <circle cx="{cx}" cy="{cy}" r="{r}" stroke="{t["ring"]}" stroke-width="9" stroke-linecap="round" fill="none" class="ring-arc"/>
    <text x="{cx}" y="{cy + 4}" text-anchor="middle" class="big">{stats["solved"]}</text>
    <text x="{cx}" y="{cy + 22}" text-anchor="middle" class="small">SOLVED</text>

    {bar_row("EASY", stats["easy"], stats["total_easy"], 76, t["easy"], "b1")}
    {bar_row("MEDIUM", stats["medium"], stats["total_medium"], 116, t["med"], "b2")}
    {bar_row("HARD", stats["hard"], stats["total_hard"], 156, t["hard"], "b3")}
  </g>
</svg>
"""


def main() -> int:
    stats = fetch_leetcode_stats(USERNAME)
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    for mode in ("dark", "light"):
        out = OUT_DIR / f"leetcode-{mode}.svg"
        out.write_text(render_svg(stats, mode, USERNAME), encoding="utf-8")
    print(
        f"Generated animated leetcode-dark/light.svg for @{USERNAME}: "
        f"{stats['solved']} solved (E:{stats['easy']} M:{stats['medium']} H:{stats['hard']}), "
        f"rank #{stats['ranking']}."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
