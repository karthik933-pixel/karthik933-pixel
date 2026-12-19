#!/usr/bin/env python3
"""
Generate custom blood-red & matte-black LeetCode Stats SVGs.

Fetches live problem-solving stats for LEETCODE_USERNAME using public JSON
APIs (with fallback), and renders adaptive `assets/leetcode-dark.svg` and
`assets/leetcode-light.svg` cards matching the profile's sharp styling.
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
        "title": "#DC2626",
        "text": "#F5F0F0",
        "muted": "#A19093",
        "sub": "#7F6D70",
        "easy": "#DC2626",
        "med": "#B91C1C",
        "hard": "#7F1D1D",
        "ring": "#DC2626",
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
        "ring": "#991B1B",
    },
}


def fetch_json(url: str) -> dict:
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=20) as resp:
        return json.loads(resp.read().decode("utf-8"))


def fetch_leetcode_stats(username: str) -> dict:
    # Primary endpoint (includes totals and ranking)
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

    # Fallback endpoint
    d = fetch_json(f"https://alfa-leetcode-api.onrender.com/{username}/solved")
    return {
        "solved": int(d.get("solvedProblem", 0)),
        "total": 3500,
        "easy": int(d.get("easySolved", 0)),
        "total_easy": 850,
        "medium": int(d.get("mediumSolved", 0)),
        "total_medium": 1800,
        "hard": int(d.get("hardSolved", 0)),
        "total_hard": 850,
        "ranking": 0,
    }


def render_svg(stats: dict, mode: str, username: str) -> str:
    t = THEMES[mode]
    w, h = 495, 195

    # Radial progress ring geometry
    cx, cy, r = 92, 110, 48
    circ = 2 * math.pi * r
    pct = min(1.0, stats["solved"] / max(1, stats["total"]))
    # Show a visually readable arc even for early % (min 12% visual stroke)
    visual_pct = max(0.08, pct)
    dash_offset = circ * (1 - visual_pct)

    bar_x = 186
    bar_w = 278

    def bar_row(label: str, solved: int, total: int, y: int, color: str, cls: str) -> str:
        ratio = min(1.0, solved / max(1, total))
        fill_w = max(4.0, bar_w * ratio)
        return (
            f'<text x="{bar_x}" y="{y}" class="label">{label}</text>'
            f'<text x="{bar_x + bar_w}" y="{y}" text-anchor="end" class="count">{solved} / {total}</text>'
            f'<rect x="{bar_x}" y="{y + 7}" width="{bar_w}" height="8" rx="4" fill="{t["track"]}"/>'
            f'<rect x="{bar_x}" y="{y + 7}" width="{fill_w:.1f}" height="8" rx="4" fill="{color}" class="{cls}"/>'
        )

    rank_text = f"Rank #{stats['ranking']:,}" if stats["ranking"] else "Live Stats"

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" fill="none">
  <defs>
    <style>
      .title {{ font: 700 13px/1 'SFMono-Regular', Consolas, 'Liberation Mono', Menlo, monospace; letter-spacing: 1.5px; fill: {t["title"]}; }}
      .meta {{ font: 500 11px/1 'SFMono-Regular', Consolas, 'Liberation Mono', Menlo, monospace; fill: {t["muted"]}; }}
      .big {{ font: 700 28px/1 -apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif; fill: {t["text"]}; }}
      .small {{ font: 500 11px/1 'SFMono-Regular', Consolas, 'Liberation Mono', Menlo, monospace; fill: {t["sub"]}; }}
      .label {{ font: 600 12px/1 'SFMono-Regular', Consolas, 'Liberation Mono', Menlo, monospace; fill: {t["text"]}; }}
      .count {{ font: 500 11px/1 'SFMono-Regular', Consolas, 'Liberation Mono', Menlo, monospace; fill: {t["muted"]}; }}
      @keyframes ringSweep {{
        0% {{ stroke-dashoffset: {circ:.1f}; }}
        100% {{ stroke-dashoffset: {dash_offset:.1f}; }}
      }}
      @keyframes barGrow {{
        0% {{ opacity: 0.3; transform: scaleX(0.15); }}
        100% {{ opacity: 1; transform: scaleX(1); }}
      }}
      .ring-arc {{
        stroke-dasharray: {circ:.1f};
        stroke-dashoffset: {dash_offset:.1f};
        transform: rotate(-90deg);
        transform-origin: {cx}px {cy}px;
        animation: ringSweep 1.6s ease-out forwards;
      }}
      .b1 {{ transform-origin: {bar_x}px 0px; animation: barGrow 1.1s ease-out forwards; }}
      .b2 {{ transform-origin: {bar_x}px 0px; animation: barGrow 1.3s ease-out forwards; }}
      .b3 {{ transform-origin: {bar_x}px 0px; animation: barGrow 1.5s ease-out forwards; }}
    </style>
  </defs>

  <rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="12" fill="{t["bg"]}" stroke="{t["border"]}" stroke-width="1.5"/>
  <rect x="24" y="0" width="64" height="2.5" rx="1.25" fill="{t["title"]}"/>

  <text x="24" y="30" class="title">LEETCODE · {html.escape(username)}</text>
  <text x="{w - 24}" y="30" text-anchor="end" class="meta">{html.escape(rank_text)}</text>

  <circle cx="{cx}" cy="{cy}" r="{r}" stroke="{t["track"]}" stroke-width="8" fill="none"/>
  <circle cx="{cx}" cy="{cy}" r="{r}" stroke="{t["ring"]}" stroke-width="8" stroke-linecap="round" fill="none" class="ring-arc"/>
  <text x="{cx}" y="{cy + 4}" text-anchor="middle" class="big">{stats["solved"]}</text>
  <text x="{cx}" y="{cy + 22}" text-anchor="middle" class="small">SOLVED</text>

  {bar_row("EASY", stats["easy"], stats["total_easy"], 74, t["easy"], "b1")}
  {bar_row("MEDIUM", stats["medium"], stats["total_medium"], 114, t["med"], "b2")}
  {bar_row("HARD", stats["hard"], stats["total_hard"], 154, t["hard"], "b3")}
</svg>
"""


def main() -> int:
    stats = fetch_leetcode_stats(USERNAME)
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    for mode in ("dark", "light"):
        out = OUT_DIR / f"leetcode-{mode}.svg"
        out.write_text(render_svg(stats, mode, USERNAME), encoding="utf-8")
    print(
        f"Generated leetcode-dark/light.svg for @{USERNAME}: "
        f"{stats['solved']} solved (E:{stats['easy']} M:{stats['medium']} H:{stats['hard']}), "
        f"rank #{stats['ranking']}."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
