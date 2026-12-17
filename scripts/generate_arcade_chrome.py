#!/usr/bin/env python3
"""Render the Midnight Arcade technical loadout, section divider and footer.

    python3 scripts/generate_arcade_chrome.py

Technology marks come from assets/tech/icons (Simple Icons, CC0) and are
rasterised with ImageMagick, then reduced to one-bit pixel marks so they sit on
the same native grid as the cards. The "used in" line lists only projects whose
own dependency files or READMEs name the technology.
"""
from pathlib import Path
import subprocess
import sys
import tempfile
from PIL import Image, ImageDraw

sys.path.insert(0, str(Path(__file__).resolve().parent))
from arcade_kit import (  # noqa: E402
    BIG, GRAPHITE, INK, OUT, PEWTER, PHOS_DIM, RED, ROOT, SILVER, STEEL, WHITE, draw_text,
    smooth, text_width, write_card,
)

TICK_MS = 80
ICONS = ROOT / 'assets/tech/icons'
UI = OUT / 'ui'

# (label, icon file, projects that use it — verified against each repository)
LOADOUT = [
    ('PYTHON', 'python', 'EQUITYTRACE · R.E.A.C.T. · INTEGRATIONLAB · CAREERPILOT'),
    ('TYPESCRIPT', 'typescript', 'INTEGRATIONLAB · CAREERPILOT · PAGEPULSE · STRIKECALLER · SYSTEM DOWN'),
    ('REACT', 'react', 'INTEGRATIONLAB · CAREERPILOT · PAGEPULSE · STRIKECALLER · SYSTEM DOWN'),
    ('FASTAPI', 'fastapi', 'INTEGRATIONLAB · CAREERPILOT'),
    ('NODE.JS', 'nodedotjs', 'PAGEPULSE · R.E.A.C.T. · INTEGRATIONLAB SDK'),
    ('PYDANTIC', 'pydantic', 'EQUITYTRACE · INTEGRATIONLAB · CAREERPILOT'),
    ('POSTGRES', 'postgresql', 'INTEGRATIONLAB'),
    ('SQLITE', 'sqlite', 'CAREERPILOT · PAGEPULSE · R.E.A.C.T.'),
    ('DUCKDB', 'duckdb', 'EQUITYTRACE'),
    ('POLARS', 'polars', 'EQUITYTRACE'),
    ('DOCKER', 'docker', 'INTEGRATIONLAB'),
    ('VITE', 'vite', 'INTEGRATIONLAB · CAREERPILOT · PAGEPULSE · STRIKECALLER · SYSTEM DOWN'),
]


def pixel_mark(name, size):
    """Rasterise a Simple Icons SVG and keep a crisp one-bit silhouette."""
    svg = (ICONS / f'{name}.svg').read_text().replace('<path ', '<path fill="#ffffff" ')
    with tempfile.TemporaryDirectory() as tmp:
        src, dst = Path(tmp) / 'i.svg', Path(tmp) / 'i.png'
        src.write_text(svg)
        subprocess.run(['magick', '-background', 'none', '-density', '600', str(src), '-resize',
                        f'{size * 4}x{size * 4}', str(dst)], check=True,
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        im = Image.open(dst).convert('RGBA')
    canvas = Image.new('RGBA', (size * 4, size * 4))
    canvas.paste(im, ((size * 4 - im.width) // 2, (size * 4 - im.height) // 2))
    a = canvas.getchannel('A').resize((size, size), Image.Resampling.BOX)
    return a.point(lambda v: 255 if v >= 128 else 0)


def wrap(words, width):
    lines, cur = [], ''
    for part in words.split(' · '):
        trial = part if not cur else f'{cur} · {part}'
        if text_width(trial) <= width:
            cur = trial
        else:
            lines.append(cur)
            cur = part
    lines.append(cur)
    return lines


def loadout(mobile):
    cols = 2 if mobile else 4
    w = 180 if mobile else 270
    slot_w = (w - 6) // cols
    slot_h = 22
    rows = (len(LOADOUT) + cols - 1) // cols
    top = 14
    h = top + rows * slot_h + 4 + (22 if mobile else 16)
    marks = {name: pixel_mark(name, 16) for _, name, _ in LOADOUT}
    per = 8                                   # ticks per slot (0.64 s)
    frames = []
    for i in range(len(LOADOUT) * per):
        sel = i // per
        sub = (i % per) / per
        im = Image.new('RGB', (w, h), GRAPHITE)
        d = ImageDraw.Draw(im)
        d.rectangle((0, 0, w - 1, h - 1), outline=INK)
        d.line((1, 1, w - 2, 1), fill=STEEL)
        draw_text(im, (5, 4), 'TECHNICAL LOADOUT', SILVER)
        draw_text(im, (w - 5, 4), 'SELECT', PEWTER, anchor='r')
        d.line((4, 11, w - 5, 11), fill=INK)
        for k, (label, name, _) in enumerate(LOADOUT):
            c, r = k % cols, k // cols
            x = 3 + c * slot_w
            y = top + r * slot_h
            on = k == sel
            d.rectangle((x + 1, y + 1, x + slot_w - 2, y + slot_h - 3),
                        fill=(36, 41, 47) if on else (22, 25, 29), outline=STEEL if on else (40, 45, 51))
            mark = marks[name]
            col = WHITE if on else (150, 158, 166)
            im.paste(col, (x + 3, y + 2), mark)
            draw_text(im, (x + 21, y + 8), label, WHITE if on else SILVER)
            if on:
                # Selector brackets close in on the active slot.
                g = round(3 * (1 - smooth(min(1, sub * 3))))
                x0, y0, x1, y1 = x - g, y - g, x + slot_w - 1 + g, y + slot_h - 2 + g
                for cx, cy, sx, sy in ((x0, y0, 1, 1), (x1, y0, -1, 1), (x0, y1, 1, -1), (x1, y1, -1, -1)):
                    d.line((cx, cy, cx + 3 * sx, cy), fill=RED)
                    d.line((cx, cy, cx, cy + 3 * sy), fill=RED)
        used = LOADOUT[sel][2]
        y = top + rows * slot_h + 3
        d.line((4, y - 1, w - 5, y - 1), fill=INK)
        draw_text(im, (5, y + 2), 'USED IN', RED)
        lines = wrap(used, w - 44)
        for n, line in enumerate(lines[:3]):
            draw_text(im, (40, y + 2 + n * 7), line, SILVER)
        frames.append(im)
    name = 'loadout-mobile' if mobile else 'loadout-desktop'
    write_card(frames, UI / f'{name}.webp', 2 if mobile else 3, TICK_MS, colors=48,
               still_index=0, still_path=UI / f'{name}-static.webp')


def footer(mobile):
    w, h = (180, 34) if mobile else (270, 30)
    frames = []
    for i in range(30):                       # 2.4 s
        im = Image.new('RGB', (w, h), GRAPHITE)
        d = ImageDraw.Draw(im)
        d.rectangle((0, 0, w - 1, h - 1), outline=INK)
        d.line((1, 1, w - 2, 1), fill=STEEL)
        draw_text(im, (w // 2, 6), 'THANKS FOR VISITING', SILVER, face=BIG, shadow=INK, anchor='c')
        if (i // 4) % 2 == 0:
            draw_text(im, (w // 2, 17), 'PRESS START TO CONNECT', RED, anchor='c')
        # A signal lamp sweeps the bottom rail and back.
        rail = h - 5
        d.line((6, rail, w - 7, rail), fill=INK)
        f = i / 30
        pos = 6 + (w - 13) * (1 - abs(1 - 2 * f))
        for k, a in ((0, RED), (-3, (130, 36, 34)), (3, (130, 36, 34))):
            x = round(pos) + k
            if 6 <= x <= w - 7:
                d.rectangle((x, rail - 1, x + 1, rail), fill=a)
        frames.append(im)
    name = 'footer-mobile' if mobile else 'footer-desktop'
    write_card(frames, UI / f'{name}.webp', 2 if mobile else 3, TICK_MS, colors=24,
               still_index=0, still_path=UI / f'{name}-static.webp')


def divider():
    w, h = 270, 5
    im = Image.new('RGB', (w, h), GRAPHITE)
    d = ImageDraw.Draw(im)
    d.rectangle((0, 0, w - 1, h - 1), outline=INK)
    d.line((1, 1, w - 2, 1), fill=STEEL)
    d.rectangle((3, 2, 22, 3), fill=RED)
    for x in range(28, w - 4, 6):
        d.point((x, 2), fill=PEWTER)
    d.rectangle((w - 12, 2, w - 4, 3), fill=PHOS_DIM)
    im.resize((w * 3, h * 3), Image.Resampling.NEAREST).save(UI / 'divider.webp', 'WEBP', lossless=True,
                                                             quality=100, method=6)


def main():
    UI.mkdir(parents=True, exist_ok=True)
    for mobile in (False, True):
        loadout(mobile)
        footer(mobile)
    divider()
    for p in sorted(UI.glob('*.webp')):
        print(f'{p.relative_to(ROOT)}: {p.stat().st_size:,} B')


if __name__ == '__main__':
    main()
