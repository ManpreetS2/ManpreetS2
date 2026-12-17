#!/usr/bin/env python3
"""Render the "Midnight Burnout" profile hero from the cleaned `burnout/` sources.

Everything is drawn on a low internal pixel grid (320 x 106 on desktop,
180 x 120 on mobile) and enlarged with nearest-neighbour sampling, so the car,
smoke and lettering share one pixel grid. Run from the repository root:

    python3 scripts/generate_burnout_hero.py

Requires Pillow built with WebP support. Output is lossless animated WebP plus a still.
Prepare the sources first with scripts/prepare_burnout_sources.py if they are absent.

Timeline (12.0 s loop, 80 ms ticks)
  0-2 s   ignition: rear close-up, engine shake, taillight pulse
  2-4 s   launch: the car pulls away down the garage, tyre smoke starts below frame
  4-6 s   takeover: a rising wall of smoke covers car and garage
  6-9 s   identity: arcade lettering stamps in over drifting silver smoke
  9-12 s  reset: lettering blinks out, the smoke disperses left to right and
          uncovers the close-up the loop starts on
"""
from pathlib import Path
import math
import random
from PIL import Image, ImageChops

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'assets/living'
SRC = OUT / 'burnout'
TICK = 0.08
TICKS = 150  # 12.0 s

CAR = Image.open(SRC / 'car.webp').convert('RGBA')
GARAGE = Image.open(SRC / 'garage.webp').convert('RGB')
SMOKE_SRC = [Image.open(SRC / f'smoke{i:02d}.webp').convert('RGBA') for i in range(12)]

# Car-image landmarks (car.webp is 800 px wide): plate/badge focus and tyre contact.
FOCUS = (400, 226)
CONTACT_V = 556
TYRES_U = (96, 704)
TAIL_MASK = None

# --------------------------------------------------------------------- lettering
# Original 7-row arcade face with two-pixel stems for the name.
BIG = {
    'M': ['##...##', '###.###', '#######', '##.#.##', '##...##', '##...##', '##...##'],
    'A': ['..###..', '.##.##.', '##...##', '##...##', '#######', '##...##', '##...##'],
    'N': ['##...##', '###..##', '####.##', '##.####', '##..###', '##...##', '##...##'],
    'P': ['######.', '##...##', '##...##', '######.', '##.....', '##.....', '##.....'],
    'R': ['######.', '##...##', '##...##', '######.', '##.##..', '##..##.', '##...##'],
    'E': ['#######', '##.....', '##.....', '######.', '##.....', '##.....', '#######'],
    'T': ['#######', '..###..', '..###..', '..###..', '..###..', '..###..', '..###..'],
    'S': ['.######', '##.....', '##.....', '.#####.', '.....##', '.....##', '######.'],
    'I': ['#####', '.###.', '.###.', '.###.', '.###.', '.###.', '#####'],
    'G': ['.######', '##.....', '##.....', '##..###', '##...##', '##...##', '.######'],
    'H': ['##...##', '##...##', '##...##', '#######', '##...##', '##...##', '##...##'],
    ' ': ['...'] * 7,
}
# Compact 5-row face for the discipline line.
SMALL = {
    'S': ['.###', '#...', '.##.', '...#', '###.'], 'O': ['.##.', '#..#', '#..#', '#..#', '.##.'],
    'F': ['####', '#...', '###.', '#...', '#...'], 'T': ['###', '.#.', '.#.', '.#.', '.#.'],
    'W': ['#...#', '#...#', '#.#.#', '##.##', '#...#'], 'A': ['.##.', '#..#', '####', '#..#', '#..#'],
    'R': ['###.', '#..#', '###.', '#.#.', '#..#'], 'E': ['####', '#...', '###.', '#...', '####'],
    'Y': ['#.#', '#.#', '.#.', '.#.', '.#.'], 'M': ['#...#', '##.##', '#.#.#', '#...#', '#...#'],
    'I': ['###', '.#.', '.#.', '.#.', '###'], 'Q': ['.##.', '#..#', '#..#', '#.#.', '.#.#'],
    'U': ['#..#', '#..#', '#..#', '#..#', '.##.'], 'N': ['#..#', '##.#', '#.##', '#..#', '#..#'],
    'V': ['#...#', '#...#', '#...#', '.#.#.', '..#..'], 'C': ['.###', '#...', '#...', '#...', '.###'],
    'H': ['#..#', '#..#', '####', '#..#', '#..#'], '·': ['.', '.', '#', '.', '.'], ' ': ['..'],
}
SMALL[' '] = ['..'] * 5


def glyph_mask(text, face, scale, gap):
    """Return the text as a 1-bit mask plus each glyph's x-extent."""
    widths = [len(face[c][0]) * scale for c in text]
    w = sum(widths) + gap * (len(text) - 1)
    h = len(face['A' if 'A' in face else 'S']) * scale
    mask = Image.new('1', (w, h))
    px = mask.load()
    spans, x = [], 0
    for c, cw in zip(text, widths):
        for r, row in enumerate(face[c]):
            for k, ch in enumerate(row):
                if ch == '#':
                    for dy in range(scale):
                        for dx in range(scale):
                            px[x + k * scale + dx, r * scale + dy] = 1
        spans.append((x, x + cw, c))
        x += cw + gap
    return mask, spans


def outline(mask):
    """Eight-neighbour dilation of a mode-1 mask by one pixel."""
    out = mask.copy()
    for dx in (-1, 0, 1):
        for dy in (-1, 0, 1):
            out = ImageChops.logical_or(out, ImageChops.offset(mask, dx, dy))
    return out


def lettering(lines, w, h, theme):
    """Pre-render the identity block: per-line masks, positions and colours."""
    blocks = []
    total = sum(m.height for m, _, _ in lines) + sum(g for _, _, g in lines[:-1])
    y = (h - total) // 2 + (1 if h > 110 else 0)
    for mask, spans, gap_after in lines:
        x = (w - mask.width) // 2
        blocks.append((mask, spans, x, y))
        y += mask.height + gap_after
    return blocks


# ------------------------------------------------------------------------ smoke
def smoke_native():
    """Reduce each smoke cell to its 40 px native grid: tone index + 1-bit alpha."""
    cells = []
    for im in SMOKE_SRC:
        small = im.resize((40, 40), Image.Resampling.BOX)
        lum = small.convert('L')
        alpha = small.getchannel('A').point(lambda a: 255 if a >= 120 else 0)
        # Sheet tones cluster near 56 / 104 / 155 / 215 luminance.
        tone = lum.point(lambda v: 0 if v < 80 else 1 if v < 128 else 2 if v < 182 else 3)
        cells.append((tone, alpha))
    return cells


NATIVE = smoke_native()
_cloud_cache = {}


def cloud(cell, m, palette, flip=False):
    key = (cell, m, palette, flip)
    if key not in _cloud_cache:
        tone, alpha = NATIVE[cell]
        size = (40 * m, 40 * m)
        rgb = Image.new('RGB', tone.size)
        lut = []
        for ch in range(3):
            lut += [palette[i][ch] if i < 4 else 0 for i in range(256)]
        rgb = Image.merge('RGB', [tone.point(lut[ch * 256:(ch + 1) * 256]) for ch in range(3)])
        sprite = rgb.convert('RGBA')
        sprite.putalpha(alpha)
        sprite = sprite.resize(size, Image.Resampling.NEAREST)
        _cloud_cache[key] = sprite.transpose(Image.Transpose.FLIP_LEFT_RIGHT) if flip else sprite
    return _cloud_cache[key]


def mix(a, b, u):
    return tuple(tuple(round(x + (y - x) * u) for x, y in zip(ca, cb)) for ca, cb in zip(a, b))


# ------------------------------------------------------------------------- scene
def ease_in(u, p=2.2):
    u = max(0.0, min(1.0, u))
    return u ** p


def smooth(u):
    u = max(0.0, min(1.0, u))
    return u * u * (3 - 2 * u)


class Scene:
    def __init__(self, mobile, light):
        self.mobile, self.light = mobile, light
        self.w, self.h = (180, 120) if mobile else (320, 106)
        self.up = 2 if mobile else 3
        w, h = self.w, self.h
        # Static garage on the internal grid.
        gh = h if mobile else round(GARAGE.height * w / GARAGE.width)
        gw = round(GARAGE.width * gh / GARAGE.height) if mobile else w
        g = GARAGE.resize((gw, gh), Image.Resampling.BOX)
        left = (gw - w) // 2
        self.garage = g.crop((left, 0, left + w, h))
        self.horizon = 185 / 321 * gh  # floor vanishing line of the supplied garage
        # Close-up framing: plate, badge and inner taillights fill the frame.
        self.s0 = w / (480 if mobile else 700)
        self.c1 = h / 2 + (CONTACT_V - FOCUS[1]) * self.s0
        # Smoke palettes: sheet tones for the takeover, lifted silver for the reveal.
        self.p_take = ((52, 60, 72), (98, 106, 117), (150, 156, 164), (214, 218, 222))
        lift = 10 if light else 0
        self.p_reveal = tuple(tuple(min(255, v + lift) for v in c) for c in
                              ((146, 153, 162), (170, 176, 184), (191, 196, 202), (214, 218, 223)))
        rnd = random.Random(1987)
        self.particles = []
        # Tyre smoke during the launch, emitted where each rear tyre is at that moment.
        for k in range(0, 27):
            t0 = 2.0 + k * 0.08
            z = self.z(t0)
            for side, u in enumerate(TYRES_U):
                if k % 2 != side % 2 and z > 2.5:
                    continue
                x, y = self.car_point(t0, u, CONTACT_V)
                m = 3 if z < 3 else 2 if z < 6 else 1
                self.particles.append(dict(t0=t0, x=x + rnd.randint(-4, 4), y=y, m=m, life=rnd.uniform(1.1, 1.6),
                                           vx=(-1 if side == 0 else 1) * rnd.uniform(1, 4) * m,
                                           vy=-rnd.uniform(3, 7) * m, z=z, start=0))
        # The blanket: a dense grid of grown clouds that rises as one wall and
        # becomes the silver background for the lettering.
        m = 2 if mobile else 3
        cols, rows, dx = (7, 5, 32) if mobile else (8, 4, 48)
        self.blanket = []
        for r in range(rows):
            for c in range(cols):
                self.blanket.append(dict(
                    x=-8 + c * dx + (dx // 2 if r % 2 else 0) + rnd.randint(-5, 5),
                    y=(50 if not mobile else 34) + r * (30 if not mobile else 28) + rnd.randint(-4, 4),
                    m=m, lag=rnd.uniform(0, 0.35), flip=rnd.random() < 0.5, dis=rnd.uniform(-30, 30), full=rnd.choice((7, 8, 8)), grow=rnd.uniform(0.7, 1.1), phase=rnd.uniform(0, 6.28)))
        self.jag = [rnd.randint(-8, 8) for _ in range(h // 4 + 1)]
        self.particles.sort(key=lambda p: -p['z'])
        # Text.
        if mobile:
            lines = [glyph_mask('MANPREET', BIG, 2, 2) + (5,), glyph_mask('SINGH', BIG, 2, 2) + (9,),
                     glyph_mask('SOFTWARE SYSTEMS · AI', SMALL, 1, 1) + (3,),
                     glyph_mask('QUANTITATIVE RESEARCH', SMALL, 1, 1) + (0,)]
        else:
            lines = [glyph_mask('MANPREET SINGH', BIG, 2, 2) + (9,),
                     glyph_mask('SOFTWARE SYSTEMS · AI · QUANTITATIVE RESEARCH', SMALL, 1, 1) + (0,)]
        self.blocks = lettering(lines, w, h, light)

    # Perspective: z = 1 is the close-up; the car recedes toward the garage horizon.
    def z(self, t):
        u = max(0.0, min(1.3, (t - 2.0) / 2.3))
        return 1 + 15 * u ** 2.4

    def car_scale(self, t):
        return self.s0 / self.z(t)

    def sway(self, t):
        if t < 2.0:
            return 0.0
        return 3.0 * math.sin((t - 2.0) * 11) * max(0.0, 1 - (t - 2.0) / 1.6)

    def car_point(self, t, u, v):
        s = self.car_scale(t)
        cy = self.horizon + (self.c1 - self.horizon) / self.z(t)
        x = self.w / 2 + self.sway(t) + (u - FOCUS[0]) * s
        y = cy - (CONTACT_V - v) * s
        return x, y

    def rise(self, t, lag=0.0):
        """How far the smoke blanket still sits below its resting place."""
        return (self.h + 110) * (1 - smooth((t - 3.7 - lag) / 1.85))

    def palette(self, t):
        u = min(1.0, max(0.0, math.floor((t - 5.6) / 0.12) / 4)) if t >= 5.6 else 0.0
        return mix(self.p_take, self.p_reveal, u)

    def draw_car(self, im, t, tick):
        if 6.0 <= t < 9.0:
            return
        if t >= 9.0:
            t = 0.0  # the reset uncovers the opening close-up
        s = self.car_scale(t)
        cw, ch = max(1, round(CAR.width * s)), max(1, round(CAR.height * s))
        sprite = CAR.resize((cw, ch), Image.Resampling.LANCZOS if s < 0.6 else Image.Resampling.BOX)
        sprite.putalpha(sprite.getchannel('A').point(lambda a: 255 if a >= 128 else 0))
        idle = t < 2.0
        shake = 1 if idle and tick % 12 in (2, 3) else 0
        if idle and tick % 12 in (2, 3, 4):  # rev: taillights flare with the shake
            sprite = self.flare(sprite)
        x0, y0 = self.car_point(t, 0, 0)
        im.alpha_composite(sprite, (round(x0), round(y0) + shake))

    def flare(self, sprite):
        r, g, b, a = sprite.split()
        hot = ImageChops.subtract(r, g).point(lambda v: 255 if v > 90 else 0)
        boosted = Image.merge('RGBA', (r.point(lambda v: min(255, v + 45)), g.point(lambda v: min(255, v + 18)),
                                       b.point(lambda v: min(255, v + 18)), a))
        return Image.composite(boosted, sprite, hot)

    def render(self, tick, still=False):
        t = 7.6 if still else tick * TICK
        w, h = self.w, self.h
        im = self.garage.convert('RGBA')
        self.draw_car(im, t, tick)
        pal = self.palette(t)
        layer = Image.new('RGBA', (w, h))
        # Tyre smoke: left behind where the rear tyres were, growing and lifting.
        if 2.0 <= t < 6.2:
            for p in self.particles:
                age = t - p['t0']
                if age < 0:
                    continue
                cell = min(8, int(age / p['life'] * 8))
                m = p['m']
                layer.alpha_composite(cloud(cell, m, pal), (round(p['x'] + p['vx'] * age - 20 * m),
                                                            round(p['y'] + p['vy'] * age - 38 * m)))
        sweep = -70 + (t - 9.3) / 1.9 * (w + 170) if t >= 9.3 else None
        if 3.7 <= t < 11.8:
            # Solid body under the blanket so no garage shows through its gaps.
            body = Image.new('L', (w, h))
            top = round(self.rise(t, 0.35) + 4)
            if top < h:
                body.paste(255, (0, max(0, top), w, h))
            if sweep is not None:
                for i, j in enumerate(self.jag):
                    body.paste(0, (0, i * 4, max(0, min(w, round(sweep + 34 + j - (i * 4 - h / 2) * 0.7))), i * 4 + 4))
            layer.paste(pal[2] + (255,), (0, 0), body)
            hold = 6.0 <= t < 9.3
            tq = math.floor(t / 0.24) * 0.24  # quantised drift keeps the GIF light
            for c in self.blanket:
                age = t - 3.7 - c['lag']
                if age < 0:
                    continue
                cell = min(c['full'], 3 + int(age / c['grow'] * 5))
                x, y = c['x'], c['y'] + self.rise(t, c['lag'])
                if t >= 5.8:
                    x += round(1.5 * math.sin(tq * 1.9 + c['phase']))
                    y += round(math.sin(tq * 1.3 + c['phase'] * 2))
                if sweep is not None:
                    g = (sweep - x + c['dis'] - (y - h / 2) * 0.7) / 85
                    if g > 0:
                        if g >= 1:
                            continue
                        cell = 9 + int(g * 3)
                        x += g * 34
                        y -= g * 8
                m = c['m']
                layer.alpha_composite(cloud(cell, m, pal, c['flip']), (round(x - 20 * m), round(y - 38 * m)))
        im.alpha_composite(layer)
        if still or 6.0 <= t < 9.0:
            self.draw_text(im, 8.0 if still else t, tick)
        return im.convert('RGB')

    def draw_text(self, im, t, tick):
        ink = (38, 43, 50)
        bevel = (70, 78, 88)
        rim = (240, 243, 246)
        shadow = (112, 120, 130)
        if t >= 9.0 - 0.32 and int((t - 8.68) / 0.08) % 2 == 0:
            return  # arcade blink-out before the reset
        n_big = sum(1 for _, spans, _, _ in self.blocks[:-2 if self.mobile else -1] for _ in spans)
        shown = 0
        for li, (mask, spans, x, y) in enumerate(self.blocks):
            small = mask.height <= 5
            for sx0, sx1, c in spans:
                if small:
                    appear = 6.95 + shown * 0.012
                else:
                    appear = 6.05 + shown * 0.055
                shown += 1
                if t < appear or c == ' ':
                    continue
                g = mask.crop((sx0, 0, sx1, mask.height))
                fresh = t - appear < 0.08 and not small
                pad = Image.new('1', (g.width + 4, g.height + 4))
                pad.paste(g, (2, 2))
                ring = outline(pad)
                gx, gy = x + sx0 - 2, y - 2
                im.paste(shadow, (gx + 1, gy + 1), ring)
                im.paste(rim, (gx, gy), ring)
                if fresh:
                    continue  # first frame: white silhouette "stamp"
                im.paste(ink, (gx, gy), pad)
                if not small:
                    top = ImageChops.logical_and(pad, ImageChops.invert(ImageChops.offset(pad, 0, 1)))
                    top2 = ImageChops.logical_and(pad, ImageChops.invert(ImageChops.offset(pad, 0, 2)))
                    im.paste(bevel, (gx, gy), ImageChops.logical_or(top, top2))


def palette_for(frames):
    """One shared 128-colour palette, so every frame uses the same pixel-art inks."""
    sample = Image.new('RGB', (frames[0].width, frames[0].height * len(frames[::3])))
    for i, f in enumerate(frames[::3]):
        sample.paste(f, (0, i * f.height))
    return sample.quantize(colors=128, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE)


def enlarge(frame, pal, up):
    flat = frame.quantize(palette=pal, dither=Image.Dither.NONE).convert('RGB')
    return flat.resize((frame.width * up, frame.height * up), Image.Resampling.NEAREST)


def write_animation(frames, path, up, pal):
    """Lossless animated WebP: identical consecutive frames become longer holds."""
    big = [enlarge(f, pal, up) for f in frames]
    merged, durations = [big[0]], [round(TICK * 1000)]
    for f in big[1:]:
        if ImageChops.difference(f, merged[-1]).getbbox() is None:
            durations[-1] += round(TICK * 1000)
        else:
            merged.append(f)
            durations.append(round(TICK * 1000))
    merged[0].save(path, save_all=True, append_images=merged[1:], duration=durations, loop=0,
                   lossless=True, quality=100, method=4)


def run(mobile, light):
    scene = Scene(mobile, light)
    frames = [scene.render(i) for i in range(TICKS)]
    key = f'hero-{"mobile" if mobile else "desktop"}-{"light" if light else "dark"}'
    pal = palette_for(frames)
    write_animation(frames, OUT / f'{key}.webp', scene.up, pal)
    enlarge(scene.render(0, still=True), pal, scene.up).save(OUT / f'{key}-static.webp', lossless=True, method=6)
    return frames


if __name__ == '__main__':
    import sys
    only = sys.argv[1:]
    for mobile in (False, True):
        for light in (False, True):
            key = f'{"mobile" if mobile else "desktop"}-{"light" if light else "dark"}'
            if only and key not in only:
                continue
            run(mobile, light)
            print('rendered', key)
