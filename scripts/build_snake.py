#!/usr/bin/env python3
"""Draw an animated contribution snake from GitHub's public calendar."""

from __future__ import annotations

import json
import re
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "assets" / "snake.svg"
USER = "Tuggooo"
COLORS = ["#12202c", "#134056", "#1a6f8c", "#2eb4d4", "#e8b86d"]


def fetch_cells() -> list[dict]:
    req = urllib.request.Request(
        f"https://github.com/users/{USER}/contributions",
        headers={"User-Agent": "Mozilla/5.0"},
    )
    with urllib.request.urlopen(req, timeout=30) as response:
        html = response.read().decode("utf-8", "replace")
    cells = []
    pattern = re.compile(
        r'data-date="(\d{4}-\d{2}-\d{2})" id="contribution-day-component-(\d+)-(\d+)" data-level="(\d+)"'
    )
    for date, row, col, level in pattern.findall(html):
        cells.append(
            {"date": date, "row": int(row), "col": int(col), "level": int(level)}
        )
    if len(cells) < 300:
        raise SystemExit(f"contribution calendar looked incomplete: {len(cells)} days")
    return cells


def snake_path(cells: list[dict]) -> list[tuple[int, int]]:
    targets = sorted(
        ((c["col"], c["row"]) for c in cells if c["level"] > 0),
        key=lambda item: (item[0], item[1]),
    )
    if not targets:
        targets = [(0, 0), (8, 3), (16, 6), (24, 2), (32, 5), (40, 1), (48, 4)]
    path = [(0, 3)]
    for col, row in targets:
        last_col, last_row = path[-1]
        step = 1 if col >= last_col else -1
        for c in range(last_col, col, step):
            path.append((c, last_row))
        step = 1 if row >= last_row else -1
        for r in range(last_row, row + step, step):
            path.append((col, r))
    # close the loop along the bottom, then back to the start
    last_col, last_row = path[-1]
    for c in range(last_col, 52):
        path.append((c, last_row))
    for r in range(last_row, 7):
        path.append((52, min(r, 6)))
    for c in range(52, -1, -1):
        path.append((c, 6))
    for r in range(6, 2, -1):
        path.append((0, r))
    # drop consecutive duplicates
    cleaned = [path[0]]
    for point in path[1:]:
        if point != cleaned[-1]:
            cleaned.append(point)
    return cleaned


def main() -> None:
    cells = fetch_cells()
    by_pos = {(c["col"], c["row"]): c for c in cells}
    cols = max(c["col"] for c in cells) + 1
    width = 880
    origin_x, origin_y = 36, 46
    step = (width - origin_x * 2) / cols
    size = step - 3
    height = origin_y + 7 * step + 22

    rects = []
    for col in range(cols):
        for row in range(7):
            cell = by_pos.get((col, row))
            level = cell["level"] if cell else 0
            x = origin_x + col * step
            y = origin_y + row * step
            rects.append(
                f'<rect x="{x:.1f}" y="{y:.1f}" width="{size:.1f}" height="{size:.1f}" rx="2" fill="{COLORS[level]}"/>'
            )

    points = snake_path(cells)
    coords = [
        (
            origin_x + col * step + size / 2,
            origin_y + row * step + size / 2,
        )
        for col, row in points
    ]
    d = "M " + " L ".join(f"{x:.1f} {y:.1f}" for x, y in coords)
    duration = max(12, len(coords) * 0.18)

    body_bits = []
    for i, radius in enumerate((7.2, 6.2, 5.2, 4.2)):
        body_bits.append(
            f'''<circle r="{radius}" fill="#3dd6f5" opacity="{0.95 - i * 0.18:.2f}">
      <animateMotion dur="{duration:.1f}s" repeatCount="indefinite" begin="-{i * 0.16:.2f}s" path="{d}"/>
    </circle>'''
        )

    total = sum(1 for c in cells if c["level"])
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-label="Contribution snake for {USER}">
<title>Contribution snake for {USER}</title>
<style>
text{{font-family:ui-monospace,SFMono-Regular,Menlo,Consolas,monospace}}
</style>
<rect width="{width}" height="{height}" fill="#05080d"/>
<rect x="14" y="12" width="852" height="{height - 24}" rx="8" fill="#0b1c2b" stroke="#3dd6f5" stroke-opacity=".45"/>
<text x="36" y="30" fill="#3dd6f5" font-size="12" letter-spacing="1">PUBLIC CONTRIBUTIONS · LAST YEAR</text>
<text x="844" y="30" text-anchor="end" fill="#8b949e" font-size="12">{total} active days on the public graph</text>
{''.join(rects)}
{''.join(body_bits)}
</svg>
'''
    OUT.parent.mkdir(exist_ok=True)
    OUT.write_text(svg)
    print(f"wrote {OUT} ({len(cells)} days, {len(coords)} path points)")


if __name__ == "__main__":
    main()
