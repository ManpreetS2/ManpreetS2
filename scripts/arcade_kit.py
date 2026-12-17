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
PEWTER = (112, 120, 130)    # inactive labels
SILVER = (196, 202, 208)    # primary lettering
WHITE = (238, 241, 242)     # stamps / highlights
RED = (212, 56, 50)         # signal red (matches the artwork's LEDs)
RED_DARK = (118, 28, 30)
GLASS = (20, 30, 34)        # CRT interior base
PHOS = (172, 192, 196)      # CRT phosphor
PHOS_DIM = (76, 98, 104)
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


def compose(scene, number, title, stages, active, blink=True, tick=0, chips=True):
    """Wrap a native scene in the shared cabinet bezel and HUD marquee."""
    w, h = scene.size
    card = Image.new('RGB', (w, h + HUD_H), GRAPHITE)
    card.paste(scene, (0, 0))
    d = ImageDraw.Draw(card)
    y0 = h
    d.line((0, y0, w, y0), fill=INK)
    d.line((0, y0 + 1, w, y0 + 1), fill=STEEL)
    # Stage number plate.
    d.rectangle((2, y0 + 3, 14, y0 + 10), fill=RED)
    draw_text(card, (8, y0 + 4), number, WHITE, anchor='c')
    x = 18
    x += draw_text(card, (x, y0 + 3), title, SILVER, face=BIG, shadow=INK)
    if chips:
        labels = [s for s in stages]
        widths = [text_width(s) for s in labels]
        total = sum(widths) + 7 * (len(labels) - 1)
        cx = w - 4 - total
        for i, (s, sw) in enumerate(zip(labels, widths)):
            on = i == active
            col = WHITE if on else PEWTER
            draw_text(card, (cx, y0 + 4), s, col)
            if on:
                d.line((cx, y0 + 10, cx + sw - 1, y0 + 10), fill=RED)
            if i < len(labels) - 1:
                d.point((cx + sw + 3, y0 + 6), fill=STEEL)
            cx += sw + 7
    else:
        label = stages[active]
        pips = len(stages)
        px0 = w - 4 - pips * 4 + 1
        for i in range(pips):
            fill = RED if i == active else (STEEL if i > active else PEWTER)
            d.rectangle((px0 + i * 4, y0 + 5, px0 + i * 4 + 2, y0 + 7), fill=fill)
        draw_text(card, (px0 - 5, y0 + 4), label, WHITE, anchor='r')
    # Bezel: one-pixel ink rim with a steel inner line on the scene edge.
    d.rectangle((0, 0, w - 1, h + HUD_H - 1), outline=INK)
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
