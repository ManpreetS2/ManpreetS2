#!/usr/bin/env python3
"""
Generate ManpreetS2 Engineering Archive SVGs (MS-LAB-01 — Simplified Pass):
- Rebalanced desktop & mobile hero blueprints without MS insignia
- Simplified desktop & mobile footer seals without MS insignia
- Mobile section dividers (01 Systems, 02 Capabilities)
- Verified technology icon plates (dark & light emerald laboratory style)
"""

from __future__ import annotations

import html
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "assets"
ICONS = ASSETS / "icons"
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


def svg_grid_defs(uid: str, p: dict[str, str]) -> str:
    return f"""<defs>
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
  </defs>"""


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


def render_hero_desktop(theme: str, p: dict[str, str]) -> str:
    uid = f"hero-{theme}"
    top_ticks = "".join(
        f'<line x1="{tx}" y1="12" x2="{tx}" y2="{12 + (7 if tx % 64 == 0 else (4.5 if tx % 32 == 0 else 2.5))}" '
        f'stroke="{p["datum"] if tx % 64 == 0 else p["hairline"]}" stroke-width="{0.9 if tx % 64 == 0 else 0.6}"/>'
        for tx in range(20, 877, 8)
    )
    left_ticks = "".join(
        f'<line x1="12" y1="{ty}" x2="{12 + (7 if ty % 64 == 0 else (4.5 if ty % 32 == 0 else 2.5))}" y2="{ty}" '
        f'stroke="{p["datum"] if ty % 64 == 0 else p["hairline"]}" stroke-width="{0.9 if ty % 64 == 0 else 0.6}"/>'
        for ty in range(20, 301, 8)
    )

    return f"""<svg viewBox="0 0 896 320" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="MS Engineering Archive — Technical Blueprint Header">
  {svg_grid_defs(uid, p)}
  <rect width="896" height="320" fill="{p['field']}"/>
  <rect x="12" y="12" width="872" height="296" fill="url(#{uid}-g64)" stroke="{p['hairline']}" stroke-width="1"/>
  {top_ticks}
  {left_ticks}
  <polyline points="6,24 6,6 24,6" fill="none" stroke="{p['active']}" stroke-width="1.6"/>
  <polyline points="872,6 890,6 890,24" fill="none" stroke="{p['active']}" stroke-width="1.6"/>
  <polyline points="6,296 6,314 24,314" fill="none" stroke="{p['active']}" stroke-width="1.6"/>
  <polyline points="872,314 890,314 890,296" fill="none" stroke="{p['active']}" stroke-width="1.6"/>

  <rect x="12" y="12" width="872" height="26" fill="{p['plate']}" stroke="{p['hairline']}" stroke-width="0.9"/>
  <text x="26" y="29" font-family="{FONT}" font-size="10.5" font-weight="600" letter-spacing="1.2" fill="{p['active']}">DOC.NO // MS-LAB-01</text>
  <text x="448" y="29" text-anchor="middle" font-family="{FONT}" font-size="10.5" letter-spacing="1.4" fill="{p['inkSec']}">ARCHIVE: MANPREETS2</text>
  <text x="870" y="29" text-anchor="end" font-family="{FONT}" font-size="10.5" letter-spacing="1.2" fill="{p['datum']}">SCALE 1:1 // REV.2026</text>

  <line x1="556" y1="38" x2="556" y2="308" stroke="{p['hairline']}" stroke-width="1"/>

  <!-- Balanced Left-Center Zone (no insignia): Nameplate, Rule, Subtitle, Index Cells, Origin -->
  <text x="36" y="110" font-family="{FONT}" font-size="38" font-weight="700" letter-spacing="2.2" fill="{p['ink']}">MANPREET SINGH</text>
  <line x1="36" y1="126" x2="528" y2="126" stroke="{p['active']}" stroke-width="1.4"/>
  <text x="36" y="148" font-family="{FONT}" font-size="10.5" font-weight="500" letter-spacing="0.8" fill="{p['inkSec']}">SOFTWARE SYSTEMS / AI RESEARCH / QUANTITATIVE INFRASTRUCTURE</text>

  <g transform="translate(36, 194)">
    <rect x="0" y="0" width="154" height="44" fill="{p['plate']}" stroke="{p['hairline']}" stroke-width="1"/>
    <rect x="0" y="0" width="4" height="44" fill="{p['active']}"/>
    <text x="14" y="17" font-family="{FONT}" font-size="9.5" fill="{p['active']}">[01]</text>
    <text x="14" y="34" font-family="{FONT}" font-size="12.5" font-weight="600" letter-spacing="1.2" fill="{p['ink']}">SYSTEMS</text>

    <rect x="169" y="0" width="154" height="44" fill="{p['plate']}" stroke="{p['hairline']}" stroke-width="1"/>
    <rect x="169" y="0" width="4" height="44" fill="{p['active']}"/>
    <text x="183" y="17" font-family="{FONT}" font-size="9.5" fill="{p['active']}">[02]</text>
    <text x="183" y="34" font-family="{FONT}" font-size="12.5" font-weight="600" letter-spacing="1.2" fill="{p['ink']}">INTELLIGENCE</text>

    <rect x="338" y="0" width="154" height="44" fill="{p['plate']}" stroke="{p['hairline']}" stroke-width="1"/>
    <rect x="338" y="0" width="4" height="44" fill="{p['active']}"/>
    <text x="352" y="17" font-family="{FONT}" font-size="9.5" fill="{p['active']}">[03]</text>
    <text x="352" y="34" font-family="{FONT}" font-size="12.5" font-weight="600" letter-spacing="1.2" fill="{p['ink']}">RESEARCH</text>
  </g>

  <line x1="36" y1="266" x2="528" y2="266" stroke="{p['hairline']}" stroke-width="0.8"/>
  <text x="36" y="288" font-family="{FONT}" font-size="10.5" letter-spacing="1.1" fill="{p['datum']}">DE ANZA COLLEGE -&gt; SAN JOSE STATE UNIVERSITY</text>

  <!-- Right Zone: Mechanical Cross-Section & PCB Bus -->
  <text x="572" y="58" font-family="{FONT}" font-size="9.5" font-weight="600" letter-spacing="1.2" fill="{p['active']}">SECTION A-A // MECHANISM &amp; BUS</text>
  <g transform="translate(672, 154)">
    <line x1="-88" y1="0" x2="88" y2="0" stroke="{p['datum']}" stroke-width="0.75" stroke-dasharray="8 3 2 3"/>
    <line x1="0" y1="-82" x2="0" y2="82" stroke="{p['datum']}" stroke-width="0.75" stroke-dasharray="8 3 2 3"/>
    <polygon points="-28,-66 28,-66 66,-28 66,28 28,66 -28,66 -66,28 -66,-28" fill="url(#{uid}-hatch)" stroke="{p['hairline']}" stroke-width="1.2"/>
    <circle cx="0" cy="0" r="48" fill="{p['field']}" stroke="{p['active']}" stroke-width="1.2"/>
    <circle cx="0" cy="0" r="36" fill="url(#{uid}-hatch-rev)" stroke="{p['hairline']}" stroke-width="1"/>
    <circle cx="0" cy="0" r="20" fill="{p['plate']}" stroke="{p['ink']}" stroke-width="1.3"/>
    <circle cx="0" cy="0" r="8" fill="none" stroke="{p['active']}" stroke-width="1.1"/>
    <circle cx="0" cy="0" r="2.2" fill="{p['active']}"/>
    <line x1="-34" y1="-34" x2="-58" y2="-58" stroke="{p['datum']}" stroke-width="0.8"/>
    <line x1="-58" y1="-58" x2="-92" y2="-58" stroke="{p['datum']}" stroke-width="0.8"/>
    <text x="-90" y="-62" font-family="{FONT}" font-size="9" fill="{p['inkSec']}">&#216; 48.0</text>
    <line x1="14" y1="14" x2="36" y2="36" stroke="{p['datum']}" stroke-width="0.8"/>
    <line x1="36" y1="36" x2="72" y2="36" stroke="{p['datum']}" stroke-width="0.8"/>
    <text x="38" y="32" font-family="{FONT}" font-size="9" fill="{p['inkSec']}">R 14.2</text>
    <rect x="-8" y="-79" width="16" height="12" fill="{p['plate']}" stroke="{p['active']}" stroke-width="0.9"/>
    <text x="0" y="-70" text-anchor="middle" font-family="{FONT}" font-size="8.5" font-weight="600" fill="{p['active']}">A</text>
  </g>

  <path d="M 738 134 L 774 134 L 788 120 L 814 120" fill="none" stroke="{p['active']}" stroke-width="1.2"/>
  <path d="M 738 148 L 778 148 L 792 138 L 814 138" fill="none" stroke="{p['hairline']}" stroke-width="1.1"/>
  <path d="M 738 162 L 778 162 L 792 156 L 814 156" fill="none" stroke="{p['hairline']}" stroke-width="1.1"/>
  <path d="M 738 176 L 774 176 L 788 174 L 814 174" fill="none" stroke="{p['active']}" stroke-width="1.2"/>
  {via_pad(774, 134, p, True)}
  {via_pad(778, 148, p, False)}
  {via_pad(778, 162, p, False)}
  {via_pad(774, 176, p, True)}

  <rect x="814" y="106" width="54" height="82" fill="{p['plate']}" stroke="{p['hairline']}" stroke-width="1"/>
  <line x1="814" y1="120" x2="824" y2="120" stroke="{p['active']}" stroke-width="1.4"/>
  <line x1="814" y1="138" x2="824" y2="138" stroke="{p['datum']}" stroke-width="1.4"/>
  <line x1="814" y1="156" x2="824" y2="156" stroke="{p['datum']}" stroke-width="1.4"/>
  <line x1="814" y1="174" x2="824" y2="174" stroke="{p['active']}" stroke-width="1.4"/>
  <text x="841" y="143" text-anchor="middle" font-family="{FONT}" font-size="8.5" font-weight="600" fill="{p['ink']}">BUS.01</text>
  <text x="841" y="156" text-anchor="middle" font-family="{FONT}" font-size="8.5" fill="{p['active']}">// IO</text>

  <rect x="556" y="264" width="328" height="44" fill="{p['plate']}" stroke="{p['hairline']}" stroke-width="0.9"/>
  <line x1="786" y1="264" x2="786" y2="308" stroke="{p['hairline']}" stroke-width="0.9"/>
  <text x="570" y="282" font-family="{FONT}" font-size="9.5" fill="{p['datum']}">PROJECTION: ISO THIRD-ANGLE</text>
  <text x="570" y="298" font-family="{FONT}" font-size="9.5" fill="{p['inkSec']}">TOLERANCE: +/- 0.01 // UNITS: MM</text>
  {render_projection_symbol(810, 276, p)}
</svg>"""


def render_hero_mobile(theme: str, p: dict[str, str]) -> str:
    uid = f"hero-mob-{theme}"
    top_ticks = "".join(
        f'<line x1="{tx}" y1="10" x2="{tx}" y2="{10 + (6 if tx % 64 == 0 else (4 if tx % 32 == 0 else 2.2))}" '
        f'stroke="{p["datum"] if tx % 64 == 0 else p["hairline"]}" stroke-width="0.7"/>'
        for tx in range(16, 375, 8)
    )
    return f"""<svg viewBox="0 0 390 396" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="MS Engineering Archive — Mobile Technical Blueprint Header">
  {svg_grid_defs(uid, p)}
  <rect width="390" height="396" fill="{p['field']}"/>
  <rect x="10" y="10" width="370" height="376" fill="url(#{uid}-g64)" stroke="{p['hairline']}" stroke-width="1"/>
  {top_ticks}
  <polyline points="4,22 4,4 22,4" fill="none" stroke="{p['active']}" stroke-width="1.6"/>
  <polyline points="368,4 386,4 386,22" fill="none" stroke="{p['active']}" stroke-width="1.6"/>
  <polyline points="4,374 4,392 22,392" fill="none" stroke="{p['active']}" stroke-width="1.6"/>
  <polyline points="368,392 386,392 386,374" fill="none" stroke="{p['active']}" stroke-width="1.6"/>

  <rect x="10" y="10" width="370" height="24" fill="{p['plate']}" stroke="{p['hairline']}" stroke-width="0.9"/>
  <text x="20" y="26" font-family="{FONT}" font-size="9.5" font-weight="600" letter-spacing="1" fill="{p['active']}">DOC.NO // MS-LAB-01</text>
  <text x="370" y="26" text-anchor="end" font-family="{FONT}" font-size="9.5" letter-spacing="1" fill="{p['datum']}">REV.2026</text>

  <!-- Rebalanced Mobile Header (no insignia) -->
  <text x="22" y="68" font-family="{FONT}" font-size="25" font-weight="700" letter-spacing="1.6" fill="{p['ink']}">MANPREET SINGH</text>
  <line x1="22" y1="80" x2="368" y2="80" stroke="{p['active']}" stroke-width="1.3"/>
  <text x="22" y="98" font-family="{FONT}" font-size="9" font-weight="500" letter-spacing="0.6" fill="{p['inkSec']}">SOFTWARE SYSTEMS / AI RESEARCH / QUANT</text>

  <g transform="translate(22, 118)">
    <rect x="0" y="0" width="106" height="38" fill="{p['plate']}" stroke="{p['hairline']}" stroke-width="1"/>
    <rect x="0" y="0" width="3" height="38" fill="{p['active']}"/>
    <text x="10" y="14" font-family="{FONT}" font-size="8.5" fill="{p['active']}">[01]</text>
    <text x="10" y="29" font-family="{FONT}" font-size="10" font-weight="600" fill="{p['ink']}">SYSTEMS</text>

    <rect x="116" y="0" width="120" height="38" fill="{p['plate']}" stroke="{p['hairline']}" stroke-width="1"/>
    <rect x="116" y="0" width="3" height="38" fill="{p['active']}"/>
    <text x="126" y="14" font-family="{FONT}" font-size="8.5" fill="{p['active']}">[02]</text>
    <text x="126" y="29" font-family="{FONT}" font-size="9.5" font-weight="600" fill="{p['ink']}">INTELLIGENCE</text>

    <rect x="246" y="0" width="100" height="38" fill="{p['plate']}" stroke="{p['hairline']}" stroke-width="1"/>
    <rect x="246" y="0" width="3" height="38" fill="{p['active']}"/>
    <text x="256" y="14" font-family="{FONT}" font-size="8.5" fill="{p['active']}">[03]</text>
    <text x="256" y="29" font-family="{FONT}" font-size="10" font-weight="600" fill="{p['ink']}">RESEARCH</text>
  </g>

  <line x1="10" y1="172" x2="380" y2="172" stroke="{p['hairline']}" stroke-width="1"/>
  <text x="22" y="190" font-family="{FONT}" font-size="9" font-weight="600" letter-spacing="1" fill="{p['active']}">SECTION A-A // MECHANISM &amp; BUS</text>

  <g transform="translate(132, 262)">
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

  <path d="M 184 246 L 236 246 L 248 234 L 288 234" fill="none" stroke="{p['active']}" stroke-width="1.2"/>
  <path d="M 184 258 L 240 258 L 252 252 L 288 252" fill="none" stroke="{p['hairline']}" stroke-width="1.1"/>
  <path d="M 184 270 L 240 270 L 252 270 L 288 270" fill="none" stroke="{p['hairline']}" stroke-width="1.1"/>
  <path d="M 184 282 L 236 282 L 248 288 L 288 288" fill="none" stroke="{p['active']}" stroke-width="1.2"/>
  {via_pad(236, 246, p, True)}
  {via_pad(240, 258, p, False)}
  {via_pad(240, 270, p, False)}
  {via_pad(236, 282, p, True)}

  <rect x="288" y="222" width="68" height="78" fill="{p['plate']}" stroke="{p['hairline']}" stroke-width="1"/>
  <text x="322" y="257" text-anchor="middle" font-family="{FONT}" font-size="9" font-weight="600" fill="{p['ink']}">BUS.01</text>
  <text x="322" y="271" text-anchor="middle" font-family="{FONT}" font-size="9" fill="{p['active']}">// IO</text>

  <rect x="10" y="342" width="370" height="44" fill="{p['plate']}" stroke="{p['hairline']}" stroke-width="0.9"/>
  <line x1="298" y1="342" x2="298" y2="386" stroke="{p['hairline']}" stroke-width="0.9"/>
  <text x="20" y="360" font-family="{FONT}" font-size="9" fill="{p['datum']}">DE ANZA -&gt; SJSU</text>
  <text x="20" y="376" font-family="{FONT}" font-size="9" fill="{p['inkSec']}">ISO THIRD-ANGLE // +/- 0.01 MM</text>
  {render_projection_symbol(315, 354, p)}
</svg>"""


def render_footer_desktop(p: dict[str, str]) -> str:
    return f"""<svg viewBox="0 0 896 54" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="End of Document — MS-LAB-01">
  <rect width="896" height="54" fill="{p['field']}"/>
  <line x1="0" y1="16" x2="896" y2="16" stroke="{p['hairline']}" stroke-width="1"/>
  <line x1="396" y1="16" x2="500" y2="16" stroke="{p['active']}" stroke-width="1.6"/>
  <line x1="448" y1="10" x2="448" y2="22" stroke="{p['active']}" stroke-width="1.4"/>
  <rect x="445" y="13" width="6" height="6" transform="rotate(45 448 16)" fill="{p['active']}"/>
  <text x="12" y="40" font-family="{FONT}" font-size="10" letter-spacing="1.1" fill="{p['datum']}">END OF DOCUMENT // MS-LAB-01 // MANPREETS2</text>
  {render_projection_symbol(838, 26, p)}
</svg>"""


def render_footer_mobile(p: dict[str, str]) -> str:
    return f"""<svg viewBox="0 0 390 56" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="End of Document — MS-LAB-01">
  <rect width="390" height="56" fill="{p['field']}"/>
  <line x1="0" y1="16" x2="390" y2="16" stroke="{p['hairline']}" stroke-width="1"/>
  <line x1="155" y1="16" x2="235" y2="16" stroke="{p['active']}" stroke-width="1.5"/>
  <line x1="195" y1="10" x2="195" y2="22" stroke="{p['active']}" stroke-width="1.3"/>
  <rect x="192" y="13" width="6" height="6" transform="rotate(45 195 16)" fill="{p['active']}"/>
  <text x="12" y="42" font-family="{FONT}" font-size="9.5" letter-spacing="0.9" fill="{p['datum']}">END OF DOC // MS-LAB-01</text>
  {render_projection_symbol(332, 28, p)}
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


def render_tech_icon(slug: str, label: str, glyph_fn, p: dict[str, str]) -> str:
    glyph = glyph_fn(p)
    return f"""<svg viewBox="0 0 68 72" width="68" height="72" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="{html.escape(label)}">
  <rect x="1" y="1" width="66" height="70" fill="{p['plate']}" stroke="{p['hairline']}" stroke-width="1"/>
  <rect x="1" y="1" width="66" height="3" fill="{p['active']}"/>
  <polyline points="5,10 5,6 9,6" fill="none" stroke="{p['datum']}" stroke-width="0.9"/>
  <polyline points="59,6 63,6 63,10" fill="none" stroke="{p['datum']}" stroke-width="0.9"/>
  <g transform="translate(34, 30)">{glyph}</g>
  <line x1="8" y1="53" x2="60" y2="53" stroke="{p['gridMajor']}" stroke-width="0.8"/>
  <text x="34" y="65" text-anchor="middle" font-family="{FONT}" font-size="8.5" font-weight="600" letter-spacing="0.7" fill="{p['ink']}">{html.escape(label.upper())}</text>
</svg>"""


def g_python(p):
    return (
        f'<path d="M -2 -14 H 6 C 9 -14 11 -12 11 -9 V -1 C 11 2 9 4 6 4 H -6 C -9 4 -11 6 -11 9 V 12" fill="none" stroke="{p["active"]}" stroke-width="2.2" stroke-linejoin="round"/>'
        f'<path d="M 2 14 H -6 C -9 14 -11 12 -11 9 V 1 C -11 -2 -9 -4 -6 -4 H 6 C 9 -4 11 -6 11 -9 V -12" fill="none" stroke="{p["ink"]}" stroke-width="2.2" stroke-linejoin="round"/>'
        f'<circle cx="-4" cy="-9" r="1.4" fill="{p["ink"]}"/><circle cx="4" cy="9" r="1.4" fill="{p["active"]}"/>'
    )


def g_typescript(p):
    return (
        f'<rect x="-14" y="-14" width="28" height="28" fill="{p["wash"]}" stroke="{p["active"]}" stroke-width="1.4"/>'
        f'<text x="0" y="6" text-anchor="middle" font-family="{FONT}" font-size="14" font-weight="700" fill="{p["ink"]}">TS</text>'
    )


def g_react(p):
    return (
        f'<ellipse cx="0" cy="0" rx="16" ry="6" fill="none" stroke="{p["active"]}" stroke-width="1.3"/>'
        f'<ellipse cx="0" cy="0" rx="16" ry="6" transform="rotate(60)" fill="none" stroke="{p["inkSec"]}" stroke-width="1.3"/>'
        f'<ellipse cx="0" cy="0" rx="16" ry="6" transform="rotate(120)" fill="none" stroke="{p["inkSec"]}" stroke-width="1.3"/>'
        f'<circle cx="0" cy="0" r="2.8" fill="{p["active"]}"/>'
    )


def g_nodejs(p):
    return (
        f'<polygon points="0,-16 14,-8 14,8 0,16 -14,8 -14,-8" fill="{p["wash"]}" stroke="{p["active"]}" stroke-width="1.5"/>'
        f'<text x="0" y="4" text-anchor="middle" font-family="{FONT}" font-size="10.5" font-weight="700" fill="{p["ink"]}">JS</text>'
    )


def g_fastapi(p):
    return (
        f'<circle cx="0" cy="0" r="15" fill="{p["wash"]}" stroke="{p["active"]}" stroke-width="1.5"/>'
        f'<polygon points="2,-10 -6,2 0,2 -2,10 6,-2 0,-2" fill="{p["ink"]}"/>'
    )


def g_vite(p):
    return (
        f'<polygon points="-14,-12 14,-12 0,15" fill="none" stroke="{p["inkSec"]}" stroke-width="1.4"/>'
        f'<polygon points="3,-11 -5,1 1,1 -1,10 7,-2 1,-2" fill="{p["active"]}"/>'
    )


def g_sqlite(p):
    return (
        f'<ellipse cx="0" cy="-10" rx="13" ry="4.5" fill="{p["wash"]}" stroke="{p["active"]}" stroke-width="1.4"/>'
        f'<path d="M -13 -10 V 10 C -13 12.5 13 12.5 13 10 V -10" fill="none" stroke="{p["inkSec"]}" stroke-width="1.4"/>'
        f'<path d="M -13 0 C -13 2.5 13 2.5 13 0" fill="none" stroke="{p["active"]}" stroke-width="1.2"/>'
    )


def g_duckdb(p):
    return (
        f'<circle cx="0" cy="0" r="15" fill="{p["wash"]}" stroke="{p["active"]}" stroke-width="1.4"/>'
        f'<circle cx="-3" cy="0" r="6" fill="{p["ink"]}"/>'
        f'<polygon points="5,-3 12,0 5,3" fill="{p["active"]}"/>'
    )


def g_polars(p):
    return (
        f'<rect x="-13" y="-12" width="5" height="24" fill="{p["active"]}"/>'
        f'<rect x="-4" y="-6" width="5" height="18" fill="{p["ink"]}"/>'
        f'<rect x="5" y="-14" width="5" height="26" fill="{p["inkSec"]}"/>'
        f'<line x1="-16" y1="14" x2="16" y2="14" stroke="{p["hairline"]}" stroke-width="1"/>'
    )


def g_sql(p):
    return (
        f'<rect x="-15" y="-12" width="30" height="24" fill="{p["wash"]}" stroke="{p["hairline"]}" stroke-width="1.3"/>'
        f'<line x1="-15" y1="-4" x2="15" y2="-4" stroke="{p["active"]}" stroke-width="1.2"/>'
        f'<line x1="-15" y1="4" x2="15" y2="4" stroke="{p["hairline"]}" stroke-width="1"/>'
        f'<line x1="-2" y1="-4" x2="-2" y2="12" stroke="{p["hairline"]}" stroke-width="1"/>'
    )


TECH_ICONS = [
    ("python", "Python", g_python),
    ("typescript", "TypeScript", g_typescript),
    ("react", "React", g_react),
    ("nodejs", "Node.js", g_nodejs),
    ("fastapi", "FastAPI", g_fastapi),
    ("vite", "Vite", g_vite),
    ("sqlite", "SQLite", g_sqlite),
    ("duckdb", "DuckDB", g_duckdb),
    ("polars", "Polars", g_polars),
    ("sql", "SQL", g_sql),
]


def main() -> None:
    ICONS.mkdir(parents=True, exist_ok=True)
    dividers = [
        ("divider-01-systems", "01", "ENGINEERED SYSTEMS", "FIG. 1.1 - 1.7"),
        ("divider-02-capabilities", "02", "TECHNICAL CAPABILITIES", "SPEC. 2.1"),
    ]
    for theme, p in PALETTES.items():
        (ASSETS / f"hero-archive-{theme}.svg").write_text(render_hero_desktop(theme, p) + "\n", encoding="utf-8")
        (ASSETS / f"hero-archive-mobile-{theme}.svg").write_text(render_hero_mobile(theme, p) + "\n", encoding="utf-8")
        (ASSETS / f"footer-seal-{theme}.svg").write_text(render_footer_desktop(p) + "\n", encoding="utf-8")
        (ASSETS / f"footer-seal-mobile-{theme}.svg").write_text(render_footer_mobile(p) + "\n", encoding="utf-8")
        for stem, num, title, tag in dividers:
            (ASSETS / f"{stem}-mobile-{theme}.svg").write_text(render_divider_mobile(num, title, tag, p) + "\n", encoding="utf-8")
        for slug, label, fn in TECH_ICONS:
            (ICONS / f"{slug}-{theme}.svg").write_text(render_tech_icon(slug, label, fn, p) + "\n", encoding="utf-8")
    print(f"Generated simplified heroes, footers, mobile dividers, and {len(TECH_ICONS)*2} tech icon SVGs")


if __name__ == "__main__":
    main()
