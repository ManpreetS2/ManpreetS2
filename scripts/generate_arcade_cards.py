#!/usr/bin/env python3
"""Render the seven Midnight Arcade project cards.

    python3 scripts/generate_arcade_cards.py            # every card
    python3 scripts/generate_arcade_cards.py react      # one card

Every scene is animated on its own native grid. The flagship (EquityTrace) keeps
its full 270 x 120 scene and is enlarged 3x; the six paired cards crop a
202 x 108 window from their scene and are enlarged 2x, so two sit side by side
in GitHub's 831-pixel README column. Each card stacks the scene, a marquee bar
and an architecture rail whose lit node follows the animation. Output is a
lossless animated WebP plus a lossless still. Sources
come from assets/arcade/src (see scripts/prepare_arcade_sources.py). Every
number, chart and label shown on the screens is staged illustration, not a
product screenshot or a measured result.
"""
from pathlib import Path
import math
import random
import sys
from PIL import Image, ImageDraw

sys.path.insert(0, str(Path(__file__).resolve().parent))
from arcade_kit import (  # noqa: E402
    BIG, INK, OUT, PHOS, PHOS_DIM, PHOS_HI, PHOS_MID, RED, RED_DARK, SILVER, STEEL,
    WHITE, clamp, clean_screen, compose, draw_text, glow, harden, lerp, load_background,
    load_sprite, mix, red_mask, red_spots, rounded_mask, smooth, text_width, to_native, write_card,
)

TICK_MS = 80


PAIR = (202, 108)


class Card:
    slug = ''
    number = '00'
    title = ''
    stages = ()
    nodes = ()
    notes = None
    size = (270, 120)
    view = (0, 0)             # top-left of the paired-card window in scene coordinates
    formats = ('pair',)
    ticks = 100
    still_tick = 0
    colors = 128

    def stage(self, t):
        return 0

    def node(self, t, layout='pair'):
        return self.stage(t)

    def alarm(self, t):
        return False

    def scene(self, i, t):
        raise NotImplementedError

    def since(self, t, layout):
        """Seconds since the rail's lit node last changed (drives the packet)."""
        n = self.node(t, layout)
        back = 0.0
        while back < 1.0 and self.node((t - back - TICK_MS / 1000) % (self.ticks * TICK_MS / 1000), layout) == n:
            back += TICK_MS / 1000
        return back

    def frame(self, i, layout):
        t = i * TICK_MS / 1000
        sc = self.scene(i, t)
        nodes, notes = self.nodes, self.notes
        if layout == 'pair':
            x0, y0 = self.view
            sc = sc.crop((x0, y0, x0 + PAIR[0], y0 + PAIR[1]))
            nodes, notes = getattr(self, 'pair_nodes', nodes), None
        return compose(sc, self.number, self.title, len(self.stages), self.stage(t), nodes,
                       self.node(t, layout), self.since(t, layout), notes, i, self.alarm(t))

    def render(self):
        out = []
        for n, layout in enumerate(self.formats):
            name = self.slug if n == 0 else f'{self.slug}-mobile'
            frames = [self.frame(i, layout) for i in range(self.ticks)]
            anim = OUT / f'{name}.webp'
            k = 3 if layout == 'flag' else 2
            count, total = write_card(frames, anim, k, TICK_MS, self.colors, self.still_tick,
                                      OUT / f'{name}-static.webp')
            out.append((anim, count, total))
        return out


# =========================================================== 01 EquityTrace
class EquityTrace(Card):
    slug = 'equitytrace'
    number = '01'
    title = 'EQUITYTRACE'
    stages = ('XBRL', 'PIT', 'FACTORS', 'BACKTEST')
    nodes = ('SEC', 'DUCKDB', 'AS-OF', 'BACKTEST')
    notes = ('XBRL FACTS', 'AVAILABLE_AT', '<= AS_OF', 'FACTORS + COSTS')
    pair_nodes = ('SEC', 'AS-OF', 'BACKTEST')
    formats = ('flag', 'pair')    # desktop flagship, then the narrow-screen card
    view = (54, 6)
    ticks = 100           # 8.0 s
    still_tick = 78

    MAIN = (89, 14, 181, 85)
    LEFT = (14, 55, 55, 85)
    RIGHT = (215, 55, 255, 85)
    REELS = ((37, 35), (53, 35))

    def __init__(self):
        self.bg = load_background('equitytrace', (30, 25, 930, 425), self.size)
        for box, r in ((self.MAIN, 5), (self.LEFT, 3), (self.RIGHT, 3)):
            clean_screen(self.bg, rounded_mask(self.size, box, r))
        rnd = random.Random(11)
        # Staged facts: (period-end x, available_at x, value). Availability lags
        # the period end, which is the whole point of the as-of filter.
        self.facts = []
        x = 4
        v = 0.30
        while x < 84:
            lag = rnd.randint(5, 11)
            v = clamp(v + rnd.uniform(-0.06, 0.13), 0.1, 0.95)
            self.facts.append((x, min(86, x + lag), v))
            x += rnd.randint(7, 10)
        # Synthetic backtest path with explicit drawdowns.
        steps = [0.6, 0.9, -0.5, 1.1, 0.7, -1.4, -0.6, 1.3, 0.9, 0.4, -0.8, 1.2, 1.0, 0.5, -0.3,
                 0.8, 1.1, -0.9, 0.6, 1.0]
        self.curve = [0.0]
        for s in steps:
            self.curve.append(self.curve[-1] + s)
        self.factors = [('GRW', 0.78), ('MRG', 0.52), ('FCF', 0.9), ('ROA', 0.64)]
        self.ranks_before = ['D', 'A', 'B', 'C']
        self.ranks_after = ['C', 'A', 'D', 'B']

    def stage(self, t):
        return 0 if t < 1.6 else 1 if t < 3.6 else 2 if t < 4.8 else 3

    def node(self, t, layout='flag'):
        if layout == 'pair':
            return 0 if t < 1.4 else 1 if t < 4.8 else 2
        return 0 if t < 1.2 else 1 if t < 2.2 else 2 if t < 4.8 else 3

    # -- helpers -----------------------------------------------------------
    def crt_power(self, t):
        """0..1 picture height: boot at the start, collapse at the end."""
        if t < 0.4:
            return smooth(t / 0.4)
        if t > 7.55:
            return 1 - smooth((t - 7.55) / 0.4)
        return 1.0

    def reels(self, img, t):
        d = ImageDraw.Draw(img)
        # Reels run while filings are ingested. The whole loop turns them by an exact
        # number of thirds of a revolution (three spokes), so the seam is invisible.
        if not hasattr(self, 'spins'):
            rate = [smooth((k * 0.08 - 0.2) / 0.4) * (1 - smooth((k * 0.08 - 2.6) / 0.6)) for k in range(self.ticks)]
            third = 2 * math.pi / 3
            total = sum(rate) * 0.42
            scale = max(1, round(total / third)) * third / total * 0.42
            self.spins, acc = [], 0.0
            for r in rate:
                self.spins.append(acc)
                acc += r * scale
        spin = self.spins[min(self.ticks - 1, round(t / 0.08))]
        for n, (cx, cy) in enumerate(self.REELS):
            d.ellipse((cx - 5, cy - 5, cx + 5, cy + 5), fill=(40, 46, 52), outline=(150, 158, 166))
            for s in range(3):
                a = spin * (1 if n == 0 else 1) + s * 2 * math.pi / 3 + n * 0.5
                d.line((cx, cy, cx + round(4 * math.cos(a)), cy + round(4 * math.sin(a))),
                       fill=(196, 202, 208))
            d.point((cx, cy), fill=INK)

    def main_screen(self, t):
        x0, y0, x1, y1 = self.MAIN
        w, h = x1 - x0 + 1, y1 - y0 + 1
        scr = Image.new('RGBA', (w, h), (0, 0, 0, 0))
        d = ImageDraw.Draw(scr)
        # Header strip.
        phase_pit = t < 4.8
        head = 'AVAILABLE <= AS OF' if phase_pit else 'WEIGHT-RETURN TEST'
        draw_text(scr, (4, 3), head, PHOS)
        # Chart panel frame.
        cx0, cy0, cx1, cy1 = 3, 10, w - 4, 43
        d.rectangle((cx0, cy0, cx1, cy1), outline=PHOS_DIM)
        for gx in range(cx0 + 10, cx1, 12):
            for gy in range(cy0 + 2, cy1, 3):
                d.point((gx, gy), fill=(44, 62, 66))
        for gy in range(cy0 + 9, cy1, 10):
            for gx in range(cx0 + 2, cx1, 3):
                d.point((gx, gy), fill=(44, 62, 66))
        if phase_pit:
            asof = cx0 + 1 + (cx1 - cx0 - 2) * smooth((t - 1.4) / 3.0)
            known = []
            for px, ax, v in self.facts:
                X = cx0 + px
                A = cx0 + ax
                Y = round(cy1 - 3 - v * (cy1 - cy0 - 8))
                if t < 1.4:
                    continue
                if A <= asof:
                    d.line((X, Y, A, Y), fill=PHOS_DIM)
                    d.rectangle((X - 1, Y - 1, X + 1, Y + 1), fill=PHOS_HI)
                    known.append((X, Y))
                elif X <= asof:
                    # Period has ended but the filing is not public yet: hollow, locked out.
                    for xx in range(X + 2, min(A, round(asof)) + 1, 2):
                        d.point((xx, Y), fill=RED_DARK)
                    d.rectangle((X - 1, Y - 1, X + 1, Y + 1), outline=RED)
            if len(known) > 1:
                d.line(known, fill=PHOS)
            if t >= 1.4:
                ax = round(asof)
                for yy in range(cy0 + 1, cy1, 2):
                    d.point((ax, yy), fill=RED)
                tag = 'AS OF'
                tw = text_width(tag)
                tx = min(max(ax - tw // 2, cx0 + 1), cx1 - tw)
                d.rectangle((tx - 1, cy1 + 1, tx + tw, cy1 + 7), fill=RED)
                draw_text(scr, (tx, cy1 + 2), tag, WHITE)
        else:
            prog = smooth((t - 4.9) / 2.2)
            n = len(self.curve) - 1
            lo, hi = min(self.curve), max(self.curve)
            pts = []
            for k, v in enumerate(self.curve):
                X = cx0 + 2 + round(k * (cx1 - cx0 - 4) / n)
                Y = round(cy1 - 3 - (v - lo) / (hi - lo) * (cy1 - cy0 - 8))
                pts.append((X, Y))
            # Equal-weight baseline, dotted.
            for k in range(cx0 + 2, cx1 - 1, 2):
                f = (k - cx0) / (cx1 - cx0)
                by = round(cy1 - 6 - f * (cy1 - cy0 - 18))
                d.point((k, by), fill=PHOS_DIM)
            shown = prog * n
            for k in range(n):
                if k >= shown:
                    break
                a, b = pts[k], pts[k + 1]
                if k + 1 > shown:
                    f = shown - k
                    b = (round(lerp(a[0], b[0], f)), round(lerp(a[1], b[1], f)))
                col = PHOS_HI if self.curve[k + 1] >= self.curve[k] else RED
                d.line((a, b), fill=col)
            if 0 < prog < 1:
                head_pt = pts[min(n, int(shown) + 1)] if shown < n else pts[-1]
                d.rectangle((head_pt[0] - 1, head_pt[1] - 1, head_pt[0] + 1, head_pt[1] + 1), fill=WHITE)
            if t > 7.0:
                tag = 'GAINS + LOSSES'
                draw_text(scr, (cx0 + 3, cy0 + 2), tag, PHOS)
        # Factor bars (bottom strip).
        fy = 53
        draw_text(scr, (4, fy), 'FACTORS', PHOS_MID if t < 3.6 else PHOS)
        draw_text(scr, (w - 4, fy), 'SAMPLE', RED_DARK if t < 3.6 else RED, anchor='r')
        for k, (name, val) in enumerate(self.factors):
            col = k % 2
            row = k // 2
            bx = 4 + col * 44
            by = fy + 7 + row * 6
            draw_text(scr, (bx, by), name, PHOS)
            grow = smooth((t - 3.6 - k * 0.15) / 0.6) if t < 7.55 else 1
            length = round(22 * val * grow)
            if length:
                d.rectangle((bx + 17, by + 1, bx + 17 + length, by + 3),
                            fill=PHOS_HI if val > 0.7 else PHOS)
        p = self.crt_power(t)
        if p < 1:
            keep = max(1, round(h * p))
            band = Image.new('RGBA', (w, h), (0, 0, 0, 0))
            top = (h - keep) // 2
            band.paste(scr.crop((0, 0, w, h)).resize((w, keep), Image.Resampling.NEAREST), (0, top))
            dd = ImageDraw.Draw(band)
            if p < 0.25:
                dd.line((2, h // 2, w - 3, h // 2), fill=PHOS_HI)
            scr = band
        return scr

    def left_screen(self, t):
        x0, y0, x1, y1 = self.LEFT
        w, h = x1 - x0 + 1, y1 - y0 + 1
        scr = Image.new('RGBA', (w, h), (0, 0, 0, 0))
        d = ImageDraw.Draw(scr)
        draw_text(scr, (3, 2), 'SEC FEED', PHOS)
        rows = ['10-K', '10-Q', '10-Q', '8-K', '10-K', '10-Q', '10-Q', '10-K']
        scroll = clamp((t - 0.3) / 2.2) * 24
        bottom = h - 13 if t > 2.6 else h - 6
        for k, form in enumerate(rows):
            y = 10 + k * 6 - round(scroll)
            if y < 9 or y > bottom:
                continue
            draw_text(scr, (3, y), form, PHOS_HI if k == int(scroll / 6) + 3 else PHOS)
            fill = round(16 * clamp((t - 0.4 - k * 0.25) / 0.4))
            if fill:
                d.rectangle((21, y + 1, 21 + fill, y + 3), fill=PHOS_DIM)
            if t > 0.5 + k * 0.25:
                d.point((w - 4, y + 2), fill=PHOS_HI)
        if t > 2.6:
            draw_text(scr, (3, h - 7), 'FACTS OK', PHOS_HI if (int(t * 2) % 2) else PHOS)
        return scr

    def right_screen(self, t):
        x0, y0, x1, y1 = self.RIGHT
        w, h = x1 - x0 + 1, y1 - y0 + 1
        scr = Image.new('RGBA', (w, h), (0, 0, 0, 0))
        d = ImageDraw.Draw(scr)
        draw_text(scr, (3, 2), 'RANK', PHOS)
        swap = smooth((t - 3.9) / 0.7)
        for k, name in enumerate(self.ranks_after):
            before = self.ranks_before.index(name)
            y = round(lerp(9 + before * 5, 9 + k * 5, swap))
            top = k < 2 and swap > 0.99
            if top:
                d.rectangle((2, y - 1, w - 3, y + 4), fill=(46, 62, 66))
            draw_text(scr, (3, y), name, PHOS_HI if top else PHOS)
            score = [0.92, 0.81, 0.66, 0.52][k] if swap > 0.5 else [0.6, 0.55, 0.5, 0.45][before]
            d.rectangle((10, y + 1, 10 + round(26 * score), y + 3), fill=RED if top else PHOS_DIM)
        return scr

    def scene(self, i, t):
        img = self.bg.copy()
        self.reels(img, t)
        for scr, box in ((self.main_screen(t), self.MAIN), (self.left_screen(t), self.LEFT),
                         (self.right_screen(t), self.RIGHT)):
            img.paste(scr, box[:2], scr)
        # Console LEDs follow the pipeline stage.
        st = self.stage(t)
        leds = [(170, 92, 172, 93), (95, 104, 97, 106), (150, 104, 152, 105), (186, 106, 188, 107)]
        for k, box in enumerate(leds):
            if k == st and (i // 3) % 2 == 0:
                glow(img, box, (255, 120, 110), 0.7)
        return img



# ============================================================== 02 R.E.A.C.T.
class React(Card):
    slug = 'react'
    number = '02'
    title = 'R.E.A.C.T.'
    stages = ('DESCENT', 'CORRECT', 'LAND', 'REPLAY')
    nodes = ('LLM', 'SIM', 'SQLITE', 'REPLAY')
    view = (34, 6)
    L, T, R = 38, 10, 232     # telemetry margins inside the paired window
    ticks = 100           # 8.0 s
    still_tick = 56
    PAD = (134, 80)       # touchdown point on the pad surface (feet line)
    SCALE = 0.185
    TOUCH = 3.6

    def __init__(self):
        self.bg = load_background('react', (120, 90, 840, 410), self.size)
        self.sprite = load_sprite('lander01')
        self.cache = {}
        self.beacons = [(134, 66), (134, 94), (43, 79), (225, 79)]

    def lander(self, angle):
        a = int(round(angle))
        if a not in self.cache:
            self.cache[a] = to_native(self.sprite, self.SCALE, a, pivot=(120, 120))
        return self.cache[a]

    def path(self, tp):
        """Flight state at path time tp (0..TOUCH): centre x, y, angle, speed."""
        u = clamp(tp / self.TOUCH)
        foot = 90 * self.SCALE                      # pivot-to-feet distance in native px
        y_end = self.PAD[1] - foot
        y = lerp(-22, y_end, 1 - (1 - u) ** 2)
        vy = 2 * (1 - u)                            # normalised descent speed
        x = lerp(108, self.PAD[0], smooth(min(1, u * 1.25)))
        ang = -14 * math.exp(-1.15 * tp) * math.cos(1.9 * tp)
        if u >= 1:
            ang = 0
        return x, y, ang, vy

    def stage(self, t):
        if t < 1.1:
            return 0
        if t < self.TOUCH:
            return 1
        if t < 5.5:
            return 2
        return 3

    def node(self, t, layout='pair'):
        return 0 if t < 0.6 else 1 if t < self.TOUCH + 0.6 else 2 if t < 5.5 else 3

    def path_time(self, t):
        if t <= self.TOUCH:
            return t, False
        if t < 5.5:
            return self.TOUCH, False
        r = smooth((t - 5.5) / 2.25)
        return self.TOUCH * (1 - r), True

    def scene(self, i, t):
        img = self.bg.copy()
        d = ImageDraw.Draw(img)
        tp, rewinding = self.path_time(t)
        x, y, ang, vy = self.path(tp)
        landed = (not rewinding) and t >= self.TOUCH
        # Shadow on the pad grows as the lander nears the surface.
        near = clamp((y + 22) / (self.PAD[1] - 90 * self.SCALE + 22))
        if near > 0.35:
            sw = round(4 + 14 * near)
            shade = Image.new('L', self.size, 0)
            ImageDraw.Draw(shade).ellipse((round(x) - sw, self.PAD[1] - 1, round(x) + sw, self.PAD[1] + 2),
                                          fill=round(120 * near))
            img.paste((26, 28, 32), (0, 0), shade)
        # Beacons pulse after touchdown, in sequence.
        if landed:
            for k, (bx, by) in enumerate(self.beacons):
                if (i + k) % 4 < 2:
                    glow(img, (bx - 1, by - 1, bx + 2, by + 2), (255, 110, 100), 0.75)
        # Exhaust glow on the pad close to the ground.
        burning = not rewinding and t < self.TOUCH
        if burning and near > 0.6:
            glow(img, (round(x) - 6, self.PAD[1] - 2, round(x) + 6, self.PAD[1] + 1), (230, 220, 200), 0.25 * near)
        # Ghost trail while rewinding.
        if rewinding and tp > 0.05:
            for g in (0.45, 0.25):
                gx, gy, ga, _ = self.path(min(self.TOUCH, tp + g))
                ghost, (axx, ayy) = self.lander(ga)
                faded = ghost.copy()
                faded.putalpha(ghost.getchannel('A').point(lambda v: 90 if v else 0))
                img.paste(Image.new('RGB', ghost.size, (120, 140, 150)), (round(gx - axx), round(gy - ayy)), faded)
        spr, (ax, ay) = self.lander(ang)
        ox, oy = round(x - ax), round(y - ay)
        rad = math.radians(-ang)
        cs, sn = math.cos(rad), math.sin(rad)

        def at(dx, dy):
            return x + dx * cs - dy * sn, y + dx * sn + dy * cs

        if burning:
            length = 4 + (i % 3) + round(5 * clamp(1.2 - vy))
            nx, ny = at(0, 78 * self.SCALE)
            for j in range(length):
                px, py = at(0, 78 * self.SCALE + 1 + j)
                col = WHITE if j < length * 0.45 else (RED if j < length * 0.8 else RED_DARK)
                half = 1 if j < length * 0.6 else 0
                for hx in range(-half, half + 1):
                    d.point((round(px + hx), round(py)), fill=col)
            # Corrective RCS puffs, fired against the tilt.
            if abs(ang) > 1.2 and (i % 2 == 0):
                side = 1 if ang < 0 else -1
                for j in range(1, 4 + i % 2):
                    px, py = at(side * (63.4 * self.SCALE + j), -27.4 * self.SCALE)
                    d.point((round(px), round(py)), fill=WHITE if j < 3 else PHOS)
        img.paste(spr, (ox, oy), spr)
        # Touchdown dust.
        if landed and t < self.TOUCH + 1.0:
            age = (t - self.TOUCH) / 1.0
            for k in range(8):
                spread = (3 + k * 2.2) * (0.3 + age)
                for sgn in (-1, 1):
                    px = round(self.PAD[0] + sgn * spread)
                    py = self.PAD[1] - (k % 3 == 0) - round(2 * (1 - age) * (k % 2))
                    if age < 0.85:
                        d.point((px, py), fill=mix((214, 218, 222), (120, 124, 130), age))
        # Telemetry (illustrative).
        alt = clamp((self.PAD[1] - 90 * self.SCALE - y) / 90)
        L, T, R = self.L, self.T, self.R
        draw_text(img, (L, T), 'ALT', PHOS)
        d.rectangle((L + 16, T + 1, L + 46, T + 3), outline=PHOS_DIM)
        if alt > 0:
            d.rectangle((L + 16, T + 1, L + 16 + round(30 * alt), T + 3), fill=PHOS_HI)
        draw_text(img, (L, T + 7), 'VEL', PHOS)
        d.rectangle((L + 16, T + 8, L + 46, T + 10), outline=PHOS_DIM)
        v = 0 if landed else vy / 2
        if v > 0:
            d.rectangle((L + 16, T + 8, L + 16 + round(30 * v), T + 10), fill=RED if v > 0.6 else PHOS_HI)
        draw_text(img, (L, T + 14), 'ANG', PHOS)
        cx, cy = L + 24, T + 16
        a = math.radians(-ang * 3)
        d.line((round(cx - 6 * math.cos(a)), round(cy - 6 * math.sin(a)),
                round(cx + 6 * math.cos(a)), round(cy + 6 * math.sin(a))), fill=PHOS_HI)
        d.point((cx, cy), fill=RED)
        draw_text(img, (R, T), 'PHYSICS SIM', PHOS_MID, anchor='r')
        if landed:
            draw_text(img, (R, T + 7), 'LANDED', WHITE, anchor='r')
            if t > self.TOUCH + 0.6:
                draw_text(img, (R, T + 14), 'LOGGED > SQLITE', PHOS, anchor='r')
        if rewinding and t < 7.9:
            if (i // 3) % 2 == 0:
                draw_text(img, (R, T + 7), '<< REPLAY', RED, anchor='r')
            draw_text(img, (R, T + 14), '.FLIGHT.JSON', PHOS, anchor='r')
            # Tape-rewind tracking lines.
            for k in range(2):
                yy = (i * 7 + k * 53) % 120
                d.line((0, yy, 269, yy), fill=(64, 72, 80))
        return img


# ========================================================== 03 IntegrationLab
class IntegrationLab(Card):
    slug = 'integrationlab'
    number = '03'
    title = 'INTEGRATIONLAB'
    stages = ('TRAFFIC', 'FAULT', 'SCAN', 'EVIDENCE')
    nodes = ('STRIPE', 'VERIFY', 'DB', 'CASE')
    view = (30, 8)
    ticks = 100
    still_tick = 74
    CRT = (86, 30, 161, 87)
    BEACONS = ((227, 21), (261, 17))

    def __init__(self):
        self.bg = load_background('integrationlab', (120, 60, 900, 407), self.size)
        clean_screen(self.bg, rounded_mask(self.size, self.CRT, 5))
        x0, y0, _, _ = self.CRT
        # Node boxes in screen coordinates: name -> (x, y, w, h).
        self.map_nodes = {
            'GH': (4, 12, 15, 9), 'STRIPE': (2, 38, 27, 9), 'API': (31, 24, 15, 9),
            'DB': (57, 12, 13, 9), 'SDK': (55, 38, 17, 9),
        }
        self.links = [('GH', 'API'), ('STRIPE', 'API'), ('API', 'DB'), ('SDK', 'API')]

    def stage(self, t):
        return 0 if t < 2.4 or t >= 7.6 else 1 if t < 3.7 else 2 if t < 5.3 else 3

    def node(self, t, layout='pair'):
        if t < 2.4 or t >= 7.6:
            return int((t % 8.0) / 0.8) % 3 if t < 2.4 else 0
        return 0 if t < 3.7 else 2 if t < 5.3 else 3

    def alarm(self, t):
        return 2.4 <= t < 3.7

    def centre(self, n):
        x, y, w, h = self.map_nodes[n]
        return x + w // 2, y + h // 2

    def route(self, a, b):
        """Orthogonal path between two nodes: horizontal, vertical, horizontal."""
        (ax, ay), (bx, by) = self.centre(a), self.centre(b)
        mx = (ax + bx) // 2
        return [(ax, ay), (mx, ay), (mx, by), (bx, by)]

    def along(self, pts, f):
        segs = [(pts[k], pts[k + 1]) for k in range(len(pts) - 1)]
        lens = [abs(b[0] - a[0]) + abs(b[1] - a[1]) for a, b in segs]
        target = f * sum(lens)
        for (a, b), L in zip(segs, lens):
            if target <= L and L:
                g = target / L
                return round(lerp(a[0], b[0], g)), round(lerp(a[1], b[1], g))
            target -= L
        return pts[-1]

    def screen(self, i, t):
        if t < 7.45:
            return self.state(i, t, 2.4 <= t)
        # Refresh sweep: the live map replaces the captured fault from the top down.
        x0, y0, x1, y1 = self.CRT
        w, h = x1 - x0 + 1, y1 - y0 + 1
        cut = round(h * smooth((t - 7.45) / 0.5))
        old, new = self.state(i, t, True), self.state(i, t, False)
        old.paste(new.crop((0, 0, w, cut)), (0, 0))
        if 0 < cut < h:
            ImageDraw.Draw(old).line((1, cut, w - 2, cut), fill=PHOS_HI)
        return old

    def state(self, i, t, failed):
        x0, y0, x1, y1 = self.CRT
        w, h = x1 - x0 + 1, y1 - y0 + 1
        scr = Image.new('RGBA', (w, h), (0, 0, 0, 0))
        d = ImageDraw.Draw(scr)
        head = 'FAILURE LAB' if failed else 'LIVE MAP'
        draw_text(scr, (3, 2), head, RED if failed and (i // 3) % 2 == 0 and t < 3.7 else PHOS)
        foot = None
        if failed:
            foot = 'SIMULATED RUN' if t < 3.7 else 'DIAGNOSTICS' if t < 5.3 else None
        if foot:
            draw_text(scr, (3, h - 8), foot, PHOS_MID if t < 5.3 else PHOS_HI)
        # Links.
        for a, b in self.links:
            pts = self.route(a, b)
            bad = failed and 'STRIPE' in (a, b)
            col = RED if bad else PHOS_DIM
            for k in range(len(pts) - 1):
                (ax, ay), (bx, by) = pts[k], pts[k + 1]
                if bad:
                    n = max(abs(bx - ax), abs(by - ay))
                    for s in range(0, n + 1, 2):
                        d.point((round(lerp(ax, bx, s / max(n, 1))), round(lerp(ay, by, s / max(n, 1)))), fill=col)
                else:
                    d.line((ax, ay, bx, by), fill=col)
            if bad:
                mx, my = pts[1][0], (pts[1][1] + pts[2][1]) // 2
                d.line((mx - 2, my - 2, mx + 2, my + 2), fill=RED)
                d.line((mx - 2, my + 2, mx + 2, my - 2), fill=RED)
        # Packets: four whole trips per 8 s loop, so they never jump at the seam.
        for n, (a, b) in enumerate(self.links):
            pts = self.route(a, b)
            for k in range(2):
                f = (t * 0.5 + n * 0.29 + k * 0.5) % 1.0
                if failed and 'STRIPE' in (a, b):
                    if t < 2.9 and k == 0:
                        f = min(f, 0.5)        # the last delivery stalls at the break
                    else:
                        continue
                p = self.along(pts, f)
                d.rectangle((p[0] - 1, p[1] - 1, p[0], p[1]), fill=PHOS_HI)
        # Nodes.
        scan_y = None
        if 3.7 <= t < 5.3:
            scan_y = round(lerp(8, h - 3, (t - 3.7) / 1.4))
        for name, (nx, ny, nw, nh) in self.map_nodes.items():
            bad = failed and name == 'STRIPE'
            checked = failed and (scan_y is not None and scan_y > ny + nh or t >= 5.3)
            # A scanned node is marked by its own box (no loose glyphs beside it).
            fill = (64, 22, 24) if bad and checked else (34, 54, 58) if checked else (24, 34, 38)
            d.rectangle((nx, ny, nx + nw, ny + nh), fill=fill, outline=RED if bad else PHOS_HI if checked else PHOS)
            draw_text(scr, (nx + nw // 2 + 1, ny + 2), name, WHITE if bad and checked else RED if bad else PHOS_HI,
                      anchor='c')
        if scan_y is not None:
            d.line((1, scan_y, w - 2, scan_y), fill=PHOS_HI)
            d.line((1, scan_y - 1, w - 2, scan_y - 1), fill=PHOS_DIM)
        # Evidence capture: brackets close on the failed link, then a case record files away.
        if failed and t >= 5.3:
            sx, sy = self.route('STRIPE', 'API')[1][0], 34
            g = smooth((t - 5.3) / 0.4)
            r = round(lerp(14, 5, g))
            for cxs, cys in ((-1, -1), (1, -1), (-1, 1), (1, 1)):
                cx, cy = sx + cxs * r, sy + cys * r
                d.line((cx, cy, cx - cxs * 2, cy), fill=WHITE)
                d.line((cx, cy, cx, cy - cys * 2), fill=WHITE)
            if t > 5.8:
                # The case record prints along the bottom row, clear of the map.
                word = 'CASE #1 PINNED'
                full = text_width(word) + 4
                grow = round(full * smooth((t - 5.8) / 0.4))
                d.rectangle((2, h - 9, 2 + grow, h - 2), fill=(52, 20, 22), outline=RED)
                if grow >= full:
                    draw_text(scr, (4, h - 7), word, WHITE)
        return scr

    def scene(self, i, t):
        img = self.bg.copy()
        scr = self.screen(i, t)
        img.paste(scr, self.CRT[:2], scr)
        alert = 2.4 <= t < 5.3
        for k, (bx, by) in enumerate(self.BEACONS):
            on = alert and (i + k * 2) % 4 < 2
            glow(img, (bx - 5, by - 4, bx + 6, by + 5), (255, 80, 70), 0.5 if on else 0.0, round_=True)
            if on:
                d = ImageDraw.Draw(img)
                d.point((bx - 6, by), fill=RED)
                d.point((bx + 6, by), fill=RED)
        # Rack lamps echo packet traffic.
        for k, (lx, ly) in enumerate(((226, 38), (236, 38), (252, 67), (258, 67))):
            if (i // 2 + k) % 3 == 0 and not alert:
                glow(img, (lx - 1, ly - 1, lx + 2, ly + 2), (255, 140, 130), 0.6, round_=True)
        return img



class AppCard(Card):
    size = (240, 108)


def screen_layer(box):
    x0, y0, x1, y1 = box
    scr = Image.new('RGBA', (x1 - x0 + 1, y1 - y0 + 1), (0, 0, 0, 0))
    return scr, ImageDraw.Draw(scr)


# ============================================================ 04 CareerPilot
class CareerPilot(AppCard):
    slug = 'careerpilot'
    number = '04'
    title = 'CAREERPILOT'
    stages = ('INTAKE', 'EVIDENCE', 'FIT', 'REVIEW')
    nodes = ('RESUME', 'MATCH', 'FIT', 'YOU')
    view = (19, 0)
    ticks = 100
    still_tick = 40
    MON = (97, 12, 147, 48)
    BELT = (56, 76, 178, 89)        # belt top surface band
    POST = (118, 51, 130, 92)       # scanner front upright, drawn over documents
    GATE = (134, 162)               # x-range lit by the scan beam
    BELT_Y = 82

    def __init__(self):
        self.bg = load_background('careerpilot', (0, 40, 960, 472), self.size)
        clean_screen(self.bg, rounded_mask(self.size, self.MON, 4))
        self.post = self.bg.crop(self.POST)
        # The beam's red reflection is light, not paint: lift it off the belt band so only
        # the slats move, then lay it back on top at its fixed place.
        band = self.bg.crop(self.BELT)
        red = red_mask(band, 18)
        grey = band.convert('L').convert('RGB')
        self.belt = Image.composite(grey, band, red)
        self.belt_light = (band, red)
        self.beam = red_mask(self.bg.crop((128, 56, 176, 92)), 22)
        self.docs = {}
        for n in range(1, 5):
            spr = load_sprite(f'documents{n:02d}')
            box = spr.getchannel('A').getbbox()
            spr = spr.crop(box)
            self.docs[n] = to_native(spr, 0.17)[0]

    def phase(self, t):
        """Progress through the cycle of the document nearest the scanner (0..1)."""
        return ((t / 8.0) * 3 + 0.02) % 1.0

    def stage(self, t):
        ph = self.phase(t)
        return 0 if ph < 0.12 else 1 if ph < 0.5 else 2 if ph < 0.72 else 3

    def monitor(self, i, t):
        scr, d = screen_layer(self.MON)
        w, h = scr.size
        ph = self.phase(t)
        draw_text(scr, (3, 2), 'EVIDENCE', PHOS)
        # Evidence lines extracted while the document is under the beam.
        skills = ['PYTHON', 'SQL', 'REACT']
        for k, sk in enumerate(skills):
            on = ph > 0.14 + k * 0.1
            y = 10 + k * 6
            draw_text(scr, (3, y), sk, PHOS_HI if on else PHOS_MID)
            if on:
                draw_text(scr, (w - 4, y), '+' if k < 2 else '?', PHOS_HI if k < 2 else RED, anchor='r')
        # Deterministic fit bar.
        if ph > 0.72:
            blink = (i // 3) % 2 == 0
            d.rectangle((2, 27, w - 3, 34), fill=(70, 24, 26) if blink else (40, 22, 24))
            draw_text(scr, (w // 2, 29), 'APPROVE?', WHITE, anchor='c')
        else:
            draw_text(scr, (3, 28), 'FIT', PHOS)
            d.rectangle((17, 29, w - 4, 31), outline=PHOS_DIM)
            fill = smooth((ph - 0.5) / 0.2)
            if fill:
                d.rectangle((17, 29, 17 + round((w - 22) * 0.68 * fill), 31), fill=PHOS_HI)
        return scr

    def scene(self, i, t):
        img = self.bg.copy()
        d = ImageDraw.Draw(img)
        # Belt slats advance; one full band width per loop keeps the seam exact.
        bw = self.belt.width
        shift = round(t / 8.0 * bw * 2) % bw
        moved = Image.new('RGB', self.belt.size)
        moved.paste(self.belt.crop((bw - shift, 0, bw, self.belt.height)), (0, 0))
        moved.paste(self.belt.crop((0, 0, bw - shift, self.belt.height)), (shift, 0))
        band, red = self.belt_light
        moved.paste(band, (0, 0), red)
        img.paste(moved, self.BELT[:2])
        speed = bw * 2 / 8.0                      # documents ride the belt
        # Documents: one released every 8/3 s; each rides the belt and drops off the end.
        for k in range(3):
            age = ((t / 8.0) + k / 3) % 1.0 * 8.0
            x = 40 + age * speed
            if x > 200:
                continue
            state = 1 if k != 1 else 2
            if x > self.GATE[0] + 8 and state == 1:
                state = 4
            under = self.GATE[0] <= x <= self.GATE[1]
            if under and state == 1:
                state = 3
            spr = self.docs[state]
            ox = round(x - spr.width / 2)
            oy = self.BELT_Y - spr.height // 2 - (1 if state == 2 else 0)
            drop = 0
            if x > 176:
                drop = round((x - 176) * 0.5)
            if ox + spr.width <= 58:
                continue
            if x < 60:
                # Emerging from the feeder: only the part right of the rollers shows.
                clip = Image.new('L', spr.size, 0)
                ImageDraw.Draw(clip).rectangle((max(0, 58 - ox), 0, spr.width, spr.height), fill=255)
                mask = Image.composite(spr.getchannel('A'), Image.new('L', spr.size, 0), clip)
            elif drop:
                clip = Image.new('L', spr.size, 0)
                ImageDraw.Draw(clip).rectangle((0, 0, spr.width, max(0, spr.height - drop * 2)), fill=255)
                mask = Image.composite(spr.getchannel('A'), Image.new('L', spr.size, 0), clip)
            else:
                mask = spr.getchannel('A')
            img.paste(spr, (ox, oy + drop), mask)
            if under:
                beam_x = round(lerp(ox, ox + spr.width, (i % 6) / 5))
                for yy in range(oy, oy + spr.height):
                    if 0 <= beam_x < self.size[0] and mask.getpixel((min(spr.width - 1, beam_x - ox), yy - oy)):
                        d.point((beam_x, yy), fill=RED)
        img.paste(self.post, self.POST[:2])
        # Beam pulse and tray lamp when a packet lands.
        pulse = 0.25 if (i // 2) % 2 else 0.0
        if pulse:
            region = img.crop((128, 56, 176, 92))
            lit = Image.blend(region, Image.new('RGB', region.size, (255, 96, 86)), pulse)
            img.paste(lit, (128, 56), self.beam)
        for k in range(3):
            age = ((t / 8.0) + k / 3) % 1.0 * 8.0
            if 196 < 40 + age * speed < 212:
                glow(img, (199, 59, 203, 63), (255, 120, 110), 0.8, round_=True)
        scr = self.monitor(i, t)
        img.paste(scr, self.MON[:2], scr)
        return img


# ============================================================== 05 PagePulse
class PagePulse(AppCard):
    slug = 'pagepulse'
    number = '05'
    title = 'PAGEPULSE'
    stages = ('SCAN', 'COMPARE', 'FILTER', 'ALERT')
    nodes = ('FETCH', 'FACTS', 'DIFF', 'ALERT')
    view = (19, 0)
    ticks = 100
    still_tick = 78
    SCREENS = {
        'TL': (28, 12, 76, 46), 'TC': (98, 14, 146, 46), 'TR': (168, 12, 215, 46),
        'BL': (28, 64, 76, 98), 'BC': (98, 66, 146, 98), 'BR': (168, 64, 215, 98),
    }
    LEDS = {'TL': (72, 53), 'TC': (143, 53), 'TR': (213, 53), 'BL': (72, 104), 'BC': (143, 104), 'BR': (213, 104)}
    ORDER = [('TL', 'OK'), ('TR', 'NOISE'), ('BL', 'OK'), ('BR', 'OFF-INTENT'), ('BC', 'OK')]

    def __init__(self):
        self.bg = load_background('pagepulse', (0, 24, 960, 456), self.size)
        for box in self.SCREENS.values():
            clean_screen(self.bg, rounded_mask(self.size, box, 4))
        rnd = random.Random(5)
        self.layouts = {}
        for name in self.SCREENS:
            blocks = []
            y = 8
            while y < 28:
                kind = rnd.choice(['text', 'text', 'img', 'cols'])
                blocks.append((kind, y, rnd.randint(18, 36)))
                y += 6 if kind == 'text' else 9
            self.layouts[name] = blocks

    def stage(self, t):
        if t < 3.6 or t >= 7.6:
            return 0
        if t < 4.6:
            return 1
        if t < 5.2:
            return 2
        return 3

    def page(self, name, t, scan=None, tag=None, wobble=0):
        box = self.SCREENS[name]
        scr, d = screen_layer(box)
        w, h = scr.size
        d.rectangle((3, 3, w - 4, 5), fill=PHOS_DIM)
        d.point((w - 6, 4), fill=PHOS_HI)
        for kind, y, ln in self.layouts[name]:
            if y > h - 9:
                break
            if kind == 'text':
                d.line((4 + wobble, y, 4 + ln + wobble, y), fill=PHOS)
                d.line((4, y + 2, 4 + ln - 6, y + 2), fill=PHOS_DIM)
            elif kind == 'img':
                d.rectangle((4, y, 18, y + 6), outline=PHOS_DIM)
                d.line((5, y + 5, 10, y + 2), fill=PHOS_DIM)
                d.line((20, y + 1, 20 + ln // 2, y + 1), fill=PHOS)
            else:
                for c in range(3):
                    d.rectangle((4 + c * 13, y, 14 + c * 13, y + 5), outline=PHOS_DIM)
        if scan is not None:
            yy = round(lerp(2, h - 3, scan))
            d.rectangle((1, yy - 1, w - 2, yy), fill=PHOS_HI)
            d.line((1, yy - 2, w - 2, yy - 2), fill=PHOS_DIM)
            d.line((1, yy + 1, w - 2, yy + 1), fill=PHOS_DIM)
        if tag:
            word, col = tag
            tw = text_width(word)
            d.rectangle((max(1, w - tw - 6), h - 9, w - 3, h - 3), fill=(24, 30, 34))
            draw_text(scr, (w - 4, h - 8), word, col, anchor='r')
        return scr

    def focal(self, i, t):
        scr, d = screen_layer(self.SCREENS['TC'])
        w, h = scr.size
        mid = w // 2
        alert = t >= 5.2 and t < 7.6
        draw_text(scr, (w // 2, 2), 'MIN GPA', PHOS, anchor='c')
        d.line((mid, 9, mid, h - 11), fill=PHOS_DIM)
        draw_text(scr, (mid // 2 + 1, 9), 'BASE', PHOS_MID, anchor='c')
        draw_text(scr, (mid + mid // 2 + 1, 9), 'NOW', PHOS_MID, anchor='c')
        changed = 4.2 <= t < 7.6
        lx = mid // 2 + 1
        rx = mid + mid // 2 + 1
        draw_text(scr, (lx, 16), '3.20', PHOS_HI, anchor='c')
        draw_text(scr, (rx, 16), '3.40' if changed else '3.20', RED if changed else PHOS_HI, anchor='c')
        if 3.6 <= t < 4.6:
            yy = round(lerp(9, h - 4, (t - 3.6) / 1.0))
            d.line((1, yy, w - 2, yy), fill=PHOS_HI)
        if changed and t >= 4.6:
            d.rectangle((rx - 9, 14, rx + 8, 22), outline=RED)
        if alert:
            on = (i // 3) % 2 == 0
            d.rectangle((2, h - 9, w - 3, h - 3), fill=(70, 24, 26) if on else (40, 22, 24))
            draw_text(scr, (w // 2, h - 8), 'ALERT', WHITE, anchor='c')
        elif 4.6 <= t < 5.2:
            draw_text(scr, (w // 2, h - 8), 'MEANINGFUL', RED, anchor='c')
        if t >= 7.6:
            cut = round(h * smooth((t - 7.6) / 0.38))
            d.rectangle((0, 0, w, cut), fill=(0, 0, 0, 0))
        return scr

    def scene(self, i, t):
        img = self.bg.copy()
        for k, (name, verdict) in enumerate(self.ORDER):
            start = 0.5 + k * 0.62
            scan = None
            tag = None
            if start <= t < start + 0.6:
                scan = (t - start) / 0.6
            if start + 0.6 <= t < 7.6:
                col = PHOS_HI if verdict == 'OK' else PHOS
                word = verdict if verdict == 'OK' else 'IGNORED' if t > start + 1.1 else verdict
                tag = (word, col)
            wob = 3 if verdict == 'NOISE' and start <= t < 7.6 and (i // 3) % 2 else 0
            scr = self.page(name, t, scan, tag, wob)
            img.paste(scr, self.SCREENS[name][:2], scr)
        foc = self.focal(i, t)
        img.paste(foc, self.SCREENS['TC'][:2], foc)
        if 5.2 <= t < 7.6 and (i // 3) % 2 == 0:
            x0, y0, x1, y1 = self.SCREENS['TC']
            ImageDraw.Draw(img).rounded_rectangle((x0 - 1, y0 - 1, x1 + 1, y1 + 1), radius=4, outline=RED)
        if 5.2 <= t < 7.6:
            for name, (lx, ly) in self.LEDS.items():
                if name == 'TC' and (i // 2) % 2 == 0:
                    glow(img, (lx - 2, ly - 2, lx + 3, ly + 3), (255, 100, 90), 0.8, round_=True)
        return img


# =========================================================== 06 StrikeCaller
class StrikeCaller(AppCard):
    slug = 'strikecaller'
    number = '06'
    title = 'STRIKECALLER'
    stages = ('GUARD', 'JAB', 'CROSS', 'KICK')
    nodes = ('COMBO', 'RULES', 'PACE', 'VOICE')
    view = (19, 0)
    L, R = 23, 217
    ticks = 90            # 7.2 s
    still_tick = 40
    FLOOR = 102
    PIVOT = (150, 2)
    FSCALE = 0.29
    BSCALE = 0.3

    def __init__(self):
        self.bg = load_background('strikecaller', (66, 60, 893, 432), self.size)
        self.poses = {}
        for n in range(1, 13):
            spr = load_sprite(f'fighter{n:02d}')
            self.poses[n] = to_native(spr, self.FSCALE)[0]
        self.bag = load_sprite('bag01')
        self.bag_cache = {}
        # (start, pose, x-offset of the planted back foot)
        self.X0, self.X1 = 66, 95
        self.hits = [(1.72, 'JAB', 4.0), (2.36, 'CROSS', 6.0), (3.26, 'KICK', 11.0)]

    def bag_img(self, angle):
        a = round(angle * 2) / 2
        if a not in self.bag_cache:
            self.bag_cache[a] = to_native(self.bag, self.BSCALE, a, pivot=(120, 20))
        return self.bag_cache[a]

    def bag_angle(self, t):
        ang = 0.0
        for th, _, amp in self.hits:
            if t >= th:
                dt = t - th
                ang += amp * math.exp(-1.25 * dt) * math.sin(4.6 * dt)
        return ang

    def timeline(self, t):
        """Pose number and back-foot x at time t."""
        X0, X1 = self.X0, self.X1
        if t < 0.6:
            return (1 if (int(t / 0.32) % 2 == 0) else 12), X0
        if t < 1.4:
            # Three shuffle steps forward: lead foot steps (pose 2), rear foot follows (pose 1).
            k = (t - 0.6) / 0.8
            step = min(2, int(k * 3))
            sub = (k * 3) % 1
            x = X0 + (X1 - X0) * (step + (0.5 if sub > 0.5 else 0)) / 3
            return (2 if sub < 0.5 else 1), round(x)
        seq = [(1.4, 4), (1.68, 3), (1.92, 4), (2.32, 5), (2.6, 6), (3.0, 9), (3.22, 10), (3.56, 11),
               (3.76, 12), (4.0, 8)]
        if t < 4.2:
            pose = 4
            for start, n in seq:
                if t >= start:
                    pose = n
            return pose, X1
        if t < 5.0:
            k = (t - 4.2) / 0.8
            step = min(2, int(k * 3))
            sub = (k * 3) % 1
            x = X1 - (X1 - X0) * (step + (0.5 if sub > 0.5 else 0)) / 3
            return (2 if sub < 0.5 else 1), round(x)
        return (1 if (int(t / 0.32) % 2 == 0) else 12), X0

    def node(self, t, layout='pair'):
        # Pick a curated combo, check it against the rules, then pace and voice each call.
        for th, _, _ in self.hits:
            if th - 0.36 <= t < th + 0.3:
                return 3
        if t < 0.8 or t >= 4.6:
            return 0
        if t < 1.36:
            return 1
        return 2

    def stage(self, t):
        if t < 1.6 or t >= 4.2:
            return 0
        if t < 2.3:
            return 1
        if t < 2.95:
            return 2
        return 3

    def scene(self, i, t):
        img = self.bg.copy()
        d = ImageDraw.Draw(img)
        # Bag and its floor shadow.
        ang = self.bag_angle(t)
        bag, (ax, ay) = self.bag_img(ang)
        bx, by = self.PIVOT
        swing = math.sin(math.radians(ang)) * 86
        shade = Image.new('L', self.size, 0)
        sx = round(bx + swing)
        ImageDraw.Draw(shade).ellipse((sx - 11, 99, sx + 11, 103), fill=110)
        img.paste((20, 22, 26), (0, 0), shade)
        img.paste(bag, (round(bx - ax), round(by - ay)), bag)
        # Fighter.
        pose, x = self.timeline(t)
        spr = self.poses[pose]
        # Sheet cells are registered on the torso; the planted back foot sits at cell x 48.
        foot = 48 * self.FSCALE
        oy = self.FLOOR - spr.height + round((240 - 231) * self.FSCALE)
        shade = Image.new('L', self.size, 0)
        ImageDraw.Draw(shade).ellipse((x - 2, self.FLOOR - 1, x + 22, self.FLOOR + 2), fill=120)
        img.paste((20, 22, 26), (0, 0), shade)
        img.paste(spr, (round(x - foot), oy), spr)
        # Impact flash on contact.
        for th, word, amp in self.hits:
            if th <= t < th + 0.16:
                hx = round(bx + math.sin(math.radians(ang)) * 50) - 11
                hy = 44 if word != 'KICK' else 62
                for dx, dy in ((-3, 0), (3, 0), (0, -3), (0, 3), (-2, -2), (2, 2), (-2, 2), (2, -2)):
                    d.point((hx + dx, hy + dy), fill=WHITE)
        # Spoken call-out panel and round timer.
        call = None
        for th, word, _ in self.hits:
            if th - 0.36 <= t < th + 0.3:
                call = word
        d.rectangle((86, 4, 154, 22), fill=(16, 18, 22), outline=STEEL)
        if call:
            draw_text(img, (120, 8), call + '!', RED, face=BIG, gap=1, anchor='c')
        else:
            label = 'READY' if t < 1.4 or t >= 4.2 else ''
            draw_text(img, (120, 8), label, SILVER, face=BIG, anchor='c')
        # Sound waves beside the call while it is spoken.
        if call:
            for r in (2, 4):
                d.arc((152 - r, 13 - r, 152 + r, 13 + r), -50, 50, fill=PHOS_HI)
        # Round clock: counts the loop down to zero, so the restart reads as a new round.
        secs = max(0, 7 - int(t))
        draw_text(img, (self.L, 6), f'R1 0:{secs:02d}', RED if secs == 0 else PHOS)
        draw_text(img, (self.R, 6), '1-2-KICK', PHOS_MID, anchor='r')
        return img


# ============================================================ 07 System Down
class SystemDown(AppCard):
    slug = 'system-down'
    number = '07'
    title = 'SYSTEM DOWN'
    stages = ('NORMAL', 'FAULT', 'TRIAGE', 'RECOVER')
    nodes = ('EVENT', 'REDUCER', 'STATE')
    view = (20, 0)
    ticks = 100
    still_tick = 46
    CRT = (100, 31, 143, 65)
    FANS = ((29, 64), (212, 64))
    RX, RY = 9, 12

    def __init__(self):
        self.bg = load_background('systemdown', (0, 40, 960, 472), self.size)
        self.lamps = [(x, y) for x, y, n in red_spots(self.bg) if not (95 < x < 150)][:14]
        clean_screen(self.bg, rounded_mask(self.size, self.CRT, 4))
        rotor = load_sprite('fan01')
        box = rotor.getchannel('A').getbbox()
        self.rotor = rotor.crop(box)
        self.rotor_cache = {}
        # The right-hand fan is the one that faults; the left keeps spinning.
        self.angle = [0.0]
        self.speeds = []
        a = 0.0
        angles = []
        for k in range(self.ticks):
            t = k * TICK_MS / 1000
            sp = self.fan_speed(t)
            angles.append(a)
            a += sp
        # Normalise so the right rotor makes whole sixths of a turn over the loop.
        total = a
        target = round(total / 60) * 60
        self.right_angles = [x * target / total for x in angles]

    def fan_speed(self, t):
        if t < 1.6:
            return 24.0
        if t < 2.6:
            return 24.0 * (1 - smooth((t - 1.6) / 1.0))
        if t < 5.2:
            return 0.0
        if t < 6.4:
            return 24.0 * smooth((t - 5.2) / 1.2)
        return 24.0

    def rotor_img(self, angle):
        a = int(angle) % 60
        if a not in self.rotor_cache:
            w = self.RX * 2 + 1
            h = self.RY * 2 + 1
            big = self.rotor.rotate(a, resample=Image.Resampling.BICUBIC)
            small = harden(big.resize((w, h), Image.Resampling.BOX))
            dim = small.convert('RGB').point(lambda v: int(v * 0.62))
            dim.putalpha(small.getchannel('A'))
            self.rotor_cache[a] = dim
        return self.rotor_cache[a]

    def fan(self, img, centre, angle):
        cx, cy = centre
        rx, ry = self.RX, self.RY
        d = ImageDraw.Draw(img)
        d.ellipse((cx - rx, cy - ry, cx + rx, cy + ry), fill=(14, 16, 19))
        rot = self.rotor_img(angle)
        img.paste(rot, (cx - rx, cy - ry), rot)
        # Fixed grille in front: rings and a cross brace, never rotated.
        for f in (1.0, 0.62):
            d.ellipse((round(cx - rx * f), round(cy - ry * f), round(cx + rx * f), round(cy + ry * f)),
                      outline=(178, 184, 192) if f == 1.0 else (132, 138, 146))
        d.line((cx - rx + 1, cy, cx + rx - 1, cy), fill=(132, 138, 146))
        d.line((cx, cy - ry + 1, cx, cy + ry - 1), fill=(132, 138, 146))
        d.ellipse((cx - 1, cy - 2, cx + 1, cy + 2), fill=(196, 202, 208))

    def stage(self, t):
        if t < 1.6 or t >= 7.2:
            return 0
        if t < 3.2:
            return 1
        if t < 5.2:
            return 2
        return 3

    def node(self, t, layout='pair'):
        # An incident event is dispatched, the single reducer resolves it, state settles.
        return {0: 2, 1: 0, 2: 1, 3: 2}[self.stage(t)]

    def alarm(self, t):
        return 1.6 <= t < 3.2

    def dashboard(self, i, t):
        scr, d = screen_layer(self.CRT)
        w, h = scr.size
        st = self.stage(t)
        temp = clamp(0.35 + 0.55 * smooth((t - 1.8) / 2.0) - 0.55 * smooth((t - 5.4) / 1.6))
        head = {0: 'ALL OK', 1: 'SEV1', 2: 'TRIAGE', 3: 'RECOVER'}[st]
        col = RED if st == 1 and (i // 3) % 2 == 0 else PHOS_HI
        draw_text(scr, (3, 2), head, col)
        draw_text(scr, (3, 9), 'TEMP', PHOS)
        d.rectangle((23, 10, w - 4, 12), outline=PHOS_DIM)
        d.rectangle((23, 10, 23 + round((w - 27) * temp), 12), fill=RED if temp > 0.6 else PHOS_HI)
        if 1.8 <= t < 7.2:
            word = 'FAN STOP' if t < 5.2 else 'RESTART' if t < 6.4 else 'FAN OK'
            draw_text(scr, (3, 16), word, RED if t < 5.2 else PHOS_HI)
        if 3.2 <= t < 7.2:
            word = 'LOGS ?' if t < 3.7 else 'METRICS ?' if t < 4.2 else 'EVIDENCE'
            draw_text(scr, (3, 22), word, PHOS_HI if t >= 4.2 else PHOS)
            if t > 4.4:
                d.rectangle((2, 28, w - 3, 34), fill=(46, 62, 66))
                draw_text(scr, (w // 2, 29), 'FAILOVER', WHITE, anchor='c')
        return scr

    def scene(self, i, t):
        img = self.bg.copy()
        left = (i * 24.0) % 60
        self.fan(img, self.FANS[0], left)
        self.fan(img, self.FANS[1], self.right_angles[i % self.ticks])
        fault = 1.8 <= t < 6.0
        # Rack lamps: steady during normal running, strobing red during the fault.
        for k, (lx, ly) in enumerate(self.lamps):
            on = (i + k) % 6 < 3 if fault else (i // 4 + k) % 5 == 0
            glow(img, (lx - 1, ly - 1, lx + 2, ly + 2), (255, 70, 60) if fault else (255, 150, 140),
                 0.8 if on else 0.0, round_=True)
        scr = self.dashboard(i, t)
        img.paste(scr, self.CRT[:2], scr)
        return img


CARDS = {c.slug: c for c in (EquityTrace, React, IntegrationLab, CareerPilot, PagePulse, StrikeCaller,
                             SystemDown)}


def main(argv):
    names = argv or list(CARDS)
    OUT.mkdir(parents=True, exist_ok=True)
    for name in names:
        card = CARDS[name]()
        for path, n, total in card.render():
            print(f'{path.relative_to(OUT.parent.parent)}: {n} frames, {total / 1000:.2f} s, '
                  f'{path.stat().st_size:,} B')


if __name__ == '__main__':
    main(sys.argv[1:])
