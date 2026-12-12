#!/usr/bin/env python3
"""
Generate 390px mobile SVG variants complementing the supplied Engineering Archive
desktop SVGs (preserving exact palettes, MS insignia, and section metadata).
"""

from __future__ import annotations

import html
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "assets"
FONT = "'IBM Plex Mono', 'JetBrains Mono', ui-monospace, SFMono-Regular, Menlo, Consolas, monospace"

PALETTES = {
    "dark": {
        "field": "#050907",
        "plate": "#09110E",
        "gridMinor": "#0E1D17",
        "gridMajor": "#152C23",
        "hairline": "#234B3B",
        "active": "#38A375",
        "wash": "rgba(56, 163, 117, 0.08)",
        "ink": "#DCE8E1",
        "inkSec": "#88A698",
        "datum": "#4F7A67",
        "hatch": "#1B3B2E",
    },
    "light": {
        "field": "#F5F8F6",
        "plate": "#FFFFFF",
        "gridMinor": "#E5EEE9",
        "gridMajor": "#D1E1D9",
        "hairline": "#8FB0A1",
        "active": "#136040",
        "wash": "rgba(19, 96, 64, 0.07)",
        "ink": "#0B1712",
        "inkSec": "#3D574B",
        "datum": "#5F7D6F",
        "hatch": "#C0D4CA",
    },
}


def render_ms_insignia(x: float, y: float, scale: float, p: dict[str, str]) -> str:
    ticks = []
    for deg in range(0, 360, 15):
        rad = math.radians(deg)
        major = deg % 45 == 0
        r1 = 45 if major else 48
        r2 = 52
        ticks.append(
            f'<line x1="{math.cos(rad)*r1:.1f}" y1="{math.sin(rad)*r1:.1f}" '
            f'x2="{math.cos(rad)*r2:.1f}" y2="{math.sin(rad)*r2:.1f}" '
            f'stroke="{p["active"] if major else p["datum"]}" stroke-width="{1.2 if major else 0.7}"/>'
        )
    return f"""<g transform="translate({x}, {y}) scale({scale})">
    <line x1="-58" y1="0" x2="58" y2="0" stroke="{p['hairline']}" stroke-width="0.75" stroke-dasharray="6 3 2 3"/>
    <line x1="0" y1="-58" x2="0" y2="58" stroke="{p['hairline']}" stroke-width="0.75" stroke-dasharray="6 3 2 3"/>
    <polyline points="-18,-44 -34,-44 -44,-34 -44,-18" fill="none" stroke="{p['active']}" stroke-width="1.6"/>
    <polyline points="18,-44 34,-44 44,-34 44,-18" fill="none" stroke="{p['active']}" stroke-width="1.6"/>
    <polyline points="-18,44 -34,44 -44,34 -44,18" fill="none" stroke="{p['active']}" stroke-width="1.6"/>
    <polyline points="18,44 34,44 44,34 44,18" fill="none" stroke="{p['active']}" stroke-width="1.6"/>
    {"".join(ticks)}
    <polygon points="-24,-36 24,-36 36,-24 36,24 24,36 -24,36 -36,24 -36,-24" fill="{p['plate']}" stroke="{p['hairline']}" stroke-width="1"/>
    <path d="M -25 20 L -25 -20 L -15 -20 L 0 2 L 15 -20 L 25 -20 L 25 20" fill="none" stroke="{p['ink']}" stroke-width="3.2" stroke-linejoin="miter"/>
    <path d="M 16 -10 L -14 -10 L -14 0 L 14 0 L 14 20 L -16 20" fill="none" stroke="{p['active']}" stroke-width="2.1" stroke-linejoin="miter"/>
    <rect x="-3.5" y="-3.5" width="7" height="7" transform="rotate(45)" fill="{p['active']}" stroke="{p['field']}" stroke-width="1"/>
  </g>"""


def render_projection_symbol(x: float, y: float, p: dict[str, str]) -> str:
    return f"""<g transform="translate({x}, {y})">
    <line x1="0" y1="10" x2="48" y2="10" stroke="{p['datum']}" stroke-width="0.65" stroke-dasharray="5 2 1.5 2"/>
    <line x1="36" y1="0" x2="36" y2="20" stroke="{p['datum']}" stroke-width="0.65" stroke-dasharray="5 2 1.5 2"/>
    <polygon points="4,6 20,3 20,17 4,14" fill="none" stroke="{p['inkSec']}" stroke-width="1"/>
    <circle cx="36" cy="10" r="7" fill="none" stroke="{p['inkSec']}" stroke-width="1"/>
    <circle cx="36" cy="10" r="3.5" fill="none" stroke="{p['inkSec']}" stroke-width="1"/>
  </g>"""


def via_pad(x: float, y: float, p: dict[str, str], active: bool = True) -> str:
    return (
        f'<circle cx="{x}" cy="{y}" r="3.2" fill="{p["field"]}" stroke="{p["active"] if active else p["hairline"]}" stroke-width="1.2"/>'
        f'<circle cx="{x}" cy="{y}" r="1.1" fill="{p["active"] if active else p["datum"]}"/>'
    )


def render_hero_mobile(theme: str, p: dict[str, str]) -> str:
    uid = f"hero-mob-{theme}"
    top_ticks = "".join(
        f'<line x1="{tx}" y1="10" x2="{tx}" y2="{10 + (6 if tx % 64 == 0 else (4 if tx % 32 == 0 else 2.2))}" '
        f'stroke="{p["datum"] if tx % 64 == 0 else p["hairline"]}" stroke-width="0.7"/>'
        for tx in range(16, 375, 8)
    )
    return f"""<svg viewBox="0 0 390 420" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="MS Engineering Archive — Mobile Technical Blueprint Header">
  <defs>
    <pattern id="{uid}-g16" width="16" height="16" patternUnits="userSpaceOnUse">
      <path d="M 16 0 L 0 0 0 16" fill="none" stroke="{p['gridMinor']}" stroke-width="0.6"/>
    </pattern>
    <pattern id="{uid}-g64" width="64" height="64" patternUnits="userSpaceOnUse">
      <rect width="64" height="64" fill="url(#{uid}-g16)"/>
      <path d="M 64 0 L 0 0 0 64" fill="none" stroke="{p['gridMajor']}" stroke-width="0.85"/>
    </pattern>
    <pattern id="{uid}-hatch" width="7" height="7" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">
      <line x1="0" y1="0" x2="0" y2="7" stroke="{p['hatch']}" stroke-width="1.2"/>
    </pattern>
    <pattern id="{uid}-hatch-rev" width="7" height="7" patternUnits="userSpaceOnUse" patternTransform="rotate(-45)">
      <line x1="0" y1="0" x2="0" y2="7" stroke="{p['hatch']}" stroke-width="1.0"/>
    </pattern>
  </defs>
  <rect width="390" height="420" fill="{p['field']}"/>
  <rect x="10" y="10" width="370" height="400" fill="url(#{uid}-g64)" stroke="{p['hairline']}" stroke-width="1"/>
  {top_ticks}
  <polyline points="4,22 4,4 22,4" fill="none" stroke="{p['active']}" stroke-width="1.6"/>
  <polyline points="368,4 386,4 386,22" fill="none" stroke="{p['active']}" stroke-width="1.6"/>
  <polyline points="4,398 4,416 22,416" fill="none" stroke="{p['active']}" stroke-width="1.6"/>
  <polyline points="368,416 386,416 386,398" fill="none" stroke="{p['active']}" stroke-width="1.6"/>

  <rect x="10" y="10" width="370" height="24" fill="{p['plate']}" stroke="{p['hairline']}" stroke-width="0.9"/>
  <text x="20" y="26" font-family="{FONT}" font-size="9.5" font-weight="600" letter-spacing="1" fill="{p['active']}">DOC.NO // MS-LAB-01</text>
  <text x="370" y="26" text-anchor="end" font-family="{FONT}" font-size="9.5" letter-spacing="1" fill="{p['datum']}">REV.2026</text>

  {render_ms_insignia(56, 84, 0.68, p)}
  <text x="108" y="76" font-family="{FONT}" font-size="20" font-weight="700" letter-spacing="1.1" fill="{p['ink']}">MANPREET SINGH</text>
  <line x1="108" y1="86" x2="366" y2="86" stroke="{p['active']}" stroke-width="1.2"/>
  <text x="108" y="102" font-family="{FONT}" font-size="9" font-weight="500" letter-spacing="0.5" fill="{p['inkSec']}">SYSTEMS / AI RESEARCH / QUANT</text>

  <g transform="translate(22, 138)">
    <rect x="0" y="0" width="102" height="40" fill="{p['plate']}" stroke="{p['hairline']}" stroke-width="1"/>
    <rect x="0" y="0" width="3" height="40" fill="{p['active']}"/>
    <text x="10" y="15" font-family="{FONT}" font-size="8.5" fill="{p['active']}">[01]</text>
    <text x="10" y="31" font-family="{FONT}" font-size="10" font-weight="600" fill="{p['ink']}">SYSTEMS</text>

    <rect x="112" y="0" width="124" height="40" fill="{p['plate']}" stroke="{p['hairline']}" stroke-width="1"/>
    <rect x="112" y="0" width="3" height="40" fill="{p['active']}"/>
    <text x="122" y="15" font-family="{FONT}" font-size="8.5" fill="{p['active']}">[02]</text>
    <text x="122" y="31" font-family="{FONT}" font-size="9.5" font-weight="600" fill="{p['ink']}">INTELLIGENCE</text>

    <rect x="246" y="0" width="100" height="40" fill="{p['plate']}" stroke="{p['hairline']}" stroke-width="1"/>
    <rect x="246" y="0" width="3" height="40" fill="{p['active']}"/>
    <text x="256" y="15" font-family="{FONT}" font-size="8.5" fill="{p['active']}">[03]</text>
    <text x="256" y="31" font-family="{FONT}" font-size="10" font-weight="600" fill="{p['ink']}">RESEARCH</text>
  </g>

  <line x1="10" y1="194" x2="380" y2="194" stroke="{p['hairline']}" stroke-width="1"/>
  <text x="22" y="212" font-family="{FONT}" font-size="9" font-weight="600" letter-spacing="1" fill="{p['active']}">SECTION A-A // MECHANISM &amp; BUS</text>

  <g transform="translate(132, 286)">
    <line x1="-68" y1="0" x2="68" y2="0" stroke="{p['datum']}" stroke-width="0.75" stroke-dasharray="6 3 2 3"/>
    <line x1="0" y1="-64" x2="0" y2="64" stroke="{p['datum']}" stroke-width="0.75" stroke-dasharray="6 3 2 3"/>
    <polygon points="-22,-52 22,-52 52,-22 52,22 22,52 -22,52 -52,22 -52,-22" fill="url(#{uid}-hatch)" stroke="{p['hairline']}" stroke-width="1.2"/>
    <circle cx="0" cy="0" r="38" fill="{p['field']}" stroke="{p['active']}" stroke-width="1.2"/>
    <circle cx="0" cy="0" r="28" fill="url(#{uid}-hatch-rev)" stroke="{p['hairline']}" stroke-width="1"/>
    <circle cx="0" cy="0" r="16" fill="{p['plate']}" stroke="{p['ink']}" stroke-width="1.3"/>
    <circle cx="0" cy="0" r="6" fill="none" stroke="{p['active']}" stroke-width="1.1"/>
    <circle cx="0" cy="0" r="2" fill="{p['active']}"/>
    <rect x="-7" y="-61" width="14" height="11" fill="{p['plate']}" stroke="{p['active']}" stroke-width="0.9"/>
    <text x="0" y="-53" text-anchor="middle" font-family="{FONT}" font-size="8" font-weight="600" fill="{p['active']}">A</text>
  </g>

  <path d="M 184 270 L 236 270 L 248 258 L 288 258" fill="none" stroke="{p['active']}" stroke-width="1.2"/>
  <path d="M 184 282 L 240 282 L 252 276 L 288 276" fill="none" stroke="{p['hairline']}" stroke-width="1.1"/>
  <path d="M 184 294 L 240 294 L 252 294 L 288 294" fill="none" stroke="{p['hairline']}" stroke-width="1.1"/>
  <path d="M 184 306 L 236 306 L 248 312 L 288 312" fill="none" stroke="{p['active']}" stroke-width="1.2"/>
  {via_pad(236, 270, p, True)}
  {via_pad(240, 282, p, False)}
  {via_pad(240, 294, p, False)}
  {via_pad(236, 306, p, True)}

  <rect x="288" y="246" width="68" height="78" fill="{p['plate']}" stroke="{p['hairline']}" stroke-width="1"/>
  <text x="322" y="281" text-anchor="middle" font-family="{FONT}" font-size="9" font-weight="600" fill="{p['ink']}">BUS.01</text>
  <text x="322" y="295" text-anchor="middle" font-family="{FONT}" font-size="9" fill="{p['active']}">// IO</text>

  <rect x="10" y="366" width="370" height="44" fill="{p['plate']}" stroke="{p['hairline']}" stroke-width="0.9"/>
  <line x1="298" y1="366" x2="298" y2="410" stroke="{p['hairline']}" stroke-width="0.9"/>
  <text x="20" y="384" font-family="{FONT}" font-size="9" fill="{p['datum']}">DE ANZA -&gt; SJSU</text>
  <text x="20" y="400" font-family="{FONT}" font-size="9" fill="{p['inkSec']}">ISO THIRD-ANGLE // +/- 0.01 MM</text>
  {render_projection_symbol(315, 378, p)}
</svg>"""


def render_divider_mobile(num: str, title: str, right_tag: str, p: dict[str, str]) -> str:
    return f"""<svg viewBox="0 0 390 38" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="{html.escape(num)} {html.escape(title)}">
  <rect width="390" height="38" fill="{p['field']}"/>
  <line x1="0" y1="36" x2="390" y2="36" stroke="{p['hairline']}" stroke-width="1"/>
  <rect x="0" y="6" width="4" height="30" fill="{p['active']}"/>
  <polygon points="0,36 96,36 104,28 0,28" fill="{p['wash']}"/>
  <text x="14" y="24" font-family="{FONT}" font-size="10.5" font-weight="700" letter-spacing="0.5" fill="{p['ink']}">{html.escape(num)} // {html.escape(title)}</text>
  <text x="382" y="24" text-anchor="end" font-family="{FONT}" font-size="8.5" letter-spacing="0.5" fill="{p['datum']}">{html.escape(right_tag)}</text>
</svg>"""


def render_footer_mobile(p: dict[str, str]) -> str:
    return f"""<svg viewBox="0 0 390 92" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="End of Document — MS-LAB-01">
  <rect width="390" height="92" fill="{p['field']}"/>
  <line x1="0" y1="32" x2="152" y2="32" stroke="{p['hairline']}" stroke-width="1"/>
  <line x1="238" y1="32" x2="390" y2="32" stroke="{p['hairline']}" stroke-width="1"/>
  <line x1="110" y1="32" x2="152" y2="32" stroke="{p['active']}" stroke-width="1.4"/>
  <line x1="238" y1="32" x2="280" y2="32" stroke="{p['active']}" stroke-width="1.4"/>
  {render_ms_insignia(195, 32, 0.48, p)}
  <text x="12" y="80" font-family="{FONT}" font-size="9.5" letter-spacing="0.9" fill="{p['datum']}">END OF DOC // MS-LAB-01 // MANPREETS2</text>
  {render_projection_symbol(334, 66, p)}
</svg>"""


def main() -> None:
    dividers = [
        ("divider-01-systems", "01", "ENGINEERED SYSTEMS", "FIG. 1.1 - 1.7"),
        ("divider-02-capabilities", "02", "TECHNICAL CAPABILITIES", "SPEC. 2.1"),
        ("divider-03-standards", "03", "OPERATING STANDARDS", "STD. 3.1 - 3.4"),
    ]
    for theme, p in PALETTES.items():
        (ASSETS / f"hero-archive-mobile-{theme}.svg").write_text(render_hero_mobile(theme, p) + "\n", encoding="utf-8")
        (ASSETS / f"footer-seal-mobile-{theme}.svg").write_text(render_footer_mobile(p) + "\n", encoding="utf-8")
        for stem, num, title, tag in dividers:
            (ASSETS / f"{stem}-mobile-{theme}.svg").write_text(render_divider_mobile(num, title, tag, p) + "\n", encoding="utf-8")
    print("Generated 10 mobile SVG variants in assets/")


if __name__ == "__main__":
    main()
