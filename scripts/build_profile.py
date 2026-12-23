#!/usr/bin/env python3
"""Generate the animated SVG panels used by the profile README."""

from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "assets"

STYLE = """
text{font-family:ui-monospace,SFMono-Regular,Menlo,Consolas,monospace}
.dim{fill:#8b949e}.cy{fill:#3dd6f5}.fg{fill:#d7e2ea}.gd{fill:#e8b86d}.gr{fill:#3fb950}
@keyframes fadein{from{opacity:0;transform:translateY(6px)}to{opacity:1;transform:none}}
@keyframes blink{0%,49%{opacity:1}50%,100%{opacity:0}}
@keyframes pulse{0%,100%{opacity:1}50%{opacity:.3}}
@keyframes wave{from{transform:translateX(0)}to{transform:translateX(-440px)}}
@keyframes scan{from{transform:translateY(-40px)}to{transform:translateY(360px)}}
.ln{animation:fadein .45s ease-out both}
.cursor{animation:blink 1.05s step-end infinite}
.dot{animation:pulse 1.8s ease-in-out infinite}
.wave{animation:wave 8s linear infinite}
.scan{animation:scan 5.5s linear infinite}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
"""


def svg(width, height, title, body, extra_style=""):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-label="{title}">
<title>{title}</title>
<style>{STYLE}{extra_style}</style>
{body}
</svg>
'''


def header():
    body = '''
<defs>
  <pattern id="grid" width="36" height="36" patternUnits="userSpaceOnUse">
    <path d="M36 0H0V36" fill="none" stroke="#3dd6f5" stroke-opacity=".07"/>
  </pattern>
  <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0%" stop-color="#071018"/>
    <stop offset="55%" stop-color="#0b1c2b"/>
    <stop offset="100%" stop-color="#10283a"/>
  </linearGradient>
  <clipPath id="frame"><rect x="14" y="14" width="852" height="292" rx="8"/></clipPath>
</defs>
<rect width="880" height="320" fill="#05080d"/>
<rect x="14" y="14" width="852" height="292" rx="8" fill="url(#bg)"/>
<rect x="14" y="14" width="852" height="292" rx="8" fill="url(#grid)"/>
<g clip-path="url(#frame)">
  <rect class="scan" x="14" y="0" width="852" height="28" fill="#3dd6f5" opacity=".05"/>
  <g class="wave">
    <path d="M0 268 C 110 238, 220 298, 330 268 S 550 238, 660 268 S 880 298, 990 268 S 1210 238, 1320 268 V 320 H 0 Z" fill="#12344a" opacity=".9"/>
    <path d="M0 284 C 110 258, 220 310, 330 284 S 550 258, 660 284 S 880 310, 990 284 S 1210 258, 1320 284 V 320 H 0 Z" fill="#1a4a6b" opacity=".85"/>
  </g>
</g>
<rect x="14" y="14" width="852" height="292" rx="8" fill="none" stroke="#3dd6f5" stroke-opacity=".55"/>
<path d="M14 48 H866" stroke="#3dd6f5" stroke-opacity=".35"/>
<text x="32" y="37" class="cy" font-size="12" letter-spacing="1.2">SYS://GGWALL // NODE:LISBON</text>
<circle class="dot" cx="690" cy="32" r="4" fill="#3fb950"/>
<text x="704" y="37" class="dim" font-size="12" letter-spacing="1">ONLINE · OPERATIONS</text>
<g class="ln" style="animation-delay:.15s">
  <text x="36" y="86" font-size="15"><tspan class="gr">$</tspan><tspan class="dim"> whoami</tspan></text>
</g>
<g class="ln" style="animation-delay:.45s">
  <text x="36" y="142" fill="#3dd6f5" opacity=".35" font-size="34" font-weight="700">GONÇALO GABRIEL BARREIRA</text>
  <text x="38" y="140" fill="#e8b86d" opacity=".55" font-size="34" font-weight="700">GONÇALO GABRIEL BARREIRA</text>
  <text x="36" y="140" fill="#f4efe6" font-size="34" font-weight="700">GONÇALO GABRIEL BARREIRA</text>
</g>
<g class="ln" style="animation-delay:.8s">
  <text x="36" y="176" class="fg" font-size="15"><tspan class="cy">&gt;&gt;</tspan> Gabriel · GGWall · Lisbon</text>
</g>
<g class="ln" style="animation-delay:1.05s">
  <text x="36" y="200" class="fg" font-size="15"><tspan class="cy">&gt;&gt;</tspan> operations, tracking, and tools I actually use</text>
</g>
<g class="ln" style="animation-delay:1.3s">
  <text x="36" y="224" class="fg" font-size="15"><tspan class="cy">&gt;&gt;</tspan> portfolios, personal systems, and Unity experiments</text>
</g>
<g class="ln" style="animation-delay:1.55s">
  <text x="36" y="252" class="gr" font-size="15">$</text>
  <rect class="cursor" x="54" y="239" width="10" height="16" fill="#3dd6f5"/>
</g>
'''
    return svg(880, 320, "Gonçalo Gabriel Barreira, GGWall, Lisbon", body)


def section(label, index):
    body = f'''
<rect width="880" height="46" fill="#05080d"/>
<text x="8" y="28" class="cy" font-size="16">~/{label}</text>
<text x="872" y="28" text-anchor="end" class="dim" font-size="13">// {index}</text>
<path d="M8 38 H872" stroke="#3dd6f5" stroke-opacity=".35"/>
'''
    return svg(880, 46, label, body)


def card(filename, title, tag, lines, stack):
    text = "\n".join(
        f'<text x="36" y="{78 + i * 22}" class="fg" font-size="16">{line}</text>'
        for i, line in enumerate(lines)
    )
    body = f'''
<defs>
  <pattern id="grid" width="28" height="28" patternUnits="userSpaceOnUse">
    <path d="M28 0H0V28" fill="none" stroke="#3dd6f5" stroke-opacity=".06"/>
  </pattern>
</defs>
<rect width="880" height="168" fill="#05080d"/>
<g class="ln">
  <path d="M16 12 H840 L864 36 V156 H40 L16 132 Z" fill="#0b1c2b"/>
  <path d="M16 12 H840 L864 36 V156 H40 L16 132 Z" fill="url(#grid)"/>
  <path d="M16 12 H840 L864 36 V156 H40 L16 132 Z" fill="none" stroke="#3dd6f5" stroke-opacity=".5"/>
  <path d="M840 12 L864 36" stroke="#3dd6f5" stroke-width="2"/>
  <text x="36" y="46" class="cy" font-size="22" font-weight="700">{title}</text>
  <rect x="{820 - (28 + len(tag) * 9):.0f}" y="28" width="{28 + len(tag) * 9:.0f}" height="22" fill="none" stroke="#e8b86d" stroke-opacity=".9"/>
  <text x="{820 - (28 + len(tag) * 9) + 12:.0f}" y="44" class="gd" font-size="13" letter-spacing="1">{tag}</text>
  {text}
  <text x="820" y="140" text-anchor="end" class="dim" font-size="14">{stack}</text>
</g>
'''
    (ASSETS / filename).write_text(svg(880, 168, title, body))


def stack():
    rows = [
        ("languages", ["TypeScript", "JavaScript", "Java", "C#", "Python", "HTML", "CSS"]),
        ("apps", ["Next.js", "React", "Tailwind", "Electron", "Tauri", "Unity"]),
        ("data", ["PostgreSQL", "Prisma", "Supabase", "Git", "GitHub", "Maven"]),
    ]
    parts = ['<rect width="880" height="168" fill="#05080d"/>']
    y = 28
    for label, items in rows:
        parts.append(f'<text x="12" y="{y + 16}" class="dim" font-size="13">{label} ›</text>')
        widths = [22 + len(item) * 8 for item in items]
        row_w = sum(widths) + 8 * (len(items) - 1)
        x = 130 + max(0, (730 - row_w) / 2)
        for item, w in zip(items, widths):
            parts.append(
                f'<rect x="{x:.1f}" y="{y}" width="{w}" height="26" rx="4" fill="#0b1c2b" stroke="#3dd6f5" stroke-opacity=".45"/>'
                f'<text x="{x + 11:.1f}" y="{y + 18}" class="fg" font-size="12">{item}</text>'
            )
            x += w + 8
        y += 46
    return svg(880, 168, "Stack", "\n".join(parts))


def footer():
    body = '''
<rect width="880" height="78" fill="#05080d"/>
<g class="wave">
  <path d="M0 28 C 110 8, 220 48, 330 28 S 550 8, 660 28 S 880 48, 990 28 S 1210 8, 1320 28 V 78 H 0 Z" fill="#10283a"/>
</g>
<text x="440" y="58" text-anchor="middle" class="dim" font-size="13">connection closed · GGWall · Lisbon</text>
'''
    return svg(880, 78, "Footer", body)


def main():
    ASSETS.mkdir(exist_ok=True)
    (ASSETS / "header.svg").write_text(header())
    (ASSETS / "about.svg").write_text(section("about", "01"))
    (ASSETS / "projects.svg").write_text(section("projects", "02"))
    (ASSETS / "stack-title.svg").write_text(section("stack", "03"))
    (ASSETS / "activity.svg").write_text(section("activity", "04"))
    (ASSETS / "stack.svg").write_text(stack())
    (ASSETS / "footer.svg").write_text(footer())
    card(
        "card-portfolio.svg",
        "Portfolio Tracker Max",
        "DESKTOP",
        [
            "Personal edition of Portfolio Performance.",
            "Tracks investments, cash, rent, and returns.",
            "Adds Trading 212 CSV import.",
        ],
        "Java · Maven · Desktop",
    )
    card(
        "card-systems.svg",
        "Personal systems",
        "OPERATIONS",
        [
            "Commitments, reminders, and training logs.",
            "A command center for what still needs doing.",
            "Built for daily follow-through.",
        ],
        "TypeScript · Next.js · Tauri",
    )
    card(
        "card-apps.svg",
        "Web and desktop apps",
        "INTERFACES",
        [
            "Next.js and React when a browser fits.",
            "Electron or a native window when it does not.",
            "Clear status, then the useful shortcuts.",
        ],
        "React · Electron · Tailwind",
    )
    card(
        "card-unity.svg",
        "Unity experiments",
        "PLAY",
        [
            "Unity 6 survivor-style prototypes.",
            "Movement, dash, scenes, and iteration.",
            "A clean project layout to keep building.",
        ],
        "Unity 6 · C# · Python",
    )
    print(f"wrote assets in {ASSETS}")


if __name__ == "__main__":
    main()
