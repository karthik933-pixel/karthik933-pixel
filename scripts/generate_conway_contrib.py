#!/usr/bin/env python3
"""
Generate Conway's Contribution Grid SVG (`assets/conway-contrib.svg`).

Fetches a user's real GitHub contribution calendar (via GraphQL API when
GITHUB_TOKEN is available, or via the public contributions HTML fragment
otherwise), computes contribution totals and streaks, runs Conway's Game of
Life (B3/S23) seeded from active contribution days, and renders an adaptive
warm-terracotta animated SVG.
"""

from __future__ import annotations

import html
import json
import os
import re
import sys
import urllib.request
from datetime import date, datetime, timedelta
from pathlib import Path

USERNAME = os.environ.get("GITHUB_USERNAME", "karthik933-pixel")
OUTPUT_PATH = Path(os.environ.get("OUTPUT_PATH", "assets/conway-contrib.svg"))

# Adaptive warm terracotta & neutral palette (legible on both light & dark GitHub)
LEVEL_COLORS = {
    0: "rgba(168, 159, 145, 0.16)",
    1: "#F2B89B",
    2: "#E68A63",
    3: "#D9653B",
    4: "#B8421E",
}

LEVEL_MAP = {
    "NONE": 0,
    "FIRST_QUARTILE": 1,
    "SECOND_QUARTILE": 2,
    "THIRD_QUARTILE": 3,
    "FOURTH_QUARTILE": 4,
}


def fetch_via_graphql(username: str, token: str) -> tuple[list[list[dict]], int]:
    """Fetch 52-week contribution calendar using GitHub GraphQL API."""
    query = """
    query($login: String!) {
      user(login: $login) {
        contributionsCollection {
          contributionCalendar {
            totalContributions
            weeks {
              contributionDays {
                date
                contributionCount
                contributionLevel
              }
            }
          }
        }
      }
    }
    """
    payload = json.dumps({"query": query, "variables": {"login": username}}).encode("utf-8")
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=payload,
        headers={
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/json",
            "User-Agent": "conway-contrib-generator",
        },
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=20) as resp:
        data = json.loads(resp.read().decode("utf-8"))

    if "errors" in data:
        raise RuntimeError(f"GraphQL error: {data['errors']}")

    cal = data["data"]["user"]["contributionsCollection"]["contributionCalendar"]
    weeks = []
    for week in cal["weeks"]:
        days = []
        for d in week["contributionDays"]:
            days.append(
                {
                    "date": d["date"],
                    "count": int(d["contributionCount"]),
                    "level": LEVEL_MAP.get(d["contributionLevel"], 0),
                }
            )
        weeks.append(days)
    return weeks, int(cal["totalContributions"])


def fetch_via_public_html(username: str) -> tuple[list[list[dict]], int]:
    """Fallback: fetch public contributions HTML fragment when no token is set."""
    url = f"https://github.com/users/{username}/contributions"
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=20) as resp:
        body = resp.read().decode("utf-8", errors="replace")

    # Match contribution day cells: data-date="YYYY-MM-DD" ... data-level="0..4"
    cell_re = re.compile(
        r'data-date="(?P<date>\d{4}-\d{2}-\d{2})"[^>]*data-level="(?P<level>\d)"'
    )
    cells = {}
    for m in cell_re.finditer(body):
        cells[m.group("date")] = int(m.group("level"))

    # Also try extracting total contributions heading
    total_match = re.search(r"([\d,]+)\s+contributions?\s+in\s+the\s+last\s+year", body, re.I)
    total_from_heading = int(total_match.group(1).replace(",", "")) if total_match else None

    if not cells:
        raise RuntimeError("Could not parse contribution cells from public HTML.")

    sorted_dates = sorted(cells.keys())
    start = datetime.strptime(sorted_dates[0], "%Y-%m-%d").date()
    end = datetime.strptime(sorted_dates[-1], "%Y-%m-%d").date()

    # Align start to Sunday
    days_since_sunday = (start.weekday() + 1) % 7
    cur = start - timedelta(days=days_since_sunday)

    weeks: list[list[dict]] = []
    while cur <= end:
        week = []
        for _ in range(7):
            ds = cur.isoformat()
            lvl = cells.get(ds, 0)
            week.append({"date": ds, "count": 1 if lvl > 0 else 0, "level": lvl})
            cur += timedelta(days=1)
        weeks.append(week)

    total = total_from_heading if total_from_heading is not None else sum(
        d["level"] for w in weeks for d in w
    )
    return weeks, total


def compute_streaks(weeks: list[list[dict]]) -> tuple[int, int]:
    """Compute (current_streak, longest_streak) from chronological contribution days."""
    flat = [d for w in weeks for d in w if d["date"] <= date.today().isoformat()]
    flat.sort(key=lambda d: d["date"])

    longest = 0
    running = 0
    for d in flat:
        if d["count"] > 0 or d["level"] > 0:
            running += 1
            if running > longest:
                longest = running
        else:
            running = 0

    # Current streak: allow today to be 0 if yesterday had a contribution
    current = 0
    idx = len(flat) - 1
    if idx >= 0 and flat[idx]["count"] == 0 and flat[idx]["level"] == 0:
        idx -= 1
    while idx >= 0 and (flat[idx]["count"] > 0 or flat[idx]["level"] > 0):
        current += 1
        idx -= 1

    return current, longest


def step_conway(grid: list[list[int]]) -> list[list[int]]:
    """Advance one generation of Conway's Game of Life (B3/S23) on a toroidal grid."""
    cols = len(grid)
    rows = len(grid[0]) if cols else 0
    nxt = [[0] * rows for _ in range(cols)]
    for x in range(cols):
        for y in range(rows):
            neighbors = 0
            for dx in (-1, 0, 1):
                for dy in (-1, 0, 1):
                    if dx == 0 and dy == 0:
                        continue
                    nx = (x + dx) % cols
                    ny = (y + dy) % rows
                    if grid[nx][ny] > 0:
                        neighbors += 1
            alive = grid[x][y] > 0
            if alive and neighbors in (2, 3):
                nxt[x][y] = min(4, grid[x][y] + 1)
            elif not alive and neighbors == 3:
                nxt[x][y] = 2
            else:
                nxt[x][y] = 0
    return nxt


def render_svg(
    weeks: list[list[dict]], total: int, curr_streak: int, longest_streak: int, username: str
) -> str:
    """Render an adaptive, animated Conway's Contribution Grid SVG."""
    cols = len(weeks)
    rows = 7
    cell_size = 11
    gap = 3
    step = cell_size + gap
    pad_x = 28
    pad_top = 54
    pad_bottom = 34

    grid_w = cols * step - gap
    width = max(780, grid_w + pad_x * 2)
    height = pad_top + rows * step - gap + pad_bottom

    # Center grid horizontally if width > grid_w + pad_x * 2
    offset_x = (width - grid_w) / 2

    # Build initial binary/level grid (cols x 7)
    base_grid: list[list[int]] = []
    for w in weeks:
        col = [d["level"] for d in w]
        while len(col) < 7:
            col.append(0)
        base_grid.append(col[:7])

    # Compute 8 Conway generations
    generations = [base_grid]
    cur = base_grid
    for _ in range(8):
        cur = step_conway(cur)
        generations.append(cur)

    # Build CSS keyframes per cell state signature (deduplicated so SVG stays compact)
    # Timeline: 0%..25% = real contrib, 30%..85% = Conway evolution, 92%..100% = back to real
    stops = [0, 25, 34, 42, 50, 58, 66, 74, 82, 90, 100]
    state_classes: dict[tuple[int, ...], str] = {}
    css_rules: list[str] = []

    def get_class(seq: tuple[int, ...]) -> str:
        if seq in state_classes:
            return state_classes[seq]
        cls = f"c{len(state_classes)}"
        state_classes[seq] = cls
        # If constant across all frames, no animation needed
        if len(set(seq)) == 1:
            css_rules.append(f".{cls} {{ fill: {LEVEL_COLORS[seq[0]]}; }}")
            return cls
        frames = [f"{stops[0]}%, {stops[1]}% {{ fill: {LEVEL_COLORS[seq[0]]}; }}"]
        for i in range(1, len(generations)):
            frames.append(f"{stops[i + 1]}% {{ fill: {LEVEL_COLORS[seq[i]]}; }}")
        frames.append(f"{stops[-1]}% {{ fill: {LEVEL_COLORS[seq[0]]}; }}")
        kf_name = f"k{cls}"
        css_rules.append(
            f"@keyframes {kf_name} {{ {' '.join(frames)} }}\n"
            f".{cls} {{ fill: {LEVEL_COLORS[seq[0]]}; animation: {kf_name} 14s ease-in-out infinite; }}"
        )
        return cls

    rects: list[str] = []
    for x in range(cols):
        for y in range(rows):
            seq = tuple(generations[g][x][y] for g in range(len(generations)))
            cls = get_class(seq)
            rx = offset_x + x * step
            ry = pad_top + y * step
            d_info = weeks[x][y] if y < len(weeks[x]) else {"date": "", "count": 0}
            title = html.escape(f"{d_info['date']}: {d_info['count']} contributions")
            rects.append(
                f'<rect x="{rx:.1f}" y="{ry:.1f}" width="{cell_size}" height="{cell_size}" '
                f'rx="2.5" class="{cls}"><title>{title}</title></rect>'
            )

    legend_x = width - pad_x - 130
    legend_y = height - 18

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" fill="none">
  <defs>
    <style>
      .title {{ font: 600 12px/1 'SFMono-Regular', Consolas, 'Liberation Mono', Menlo, monospace; letter-spacing: 1.4px; fill: #D97757; }}
      .meta {{ font: 500 11px/1 'SFMono-Regular', Consolas, 'Liberation Mono', Menlo, monospace; fill: #9E9589; }}
      .legend {{ font: 400 10px/1 'SFMono-Regular', Consolas, 'Liberation Mono', Menlo, monospace; fill: #8C8276; }}
      {chr(10).join("      " + r for r in css_rules)}
    </style>
  </defs>

  <rect x="1" y="1" width="{width - 2}" height="{height - 2}" rx="12" fill="rgba(168, 159, 145, 0.04)" stroke="rgba(168, 159, 145, 0.25)" stroke-width="1"/>

  <text x="{pad_x}" y="28" class="title">CONWAY'S CONTRIBUTION GRID</text>
  <text x="{width - pad_x}" y="28" text-anchor="end" class="meta">{total:,} contributions · {curr_streak}d current · {longest_streak}d best</text>

  <g>
    {chr(10).join("    " + r for r in rects)}
  </g>

  <text x="{pad_x}" y="{legend_y + 8}" class="legend">Seeded from @{html.escape(username)}'s real commits (B3/S23)</text>

  <g transform="translate({legend_x}, {legend_y})">
    <text x="0" y="8" class="legend">Less</text>
    <rect x="30" y="0" width="9" height="9" rx="2" fill="{LEVEL_COLORS[0]}"/>
    <rect x="42" y="0" width="9" height="9" rx="2" fill="{LEVEL_COLORS[1]}"/>
    <rect x="54" y="0" width="9" height="9" rx="2" fill="{LEVEL_COLORS[2]}"/>
    <rect x="66" y="0" width="9" height="9" rx="2" fill="{LEVEL_COLORS[3]}"/>
    <rect x="78" y="0" width="9" height="9" rx="2" fill="{LEVEL_COLORS[4]}"/>
    <text x="93" y="8" class="legend">More</text>
  </g>
</svg>
"""
    return svg


def main() -> int:
    token = os.environ.get("GITHUB_TOKEN", "").strip()
    if token:
        weeks, total = fetch_via_graphql(USERNAME, token)
    else:
        weeks, total = fetch_via_public_html(USERNAME)

    curr_streak, longest_streak = compute_streaks(weeks)
    svg = render_svg(weeks, total, curr_streak, longest_streak, USERNAME)

    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(svg, encoding="utf-8")
    print(
        f"Generated {OUTPUT_PATH} for @{USERNAME}: "
        f"{total} contributions, {curr_streak}d current streak, {longest_streak}d longest streak."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
