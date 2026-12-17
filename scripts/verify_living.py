#!/usr/bin/env python3
"""Check the archive's local assets, animation frames, fallbacks, and links."""
from pathlib import Path
from PIL import Image, ImageChops
import re

root = Path(__file__).resolve().parents[1]
readme = (root / 'README.md').read_text()
refs = re.findall(r'(?:src|srcset)="\./([^"]+)"', readme)
assert refs and all((root / p).is_file() for p in refs), 'missing local image'
assert readme.count('prefers-reduced-motion: reduce') >= 4, 'missing static fallbacks'
for picture in re.findall(r'<picture>(.*?)</picture>', readme, re.S):
    moving = re.search(r'\.gif"|hero-[a-z]+-[a-z]+\.webp"', picture)
    if moving:
        assert picture.index('prefers-reduced-motion: reduce') < moving.start(), 'fallback order'
        assert re.search(r'<img[^>]+-static\.webp', picture), 'missing static img fallback'
for name in ('CareerPilot', 'EquityTrace', 'R.E.A.C.T', 'StrikeCaller', 'System-Down-Simulator', 'PagePulse', 'IntegrationLab'):
    assert f'github.com/ManpreetS2/{name}' in readme, name
for link in ('https://www.linkedin.com/in/manpreet-singh-1018b3299/', 'mailto:manpreetsm2@gmail.com', 'https://github.com/ManpreetS2/CareerPilot/blob/main/docs/showcase/video/careerpilot-demo.mp4', 'https://manpreets2.github.io/StrikeCaller/', 'https://manpreets2.github.io/System-Down-Simulator/'):
    assert link in readme, link
for pattern in (r'<script\b', r'\sstyle\s*=', r'data:image'):
    assert not re.search(pattern, readme, re.I), pattern
for f in (root / 'assets/living').glob('*.gif'):
    im = Image.open(f)
    assert im.n_frames > 1, f
    first = im.convert('RGB'); im.seek(im.n_frames // 2)
    assert ImageChops.difference(first, im.convert('RGB')).getbbox(), f
    assert f.stat().st_size < 600_000, f
heroes = sorted((root / 'assets/living').glob('hero-*-*.webp'))
heroes = [f for f in heroes if not f.name.endswith('-static.webp')]
assert len(heroes) == 4, heroes
for f in heroes:
    im = Image.open(f)
    assert getattr(im, 'is_animated', False) and im.n_frames > 30, f
    first = im.convert('RGB'); im.seek(im.n_frames // 2)
    assert ImageChops.difference(first, im.convert('RGB')).getbbox(), f
    im.seek(im.n_frames - 1)
    # Seamless loop: the closing frame returns to the opening close-up.
    diff = ImageChops.difference(first, im.convert('RGB')).convert('L')
    assert sum(1 for v in diff.getdata() if v > 40) < 0.01 * first.width * first.height, f'{f} loop seam'
    assert f.stat().st_size < 800_000, f
    total = 0
    for k in range(im.n_frames):
        im.seek(k); im.load(); total += im.info['duration']
    assert 11_000 <= total <= 13_000, f'{f} loop length {total} ms'
    still = Image.open(f.with_name(f.stem + '-static.webp'))
    assert still.size == first.size, f
print(f'PASS: {len(refs)} image references; seven project destinations; {len(list((root / "assets/living").glob("*.gif")))} animated GIFs and {len(heroes)} animated hero WebPs with distinct frames within their budgets')
