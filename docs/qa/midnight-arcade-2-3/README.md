# Midnight Arcade 2.3: rendered GitHub QA

These captures come from GitHub's rendered Markdown, the blob view of `README.md` on `design/midnight-arcade-2` at commit `37d02b33869a5507a7e21c464a976d38b5fcdda9`, not from a local preview. The screenshots include GitHub's own page chrome. These files are review evidence; the profile does not load any of them.

## Recording

[`github-profile-recording-1280-dark.mp4`](github-profile-recording-1280-dark.mp4) is an 83 s H.264 screen recording at 1280×800 in dark mode. It scrolls through the whole page: the hero, the flagship, the three pairs with their Markdown blocks, the loadout and the closing scene.

Frames from the recording at 2, 10, 22, 36, 50, 64, 72 and 80 s:

![Eight frames from the GitHub recording](recording-frames.webp)

## Contact sheet

This lossless sheet uses the bento layout and shows one representative frame from each of the seven coloured cards.

![The seven coloured project cards](contact-sheet-seven-cards.webp)

## Screenshots

These are compressed WebP versions of the browser screenshots.

| Appearance | Desktop, 1280×900 CSS px | Mobile, 390×844 CSS px |
| --- | --- | --- |
| Dark | ![Flagship and bullets](github-desktop-dark-flagship.webp) ![StrikeCaller and System Down pair](github-desktop-dark-pairs.webp) | ![Mobile loadout](github-mobile-dark-loadout.webp) |
| Light | ![R.E.A.C.T. and IntegrationLab pair](github-desktop-light-pairs.webp) | ![Mobile flagship and bullets](github-mobile-light.webp) |

## Checks

- **1280 px, dark and light.** All 12 images load. The pairs sit at x 387 and x 795, each 404 px wide, aligned with the hero. Each of the seven project blocks renders as a list of five items. The light variant of the hero is selected in light mode.
- **390 px, dark and light.** `hero-mobile-*`, `equitytrace-mobile`, `loadout-mobile` and `footer-mobile` are selected. The article is 309 px wide and the scroll width is 375 px, so nothing overflows.
- **Reduced motion.** Tested in headless Chrome over CDP with `Emulation.setEmulatedMedia`.
  - With `reduce` at 1280 dark and at 390 light, all 12 images resolve to `-static.webp` stills. The System Down still shows the recovered room and the loadout still shows plates 03–07.
  - With `no-preference`, the animated files load.
  - No images were broken in any of the runs.
