# Midnight Arcade final polish: rendered GitHub QA

These captures come from GitHub's rendered Markdown, the blob view of `README.md` on `design/midnight-arcade-2` at commit `ca24eda0fa1f0a64cfa515a482afc5d6f41489d1`, not from a local preview. The screenshots include GitHub's own page chrome. These files are review evidence; the profile does not load any of them.

## What changed

The visual direction stayed the same. This pass changed the text and fixed a few small defects.

- **Project text.** Each project block now has this shape:
  - a `###` heading carrying the card's numbered plate, with the plate and name linking to the repository as one link;
  - a one-line summary;
  - **Core engineering**, as 3–4 bullets with one idea each;
  - **Stack** and **Status** lines;
  - `Repository · Architecture · …` links.
- **Intro.** One plain sentence about focus and one about the kind of tools built, followed by the De Anza → SJSU line.
- **Technology.** Six bold-labelled categories, with engineering methods on their own line. Every item was checked against the project repositories.
- **Defects fixed.**
  - EquityTrace rank monitor:
    - rows now sit on a 6 px pitch;
    - the old order drains before the new order prints top-down, so letters never cross.
  - CareerPilot `APPROVE?` no longer touches `REACT`.
  - System Down dashboard rows are evenly spaced, and `FAILOVER` sits clear of the bar above it.
  - StrikeCaller speech arcs no longer cross the panel outline.
  - PagePulse glass no longer shows mauve patches.
  - The footer save line is lighter arcade red, about 7:1 contrast, in a dark-red frame.
  - Upcoming rail steps go from 4.7:1 to 6.6:1 contrast; the active step still leads.

## Text before and after

Left: 51abaec. Right: ca24eda, the R.E.A.C.T. and IntegrationLab blocks as GitHub renders them.

![Project text before and after](text-before-after.webp)

## Defects before and after

These are enlarged crops from the same moment in each loop, old asset beside new.

![Defect crops before and after](defects-before-after.webp)

## Recording

[`github-profile-recording.mp4`](github-profile-recording.mp4) is a 96 s H.264 screen recording at 1280×800 in dark mode. It scrolls through the whole page:

- the hero;
- the flagship and its block;
- all three pairs and their blocks;
- the loadout and the technology list;
- the closing scene.

![Frames from the GitHub recording](recording-frames.webp)

## Contact sheet

This lossless sheet uses the bento layout and shows one representative frame from each of the seven cards.

![The seven project cards](contact-sheet-seven-cards.webp)

## Screenshots

| Appearance | Desktop, 1280×800 CSS px | Mobile, 390×844 CSS px |
| --- | --- | --- |
| Dark | ![Flagship and its block](github-desktop-dark-flagship.webp) ![A pair and its blocks](github-desktop-dark-pair.webp) | ![Mobile flagship and block](github-mobile-dark.webp) |
| Light | ![Loadout and technology list](github-desktop-light-loadout.webp) | ![Mobile, light](github-mobile-light.webp) |

## Why the text is not in two columns

GitHub strips CSS. The two remaining ways to put two text blocks side by side both fail:

- Tables get borders and zebra rows and squeeze each block to half width.
- Floated images leave the text cramped beside them.

Neither holds up on a phone. Instead:

- the pairs keep the bento artwork;
- the two blocks follow in reading order;
- each heading carries the same coloured `0N` plate the card shows in its HUD, so the card and its text match at a glance on any width.

## Checks

- **1280 px, dark and light.**
  - 19 images load: 12 artwork images and 7 plates.
  - No images are broken, and the scroll width is 1265 px.
  - Each heading is 20 px tall, with its 16 px plate vertically centred.
  - The seven blocks each render four bullets.
  - The light hero is selected in light mode.
- **390 px, dark and light.**
  - The mobile variants are selected.
  - The article is 309 px wide and the scroll width is 375 px, so nothing overflows.
  - Each heading is a single link to its repository.
- **Reduced motion.** Tested in headless Chrome over CDP:
  - with `reduce` at 1280 dark and at 390 light, all 12 artwork images resolve to `-static.webp`;
  - with `no-preference`, the animated files load;
  - no images were broken in any run.
- **Links.**
  - 29 of 31 README links return 200 or 206.
  - Devpost returns 403 and LinkedIn returns 999. Both block automated requests and are unchanged from `main`.
  - The section anchors used exist in the target READMEs.
- **Scripts.** `python3 scripts/verify_living.py` and `python3 scripts/verify_archive_readme.py` both pass.
  - The desktop payload is 1,477,748 B, under the 1.5 MB target.
  - All 12 animated assets loop seamlessly.
  - Two full generator runs gave identical hashes.
- **Locked pieces.**
  - The hero markup line and the 24 hero files match `main` byte for byte.
  - The loadout and divider assets are byte-identical to the reviewed 2.3 revision (51abaec).
