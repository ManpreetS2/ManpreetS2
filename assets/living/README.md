# Living Engineering Archive assets

Run `python3 scripts/generate_living.py` from the repository root with Pillow and ImageMagick (`magick`) installed. The default fonts are macOS Arial; set `ARCHIVE_FONT` and `ARCHIVE_FONT_BOLD` to paths for equivalent TrueType fonts on other systems. The generation source is `hero-schematic-source.webp` and the preserved `assets/illustrations` images. Technology marks are from `assets/tech/icons` (see its license note); the SQL symbol is drawn by the generator. Animated GIFs use 24 frames at 140 ms, and static WebP fallbacks are supplied for reduced motion. Project animation is illustrative.

The cinematic hero is rendered with `python3 scripts/generate_cinematic_hero.py`, using the curated owner-supplied `cinematic-sprites` crops. Run it after `generate_living.py`. To reproduce the crops from the supplied sheet, set `SPRITE_SHEET` to its path. Hero loops are 90 frames at 170 ms (15.30 seconds); the name remains stationary and the hover returns to its starting pose. The larger 2 MB per-hero budget accommodates the longer animation.

The current garage hero uses the owner-supplied garage, car angles and smoke frames prepared in `drift/`. Run `python3 scripts/generate_drift_hero.py` after the portfolio generator. Pillow composites the sprites and exports the GIFs and reduced-motion stills.
