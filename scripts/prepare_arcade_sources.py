#!/usr/bin/env python3
"""Derive the Midnight Arcade card sources from the supplied original artwork.

The originals (the `assets/` folder of Midnight_Arcade_Color_Assets.zip) are large
and are not committed. This script records their SHA-256 digests and writes
reduced working copies to assets/arcade/src/, which is all generate_arcade_cards.py
needs.

    ARCADE_ORIGINALS=/path/to/extracted/assets python3 scripts/prepare_arcade_sources.py

Backgrounds are box-reduced to 960 px wide and stored as lossless WebP, so the only
loss between the supplied artwork and a card is the box reduction to the card's
native grid. Sprites are cut from their sheets, their alpha is hardened to one bit,
and any isolated specks left in the transparent area are removed as connected
components before the sprite is trimmed, box-reduced and stored losslessly.
"""
from pathlib import Path
import hashlib
import json
import os
import sys
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
DST = ROOT / 'assets/arcade/src'

BACKGROUNDS = {
    'equitytrace': 'equitytrace/workstation-background.webp',
    'react': 'react/lunar-environment.webp',
    'integrationlab': 'integrationlab/network-control-center.webp',
    'careerpilot': 'careerpilot/conveyor-background-clean.webp',
    'pagepulse': 'pagepulse/crt-monitoring-wall.webp',
    'strikecaller': 'strikecaller/training-bay-empty.webp',
    'systemdown': 'system-down-simulator/server-room-background.webp',
}
# name: (source, grid columns, grid rows, stored height of each cell)
SPRITES = {
    'lander': ('react/lunar-lander-sprite.png', 1, 1, 240),
    'documents': ('careerpilot/document-spritesheet-2x2.webp', 2, 2, 120),
    'fighter': ('strikecaller/fighter-spritesheet-4x3.png', 4, 3, 240),
    'bag': ('strikecaller/punching-bag-sprite.webp', 1, 1, 320),
    'fan': ('system-down-simulator/cooling-fan-spritesheet-2x2.webp', 2, 2, 160),
}
# The renderer rotates one clean rotor rather than flipping between the four drawn
# variants (they are not equal angular steps), so only that cell is kept.
KEEP = {'fan': {1}}
# A connected opaque region smaller than this share of the sprite's largest region
# is a stray speck, not part of the drawing (chain links and paper clips are far
# larger than this).
SPECK = 0.004


def harden(im, cut=128):
    a = im.getchannel('A').point(lambda v: 255 if v >= cut else 0)
    out = im.copy()
    out.putalpha(a)
    return out


def components(alpha):
    """8-connected opaque regions of a one-bit alpha: list of pixel lists."""
    w, h = alpha.size
    data = bytearray(alpha.tobytes())
    regions = []
    for start in range(w * h):
        if not data[start]:
            continue
        data[start] = 0
        stack, pts = [start], []
        while stack:
            p = stack.pop()
            pts.append(p)
            y, x = divmod(p, w)
            for dy in (-1, 0, 1):
                yy = y + dy
                if not 0 <= yy < h:
                    continue
                row = yy * w
                for dx in (-1, 0, 1):
                    xx = x + dx
                    if 0 <= xx < w and data[row + xx]:
                        data[row + xx] = 0
                        stack.append(row + xx)
        regions.append(pts)
    return regions


def despeck(cell):
    """Clear every opaque region that is a tiny fraction of the main drawing."""
    alpha = cell.getchannel('A')
    regions = components(alpha)
    if not regions:
        return cell, 0
    largest = max(len(r) for r in regions)
    stray = [r for r in regions if len(r) < largest * SPECK]
    if not stray:
        return cell, 0
    w = alpha.width
    a = alpha.load()
    for r in stray:
        for p in r:
            y, x = divmod(p, w)
            a[x, y] = 0
    out = cell.copy()
    out.putalpha(alpha)
    return out, sum(len(r) for r in stray)


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    src = Path(os.environ.get('ARCADE_ORIGINALS', ''))
    if not (src / 'react').is_dir():
        sys.exit('Set ARCADE_ORIGINALS to the extracted assets/ folder of the colour asset ZIP.')
    DST.mkdir(parents=True, exist_ok=True)
    provenance = {}
    for name, rel in BACKGROUNDS.items():
        im = Image.open(src / rel).convert('RGB')
        provenance[f'{name}.webp'] = {'source': rel, 'sha256': digest(src / rel), 'size': im.size}
        im = im.resize((960, round(960 * im.height / im.width)), Image.Resampling.BOX)
        im.save(DST / f'{name}.webp', 'WEBP', lossless=True, quality=100, method=6)
    for name, (rel, cols, rows, height) in SPRITES.items():
        sheet = Image.open(src / rel).convert('RGBA')
        cw, ch = sheet.width // cols, sheet.height // rows
        # One scale for the whole sheet keeps every pose/state the same size.
        scale = height / ch
        for r in range(rows):
            for c in range(cols):
                n = r * cols + c + 1
                if name in KEEP and n not in KEEP[name]:
                    continue
                cell = harden(sheet.crop((c * cw, r * ch, (c + 1) * cw, (r + 1) * ch)))
                cell, removed = despeck(cell)
                box = cell.getchannel('A').getbbox()
                # Keep the cell-local bounds so frames can be re-aligned exactly.
                small = harden(cell.resize((round(cw * scale), round(ch * scale)), Image.Resampling.BOX))
                small, _ = despeck(small)
                out = DST / f'{name}{n:02d}.webp'
                small.save(out, 'WEBP', lossless=True, quality=100, method=6)
                provenance[out.name] = {'source': rel, 'sha256': digest(src / rel), 'cell': n,
                                        'alpha_bounds_source': box, 'scale': round(scale, 5),
                                        'stray_pixels_removed': removed}
    (DST / 'PROVENANCE.json').write_text(json.dumps(provenance, indent=2) + '\n')
    print(f'wrote {len(provenance)} derived sources to {DST.relative_to(ROOT)}')
    for k, v in provenance.items():
        if v.get('stray_pixels_removed'):
            print(f'  {k}: removed {v["stray_pixels_removed"]} stray source pixels')


if __name__ == '__main__':
    main()
