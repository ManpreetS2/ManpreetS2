#!/usr/bin/env python3
"""Clean the three owner-supplied hero sheets into the committed `burnout/` sources.

Usage (from the repository root):
    BURNOUT_CAR=car.png BURNOUT_GARAGE=garage.jpg BURNOUT_SMOKE=smoke.png \
        python3 scripts/prepare_burnout_sources.py

The car and smoke sheets carry faint, semi-transparent specks around the
artwork. Alpha is hardened to the pixel-art convention (fully on or off), the
smoke sheet is split into its 4 x 3 cells, and each image is stored losslessly
at a size above anything the hero renders.
"""
from pathlib import Path
import os
from PIL import Image

OUT = Path(__file__).resolve().parents[1] / 'assets/living/burnout'
ALPHA_CUT = 110  # below this the sheets contain only generation noise


def harden(im):
    im = im.convert('RGBA')
    im.putalpha(im.getchannel('A').point(lambda a: 255 if a >= ALPHA_CUT else 0))
    return im


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    car = harden(Image.open(os.environ['BURNOUT_CAR']))
    car = car.crop(car.getchannel('A').getbbox())
    # 800 px wide keeps the MANPREET plate crisp for the close-up downsample.
    car = car.resize((800, round(800 * car.height / car.width)), Image.Resampling.LANCZOS)
    car = harden(car)
    car.save(OUT / 'car.webp', lossless=True)

    garage = Image.open(os.environ['BURNOUT_GARAGE']).convert('RGB')
    garage.resize((960, round(960 * garage.height / garage.width)), Image.Resampling.LANCZOS).save(
        OUT / 'garage.webp', lossless=True)

    sheet = harden(Image.open(os.environ['BURNOUT_SMOKE']))
    cw, ch = sheet.width // 4, sheet.height // 3
    for i in range(12):
        cell = sheet.crop(((i % 4) * cw, (i // 4) * ch, (i % 4 + 1) * cw, (i // 4 + 1) * ch))
        cell = harden(cell.resize((200, 200), Image.Resampling.BOX))
        cell.save(OUT / f'smoke{i:02d}.webp', lossless=True)


if __name__ == '__main__':
    main()
