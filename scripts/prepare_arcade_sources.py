#!/usr/bin/env python3
"""Derive the Midnight Arcade card sources from the supplied original artwork.

The originals (Midnight_Arcade_Opus_Master.zip, `assets/` folder) are large and
are not committed. This script records their SHA-256 digests and writes reduced
working copies to assets/arcade/src/, which is all generate_arcade_cards.py needs.

    ARCADE_ORIGINALS=/path/to/extracted/assets python3 scripts/prepare_arcade_sources.py

Backgrounds are stored at 960 px wide (lossy WebP; every card downsamples them at
least 3x, which removes compression noise). Sprites are trimmed to their alpha
bounds, resized with a box filter and stored as lossless WebP with a hardened
1-bit alpha so no faint fringe pixels survive.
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
    'equitytrace': 'equitytrace/workstation-background.jpg',
    'react': 'react/lunar-environment.jpg',
    'integrationlab': 'integrationlab/network-control-center.jpg',
    'careerpilot': 'careerpilot/conveyor-background-clean.webp',
    'pagepulse': 'pagepulse/crt-monitoring-wall.jpg',
    'strikecaller': 'strikecaller/training-bay-empty.webp',
    'systemdown': 'system-down-simulator/server-room-background.webp',
}
# name: (source, grid columns, grid rows, stored height of each trimmed cell)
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


def harden(im, cut=128):
    a = im.getchannel('A').point(lambda v: 255 if v >= cut else 0)
    out = im.copy()
    out.putalpha(a)
    return out


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    src = Path(os.environ.get('ARCADE_ORIGINALS', ''))
    if not (src / 'react').is_dir():
        sys.exit('Set ARCADE_ORIGINALS to the extracted assets/ folder of the master ZIP.')
    DST.mkdir(parents=True, exist_ok=True)
    provenance = {}
    for name, rel in BACKGROUNDS.items():
        im = Image.open(src / rel).convert('RGB')
        provenance[f'{name}.webp'] = {'source': rel, 'sha256': digest(src / rel), 'size': im.size}
        im = im.resize((960, round(960 * im.height / im.width)), Image.Resampling.BOX)
        im.save(DST / f'{name}.webp', 'WEBP', quality=92, method=6)
    for name, (rel, cols, rows, height) in SPRITES.items():
        sheet = Image.open(src / rel).convert('RGBA')
        cw, ch = sheet.width // cols, sheet.height // rows
        cells = []
        for r in range(rows):
            for c in range(cols):
                cell = harden(sheet.crop((c * cw, r * ch, (c + 1) * cw, (r + 1) * ch)))
                cells.append(cell)
        # One scale for the whole sheet keeps every pose/state the same size.
        scale = height / ch
        for i, cell in enumerate(cells):
            if name in KEEP and i + 1 not in KEEP[name]:
                continue
            box = cell.getchannel('A').getbbox()
            # Keep the cell-local bounds so frames can be re-aligned exactly.
            small = cell.resize((round(cw * scale), round(ch * scale)), Image.Resampling.BOX)
            small = harden(small)
            out = DST / f'{name}{i + 1:02d}.webp'
            small.save(out, 'WEBP', lossless=True, quality=100, method=6)
            provenance[out.name] = {'source': rel, 'sha256': digest(src / rel), 'cell': i + 1,
                                    'alpha_bounds_source': box, 'scale': round(scale, 5)}
    (DST / 'PROVENANCE.json').write_text(json.dumps(provenance, indent=2) + '\n')
    print(f'wrote {len(provenance)} derived sources to {DST.relative_to(ROOT)}')


if __name__ == '__main__':
    main()
