#!/usr/bin/env python3
"""
Generate ManpreetS2 Engineering Archive SVGs (MS-LAB-01 — Final Layout):
- Simplified desktop & mobile footer seals without MS insignia
- Mobile section dividers (01 Systems, 02 Capabilities)

Note: Hero banners (`assets/hero-*.svg`), technology strips
(`assets/tech-strip-*.svg`), desktop dividers, and project artwork
(`assets/illustrations/*.webp`) are supplied directly and preserved.
"""

from __future__ import annotations

import html
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "assets"
FONT = "'IBM Plex Mono', 'JetBrains Mono', ui-monospace, SFMono-Regular, Menlo, Consolas, monospace"

PALETTES = {
    "dark": {
        "field": "#050907",
        "hairline": "#234B3B",
        "active": "#38A375",
        "wash": "rgba(56, 163, 117, 0.08)",
        "ink": "#DCE8E1",
        "inkSec": "#88A698",
        "datum": "#4F7A67",
    },
    "light": {
        "field": "#F5F8F6",
        "hairline": "#8FB0A1",
        "active": "#136040",
        "wash": "rgba(19, 96, 64, 0.07)",
        "ink": "#0B1712",
        "inkSec": "#3D574B",
        "datum": "#5F7D6F",
    },
}


def render_projection_symbol(x: float, y: float, p: dict[str, str]) -> str:
    return f"""<g transform="translate({x}, {y})">
    <line x1="0" y1="10" x2="48" y2="10" stroke="{p['datum']}" stroke-width="0.65" stroke-dasharray="5 2 1.5 2"/>
    <line x1="36" y1="0" x2="36" y2="20" stroke="{p['datum']}" stroke-width="0.65" stroke-dasharray="5 2 1.5 2"/>
    <polygon points="4,6 20,3 20,17 4,14" fill="none" stroke="{p['inkSec']}" stroke-width="1"/>
    <circle cx="36" cy="10" r="7" fill="none" stroke="{p['inkSec']}" stroke-width="1"/>
    <circle cx="36" cy="10" r="3.5" fill="none" stroke="{p['inkSec']}" stroke-width="1"/>
  </g>"""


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


def main() -> None:
    dividers = [
        ("divider-01-systems", "01", "ENGINEERED SYSTEMS", "FIG. 1.1 - 1.7"),
        ("divider-02-capabilities", "02", "TECHNICAL CAPABILITIES", "SPEC. 2.1"),
    ]
    for theme, p in PALETTES.items():
        (ASSETS / f"footer-seal-{theme}.svg").write_text(render_footer_desktop(p) + "\n", encoding="utf-8")
        (ASSETS / f"footer-seal-mobile-{theme}.svg").write_text(render_footer_mobile(p) + "\n", encoding="utf-8")
        for stem, num, title, tag in dividers:
            (ASSETS / f"{stem}-mobile-{theme}.svg").write_text(render_divider_mobile(num, title, tag, p) + "\n", encoding="utf-8")
    print("Generated simplified footer seals and mobile section dividers")


if __name__ == "__main__":
    main()
