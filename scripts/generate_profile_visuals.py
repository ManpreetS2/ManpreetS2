#!/usr/bin/env python3
"""Build the profile's technology tray and project cards from editable sources.

The tray is authored as SVG so every theme/device/motion variant shares one
physical layout. Card WebPs are composed from the preserved illustrations in
assets/illustrations; artwork is contained, never cropped.
"""

from __future__ import annotations

import html
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont, ImageOps

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "assets"
ACCENT = "#FF5A1F"

TECH = [
    ("Python", "python"), ("TypeScript", "ts"), ("React", "react"),
    ("FastAPI", "fastapi"), ("Node.js", "node"), ("SQL", "sql"),
    ("DuckDB", "duckdb"), ("SQLite", "sqlite"), ("Polars", "polars"),
    ("Vite", "vite"),
]

PALETTE = {
    "dark": {"ground": "#11161B", "chassis": "#252C32", "chassis2": "#394149",
             "face1": "#C3C9CC", "face2": "#929BA1", "ink": "#1A2024",
             "etch": "#38434A", "edge": "#E0E4E6", "shadow": "#080B0E"},
    "light": {"ground": "#E9ECEE", "chassis": "#AAB2B7", "chassis2": "#D2D7DA",
              "face1": "#F8F9FA", "face2": "#B8C0C5", "ink": "#20262A",
              "etch": "#505B61", "edge": "#FFFFFF", "shadow": "#687177"},
}


def icon_svg(name: str, x: float, y: float, ink: str) -> str:
    """Simple, consistent engraved marks; none has a backing card or badge."""
    g = f'<g transform="translate({x} {y})" fill="none" stroke="{ink}" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">'
    marks = {
        "python": '<path d="M12 3c-4.8 0-4.5 2-4.5 2v4h8v2H5.8S3 10.8 3 15s3 4 3 4h2v-3s0-3 3-3h5s3 0 3-3V6s.3-3-7-3Z"/><circle cx="9" cy="6" r=".7" fill="'+ink+'"/><path d="M12 21c4.8 0 4.5-2 4.5-2v-4h-8v-2h9.7s2.8.2 2.8-4-3-4-3-4h-2v3s0 3-3 3h-5s-3 0-3 3v4s-.3 3 7 3Z"/>',
        "ts": '<rect x="2.5" y="2.5" width="19" height="19" rx="2.5"/><path d="M6 9h11M11.5 9v9M16.5 13v5"/>',
        "react": '<ellipse cx="12" cy="12" rx="10" ry="4.2"/><ellipse cx="12" cy="12" rx="10" ry="4.2" transform="rotate(60 12 12)"/><ellipse cx="12" cy="12" rx="10" ry="4.2" transform="rotate(120 12 12)"/><circle cx="12" cy="12" r="1.3" fill="'+ink+'"/>',
        "fastapi": '<circle cx="12" cy="12" r="9.4"/><path d="m13.5 4.5-6 8h4l-1 7 6-9h-4Z"/>',
        "node": '<path d="m12 2.8 8 4.6v9.2l-8 4.6-8-4.6V7.4Z"/><path d="M9 15V9l6 6V9"/>',
        "sql": '<ellipse cx="12" cy="5" rx="8" ry="3"/><path d="M4 5v14c0 1.7 3.6 3 8 3s8-1.3 8-3V5M4 10c0 1.7 3.6 3 8 3s8-1.3 8-3M4 15c0 1.7 3.6 3 8 3s8-1.3 8-3"/>',
        "duckdb": '<circle cx="12" cy="12" r="9.2"/><circle cx="10" cy="12" r="2.8"/><circle cx="16.5" cy="9" r=".8" fill="'+ink+'"/>',
        "sqlite": '<path d="M5 4h13l-2 4 3 3-4 9H6l2-7-3-3Z"/><path d="m11 7-2 5h3l-1 4 4-6h-3l2-3Z"/>',
        "polars": '<path d="M4 19V11M9 19V5M14 19V8M19 19V13"/><path d="M3 21h18"/>',
        "vite": '<path d="m12 2 9 3-9 17L3 5Z"/><path d="m14 4-5 8h4l-1 5 5-8h-4Z"/>',
    }
    return g + marks[name] + "</g>"


def render_button(label: str, icon: str, x: float, y: float, w: float, h: float,
                  p: dict[str, str], mobile: bool) -> str:
    # The bevel, brushed face, engraved symbol and label are one button assembly.
    if mobile:
        ix, iy = x + 15, y + (h - 24) / 2
        tx, ty, anchor = x + 49, y + h / 2 + 5.5, "start"
        fs = 16
    else:
        ix, iy = x + 17, y + (h - 25) / 2
        tx, ty, anchor = x + 52, y + h / 2 + 5.5, "start"
        fs = 16
    safe = html.escape(label)
    return f'''<g class="control">
      <rect x="{x:.2f}" y="{y+3:.2f}" width="{w}" height="{h}" rx="10" fill="{p['shadow']}" opacity=".8"/>
      <rect x="{x:.2f}" y="{y:.2f}" width="{w}" height="{h}" rx="10" fill="url(#bevel)" stroke="{p['edge']}" stroke-opacity=".55" stroke-width="1"/>
      <rect x="{x+3:.2f}" y="{y+3:.2f}" width="{w-6}" height="{h-6}" rx="8" fill="url(#face)" stroke="{p['etch']}" stroke-opacity=".6" stroke-width=".7"/>
      <rect x="{x+4:.2f}" y="{y+4:.2f}" width="{w-8}" height="{h-8}" rx="7" fill="url(#brush)" opacity=".2"/>
      <path d="M{x+11:.2f} {y+7:.2f} H{x+w-11:.2f}" stroke="{p['edge']}" stroke-opacity=".68" stroke-width=".8"/>
      <path d="M{x+11:.2f} {y+h-7:.2f} H{x+w-11:.2f}" stroke="{p['etch']}" stroke-opacity=".55" stroke-width=".8"/>
      <circle cx="{x+9:.2f}" cy="{y+9:.2f}" r="1.5" fill="{p['etch']}" opacity=".65"/><circle cx="{x+w-9:.2f}" cy="{y+9:.2f}" r="1.5" fill="{p['etch']}" opacity=".65"/>
      {icon_svg(icon, ix, iy, p['ink'])}
      <path d="M{ix+17:.2f} {iy+4:.2f} l4 -4" stroke="{ACCENT}" stroke-width="1.8" stroke-linecap="round"/>
      <text x="{tx:.2f}" y="{ty:.2f}" text-anchor="{anchor}" font-family="Menlo, ui-monospace, monospace" font-size="{fs}" font-weight="700" letter-spacing="-.4" fill="{p['ink']}" stroke="{p['edge']}" stroke-opacity=".35" stroke-width=".25" paint-order="stroke">{safe}</text>
    </g>'''


def render_tech(theme: str, mobile: bool, animated: bool) -> str:
    p = PALETTE[theme]
    if mobile:
        width, height, x0, y0, bw, bh, gx, gy = 390, 424, 16, 14, 176, 68, 6, 14
        positions = [(x0 + col * (bw + gx), y0 + row * (bh + gy))
                     for row in range(5) for col in range(2)]
        route = "M195 8 V87 H374 V169 H16 V251 H374 V333 H16 V416 H195"
    else:
        width, height, x0, y0, bw, bh, gx, gy = 836, 304, 19, 32, 150, 104, 12, 32
        positions = [(x0 + col * (bw + gx), y) for y in (y0, y0 + bh + gy) for col in range(5)]
        route = "M6 152 H175 V20 H337 V152 H499 V20 H661 V152 H830"
    buttons = "\n".join(render_button(label, ico, x, y, bw, bh, p, mobile)
                         for (label, ico), (x, y) in zip(TECH, positions))
    motion_style = '''<style>.signal{stroke-dasharray:9 22;animation:signal 12s linear infinite}@keyframes signal{to{stroke-dashoffset:-310}}</style>''' if animated else ""
    # Rails sit only in the mechanically open channels; all rails form one route.
    rail = f'<path class="circuit" d="{route}" fill="none" stroke="{ACCENT}" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" opacity=".75"/>'
    pulse = f'<path class="signal" d="{route}" fill="none" stroke="#FF9A6B" stroke-width="1.1" stroke-linecap="round" stroke-linejoin="round" opacity=".95"/>' if animated else ""
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" role="img" aria-label="Verified technologies: Python, TypeScript, React, FastAPI, Node.js, SQL, DuckDB, SQLite, Polars and Vite">
  <defs>
    <linearGradient id="chassis" x2="0" y2="1"><stop stop-color="{p['chassis2']}"/><stop offset=".45" stop-color="{p['chassis']}"/><stop offset="1" stop-color="{p['ground']}"/></linearGradient>
    <linearGradient id="bevel" x2="0" y2="1"><stop stop-color="{p['edge']}"/><stop offset=".18" stop-color="{p['etch']}"/><stop offset=".5" stop-color="{p['chassis2']}"/><stop offset="1" stop-color="{p['shadow']}"/></linearGradient>
    <linearGradient id="face" x2="0" y2="1"><stop stop-color="{p['face1']}"/><stop offset=".28" stop-color="{p['face2']}"/><stop offset=".56" stop-color="{p['face1']}"/><stop offset="1" stop-color="{p['face2']}"/></linearGradient>
    <pattern id="brush" width="8" height="5" patternUnits="userSpaceOnUse"><path d="M0 .5 H8 M2 3 H7" stroke="{p['edge']}" stroke-opacity=".55" stroke-width=".35"/></pattern>
    <clipPath id="tray"><rect x="0.5" y="5" width="{width-1}" height="{height-10}" rx="18"/></clipPath>
  </defs>
  {motion_style}
  <g clip-path="url(#tray)">
    <rect x="0.5" y="5" width="{width-1}" height="{height-10}" rx="18" fill="url(#chassis)" stroke="{p['edge']}" stroke-opacity=".55" stroke-width="1.4"/>
    <path d="M14 26 H{width-14} M14 {height-26} H{width-14}" stroke="{p['edge']}" stroke-opacity=".16" stroke-width="1"/>
    <path d="{route}" fill="none" stroke="{p['shadow']}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round" opacity=".8"/>
    {rail}{pulse}
    {buttons}
    <rect x="1.2" y="5.7" width="{width-2.4}" height="{height-11.4}" rx="17.3" fill="none" stroke="{p['edge']}" stroke-opacity=".55" stroke-width=".8"/>
  </g>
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
    tech_dir = ASSETS / "tech"
    tech_dir.mkdir(exist_ok=True)
    for theme in THEMES:
        for mobile in (False, True):
            for animated in (False, True):
                variant = "mobile" if mobile else "desktop"
                motion = "" if animated else "-static"
                path = tech_dir / f"tech-{variant}{motion}-{theme}.svg"
                path.write_text(render_tech(theme, mobile, animated) + "\n", encoding="utf-8")
    for meta in CARDS:
        for theme in THEMES:
            make_card(meta, theme)
            make_card(meta, theme, mobile=True)
    print("Generated 8 technology SVGs and 28 project-card WebPs from preserved originals")


if __name__ == "__main__":
    main()
