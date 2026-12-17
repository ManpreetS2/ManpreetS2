# Midnight Arcade assets

The seven project cards, the technical loadout, the section divider and the footer share the Midnight Burnout hero's pixel grid and bitmap lettering. Run from the repository root (Pillow with WebP support; ImageMagick `magick` for the loadout marks):

```bash
python3 scripts/generate_arcade_cards.py      # all seven cards, or name one: react
python3 scripts/generate_arcade_chrome.py     # loadout, divider, footer
```

## Grid, timing and format

- **Native grid.** Flagship cards are composed at 270 × 132 and enlarged 3× to 810 × 396, the width at which GitHub shows them, so every source pixel is a crisp 3 × 3 block. Application cards are 240 × 120, enlarged 2× to 480 × 240. Each frame includes a 12-pixel marquee carrying the card number, the project name and the stage that the animation is currently showing.
- **Shared toolkit.** `scripts/arcade_kit.py` holds the palette, the bitmap faces (the hero's 7-row display face and 5-row compact face, completed to the full alphabet, digits and punctuation), the CRT clean-and-redraw helper, the marquee, and the WebP writer.
- **Loops.** Ticks are 80 ms. Cards loop in 8.0 s (StrikeCaller 7.2 s). Every rotation, belt shift and particle is chosen so that the last frame leads back into the first without a cut.
- **Format.** Lossless animated WebP with one adaptive palette per card and repeated frames merged. Each card has a `-static.webp` still for reduced-motion viewers.

## What each card shows

| Card | Motion |
| --- | --- |
| EquityTrace | A filing feed scrolls and the tape reels turn. A red as-of line sweeps the chart and reveals each fact only once its availability time has passed; facts whose period has ended but are not yet public stay hollow. Factor bars grow, the ranking reorders, and a backtest curve draws gains in silver and losses in red. |
| R.E.A.C.T. | The lander descends under main-engine thrust, tilts, and fires side thrusters against the tilt. It lands with its legs on the pad, kicking up dust and lighting the pad beacons. The flight is then rewound as a replay. |
| IntegrationLab | Packets flow between GitHub, Stripe, the API, the database and the SDK. A Failure Lab run breaks the Stripe link and the beacons flash. A diagnostic scan marks each node, and brackets capture the failed link as evidence that is filed to a case. A refresh sweep restores the live map. |
| CareerPilot | Résumés and a folder leave the feeder on the moving belt. Each passes behind the scanner upright and through the beam, then drops off at the trays. The monitor lists evidence, fills a fit bar and asks for human approval. |
| PagePulse | The monitors are scanned in turn. A cosmetic change and an off-intent change are tagged and ignored. The focal screen compares the baseline with the current page, boxes a meaningful change, and raises an alert. |
| StrikeCaller | The coach calls jab, cross and kick. The fighter shuffles into range, and each strike reaches the bag, which swings on its chain with damped motion and settles. The fighter then steps back to guard. |
| System Down | Both cooling fans spin behind fixed grilles. One slows and stops, the console raises SEV1, and logs and metrics are checked. After failover the fan spins back up. |

Every number, chart, label and timer on these screens is a staged illustration. None of it is a product screenshot or a measured result.

## Sources and provenance

`src/` holds reduced working copies of the twelve owner-supplied images: backgrounds at 960 px wide, and sprites trimmed to a box-filtered size with a hardened one-bit alpha. `src/PROVENANCE.json` records each original's file name, SHA-256 digest, dimensions, sprite cell and scale. To rebuild `src/` from the originals (the `assets/` folder of `Midnight_Arcade_Opus_Master.zip`), run:

```bash
ARCADE_ORIGINALS=/path/to/assets python3 scripts/prepare_arcade_sources.py
```

All other screen content is drawn programmatically: screen interiors, particles, flames, beams, rotors, the scan overlay and the telemetry. Before anything is redrawn, the baked charts are wiped from each CRT, keeping its glass shading. Technology marks come from `assets/tech/icons` (Simple Icons, CC0; see that folder's README).
