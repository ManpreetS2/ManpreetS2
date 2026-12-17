"""Shared pixel toolkit for the Midnight Arcade cards and chrome.

Every card is composed on a low native grid and enlarged with nearest-neighbour
sampling, exactly like the Midnight Burnout hero. The two bitmap faces below
extend the hero's lettering (same 7-row two-pixel-stem display face and 5-row
compact face) to the full alphabet, digits and the punctuation the cards need.
"""
from pathlib import Path
import math
from PIL import Image, ImageDraw, ImageFilter

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / 'assets/arcade/src'
OUT = ROOT / 'assets/arcade'

# ----------------------------------------------------------------- palette
INK = (11, 13, 16)          # outer rim / deepest shadow
GRAPHITE = (27, 31, 36)     # HUD panel
STEEL = (58, 64, 72)        # panel highlight
PEWTER = (128, 136, 146)    # inactive labels
SILVER = (196, 202, 208)    # primary lettering
WHITE = (238, 241, 242)     # stamps / highlights
RED = (212, 56, 50)         # signal red (matches the artwork's LEDs)
RED_DARK = (118, 28, 30)
GLASS = (20, 30, 34)        # CRT interior base
PHOS = (172, 192, 196)      # CRT phosphor
PHOS_DIM = (76, 98, 104)     # strokes and frames only, never lettering
PHOS_MID = (128, 152, 156)    # secondary lettering on glass
PHOS_HI = (226, 238, 236)

# ------------------------------------------------------------------- faces
BIG = {
    'A': ['..###..', '.##.##.', '##...##', '##...##', '#######', '##...##', '##...##'],
    'B': ['######.', '##...##', '##...##', '######.', '##...##', '##...##', '######.'],
    'C': ['.######', '##.....', '##.....', '##.....', '##.....', '##.....', '.######'],
    'D': ['######.', '##...##', '##...##', '##...##', '##...##', '##...##', '######.'],
    'E': ['#######', '##.....', '##.....', '######.', '##.....', '##.....', '#######'],
    'F': ['#######', '##.....', '##.....', '######.', '##.....', '##.....', '##.....'],
    'G': ['.######', '##.....', '##.....', '##..###', '##...##', '##...##', '.######'],
    'H': ['##...##', '##...##', '##...##', '#######', '##...##', '##...##', '##...##'],
    'I': ['#####', '.###.', '.###.', '.###.', '.###.', '.###.', '#####'],
    'J': ['....###', '.....##', '.....##', '.....##', '##...##', '##...##', '.#####.'],
    'K': ['##...##', '##..##.', '##.##..', '####...', '##.##..', '##..##.', '##...##'],
    'L': ['##.....', '##.....', '##.....', '##.....', '##.....', '##.....', '#######'],
    'M': ['##...##', '###.###', '#######', '##.#.##', '##...##', '##...##', '##...##'],
    'N': ['##...##', '###..##', '####.##', '##.####', '##..###', '##...##', '##...##'],
    'O': ['.#####.', '##...##', '##...##', '##...##', '##...##', '##...##', '.#####.'],
    'P': ['######.', '##...##', '##...##', '######.', '##.....', '##.....', '##.....'],
    'Q': ['.#####.', '##...##', '##...##', '##...##', '##.#.##', '##..##.', '.###.##'],
    'R': ['######.', '##...##', '##...##', '######.', '##.##..', '##..##.', '##...##'],
    'S': ['.######', '##.....', '##.....', '.#####.', '.....##', '.....##', '######.'],
    'T': ['#######', '..###..', '..###..', '..###..', '..###..', '..###..', '..###..'],
    'U': ['##...##', '##...##', '##...##', '##...##', '##...##', '##...##', '.#####.'],
    'V': ['##...##', '##...##', '##...##', '##...##', '.##.##.', '..###..', '...#...'],
    'W': ['##...##', '##...##', '##...##', '##.#.##', '#######', '###.###', '##...##'],
    'X': ['##...##', '.##.##.', '..###..', '..###..', '..###..', '.##.##.', '##...##'],
    'Y': ['##...##', '##...##', '.##.##.', '..###..', '..###..', '..###..', '..###..'],
    'Z': ['#######', '....##.', '...##..', '..##...', '.##....', '##.....', '#######'],
    '0': ['.#####.', '##..###', '##.####', '####.##', '###..##', '##...##', '.#####.'],
    '1': ['..###..', '.####..', '..###..', '..###..', '..###..', '..###..', '.#####.'],
    '2': ['.#####.', '##...##', '.....##', '...###.', '.###...', '##.....', '#######'],
    '3': ['######.', '.....##', '.....##', '..####.', '.....##', '.....##', '######.'],
    '4': ['##...##', '##...##', '##...##', '#######', '.....##', '.....##', '.....##'],
    '5': ['#######', '##.....', '######.', '.....##', '.....##', '##...##', '.#####.'],
    '6': ['.#####.', '##.....', '##.....', '######.', '##...##', '##...##', '.#####.'],
    '7': ['#######', '.....##', '....##.', '...##..', '..##...', '..##...', '..##...'],
    '8': ['.#####.', '##...##', '##...##', '.#####.', '##...##', '##...##', '.#####.'],
    '9': ['.#####.', '##...##', '##...##', '.######', '.....##', '.....##', '.#####.'],
    '.': ['..', '..', '..', '..', '..', '##', '##'],
    '-': ['....', '....', '....', '####', '....', '....', '....'],
    ':': ['..', '##', '##', '..', '##', '##', '..'],
    '!': ['##', '##', '##', '##', '##', '..', '##'],
    '?': ['.#####.', '##...##', '....##.', '...##..', '...##..', '.......', '...##..'],
    '·': ['..', '..', '..', '##', '##', '..', '..'],
    ' ': ['...'] * 7,
}
SMALL = {
    'A': ['.##.', '#..#', '####', '#..#', '#..#'], 'B': ['###.', '#..#', '###.', '#..#', '###.'],
    'C': ['.###', '#...', '#...', '#...', '.###'], 'D': ['###.', '#..#', '#..#', '#..#', '###.'],
    'E': ['####', '#...', '###.', '#...', '####'], 'F': ['####', '#...', '###.', '#...', '#...'],
    'G': ['.###', '#...', '#.##', '#..#', '.###'], 'H': ['#..#', '#..#', '####', '#..#', '#..#'],
    'I': ['###', '.#.', '.#.', '.#.', '###'], 'J': ['..##', '...#', '...#', '#..#', '.##.'],
    'K': ['#..#', '#.#.', '##..', '#.#.', '#..#'], 'L': ['#...', '#...', '#...', '#...', '####'],
    'M': ['#...#', '##.##', '#.#.#', '#...#', '#...#'], 'N': ['#..#', '##.#', '#.##', '#..#', '#..#'],
    'O': ['.##.', '#..#', '#..#', '#..#', '.##.'], 'P': ['###.', '#..#', '###.', '#...', '#...'],
    'Q': ['.##.', '#..#', '#..#', '#.#.', '.#.#'], 'R': ['###.', '#..#', '###.', '#.#.', '#..#'],
    'S': ['.###', '#...', '.##.', '...#', '###.'], 'T': ['###', '.#.', '.#.', '.#.', '.#.'],
    'U': ['#..#', '#..#', '#..#', '#..#', '.##.'], 'V': ['#...#', '#...#', '#...#', '.#.#.', '..#..'],
    'W': ['#...#', '#...#', '#.#.#', '##.##', '#...#'], 'X': ['#..#', '#..#', '.##.', '#..#', '#..#'],
    'Y': ['#.#', '#.#', '.#.', '.#.', '.#.'], 'Z': ['####', '...#', '.##.', '#...', '####'],
    '0': ['###', '#.#', '#.#', '#.#', '###'], '1': ['.#.', '##.', '.#.', '.#.', '###'],
    '2': ['##.', '..#', '.#.', '#..', '###'], '3': ['##.', '..#', '.#.', '..#', '##.'],
    '4': ['#.#', '#.#', '###', '..#', '..#'], '5': ['###', '#..', '##.', '..#', '##.'],
    '6': ['.##', '#..', '###', '#.#', '###'], '7': ['###', '..#', '.#.', '.#.', '.#.'],
    '8': ['###', '#.#', '###', '#.#', '###'], '9': ['###', '#.#', '###', '..#', '##.'],
    '.': ['.', '.', '.', '.', '#'], ',': ['.', '.', '.', '#', '#'], ':': ['.', '#', '.', '#', '.'],
    '-': ['...', '...', '###', '...', '...'], '+': ['...', '.#.', '###', '.#.', '...'],
    '/': ['..#', '..#', '.#.', '#..', '#..'], '>': ['#..', '.#.', '..#', '.#.', '#..'],
    '<': ['..#', '.#.', '#..', '.#.', '..#'], '=': ['...', '###', '...', '###', '...'],
    '%': ['#.#', '..#', '.#.', '#..', '#.#'], '!': ['#', '#', '#', '.', '#'],
    '?': ['##.', '..#', '.#.', '...', '.#.'], '·': ['.', '.', '#', '.', '.'],
    '(': ['.#', '#.', '#.', '#.', '.#'], ')': ['#.', '.#', '.#', '.#', '#.'],
    '_': ['...', '...', '...', '...', '###'], "'": ['#', '#', '.', '.', '.'],
    '→': ['....', '..#.', '####', '..#.', '....'], '#': ['.#.#.', '#####', '.#.#.', '#####', '.#.#.'],
    ' ': ['..'] * 5,
}


def text_mask(text, face=SMALL, gap=1):
    """1-bit mask of a string in a bitmap face (unknown characters become spaces)."""
    glyphs = [face.get(c, face[' ']) for c in text.upper()]
    rows = len(face['A'])
    w = sum(len(g[0]) for g in glyphs) + gap * max(0, len(glyphs) - 1)
    m = Image.new('1', (max(w, 1), rows))
    px = m.load()
    x = 0
    for g in glyphs:
        for r, row in enumerate(g):
            for k, ch in enumerate(row):
                if ch == '#':
                    px[x + k, r] = 1
        x += len(g[0]) + gap
    return m


def text_width(text, face=SMALL, gap=1):
    return text_mask(text, face, gap).width


def draw_text(img, xy, text, color, face=SMALL, gap=1, shadow=None, anchor='l'):
    """Stamp bitmap text; anchor 'l', 'c' or 'r' on the x coordinate."""
    m = text_mask(text, face, gap)
    x, y = xy
    if anchor == 'c':
        x -= m.width // 2
    elif anchor == 'r':
        x -= m.width
    if shadow:
        img.paste(shadow, (x + 1, y + 1), m)
    img.paste(color, (x, y), m)
    return m.width


# ---------------------------------------------------------------- utilities
def clamp(v, lo=0.0, hi=1.0):
    return lo if v < lo else hi if v > hi else v


def smooth(v):
    v = clamp(v)
    return v * v * (3 - 2 * v)


def lerp(a, b, t):
    return a + (b - a) * t


def mix(c1, c2, t):
    return tuple(round(lerp(a, b, clamp(t))) for a, b in zip(c1, c2))


def load_background(name, crop, size):
    """Crop (in the 960-wide working copy's coordinates) and box-reduce to native."""
    im = Image.open(SRC / f'{name}.webp').convert('RGB').crop(crop)
    return im.resize(size, Image.Resampling.BOX)


def load_sprite(name):
    return Image.open(SRC / f'{name}.webp').convert('RGBA')


def harden(im, cut=128):
    a = im.getchannel('A').point(lambda v: 255 if v >= cut else 0)
    out = im.copy()
    out.putalpha(a)
    return out


def to_native(sprite, scale, angle=0.0, pivot=None):
    """Rotate on the high-resolution copy, then box-reduce to the native grid.

    Returns (image, anchor) where anchor is the pivot's position in the result.
    """
    w, h = sprite.size
    px, py = pivot if pivot else (w / 2, h / 2)
    if angle:
        pad = int(math.hypot(w, h))
        canvas = Image.new('RGBA', (pad * 2, pad * 2))
        canvas.paste(sprite, (int(pad - px), int(pad - py)))
        canvas = canvas.rotate(angle, resample=Image.Resampling.BICUBIC, center=(pad, pad))
        box = canvas.getchannel('A').getbbox() or (0, 0, 1, 1)
        canvas = canvas.crop(box)
        ax, ay = pad - box[0], pad - box[1]
        sprite, px, py = canvas, ax, ay
        w, h = sprite.size
    # Snap the scale so the pivot lands on a whole native pixel.
    nw, nh = max(1, round(w * scale)), max(1, round(h * scale))
    out = harden(sprite.resize((nw, nh), Image.Resampling.BOX))
    return out, (px * scale, py * scale)


def rounded_mask(size, box, radius):
    m = Image.new('L', size, 0)
    ImageDraw.Draw(m).rounded_rectangle(box, radius=radius, fill=255)
    return m


def clean_screen(img, mask, base=GLASS, keep=0.55):
    """Wipe baked screen graphics but keep the glass shading of the original.

    The screen area is median-filtered (which removes one-pixel chart strokes),
    blurred, pulled toward `base` and re-scanlined, then pasted through `mask`.
    """
    soft = img.filter(ImageFilter.MedianFilter(5)).filter(ImageFilter.GaussianBlur(2))
    tint = Image.new('RGB', img.size, base)
    glass = Image.blend(tint, soft, keep)
    lines = Image.new('L', img.size, 0)
    d = ImageDraw.Draw(lines)
    for y in range(0, img.height, 2):
        d.line((0, y, img.width, y), fill=26)
    glass.paste((0, 0, 0), (0, 0), lines)
    img.paste(glass, (0, 0), mask)
    return img


def glow(img, box, color, strength=0.5, round_=False):
    """Brighten a small rectangle (or its inscribed ellipse) toward a colour."""
    if strength <= 0:
        return
    region = img.crop(box)
    lit = Image.blend(region, Image.new('RGB', region.size, color), strength)
    if round_:
        m = Image.new('L', region.size, 0)
        ImageDraw.Draw(m).ellipse((0, 0, region.width - 1, region.height - 1), fill=255)
        img.paste(lit, box[:2], m)
    else:
        img.paste(lit, box[:2])


def red_spots(img, box=None, excess=45, min_px=2):
    """Centres of the small red lamps baked into a background (r well above g and b)."""
    w, h = img.size
    x0, y0, x1, y1 = box or (0, 0, w, h)
    px = img.load()
    seen, spots = set(), []
    for y in range(y0, y1):
        for x in range(x0, x1):
            if (x, y) in seen:
                continue
            r, g, b = px[x, y]
            if r - max(g, b) < excess:
                continue
            stack, pts = [(x, y)], []
            seen.add((x, y))
            while stack:
                cx, cy = stack.pop()
                pts.append((cx, cy))
                for nx, ny in ((cx + 1, cy), (cx - 1, cy), (cx, cy + 1), (cx, cy - 1)):
                    if x0 <= nx < x1 and y0 <= ny < y1 and (nx, ny) not in seen:
                        rr, gg, bb = px[nx, ny]
                        if rr - max(gg, bb) >= excess:
                            seen.add((nx, ny))
                            stack.append((nx, ny))
            if len(pts) >= min_px:
                spots.append((round(sum(p[0] for p in pts) / len(pts)), round(sum(p[1] for p in pts) / len(pts)),
                              len(pts)))
    return spots


def red_mask(img, excess=25):
    """Mode-L mask of red-dominant pixels (baked light effects)."""
    r, g, b = img.split()
    from PIL import ImageChops
    diff = ImageChops.subtract(r, ImageChops.lighter(g, b))
    return diff.point(lambda v: 255 if v >= excess else 0)


# --------------------------------------------------------------- card chrome
HUD_H = 12
RAIL_BG = (17, 19, 23)
RAIL_LINE = (40, 44, 51)


def hud(w, number, title, n_stages, active, tick=0):
    """Marquee bar: red number plate, display-face title, stage pips."""
    bar = Image.new('RGB', (w, HUD_H), GRAPHITE)
    d = ImageDraw.Draw(bar)
    d.line((0, 0, w, 0), fill=INK)
    d.line((0, 1, w, 1), fill=STEEL)
    d.rectangle((2, 3, 14, 10), fill=RED)
    draw_text(bar, (8, 4), number, WHITE, anchor='c')
    draw_text(bar, (18, 3), title, SILVER, face=BIG, shadow=INK)
    px0 = w - 4 - n_stages * 4 + 1
    for i in range(n_stages):
        fill = RED if i == active else (STEEL if i > active else PEWTER)
        d.rectangle((px0 + i * 4, 5, px0 + i * 4 + 2, 7), fill=fill)
    return bar


def rail(w, nodes, active, since=1.0, notes=None, tick=0, alarm=False):
    """Architecture rail: display-face nodes joined by chevrons.

    `active` lights one node; `since` (seconds since it lit) drives a packet that
    runs along the connector from the previous node. `notes` adds a compact-face
    caption under each node. `alarm` blinks the active node instead of filling it.
    """
    h = 16 + (8 if notes else 0)
    img = Image.new('RGB', (w, h), RAIL_BG)
    d = ImageDraw.Draw(img)
    d.line((0, 0, w, 0), fill=RAIL_LINE)
    tws = [text_width(n, BIG) for n in nodes]
    pad = 3
    boxes = [tw + 2 * pad for tw in tws]
    margin = 4
    gap = (w - 2 * margin - sum(boxes)) / max(1, len(nodes) - 1)
    if gap < 9:
        pad = 2
        boxes = [tw + 2 * pad for tw in tws]
        gap = (w - 2 * margin - sum(boxes)) / max(1, len(nodes) - 1)
    assert gap >= 7, (nodes, gap)
    xs, x = [], float(margin)
    for bw in boxes:
        xs.append(round(x))
        x += bw + gap
    y0, y1 = 3, 13
    cy = 8
    # Connectors with a chevron in the middle of each gap.
    for k in range(len(nodes) - 1):
        a, b = xs[k] + boxes[k], xs[k + 1] - 1
        lit = k < active
        col = PEWTER if lit else STEEL
        for xx in range(a + 1, b):
            if lit or xx % 2 == 0:
                d.point((xx, cy), fill=col)
        mx = (a + b) // 2
        for j in range(3):
            d.point((mx - 1 + j, cy - 2 + j), fill=SILVER if lit else PEWTER)
            d.point((mx - 1 + j, cy + 2 - j), fill=SILVER if lit else PEWTER)
    # Packet travelling into the active node.
    if active > 0 and since < 0.32:
        a, b = xs[active - 1] + boxes[active - 1], xs[active] - 1
        px = round(a + (b - a) * clamp(since / 0.32))
        d.rectangle((px - 1, cy - 1, px, cy), fill=WHITE)
    for k, (label, bx, bw) in enumerate(zip(nodes, xs, boxes)):
        on = k == active
        if on and not (alarm and (tick // 3) % 2):
            d.rectangle((bx, y0, bx + bw - 1, y1), fill=RED, outline=RED)
            draw_text(img, (bx + pad, y0 + 2), label, WHITE, face=BIG)
        elif on:
            d.rectangle((bx, y0, bx + bw - 1, y1), fill=(52, 20, 22), outline=RED)
            draw_text(img, (bx + pad, y0 + 2), label, RED, face=BIG)
        else:
            done = k < active
            d.rectangle((bx, y0, bx + bw - 1, y1), fill=(26, 29, 34), outline=STEEL if done else (44, 48, 55))
            draw_text(img, (bx + pad, y0 + 2), label, SILVER if done else PEWTER, face=BIG)
        if notes and notes[k]:
            nw = text_width(notes[k])
            nx = min(max(2, bx + bw // 2 - nw // 2), w - 2 - nw)
            draw_text(img, (nx, 17), notes[k], RED if on else PEWTER)
    return img


def compose(scene, number, title, n_stages, active, nodes, node, since, notes=None, tick=0, alarm=False):
    """Stack scene, marquee and architecture rail into one card, framed by an ink rim."""
    w, h = scene.size
    bar = hud(w, number, title, n_stages, active, tick)
    rl = rail(w, nodes, node, since, notes, tick, alarm)
    card = Image.new('RGB', (w, h + HUD_H + rl.height), GRAPHITE)
    card.paste(scene, (0, 0))
    card.paste(bar, (0, h))
    card.paste(rl, (0, h + HUD_H))
    ImageDraw.Draw(card).rectangle((0, 0, w - 1, card.height - 1), outline=INK)
    return card


# ------------------------------------------------------------------- output
def build_palette(frames, colors=128):
    """One shared adaptive palette from a strip of sample frames."""
    sample = frames[::max(1, len(frames) // 24)]
    w, h = sample[0].size
    strip = Image.new('RGB', (w, h * len(sample)))
    for i, f in enumerate(sample):
        strip.paste(f, (0, i * h))
    return strip.quantize(colors=colors, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE)


def enlarge(img, k):
    return img.resize((img.width * k, img.height * k), Image.Resampling.NEAREST)


def write_card(frames, path, k, tick_ms, colors=128, still_index=0, still_path=None):
    pal = build_palette(frames, colors)
    out, durations = [], []
    prev = None
    for f in frames:
        q = f.quantize(palette=pal, dither=Image.Dither.NONE).convert('RGB')
        if prev is not None and q.tobytes() == prev.tobytes():
            durations[-1] += tick_ms
            continue
        out.append(q)
        durations.append(tick_ms)
        prev = q
    big = [enlarge(f, k) for f in out]
    big[0].save(path, 'WEBP', save_all=True, append_images=big[1:], duration=durations,
                loop=0, lossless=True, quality=100, method=4, kmin=0, kmax=0)
    if still_path is not None:
        still = frames[still_index].quantize(palette=pal, dither=Image.Dither.NONE).convert('RGB')
        enlarge(still, k).save(still_path, 'WEBP', lossless=True, quality=100, method=6)
    return len(out), sum(durations)
