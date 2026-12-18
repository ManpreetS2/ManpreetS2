# Midnight Arcade assets

The seven project cards, the equipment inventory, the section divider and the closing scene share the Midnight Burnout hero's pixel grid and bitmap lettering. Run from the repository root (Pillow with WebP support; ImageMagick `magick` for the technology marks):

```bash
python3 scripts/generate_arcade_cards.py      # all seven cards, or name one: react
python3 scripts/generate_arcade_chrome.py     # inventory, closing scene, divider (or name one: loadout)
```

## Layout, grid and format

- **Bento.** GitHub's profile README column is 831 px wide at a 1280 px window and 293 px on a phone. EquityTrace runs full width at 810 px. The other six cards are paired at 404 px, so two sit side by side under the hero and wrap to one per row on narrow screens.
- **Native grid.** Every scene is animated on its own low grid and enlarged with nearest-neighbour sampling, so each source pixel is a crisp square block. EquityTrace keeps its 270 × 120 scene (3×). Each paired card crops a 202 × 108 window from its scene (2×). EquityTrace also has a paired-format `equitytrace-mobile` that phones receive through a `max-width: 600px` source.
- **Marquee and architecture rail.** Under each scene, a 12-pixel marquee carries the card number, the project name and stage pips. Below it, a rail draws the system's architecture in the 7-row display face: four nodes joined by chevrons. The lit node follows the animation, and a packet runs into each node as it lights. EquityTrace's rail adds a caption row (`AVAILABLE_AT`, `<= AS_OF`).
- **Shared toolkit.** `scripts/arcade_kit.py` holds:
  - the palette;
  - the bitmap faces (the hero's 7-row display face and 5-row compact face, completed to the full alphabet, digits and punctuation);
  - the CRT clean-and-redraw helper;
  - the marquee and the rail;
  - the WebP writer.

  Secondary lettering on screens uses `PHOS_MID` for contrast. `PHOS_DIM` is reserved for strokes. Rows of 5-pixel lettering sit on at least a 6-pixel pitch, so no two lines touch.
- **Rails.** The lit step is filled in the project colour with white lettering. Completed steps are silver. Upcoming steps use `RAIL_NEXT`, a lighter pewter at about 6.6:1 on the rail, so they stay readable without competing with the lit step.
- **Heading plates.** `ui/plate-01.webp` to `plate-07.webp` are the 13 × 8 marquee plates from the cards, in each project's colour, at the pair cards' 2× scale. The README puts each plate in front of its project heading, so text and artwork carry the same mark on desktop and when the pairs stack on mobile.
- **Colour identity.** Each project has its own environment and a matching theme in `arcade_kit.THEMES`:

  | Card | Environment | Theme |
  | --- | --- | --- |
  | 01 EquityTrace | Emerald phosphor in bronze casings | emerald screens, bronze as-of line |
  | 02 R.E.A.C.T. | Indigo night over icy regolith | icy telemetry, violet beacons and exhaust tail |
  | 03 IntegrationLab | Amber control room, copper cabling | amber map, copper case record |
  | 04 CareerPilot | Plum machinery, lavender glass | lavender screen, violet scanner light |
  | 05 PagePulse | Petrol-blue monitor wall | cyan glass and scans |
  | 06 StrikeCaller | Burnt-orange lamps over warm boards | orange call-outs, warm-lit fighter |
  | 07 System Down | Midnight-navy server room | navy normal running, crimson emergency light |

  The theme recolours every drawn element: CRT glass and phosphor, charts and data, scanner beams and particles, telemetry, the marquee's number plate and pips, and the rail's lit node. Lettering stays neutral white and silver for contrast. Signal red is reserved for failures and warnings: backtest losses, a fast descent, the simulated Stripe fault and its beacons, an unverified skill, PagePulse's alert and System Down's incident. Each palette reserves the exact theme and signal colours, so small marks never merge into a large area of similar hue. 128 further entries adapt to the artwork.
- **Lighting.** The supplied lander and fighter are graded toward their scenes without touching their drawing: an indigo night on the lander, and warm overhead lamps that fall more on the fighter's head and shoulders than on the feet. System Down's artwork has crimson emergency light baked in. That artwork is the alarm state. Normal running is derived from it by removing the red cast and turning the ceiling fittings into cool lamps. Each frame mixes the two by the incident's light level:
  - dark navy while running;
  - a stutter to full crimson when cooling fails, then pulsing through SEV1;
  - held lower while the operator diagnoses;
  - fading out as the fan restarts.

  Its reduced-motion still shows the recovered room, not a permanently failed one.
- **Loops.** Ticks are 80 ms. Cards loop in 8.0 s (StrikeCaller 7.2 s), the inventory in 8.4 s and the closing scene in 12.0 s. Every rotation, belt shift, particle and rail change is chosen so the last frame leads back into the first without a cut.
- **Format.** Lossless animated WebP with one adaptive palette per asset and repeated frames merged. Each asset has a `-static.webp` still for reduced-motion viewers.

## What each card shows

| Card | Motion | Rail |
| --- | --- | --- |
| 01 EquityTrace | A filing feed scrolls and the tape reels turn. A bronze as-of line sweeps the emerald chart and reveals each fact only once its availability time has passed. Facts whose period has ended but that are not yet public stay hollow. Factor bars grow. The ranking monitor drains its old order and prints the new one top-down, so letters never cross. Then a backtest curve draws gains in pale green and losses in red. | SEC › DUCKDB › AS-OF › BACKTEST |
| 02 R.E.A.C.T. | The lander descends under main-engine thrust, tilts, and fires side thrusters against the tilt. It lands on the pad, kicking up dust and lighting the pad beacons, and the flight is logged. The flight is then rewound as a replay. | LLM › SIM › SQLITE › REPLAY |
| 03 IntegrationLab | Packets flow between GitHub, Stripe, the API, the database and the SDK. A Failure Lab run breaks the Stripe link and the beacons flash. A diagnostic scan shades each node as it passes (the failed one red), and brackets capture the failed link. A case record prints along the bottom row, then a refresh sweep restores the live map. | STRIPE › VERIFY › DB › CASE |
| 04 CareerPilot | Résumés and a folder leave the feeder on the moving belt. Each passes behind the scanner upright and through its violet beam, then drops off at the trays. The monitor lists evidence, fills a fit bar and asks for human approval. | RESUME › MATCH › FIT › YOU |
| 05 PagePulse | The monitors are scanned in turn. A cosmetic change and an off-intent change are tagged and ignored. The focal screen compares the baseline with the current page, boxes a meaningful change, and raises an alert. | FETCH › FACTS › DIFF › ALERT |
| 06 StrikeCaller | The coach calls jab, cross and kick. The fighter shuffles into range, and each strike reaches the bag, which swings on its chain with damped motion and settles. The fighter then steps back to guard. | COMBO › RULES › PACE › VOICE |
| 07 System Down | Both cooling fans spin behind fixed grilles. One slows and stops, the room's crimson emergency lights stutter on and the console raises SEV1. Logs and metrics are checked under the warning light. After failover the fan spins back up and the room returns to navy. | EVENT › REDUCER › STATE |

Every number, chart, label and timer on these screens is a staged illustration. None of it is a product screenshot or a measured result.

## Inventory and closing scene

- **Inventory.** Fifteen technologies are grouped by the role they play: language, services, data, interface and delivery. The frame, lettering and cursor are on the 3× grid (2× on mobile). The marks themselves are rasterised from the Simple Icons SVGs at display resolution, so they stay recognisable. Unselected marks are drawn in silver. When the cursor selects one, it lights in its brand colour (very dark brand colours are lifted for contrast). The panel then shows its name, what it does in these projects, the numbered plates of the projects that use it and their names. The plates match the card numbers and light in each card's signature colour. The reduced-motion still shows React fully selected, with all five of its plates (03–07) lit. Each "used in" entry was checked against the repositories' dependency files, Dockerfiles and workflow folders.
- **Closing scene.** This reuses the hero's `burnout/car.webp` and `burnout/garage.webp` on a 270 × 72 grid (146 × 72 on mobile):
  1. The parked BMW starts and drives off to the far end of the garage, its tail-lights reflecting on the floor.
  2. The bays go dark, nearest first.
  3. A shutter rolls down and is stamped `SEE YOU AT THE NEXT BUILD`, then `PROGRESS SAVED · CONTINUE ON GITHUB` in a lighter arcade red (about 7:1 on its dark pad) inside a dark-red frame.
  4. The shutter then rolls back up on the parked car the loop starts from.

## Sources and provenance

`src/` holds reduced working copies of the twelve owner-supplied images in `Midnight_Arcade_Color_Assets.zip`. These are the seven colour environments, the colour document, bag and fan sprites, and the original lander and fighter sheets.
- **Backgrounds** are box-reduced to 960 px wide and stored as lossless WebP, so the only loss before a card is the reduction to its native grid.
- **Sprites** are cut from their sheets and their alpha hardened to one bit. Isolated specks left in the transparent area are then removed as connected components (a plain alpha threshold misses some), and each sprite is box-reduced and stored losslessly.

The colour backgrounds register exactly on the earlier compositions, and the cleaned sprites keep the same alpha bounds, so every screen mask, path, pivot and grille coordinate carries over unchanged. `src/PROVENANCE.json` records, for each original:
- file name and SHA-256 digest;
- dimensions, sprite cell and scale;
- the number of stray pixels removed.

To rebuild `src/` from the originals (the `assets/` folder of the ZIP), run:

```bash
ARCADE_ORIGINALS=/path/to/assets python3 scripts/prepare_arcade_sources.py
```

All other screen content is drawn programmatically: screen interiors, particles, flames, beams, rotors, rails, the scan overlay and the telemetry. Before anything is redrawn, the baked charts are wiped from each CRT, keeping its glass shading. Technology marks come from `assets/tech/icons` (Simple Icons, CC0; see that folder's README).
