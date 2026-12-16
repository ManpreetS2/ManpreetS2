#!/usr/bin/env python3
"""Build transparent technology-tray overlays and project cards.

The tray JPEGs are preserved source artwork. This script embeds them unchanged
as the SVG base and overlays only transparent icon and text groups.
"""

from __future__ import annotations

import argparse
import base64
import xml.etree.ElementTree as ET
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont, ImageOps

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "assets"
TECH = [
    ("Python", "python"), ("TypeScript", "typescript"), ("React", "react"),
    ("FastAPI", "fastapi"), ("Node.js", "nodedotjs"), ("SQL", "sql"),
    ("DuckDB", "duckdb"), ("SQLite", "sqlite"), ("Polars", "polars"),
    ("Vite", "vite"),
]

TECH_PALETTE = {"dark": "#1F2328", "light": "#1F2328"}


def tech_icon_markup(slug: str, x: int, y: int, color: str, scale: float = 1.65) -> str:
    """Draw monochrome brand marks from the checked-in Simple Icons sources."""
    if slug == "sql":
        return f'''<g transform="translate({x} {y}) scale({scale})" fill="none" stroke="{color}" stroke-width="1.25" stroke-linecap="round">
          <ellipse cx="12" cy="5" rx="8" ry="3"/><path d="M4 5v14c0 1.7 3.6 3 8 3s8-1.3 8-3V5"/>
          <path d="M4 10c0 1.7 3.6 3 8 3s8-1.3 8-3M4 15c0 1.7 3.6 3 8 3s8-1.3 8-3"/>
        </g>'''
    source = ASSETS / "tech" / "icons" / f"{slug}.svg"
    root = ET.parse(source).getroot()
    paths = "".join(f'<path d="{node.attrib["d"]}"/>' for node in root.iter()
                     if node.tag.endswith("path") and node.attrib.get("d"))
    if not paths:
        raise ValueError(f"No path data found in technology icon: {source}")
    return f'<g transform="translate({x} {y}) scale({scale})" fill="{color}">{paths}</g>'


TRAY_CENTERS = (
    (210, 171), (385, 171), (561, 171), (737, 171), (912, 171),
    (210, 348), (385, 348), (561, 348), (737, 348), (912, 348),
)


def render_tech_tray(theme: str, mobile: bool) -> str:
    """Embed the retouched tray derivative and label its ten existing tiles."""
    color = TECH_PALETTE[theme]
    width, height = 1120, 510
    # At GitHub's narrow mobile rendering width the viewBox is scaled to about
    # 0.28 CSS px per source unit. Increase the transparent marks enough to
    # remain legible, while keeping the long TypeScript label within its tile.
    font_size = 42 if mobile else 20
    icon_scale = 1.6 if mobile else 1.1
    base_path = ASSETS / "tech" / f"tray-original-{theme}.jpg"
    encoded_base = base64.b64encode(base_path.read_bytes()).decode("ascii")
    groups: list[str] = []
    for (label, slug), (cx, cy) in zip(TECH, TRAY_CENTERS):
        # 24-unit source icons are centered over the tile's existing circular
        # impression. The transparent type sits just below the mark.
        # Keep each pair optically centered on the tile while leaving the
        # source artwork's baked trace visible in the open gap between mark
        # and label.
        text_fit = ' textLength="168" lengthAdjust="spacingAndGlyphs"' if mobile and slug == "typescript" else ""
        icon_top = 64 if mobile else 42
        text_baseline = 65 if mobile else 42
        groups.append(f'''<g id="technology-{slug}" role="group" aria-label="{label}">
    {tech_icon_markup(slug, round(cx - 12 * icon_scale), cy - icon_top, color, icon_scale)}
    <text x="{cx}" y="{cy + text_baseline}" text-anchor="middle" fill="{color}" font-family="Arial, Helvetica, sans-serif" font-size="{font_size}" font-weight="600"{text_fit}>{label}</text>
  </g>''')
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" role="img" aria-label="Technology tray: Python, TypeScript, React, FastAPI, Node.js, SQL, DuckDB, SQLite, Polars and Vite">
  <title>Technology tray and stack</title>
  <image x="0" y="0" width="{width}" height="{height}" href="data:image/jpeg;base64,{encoded_base}"/>
  {"".join(groups)}
</svg>'''


def get_font(size: int, bold: bool = False) -> ImageFont.FreeTypeFont:
    candidates = (["/System/Library/Fonts/Supplemental/Arial Bold.ttf"] if bold else
                  ["/System/Library/Fonts/Supplemental/Arial.ttf"])
    if not bold:
        candidates.append("/System/Library/Fonts/Menlo.ttc")
    for path in candidates:
        if Path(path).exists():
            return ImageFont.truetype(path, size=size)
    raise RuntimeError("Expected system monospace font is unavailable")


CARDS = [
    {"num":"01", "slug":"01-careerpilot", "name":"CareerPilot", "tag":"AI SYSTEMS",
     "desc":"Matches your resume to job listings and prepares clear, human-approved application materials."},
    {"num":"02", "slug":"02-equitytrace", "name":"EquityTrace", "tag":"QUANT DATA",
     "desc":"Point-in-time SEC filing normalization and reproducible financial backtests."},
    {"num":"03", "slug":"03-react", "name":"R.E.A.C.T.", "tag":"AI RESEARCH",
     "desc":"Research prototype comparing in-context AI controller revisions with and without numerical reward feedback in a simulator; small exploratory pilots are not validated, and no model ranking is claimed."},
    {"num":"04", "slug":"04-strikecaller", "name":"StrikeCaller", "tag":"AUDIO COACH",
     "desc":"Spoken martial arts coach calling realistic striking combinations."},
    {"num":"05", "slug":"05-system-down-simulator", "name":"System Down Simulator", "tag":"RELIABILITY",
     "desc":"Interactive browser strategy game for diagnosing server outages."},
    {"num":"06", "slug":"06-pagepulse", "name":"PagePulse", "tag":"MONITORING",
     "desc":"Evidence-backed public webpage change monitoring and alerts."},
    {"num":"07", "slug":"07-integrationlab", "name":"IntegrationLab", "tag":"DIAGNOSTICS",
     "desc":"Self-hosted OAuth, webhook, and API failure diagnostic workspace."},
]

# Explicit displayed geometry; these widths include the README's inline-space gutters.
CARD_GEOMETRY = {
    "01-careerpilot": (537, 388), "02-equitytrace": (269, 388),
    "03-react": (403, 302), "05-system-down-simulator": (403, 302),
    "04-strikecaller": (267, 257), "06-pagepulse": (267, 257),
    "07-integrationlab": (268, 257),
}

ART_HEIGHT = {
    "01-careerpilot": 530, "02-equitytrace": 530,
    "03-react": 330, "05-system-down-simulator": 330,
    "04-strikecaller": 260, "06-pagepulse": 260, "07-integrationlab": 260,
}

MOBILE_HEIGHT = {
    "01-careerpilot": 700, "02-equitytrace": 538,
    "03-react": 704, "05-system-down-simulator": 704,
    "04-strikecaller": 514, "06-pagepulse": 514, "07-integrationlab": 514,
}
MOBILE_ART_HEIGHT = {
    "01-careerpilot": 400, "02-equitytrace": 260,
    "03-react": 330, "05-system-down-simulator": 330,
    "04-strikecaller": 260, "06-pagepulse": 260, "07-integrationlab": 260,
}

THEMES = {
    "dark": {"body":"#10151B", "body2":"#151C23", "ink":"#F0F3F6", "muted":"#AAB4BD", "border":"#4B555F", "accent":"#FF5A1F", "grid":"#203129"},
    "light": {"body":"#F6F8FA", "body2":"#FFFFFF", "ink":"#1F2328", "muted":"#57606A", "border":"#AEB8C2", "accent":"#C94312", "grid":"#DCE6E0"},
}


def wrap_text(draw: ImageDraw.ImageDraw, text: str, font: ImageFont.FreeTypeFont, max_width: int) -> list[str]:
    words = text.split()
    lines: list[str] = []
    current = ""
    for word in words:
        candidate = f"{current} {word}".strip()
        if draw.textlength(candidate, font=font) <= max_width or not current:
            current = candidate
        else:
            lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


def make_card(meta: dict[str, str], theme: str, mobile: bool = False) -> None:
    display_w, display_h = CARD_GEOMETRY[meta["slug"]]
    w = display_w * 2
    h = MOBILE_HEIGHT[meta["slug"]] if mobile else display_h * 2
    p = THEMES[theme]
    im = Image.new("RGB", (w, h), p["body"])
    d = ImageDraw.Draw(im)
    radius = 26
    d.rounded_rectangle((1, 1, w - 2, h - 2), radius=radius, fill=p["body"], outline=p["border"], width=2)
    # A common dark picture field contains the complete 16:9 original artwork.
    x0, y0 = 18, 18
    art_w = w - 36
    art_h = MOBILE_ART_HEIGHT[meta["slug"]] if mobile else ART_HEIGHT[meta["slug"]]
    # The source illustration already carries its own etched border; this is
    # only a backing field, so a second rounded card is intentionally absent.
    d.rectangle((x0, y0, x0 + art_w, y0 + art_h), fill="#080C0E")
    source_path = ASSETS / "illustrations" / f"{meta['slug']}.webp"
    art = Image.open(source_path).convert("RGB")
    contained = ImageOps.contain(art, (art_w - 18, art_h - 18), Image.Resampling.LANCZOS)
    ax = x0 + (art_w - contained.width) // 2
    ay = y0 + (art_h - contained.height) // 2
    im.paste(contained, (ax, ay))
    d = ImageDraw.Draw(im)
    # Consistent slim divider, baseline and padding across all seven cards.
    bottom = y0 + art_h + 18
    d.line((18, bottom, w - 18, bottom), fill=p["border"], width=2)
    pad = 24
    if mobile:
        target_width = min(display_w, 309)
        scale = target_width / w
        number_size = round(10 / scale)
        title_size = round(17 / scale)
        body_size = round(12 / scale)
    else:
        number_size, title_size, body_size = 20, 34, 24
    number_font = get_font(number_size, True)
    title_font = get_font(title_size, True)
    body_font = get_font(body_size)
    label = f"{meta['num']}  /  {meta['tag']}"
    d.text((pad, bottom + 16), label, font=number_font, fill=p["accent"])
    title_y = bottom + 42
    d.text((pad, title_y), meta["name"], font=title_font, fill=p["ink"])
    # Keep a real text-to-text gutter after the larger mobile display title.
    # At the GitHub profile's narrow rendered column, the shorter desktop
    # offset let CareerPilot's long title visually collide with its copy.
    desc_y = title_y + (62 if mobile else 44)
    line_h = round(body_size * 1.3)
    max_w = w - 2 * pad
    lines = wrap_text(d, meta["desc"], body_font, max_w)
    if desc_y + line_h * len(lines) > h - 14:
        raise ValueError(f"Description does not fit without changing type size: {meta['slug']}")
    for i, line in enumerate(lines):
        d.text((pad, desc_y + i * line_h), line, font=body_font, fill=p["muted"])
    d.rounded_rectangle((1, 1, w - 2, h - 2), radius=radius, outline=p["border"], width=2)
    dest = ASSETS / "bento" / ("mobile" if mobile else "") / f"{meta['slug']}-{theme}.webp"
    dest.parent.mkdir(exist_ok=True)
    im.save(dest, "WEBP", quality=88, method=6)


def main() -> None:
    parser = argparse.ArgumentParser(description="Generate responsive profile assets")
    parser.add_argument("--tech-only", action="store_true", help="Generate only the technology tray SVGs")
    args = parser.parse_args()

    tech_dir = ASSETS / "tech"
    tech_dir.mkdir(exist_ok=True)
    for theme in THEMES:
        for mobile in (False, True):
            variant = "mobile" if mobile else "desktop"
            path = tech_dir / f"tech-tray-{variant}-{theme}.svg"
            path.write_text(render_tech_tray(theme, mobile) + "\n", encoding="utf-8")
    if not args.tech_only:
        for meta in CARDS:
            for theme in THEMES:
                make_card(meta, theme)
                make_card(meta, theme, mobile=True)
    print("Generated 4 transparent technology-tray SVGs" + ("" if args.tech_only else " and 28 project-card WebPs"))


if __name__ == "__main__":
    main()
