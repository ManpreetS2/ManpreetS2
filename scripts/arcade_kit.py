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


class Theme:
    """One project's colour identity.

    `accent` fills the marquee plate and the lit rail node (white lettering sits on
    it); `accent_hi` is its bright form for pips, captions and small highlights;
    `second` is the project's secondary colour. The phosphor ramp (`glass`, `dim`,
    `mid`, `phos`, `hi`) and the panel tones (`grid`, `fill`) recolour everything
    drawn on the screens. `lamp` lights status LEDs that are not failures; `shade`
    tints cast shadows. Signal red stays reserved for failures and warnings.
    """

    def __init__(self, **kw):
        self.__dict__.update(kw)


THEMES = {
    # Emerald phosphor in bronze casings.
    'equitytrace': Theme(
        accent=(30, 128, 88), accent_hi=(104, 220, 160), second=(206, 156, 86), second_dark=(132, 92, 44),
        glass=(12, 32, 25), dim=(48, 102, 78), mid=(108, 168, 136), phos=(156, 218, 184), hi=(218, 248, 230),
        grid=(28, 60, 46), fill=(30, 72, 54), lamp=(120, 255, 176), shade=(30, 24, 16)),
    # Indigo night, icy regolith, violet pad beacons.
    'react': Theme(
        accent=(78, 72, 178), accent_hi=(170, 160, 255), second=(184, 118, 240), second_dark=(104, 64, 160),
        glass=(16, 18, 40), dim=(76, 86, 150), mid=(134, 150, 210), phos=(180, 200, 242), hi=(228, 238, 255),
        grid=(36, 40, 80), fill=(40, 44, 92), lamp=(214, 140, 255), shade=(14, 14, 36)),
    # Amber phosphor and copper cabling.
    'integrationlab': Theme(
        accent=(170, 92, 36), accent_hi=(246, 178, 86), second=(214, 128, 64), second_dark=(110, 58, 26),
        glass=(34, 22, 10), dim=(118, 80, 38), mid=(192, 144, 82), phos=(240, 192, 112), hi=(255, 230, 176),
        grid=(68, 46, 22), fill=(80, 54, 24), lamp=(255, 192, 96), shade=(26, 18, 12)),
    # Plum steel and lavender glass.
    'careerpilot': Theme(
        accent=(118, 60, 138), accent_hi=(214, 168, 250), second=(180, 154, 232), second_dark=(88, 46, 104),
        glass=(30, 22, 42), dim=(96, 76, 130), mid=(162, 140, 204), phos=(208, 190, 242), hi=(242, 232, 255),
        grid=(52, 40, 70), fill=(62, 44, 84), lamp=(222, 150, 255), shade=(24, 16, 30)),
    # Petrol-blue housings and cyan glass.
    'pagepulse': Theme(
        accent=(22, 112, 132), accent_hi=(108, 226, 236), second=(72, 206, 220), second_dark=(16, 70, 84),
        glass=(8, 34, 40), dim=(38, 108, 118), mid=(98, 178, 186), phos=(146, 228, 232), hi=(212, 250, 250),
        grid=(18, 62, 70), fill=(16, 58, 68), lamp=(120, 240, 250), shade=(8, 22, 28)),
    # Burnt orange lamps over warm brown boards.
    'strikecaller': Theme(
        accent=(184, 84, 30), accent_hi=(255, 160, 86), second=(132, 80, 44), second_dark=(70, 40, 22),
        glass=(32, 20, 12), dim=(128, 84, 50), mid=(202, 152, 106), phos=(242, 196, 146), hi=(255, 234, 204),
        grid=(64, 40, 24), fill=(72, 42, 22), lamp=(255, 176, 96), shade=(38, 20, 12)),
    # Midnight navy; crimson is the room's emergency light, not decoration.
    'system-down': Theme(
        accent=(46, 66, 148), accent_hi=(150, 176, 255), second=(206, 34, 52), second_dark=(110, 20, 32),
        glass=(12, 16, 34), dim=(60, 74, 122), mid=(122, 140, 194), phos=(172, 192, 238), hi=(222, 232, 255),
        grid=(28, 34, 62), fill=(36, 48, 92), lamp=(150, 186, 255), shade=(10, 12, 24)),
}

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


def clean_screen(img, mask, base=GLASS, keep=0.55, red_cap='gb'):
    """Wipe baked screen graphics but keep the glass shading of the original.

    The screen area is median-filtered (which removes one-pixel chart strokes),
    blurred, stripped of baked red highlights, pulled toward `base` and
    re-scanlined, then pasted through `mask`.
    """
    soft = img.filter(ImageFilter.MedianFilter(5)).filter(ImageFilter.GaussianBlur(2))
    # Baked red highlight boxes are content, not glass: drop red to the glass's own level.
    from PIL import ImageChops
    r, g, b = soft.split()
    # red_cap='g' ties red to green in the glass's own ratio, which also removes the
    # warm and magenta casts baked content leaves on cyan glass.
    if red_cap == 'g':
        ratio = base[0] / max(1, base[1])
        cap = g.point(lambda v: round(v * ratio))
    else:
        cap = ImageChops.lighter(g, b)
    soft = Image.merge('RGB', (ImageChops.darker(r, cap), g, b))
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


def hue_mask(img, lit=('R', 'B'), excess=25):
    """Mode-L mask of pixels cast by a coloured light: every channel in `lit` exceeds
    every other channel by at least `excess` (('R', 'B') finds violet light)."""
    from PIL import ImageChops
    ch = dict(zip('RGB', img.split()))
    hi = ch[lit[0]]
    for c in lit[1:]:
        hi = ImageChops.darker(hi, ch[c])
    rest = [ch[c] for c in 'RGB' if c not in lit]
    lo = rest[0]
    for c in rest[1:]:
        lo = ImageChops.lighter(lo, c)
    return ImageChops.subtract(hi, lo).point(lambda v: 255 if v >= excess else 0)


def relight(sprite, colour, top=0.15, bottom=None):
    """Grade an RGBA sprite toward its environment's light without touching its shape.

    Each pixel is blended toward its own luminance carried in `colour` (scaled so
    brightness is kept), by `top` at the first row and `bottom` at the last, so a
    figure can take more of an overhead lamp on the head than at the feet.
    """
    bottom = top if bottom is None else bottom
    rgb = sprite.convert('RGB')
    lum = rgb.convert('L')
    luma = max(1.0, 0.299 * colour[0] + 0.587 * colour[1] + 0.114 * colour[2])
    tint = Image.merge('RGB', [lum.point(lambda v, c=c: min(255, round(v * c / luma))) for c in colour])
    grad = Image.new('L', (1, sprite.height))
    for y in range(sprite.height):
        grad.putpixel((0, y), round(255 * lerp(top, bottom, y / max(1, sprite.height - 1))))
    out = Image.composite(tint, rgb, grad.resize(sprite.size))
    out.putalpha(sprite.getchannel('A'))
    return out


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
RAIL_NEXT = (158, 165, 174)  # upcoming rail steps: readable (6.6:1), still below done silver


def tinted(base, theme, amount=0.08):
    return mix(base, theme.accent, amount) if theme else base


def hud(w, number, title, n_stages, active, tick=0, theme=None):
    """Marquee bar: number plate in the project colour, display-face title, stage pips."""
    bar = Image.new('RGB', (w, HUD_H), tinted(GRAPHITE, theme))
    d = ImageDraw.Draw(bar)
    d.line((0, 0, w, 0), fill=INK)
    d.line((0, 1, w, 1), fill=tinted(STEEL, theme, 0.18))
    d.rectangle((2, 3, 14, 10), fill=theme.accent if theme else RED)
    draw_text(bar, (8, 4), number, WHITE, anchor='c')
    draw_text(bar, (18, 3), title, SILVER, face=BIG, shadow=INK)
    px0 = w - 4 - n_stages * 4 + 1
    for i in range(n_stages):
        fill = (theme.accent_hi if theme else RED) if i == active else (STEEL if i > active else PEWTER)
        d.rectangle((px0 + i * 4, 5, px0 + i * 4 + 2, 7), fill=fill)
    return bar


def rail(w, nodes, active, since=1.0, notes=None, tick=0, alarm=False, theme=None):
    """Architecture rail: display-face nodes joined by chevrons.

    `active` lights one node; `since` (seconds since it lit) drives a packet that
    runs along the connector from the previous node. `notes` adds a compact-face
    caption under each node. The lit node is filled in the project colour; `alarm`
    blinks it in signal red instead.
    """
    on_fill = theme.accent if theme else RED
    on_text = theme.accent_hi if theme else RED
    h = 16 + (8 if notes else 0)
    img = Image.new('RGB', (w, h), tinted(RAIL_BG, theme, 0.07))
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
        if on and alarm and (tick // 3) % 2 == 0:
            d.rectangle((bx, y0, bx + bw - 1, y1), fill=RED, outline=RED)
            draw_text(img, (bx + pad, y0 + 2), label, WHITE, face=BIG)
        elif on and not alarm:
            d.rectangle((bx, y0, bx + bw - 1, y1), fill=on_fill, outline=on_fill)
            draw_text(img, (bx + pad, y0 + 2), label, WHITE, face=BIG)
        elif on:
            d.rectangle((bx, y0, bx + bw - 1, y1), fill=(52, 20, 22), outline=RED)
            draw_text(img, (bx + pad, y0 + 2), label, RED, face=BIG)
        else:
            done = k < active
            d.rectangle((bx, y0, bx + bw - 1, y1), fill=(26, 29, 34), outline=STEEL if done else (52, 57, 65))
            draw_text(img, (bx + pad, y0 + 2), label, SILVER if done else RAIL_NEXT, face=BIG)
        if notes and notes[k]:
            nw = text_width(notes[k])
            nx = min(max(2, bx + bw // 2 - nw // 2), w - 2 - nw)
            draw_text(img, (nx, 17), notes[k], on_text if on else RAIL_NEXT)
    return img


def compose(scene, number, title, n_stages, active, nodes, node, since, notes=None, tick=0, alarm=False,
            theme=None):
    """Stack scene, marquee and architecture rail into one card, framed by an ink rim."""
    w, h = scene.size
    bar = hud(w, number, title, n_stages, active, tick, theme)
    rl = rail(w, nodes, node, since, notes, tick, alarm, theme)
    card = Image.new('RGB', (w, h + HUD_H + rl.height), GRAPHITE)
    card.paste(scene, (0, 0))
    card.paste(bar, (0, h))
    card.paste(rl, (0, h + HUD_H))
    ImageDraw.Draw(card).rectangle((0, 0, w - 1, card.height - 1), outline=INK)
    return card


# ------------------------------------------------------------------- output
def theme_colours(theme):
    """Exact colours a card draws with, reserved so quantisation never shifts them."""
    fixed = [INK, WHITE, SILVER, PEWTER, STEEL, RED, RED_DARK, RAIL_NEXT]
    if theme is None:
        return fixed
    keys = ('accent', 'accent_hi', 'second', 'second_dark', 'glass', 'dim', 'mid', 'phos', 'hi', 'lamp')
    return fixed + [getattr(theme, k) for k in keys]


def build_palette(frames, colors=128, reserve=()):
    """One shared adaptive palette from a strip of sample frames.

    `colors` entries adapt to the artwork; the `reserve` colours are appended
    exactly, so small saturated marks (a red warning bar, a rail plate) keep their
    true colour instead of being merged into a large area of similar hue.
    """
    sample = frames[::max(1, len(frames) // 24)]
    w, h = sample[0].size
    strip = Image.new('RGB', (w, h * len(sample)))
    for i, f in enumerate(sample):
        strip.paste(f, (0, i * h))
    reserve = list(dict.fromkeys(tuple(c) for c in reserve))
    pal = strip.quantize(colors=colors, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE)
    if not reserve:
        return pal
    entries = pal.getpalette()[:3 * colors]
    for c in reserve:
        entries += list(c)
    assert len(entries) <= 768, len(entries)
    entries += entries[-3:] * (256 - len(entries) // 3)
    out = Image.new('P', (1, 1))
    out.putpalette(entries)
    return out


def enlarge(img, k):
    return img.resize((img.width * k, img.height * k), Image.Resampling.NEAREST)


def write_card(frames, path, k, tick_ms, colors=128, still_index=0, still_path=None, reserve=()):
    pal = build_palette(frames, colors, reserve)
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
