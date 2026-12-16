# Living Engineering Archive assets

Run `python3 scripts/generate_living.py` from the repository root with Pillow and ImageMagick (`magick`) installed. The default fonts are macOS Arial; set `ARCHIVE_FONT` and `ARCHIVE_FONT_BOLD` to paths for equivalent TrueType fonts on other systems. The generation source is `hero-schematic-source.webp` and the preserved `assets/illustrations` images. Technology marks are from `assets/tech/icons` (see its license note); the SQL symbol is drawn by the generator. Animated GIFs use 24 frames at 140 ms, and static WebP fallbacks are supplied for reduced motion. Project animation is illustrative.

The hero is separately rendered with `python3 scripts/generate_doom_hero.py`, using the curated `doom-sprites` crops supplied for this revision and independently drawn robot layers. Run it after `generate_living.py` to retain the animated sprite hero.
