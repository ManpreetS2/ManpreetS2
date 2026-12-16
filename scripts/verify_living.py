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
for name in ('CareerPilot', 'EquityTrace', 'R.E.A.C.T', 'StrikeCaller', 'System-Down-Simulator', 'PagePulse', 'IntegrationLab'):
    assert f'github.com/ManpreetS2/{name}' in readme, name
for f in (root / 'assets/living').glob('*.gif'):
    im = Image.open(f)
    assert im.n_frames > 1, f
    first = im.convert('RGB'); im.seek(im.n_frames // 2)
    assert ImageChops.difference(first, im.convert('RGB')).getbbox(), f
    assert f.stat().st_size < 600_000, f
print(f'PASS: {len(refs)} image references; seven project destinations; {len(list((root / "assets/living").glob("*.gif")))} animated files with distinct frames under 600 KB')
