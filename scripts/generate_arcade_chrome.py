#!/usr/bin/env python3
"""Render the Midnight Arcade equipment inventory, section divider and closing scene.

    python3 scripts/generate_arcade_chrome.py

Inventory: the frame, lettering and cursor sit on the same low native grid as
the cards, but the technology marks are rasterised from the Simple Icons SVGs
(assets/tech/icons, CC0) at the final display size, so each official mark stays
recognisable instead of being reduced to a one-bit blob. Items are grouped by
the role they play in the projects, and the "used in" plates light only for
projects whose own dependency files or workflows name the technology.

Closing scene: the BMW and garage from the Midnight Burnout hero
(assets/living/burnout) on the same native grid. The car starts, drives off to
the far end of the garage, the lights go out row by row, a shutter rolls down
and is stamped with the sign-off, then rolls back up on the parked car the loop
starts from.
"""
from pathlib import Path
import subprocess
import sys
import tempfile
from PIL import Image, ImageChops, ImageDraw

sys.path.insert(0, str(Path(__file__).resolve().parent))
from arcade_kit import (  # noqa: E402
    BIG, GRAPHITE, INK, OUT, PEWTER, PHOS_DIM, RED, RED_DARK, ROOT, SILVER, STEEL, THEMES, WHITE, clamp,
    build_palette, draw_text, enlarge, harden, mix, smooth, text_width,
)

TICK_MS = 80
ICONS = ROOT / 'assets/tech/icons'
UI = OUT / 'ui'
HERO = ROOT / 'assets/living/burnout'

PROJECTS = ['EQUITYTRACE', 'R.E.A.C.T.', 'INTEGRATIONLAB', 'CAREERPILOT', 'PAGEPULSE', 'STRIKECALLER',
            'SYSTEM DOWN']
# Each lit plate takes its project card's signature colour, in card order.
PLATE = [THEMES[s].accent for s in ('equitytrace', 'react', 'integrationlab', 'careerpilot', 'pagepulse',
                                    'strikecaller', 'system-down')]

# Role -> items: (label, Simple Icons slug, Simple Icons hex, what it does here, project numbers).
# Project numbers match the card plates (01 EquityTrace ... 07 System Down) and were
# checked against each repository's dependency files, Dockerfiles and workflows.
ROLES = [
    ('LANGUAGE', [
        ('PYTHON', 'python', '3776AB', 'DATA, APIS, SIMULATION', (1, 2, 3, 4)),
        ('TYPESCRIPT', 'typescript', '3178C6', 'WEB APPS, SDKS', (3, 4, 5, 6, 7)),
    ]),
    ('SERVICES', [
        ('FASTAPI', 'fastapi', '009688', 'HTTP APIS', (3, 4)),
        ('PYDANTIC', 'pydantic', 'E92063', 'SCHEMAS, VALIDATION', (1, 3, 4)),
        ('NODE.JS', 'nodedotjs', '5FA04E', 'EXPRESS, SDK, PHYSICS', (2, 3, 5)),
    ]),
    ('DATA', [
        ('POSTGRESQL', 'postgresql', '4169E1', 'EVIDENCE STORE', (3,)),
        ('SQLITE', 'sqlite', '003B57', 'LOCAL STORAGE', (2, 4, 5)),
        ('DUCKDB', 'duckdb', 'FFF000', 'POINT-IN-TIME STORE', (1,)),
        ('POLARS', 'polars', '0075FF', 'DATAFRAMES', (1,)),
    ]),
    ('INTERFACE', [
        ('REACT', 'react', '61DAFB', 'USER INTERFACES', (3, 4, 5, 6, 7)),
        ('VITE', 'vite', '9135FF', 'BUILD, DEV SERVER', (3, 4, 5, 6, 7)),
        ('TAILWIND', 'tailwindcss', '06B6D4', 'STYLING', (4, 5, 6)),
    ]),
    ('DELIVERY', [
        ('DOCKER', 'docker', '6172FF', 'CONTAINERS', (3, 5)),
        ('GH ACTIONS', 'githubactions', '2088FF', 'CI ON EVERY PROJECT', (1, 2, 3, 4, 5, 6, 7)),
        ('PYTEST', 'pytest', '0A9EDC', 'TEST SUITES', (1, 2, 3, 4)),
    ]),
]
ITEMS = [(r, *item) for r, (_, items) in enumerate(ROLES) for item in items]
PER = 7                     # ticks per selected item (0.56 s); 15 items -> 8.4 s
IDLE = (178, 184, 192)      # unselected marks


def brand(hexstr):
    """Brand colour, lifted toward white only when too dark to read on the panel."""
    c = tuple(int(hexstr[i:i + 2], 16) for i in (0, 2, 4))
    lum = (0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]) / 255
    return mix(c, (255, 255, 255), 0.55) if lum < 0.2 else c


_marks = {}


def mark(slug, px):
    """Anti-aliased alpha of a Simple Icons mark fitted into a px-by-px box."""
    if (slug, px) in _marks:
        return _marks[(slug, px)]
    svg = (ICONS / f'{slug}.svg').read_text().replace('<path ', '<path fill="#ffffff" ')
    with tempfile.TemporaryDirectory() as tmp:
        src, dst = Path(tmp) / 'i.svg', Path(tmp) / 'i.png'
        src.write_text(svg)
        subprocess.run(['magick', '-background', 'none', '-density', '1200', str(src), '-resize',
                        f'{px * 4}x{px * 4}', str(dst)], check=True,
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        im = Image.open(dst).convert('RGBA')
    canvas = Image.new('L', (px * 4, px * 4), 0)
    canvas.paste(im.getchannel('A'), ((px * 4 - im.width) // 2, (px * 4 - im.height) // 2))
    a = canvas.resize((px, px), Image.Resampling.BOX)
    _marks[(slug, px)] = a
    return a


def stamp(big, slug, colour, box, px):
    """Paste a mark (alpha) in `colour` centred in a display-pixel box."""
    a = mark(slug, px)
    x0, y0, x1, y1 = box
    big.paste(colour, (x0 + (x1 - x0 - px) // 2, y0 + (y1 - y0 - px) // 2), a)


def plates(im, x, y, lit, reveal):
    """Seven project plates numbered like the cards; lit ones take their card's colour in sequence."""
    d = ImageDraw.Draw(im)
    for n in range(1, 8):
        px = x + (n - 1) * 15
        on = n in lit and lit.index(n) < reveal
        col = PLATE[n - 1]
        d.rectangle((px, y, px + 12, y + 8), fill=col if on else (30, 33, 38),
                    outline=mix(col, WHITE, 0.35) if on else (46, 50, 57))
        draw_text(im, (px + 7, y + 2), f'{n:02d}', WHITE if on else PEWTER, anchor='c')


def wrap(parts, width):
    lines, cur = [], ''
    for part in parts:
        trial = part if not cur else f'{cur} · {part}'
        if text_width(trial) <= width:
            cur = trial
        else:
            lines.append(cur)
            cur = part
    lines.append(cur)
    return lines


def brackets(d, box, g):
    x0, y0, x1, y1 = box[0] - g, box[1] - g, box[2] + g, box[3] + g
    for cx, cy, sx, sy in ((x0, y0, 1, 1), (x1, y0, -1, 1), (x0, y1, 1, -1), (x1, y1, -1, -1)):
        d.line((cx, cy, cx + 3 * sx, cy), fill=RED)
        d.line((cx, cy, cx, cy + 3 * sy), fill=RED)


def inventory(mobile):
    k = 2 if mobile else 3
    w = 146 if mobile else 270
    grid_y = 53 if mobile else 16          # first role row
    row_h = 14
    slot_x = 50
    slot_w, slot_pitch = 16, 17
    h = grid_y + len(ROLES) * row_h + 3
    if mobile:
        panel = (3, 15, w - 4, 49)
    else:
        panel = (124, 15, w - 4, h - 4)
    frames = []
    for i in range(len(ITEMS) * PER):
        sel = i // PER
        sub = i % PER
        role, label, slug, hexstr, what, used = ITEMS[sel]
        im = Image.new('RGB', (w, h), GRAPHITE)
        d = ImageDraw.Draw(im)
        d.rectangle((0, 0, w - 1, h - 1), outline=INK)
        d.line((1, 1, w - 2, 1), fill=STEEL)
        draw_text(im, (5, 3), 'LOADOUT', SILVER, face=BIG, shadow=INK)
        if not mobile:
            draw_text(im, (w - 6, 4), 'EQUIPMENT BY ROLE', PEWTER, anchor='r')
        d.line((3, 12, w - 4, 12), fill=INK)
        # Inventory rows.
        slots = []
        for r, (rname, items) in enumerate(ROLES):
            y = grid_y + r * row_h
            here = r == role
            draw_text(im, (6, y + 5), rname, WHITE if here else PEWTER)
            if here:
                d.rectangle((3, y + 5, 4, y + 9), fill=RED)
            for c in range(len(items)):
                x = slot_x + c * slot_pitch
                box = (x, y + 1, x + slot_w - 1, y + row_h - 1)
                on = here and label == items[c][0]
                d.rectangle(box, fill=(38, 43, 50) if on else (21, 24, 28), outline=STEEL if on else (42, 47, 54))
                slots.append((box, items[c], on))
                if on:
                    brackets(d, box, round(3 * (1 - smooth(min(1, sub / 2)))))
        # Detail panel.
        x0, y0, x1, y1 = panel
        d.rectangle(panel, fill=(15, 17, 21), outline=(46, 50, 57))
        icon_box = (x0 + 3, y0 + 3, x0 + 28, y0 + 28) if not mobile else (x0 + 2, y0 + 3, x0 + 23, y0 + 24)
        col = brand(hexstr)
        tx = icon_box[2] + 5
        assert tx + text_width(what) <= x1 - 2 and tx + text_width(label, BIG) <= x1 - 2, label
        shown = label[:max(1, round(len(label) * min(1, (sub + 1) / 3)))]
        draw_text(im, (tx, y0 + 4), shown, WHITE, face=BIG, shadow=INK)
        draw_text(im, (tx, y0 + 14), what, PEWTER if sub < 2 else SILVER)
        if mobile:
            plates(im, tx, y0 + 23, list(used), sub + 1)
        else:
            draw_text(im, (tx, y0 + 24), 'USED IN', RED)
            plates(im, tx, y0 + 31, list(used), sub + 1)
            # Below the mark the names can use the panel's full width; every one must fit.
            names = wrap([PROJECTS[n - 1] for n in used], x1 - x0 - 6)
            assert len(names) <= 4 and y0 + 42 + 3 * 7 + 5 < y1, (label, names)
            for n, line in enumerate(names):
                draw_text(im, (x0 + 4, y0 + 42 + n * 7), line, SILVER)
        big = enlarge(im, k)
        # Marks at display resolution.
        for box, item, on in slots:
            b = tuple(v * k for v in box)
            stamp(big, item[1], brand(item[2]) if on else IDLE, (b[0] + k, b[1] + k, b[2], b[3]),
                  (slot_w - 4) * k)
        b = tuple(v * k for v in icon_box)
        size = (icon_box[2] - icon_box[0] - 2) * k
        # Equip: the mark scans in from the top over the first ticks of a selection.
        reveal = min(1.0, (sub + 1) / 3)
        a = mark(slug, size)
        cut = Image.new('L', a.size, 0)
        ImageDraw.Draw(cut).rectangle((0, 0, size, round(size * reveal)), fill=255)
        a = ImageChops.multiply(a, cut)
        big.paste(col, (b[0] + k, b[1] + k), a)
        if reveal < 1:
            yy = b[1] + k + round(size * reveal)
            ImageDraw.Draw(big).line((b[0], yy, b[2], yy), fill=WHITE, width=k)
        frames.append(big)
    name = 'loadout-mobile' if mobile else 'loadout-desktop'
    # The reduced-motion still shows React fully equipped: the last tick of its
    # selection, when every project plate that uses it (03-07) has lit.
    react = [item[1] for item in ITEMS].index('REACT')
    still = PER * react + PER - 1
    assert len(ITEMS[react][5]) <= PER, 'every plate must be lit by the still frame'
    write_frames(frames, UI / f'{name}.webp', colors=200, still_index=still,
                 still_path=UI / f'{name}-static.webp', reserve=[RED, WHITE] + PLATE)


# --------------------------------------------------------------- closing scene
GARAGE = None
CAR = None


def garage_native():
    global GARAGE, CAR
    if GARAGE is None:
        GARAGE = Image.open(HERO / 'garage.webp').convert('RGB').resize((270, 90), Image.Resampling.BOX)
        car = Image.open(HERO / 'car.webp').convert('RGBA')
        CAR = car.crop(car.getchannel('A').getbbox())
    return GARAGE, CAR


_car_cache = {}


def car_sprite(width):
    if width not in _car_cache:
        _, car = garage_native()
        h = max(1, round(car.height * width / car.width))
        _car_cache[width] = harden(car.resize((width, h), Image.Resampling.BOX))
    return _car_cache[width]


def tail_mask(spr):
    r, g, b, a = spr.split()
    red = ImageChops.subtract(r, ImageChops.lighter(g, b)).point(lambda v: 255 if v > 50 else 0)
    return ImageChops.multiply(red, a)


SHUTTER = [(74, 80, 88), (56, 61, 68), (38, 42, 48)]


# Lighter arcade red for the save line: about 7:1 on its pad, where signal red is under 4:1.
SAVE_RED = (255, 118, 102)


def closing(mobile):
    W, H = (146, 72) if mobile else (270, 72)
    k = 2 if mobile else 3
    bg, _ = garage_native()
    x_off = (270 - W) // 2
    scene_bg = bg.crop((x_off, 12, x_off + W, 12 + H))
    horizon = 39
    cx = 135 - x_off
    park_w, park_bottom = 64, 69
    ticks = 150                             # 12.0 s
    frames = []
    line1 = ['SEE YOU AT', 'THE NEXT BUILD'] if mobile else ['SEE YOU AT THE NEXT BUILD']
    line2 = 'CONTINUE ON GITHUB' if mobile else 'PROGRESS SAVED · CONTINUE ON GITHUB'
    for i in range(ticks):
        t = i * TICK_MS / 1000
        img = scene_bg.copy()
        d = ImageDraw.Draw(img)
        # Lights out, nearest bays first, after the car has gone.
        dark = 0.0
        if 4.2 <= t < 10.8:
            dark = smooth((t - 4.2) / 1.0)
        if dark:
            shade = Image.new('L', img.size, 0)
            sd = ImageDraw.Draw(shade)
            for y in range(H):
                # Near rows (bottom/top edges) go first, the far end last.
                dist = abs(y - horizon) / max(horizon, H - horizon)
                f = clamp(dark * 1.6 - (1 - dist) * 0.6)
                sd.line((0, y, W, y), fill=round(200 * f))
            img.paste((6, 7, 9), (0, 0), shade)
        # The car: idle, ignition, then away down the garage.
        if t < 4.2 or t >= 10.8:
            u = smooth((t - 1.0) / 3.0) if t < 4.2 else 0.0
            z = 1 + 13 * u ** 2.2
            cw = max(2, round(park_w / z))
            spr = car_sprite(cw)
            bottom = horizon + (park_bottom - horizon) / z
            shake = 1 if (0.4 <= t < 1.0 and i % 2) else 0
            x = round(cx - cw / 2) + shake
            y = round(bottom - spr.height)
            if u < 1 and cw >= 3:
                # Floor shadow, then reflections of the tail-lights trailing behind.
                sh = Image.new('L', img.size, 0)
                ImageDraw.Draw(sh).ellipse((x, round(bottom) - 1, x + cw, round(bottom) + 1), fill=150)
                img.paste((8, 9, 11), (0, 0), sh)
                lit = 0.4 <= t < 4.2
                if lit and u > 0.02:
                    for side in (0.18, 0.82):
                        lx = round(x + cw * side)
                        for yy in range(round(bottom) + 1, min(H, round(bottom) + 1 + round(10 * (1 - u)))):
                            a = 1 - (yy - bottom) / 10
                            d.point((lx, yy), fill=mix(img.getpixel((lx, yy)), RED, 0.7 * a))
                img.paste(spr, (x, y), spr)
                if lit:
                    m = tail_mask(spr)
                    glow = 0.65 if (t >= 1.0 or (i // 2) % 2 == 0) else 0.25
                    img.paste(Image.blend(img.crop((x, y, x + spr.width, y + spr.height)),
                                          Image.new('RGB', spr.size, (255, 70, 60)), glow), (x, y), m)
                elif cw > 6:
                    # Engine off: tail-lights fall to a dull red.
                    m = tail_mask(spr)
                    img.paste(Image.blend(img.crop((x, y, x + spr.width, y + spr.height)),
                                          Image.new('RGB', spr.size, (60, 16, 16)), 0.55), (x, y), m)
            elif t < 4.2 and (i // 2) % 2 == 0:
                # Two red points vanishing at the far end.
                d.point((cx - 1, horizon - 1), fill=RED)
                d.point((cx + 1, horizon - 1), fill=RED)
        # Shutter.
        if 5.4 <= t < 10.8 or t >= 10.8:
            if t < 6.4:
                drop = smooth((t - 5.4) / 1.0)
            elif t < 10.8:
                drop = 1.0
            else:
                drop = 1 - smooth((t - 10.8) / 1.1)
            edge = round(H * drop)
            if edge > 0:
                for y in range(edge):
                    d.line((0, y, W, y), fill=SHUTTER[(y + (H - edge)) % 3])
                # Bottom bar with hazard stripes.
                by = edge - 3
                d.rectangle((0, max(0, by), W, edge - 1), fill=(24, 26, 30))
                for x in range(-4, W, 6):
                    d.polygon(((x, edge - 1), (x + 3, edge - 1), (x + 5, max(0, by)), (x + 2, max(0, by))),
                              fill=RED_DARK)
                d.rectangle((W // 2 - 6, max(0, edge - 6), W // 2 + 6, max(0, edge - 5)), fill=(120, 126, 134))
        # Sign-off stamped on the closed shutter.
        if 6.5 <= t < 10.7:
            n_chars = int((t - 6.5) / 0.045)
            y = 18 if not mobile else 14
            shown = n_chars
            for line in line1:
                part = line[:max(0, shown)]
                shown -= len(line)
                if part:
                    lw = text_width(line, BIG)
                    lx = (W - lw) // 2
                    pad = Image.new('RGB', (lw + 6, 13), (20, 22, 26))
                    if part == line:
                        img.paste(pad, (lx - 3, y - 3))
                    draw_text(img, (lx, y), part, SILVER, face=BIG, shadow=INK)
                y += 12
            if t > 8.4:
                on = (i // 4) % 2 == 0 or t > 9.6
                lw = text_width(line2)
                lx = (W - lw) // 2 + 3
                d.rectangle((lx - 9, y + 1, lx + lw + 2, y + 9), fill=(12, 13, 16), outline=RED_DARK)
                if on:
                    draw_text(img, (lx, y + 3), line2, SAVE_RED)
                # Save lamp.
                d.rectangle((lx - 6, y + 4, lx - 4, y + 6), fill=RED if (i // 3) % 2 else RED_DARK)
        d.rectangle((0, 0, W - 1, H - 1), outline=INK)
        frames.append(enlarge(img, k))
    name = 'footer-mobile' if mobile else 'footer-desktop'
    write_frames(frames, UI / f'{name}.webp', colors=96, still_index=128, still_path=UI / f'{name}-static.webp',
                 reserve=[RED, RED_DARK, SAVE_RED, SILVER])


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


def heading_plates():
    """Number plates for the README project headings, drawn like the cards' marquee plates.

    Each is the 13x8 plate from the card's HUD, in the same project colour, at the
    pair cards' 2x scale, so a heading and its artwork carry the same mark.
    """
    for n, col in enumerate(PLATE, 1):
        im = Image.new('RGB', (13, 8), col)
        ImageDraw.Draw(im).rectangle((0, 0, 12, 7), outline=mix(col, WHITE, 0.35))
        draw_text(im, (6, 1), f'{n:02d}', WHITE, anchor='c')
        enlarge(im, 2).save(UI / f'plate-{n:02d}.webp', 'WEBP', lossless=True, quality=100, method=6)


def write_frames(frames, path, colors, still_index, still_path, reserve=()):
    """Frames are already at display size: one shared palette, merged repeats, lossless."""
    pal = build_palette(frames, colors, reserve)
    out, durations, prev = [], [], None
    for f in frames:
        q = f.quantize(palette=pal, dither=Image.Dither.NONE).convert('RGB')
        if prev is not None and q.tobytes() == prev.tobytes():
            durations[-1] += TICK_MS
            continue
        out.append(q)
        durations.append(TICK_MS)
        prev = q
    out[0].save(path, 'WEBP', save_all=True, append_images=out[1:], duration=durations, loop=0,
                lossless=True, quality=100, method=4, kmin=0, kmax=0)
    frames[still_index].quantize(palette=pal, dither=Image.Dither.NONE).convert('RGB').save(
        still_path, 'WEBP', lossless=True, quality=100, method=6)


def main(argv):
    UI.mkdir(parents=True, exist_ok=True)
    parts = argv or ['loadout', 'footer', 'divider', 'plates']
    for mobile in (False, True):
        if 'loadout' in parts:
            inventory(mobile)
        if 'footer' in parts:
            closing(mobile)
    if 'divider' in parts:
        divider()
    if 'plates' in parts:
        heading_plates()
    for p in sorted(UI.glob('*.webp')):
        print(f'{p.relative_to(ROOT)}: {p.stat().st_size:,} B')


if __name__ == '__main__':
    main(sys.argv[1:])
