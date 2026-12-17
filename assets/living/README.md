# Living Engineering Archive assets

Run `python3 scripts/generate_living.py` from the repository root with Pillow and ImageMagick (`magick`) installed to render the project cards and the technology panel. The default fonts are macOS Arial; set `ARCHIVE_FONT` and `ARCHIVE_FONT_BOLD` to paths for equivalent TrueType fonts on other systems. The sources are the preserved `assets/illustrations` images. Technology marks are from `assets/tech/icons` (see its license note); the SQL symbol is drawn by the generator. Animated GIFs use 24 frames at 140 ms, and static WebP fallbacks are supplied for reduced motion. Project animation is illustrative.

## Hero: Midnight Burnout

`python3 scripts/generate_burnout_hero.py` renders the hero from the owner-supplied car, garage and smoke artwork in `burnout/`. It needs only Pillow with WebP support.

- **Pixel grid.** Every frame is composed at 320 × 106 (desktop) or 180 × 120 (mobile). It is then enlarged 3× or 2× with nearest-neighbour sampling, so the car, smoke and lettering share one grid. A single 128-colour palette is used per variant.
- **Loop.** 150 ticks at 80 ms make a 12.0 second loop: ignition close-up, launch, smoke takeover, identity reveal, then a left-to-right dispersal back to the opening close-up. The first and last frames are the same idle close-up.
- **Lettering.** The name and discipline line use original bitmap faces defined in the script; no font file is required.
- **Format.** The animations are lossless animated WebP (about 0.4–0.6 MB each, against about 2.6 MB for an equivalent GIF). Each `-static.webp` still shows the name and discipline line for reduced-motion viewers.
- **Sources.** `burnout/` holds the cleaned sources. To rebuild them from the original supplied files, set `BURNOUT_CAR`, `BURNOUT_GARAGE` and `BURNOUT_SMOKE` and run `python3 scripts/prepare_burnout_sources.py`. That script hardens the faint semi-transparent specks out of the car and smoke sheets and splits the smoke sheet into its 12 cells.
