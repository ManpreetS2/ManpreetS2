#!/usr/bin/env python3
"""Check the profile README, the preserved hero and the Midnight Arcade assets offline."""
from pathlib import Path
import hashlib
import re
from PIL import Image, ImageChops

root = Path(__file__).resolve().parents[1]
readme = (root / 'README.md').read_text()

# --- The Midnight Burnout hero is preserved byte-for-byte (sources, renders, markup).
HERO_SHA256 = {
    'assets/living/burnout/car.webp': '8a9ea3c4ae4bfe7f9b96a43511967dabe430bcc635a28496fd69456cca17a113',
    'assets/living/burnout/garage.webp': 'abb3fd80d32c16de36bd8a1daae169618685894d976755240580e799c80d7400',
    'assets/living/burnout/smoke00.webp': '05cb339057ea3b7a3e82d582d6a5ce6a0e972b1748ed0c37dc521fd37b905249',
    'assets/living/burnout/smoke01.webp': '6659c04e20f16c24a8a27d368e68ed0a8c5918ed0e210bf065a4a57bc52ff980',
    'assets/living/burnout/smoke02.webp': '3af3125fb05bbb9b81a8088253180547f206c7490c8ba5515cff656e1a61420f',
    'assets/living/burnout/smoke03.webp': '5c6ab6464e3e0c2db1c856cea8389497a75b50e7d1f2dd16f45a558ad4f721c8',
    'assets/living/burnout/smoke04.webp': '0219ea62562ed67ff257ebe06f2e0be8b5127915fd00b35cfc961ce070fe7645',
    'assets/living/burnout/smoke05.webp': '8f5b881fefdfc8e7c89e77e12c3650158172321bb6817cf0cc4899438e0a5c03',
    'assets/living/burnout/smoke06.webp': '86aa38124dc9412e8182d533695ba3af713a7cbc5b02a55840ca6355dfbf83e5',
    'assets/living/burnout/smoke07.webp': '795fe9a779bdcc0d9f65d31a790a18799858e677cc5f09843a27f54bc9ce78dc',
    'assets/living/burnout/smoke08.webp': '38366ea606455366a42de932b0a102f94ce9a558220a0d181e8f70ae3cb01f4f',
    'assets/living/burnout/smoke09.webp': 'f2fd0a99c80c58fb0c157c8aa4c7d46c8d29fe6696485e5ceb3644ff89c08027',
    'assets/living/burnout/smoke10.webp': '2b5a9670d2ce283015ee101c13f2708a180ed081bb72d40ac3cdd7c7d4479c05',
    'assets/living/burnout/smoke11.webp': '9567601465eae093064534549eb39ee65bbf563bf89e0774ab46fade7cebddc3',
    'assets/living/hero-desktop-dark-static.webp': '3f25497686a3353c8892f1b506b386008b47d5419ef2ff8e52171f384a3aaa8e',
    'assets/living/hero-desktop-dark.webp': 'c14ee615f1ca7087ab4b0097dc39561ff749038ceb0da4e34811b106b6e54375',
    'assets/living/hero-desktop-light-static.webp': '662bbb2523c34154a9c0264ebb03382f9ca60fab71b53bcb79805341ccd18697',
    'assets/living/hero-desktop-light.webp': '3c7959cf4256836c6c8178d6b8555496735a7f341fb691105af5b8dd309ae5a0',
    'assets/living/hero-mobile-dark-static.webp': '92e59d357cdd8c4a35f521eb9328e2121a2e27b07d432b8a26cbf000442b7a0e',
    'assets/living/hero-mobile-dark.webp': 'c09f83cb027954b132019ea103ba923296e4c253f14fc735d1befaf70c6b1056',
    'assets/living/hero-mobile-light-static.webp': '40b98cd6c0f5008a8563b280367fedc79886b4fb2a794f793a15e1142b285439',
    'assets/living/hero-mobile-light.webp': '89cf1008d1da4485d093ea6e611a3a565a9868e5158be2a362c11b1240e4548c',
    'scripts/generate_burnout_hero.py': '64004ec7a736be5313b4f823993257a25ad8d948bdb8f9f9228b9508bcf060fd',
    'scripts/prepare_burnout_sources.py': '51b43b3679d66d67bb6d4df2392059203f33923919e33a42e4bc9326271d4c64',
}
HERO_LINE_SHA256 = '19443be9e6a9c0c1ed9d8a5e5ed47aa5d9bd6c78a12a9eb001014c23335d40df'
for rel, digest in HERO_SHA256.items():
    assert hashlib.sha256((root / rel).read_bytes()).hexdigest() == digest, f'hero file changed: {rel}'
assert hashlib.sha256(readme.split('\n')[0].encode()).hexdigest() == HERO_LINE_SHA256, 'hero markup changed'

# --- README structure: local images exist, motion has reduced-motion stills first, no unsafe markup.
refs = re.findall(r'(?:src|srcset)="\./([^"]+)"', readme)
assert refs and all((root / p).is_file() for p in refs), 'missing local image'
pictures = re.findall(r'<picture>(.*?)</picture>', readme, re.S)
assert len(pictures) == 10, f'expected hero, seven cards, loadout and footer; found {len(pictures)}'
for picture in pictures:
    animated = [m for m in re.finditer(r'(?:srcset|src)="\./([^"]+\.webp)"', picture)
                if not m.group(1).endswith('-static.webp')]
    assert animated, picture[:80]
    first_motion = animated[0].start()
    assert picture.index('prefers-reduced-motion: reduce') < first_motion, 'reduced-motion source must come first'
    alt = re.search(r'<img[^>]*\salt="([^"]+)"', picture)
    assert alt and len(alt.group(1)) > 10, 'missing alt text'
for name in ('CareerPilot', 'EquityTrace', 'R.E.A.C.T', 'StrikeCaller', 'System-Down-Simulator', 'PagePulse',
             'IntegrationLab'):
    assert f'github.com/ManpreetS2/{name}' in readme, name
for link in ('https://www.linkedin.com/in/manpreet-singh-1018b3299/', 'mailto:manpreetsm2@gmail.com',
             'https://github.com/ManpreetS2/CareerPilot/blob/main/docs/showcase/video/careerpilot-demo.mp4',
             'https://devpost.com/software/careerpilot-vco4nf', 'https://manpreets2.github.io/StrikeCaller/',
             'https://manpreets2.github.io/System-Down-Simulator/'):
    assert link in readme, link
for pattern in (r'<script\b', r'\sstyle\s*=', r'data:image', r'<details'):
    assert not re.search(pattern, readme, re.I), pattern
# Technical content lives in selectable text, not only in images. Every project is a
# heading with its card's number plate and repository link, a one-line summary, three or
# four short "Core engineering" bullets, Stack and Status, then a links line that starts
# with the repository.
for phrase in ('available_at <= as_of', 'never submits', 'not investment advice', 'no model results published'):
    assert phrase in readme, phrase
BLOCK = re.compile(
    r'^### <img src="\./assets/arcade/ui/plate-0([1-7])\.webp" width="26" height="16" alt="0\1"> '
    r'\[[^\]]+\]\((https://github\.com/ManpreetS2/[^)]+)\)\n'
    r'([^\n#*-][^\n]+)\n\n'
    r'\*\*Core engineering\*\*\n((?:- [^\n]+\n)+)\n'
    r'\*\*Stack:\*\* [^\n]+<br>\n\*\*Status:\*\* [^\n]+\n\n'
    r'(\[Repository\]\(([^)]+)\)[^\n]*)$', re.M)
blocks = BLOCK.findall(readme)
assert [b[0] for b in blocks] == list('1234567'), [b[0] for b in blocks]
for n, repo, summary, items, links, repo_link in blocks:
    bullets = items.strip().split('\n')
    assert 3 <= len(bullets) <= 4, f'project 0{n}: {len(bullets)} bullets'
    assert all(len(x) <= 120 for x in bullets), f'project 0{n}: bullet longer than one line'
    assert len(summary) <= 110, f'project 0{n}: summary longer than one line'
    assert repo_link == repo, f'project 0{n}: links line must start with its repository'
    assert links.count('](') >= 3, f'project 0{n} needs repository plus at least two docs or demos'
# Bento rows: three paragraphs of two 404-pixel cards (808 px plus a space fits the 831-px column).
rows = [p for p in re.findall(r'<p align="center">(.*?)</p>', readme, re.S) if p.count('<picture>') == 2]
assert len(rows) == 3 and all(r.count('width="404"') == 2 for r in rows), 'paired rows'
assert max(int(v) for v in re.findall(r'width="(\d+)"', readme)) <= 810, 'image wider than the column'
for wide in ('equitytrace', 'loadout', 'footer'):
    assert re.search(rf'max-width: 600px\)" srcset="\./assets/arcade/(?:ui/)?{wide}-mobile', readme), wide


def frames(path):
    im = Image.open(path)
    out, total = [], 0
    for k in range(im.n_frames):
        im.seek(k)
        im.load()
        total += im.info['duration']
        out.append(im.convert('RGB'))
    return out, total


def seam(a, b):
    diff = ImageChops.difference(a, b).convert('L')
    return sum(1 for v in diff.getdata() if v > 40) / (a.width * a.height)


# --- Hero (unchanged) still satisfies its original checks.
heroes = sorted(f for f in (root / 'assets/living').glob('hero-*-*.webp') if not f.name.endswith('-static.webp'))
assert len(heroes) == 4, heroes
for f in heroes:
    fr, total = frames(f)
    assert len(fr) > 30 and ImageChops.difference(fr[0], fr[len(fr) // 2]).getbbox(), f
    assert seam(fr[0], fr[-1]) < 0.01, f'{f} loop seam'
    assert 11_000 <= total <= 13_000, f'{f} loop length {total} ms'

# --- Arcade cards and chrome: animated, distinct, seamless, sized, with matching stills.
CARDS = {'equitytrace': (810, 468), 'react': (404, 272), 'integrationlab': (404, 272),
         'careerpilot': (404, 272), 'pagepulse': (404, 272), 'strikecaller': (404, 272),
         'system-down': (404, 272)}
MOBILE = {'equitytrace-mobile': (404, 272)}
UI = {'ui/loadout-desktop': (810, 267), 'ui/loadout-mobile': (292, 252), 'ui/footer-desktop': (810, 216),
      'ui/footer-mobile': (292, 144)}
report = []
for name, size in {**CARDS, **MOBILE, **UI}.items():
    path = root / 'assets/arcade' / f'{name}.webp'
    fr, total = frames(path)
    assert fr[0].size == size, (name, fr[0].size)
    assert len(fr) >= 20, f'{name} has too few frames'
    # Motion must be visible, not a blinking LED: the changed area across the loop is substantial.
    union = None
    for f in fr[1:]:
        box = ImageChops.difference(fr[0], f).getbbox()
        if box:
            union = box if union is None else (min(union[0], box[0]), min(union[1], box[1]),
                                               max(union[2], box[2]), max(union[3], box[3]))
    area = 0 if union is None else (union[2] - union[0]) * (union[3] - union[1])
    assert area > 0.08 * size[0] * size[1], f'{name} motion area too small'
    # The last frame must flow into the first without a cut.
    jump = seam(fr[-1], fr[0])
    worst = max(seam(fr[k], fr[k + 1]) for k in range(len(fr) - 1))
    assert jump <= max(0.04, worst * 1.05), f'{name} loop seam {jump:.3f} (largest step {worst:.3f})'
    if name in CARDS or name in MOBILE:
        assert 6_000 <= total <= 8_500, f'{name} loop length {total} ms'
        assert path.stat().st_size < 260_000, f'{name} too large'
    still = Image.open(path.with_name(path.stem + '-static.webp'))
    assert still.size == size, f'{name} still size'
    report.append((name, path.stat().st_size, total))

desktop = ['assets/living/hero-desktop-dark.webp'] + [f'assets/arcade/{n}.webp' for n in CARDS] + [
    'assets/arcade/ui/loadout-desktop.webp', 'assets/arcade/ui/footer-desktop.webp', 'assets/arcade/ui/divider.webp'] + [
    f'assets/arcade/ui/plate-0{n}.webp' for n in range(1, 8)]
payload = sum((root / p).stat().st_size for p in desktop)
assert payload < 1_500_000, f'desktop payload {payload}'
print(f'PASS: hero preserved ({len(HERO_SHA256)} files + markup); {len(refs)} image references; '
      f'{len(pictures)} pictures with reduced-motion stills first; seven structured project blocks; '
      f'{len(report)} animated arcade assets seamless and within budget; desktop payload {payload:,} B')
for name, size, total in report:
    print(f'  {name:<20} {size:>9,} B  {total / 1000:.2f} s')
