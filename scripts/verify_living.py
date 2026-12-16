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
    if '.gif' in picture:
        assert picture.index('prefers-reduced-motion: reduce') < picture.index('.gif'), 'fallback order'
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
    # The 10.88 s cinematic hero uses a larger budget than the short card loops.
    limit = 2_000_000 if f.name.startswith('hero-') else 600_000
    assert f.stat().st_size < limit, f
print(f'PASS: {len(refs)} image references; seven project destinations; {len(list((root / "assets/living").glob("*.gif")))} animated files with distinct frames within their budgets')
