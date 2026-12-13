# Quiet Sovereign Archive — rendered GitHub QA

Captured from GitHub's rendered Markdown page (not the local HTML preview) on the
`redesign/quiet-sovereign-archive` branch at README commit
`8709c7ca89403573649552bc01f3930497799122`. Screenshots include GitHub's own
repository chrome and the rendered profile README.

## Rendered screenshots

| GitHub appearance | Desktop, 1280×900 CSS px | Mobile, 375×812 CSS px |
| --- | --- | --- |
| Dark | ![GitHub rendered profile in dark mode at desktop width](github-desktop-dark.webp) | ![GitHub rendered profile in dark mode at mobile width](github-mobile-dark.webp) |
| Light | ![GitHub rendered profile in light mode at desktop width](github-desktop-light.webp) | ![GitHub rendered profile in light mode at mobile width](github-mobile-light.webp) |

The image files are compressed WebP screenshots, not archive masters. The full
resolution source screenshots remain in the local browser-artifact cache.

## Actual GitHub mobile table check

At a 375×812 CSS-pixel preview viewport, GitHub's page content uses a 360 px
document width. The README projects table measured 294 px wide (294 px scroll
width, no horizontal overflow). Each image cell was 123.05 px, the adjacent
description cell 169.95 px, and each WebP plate rendered at 96.05×54 px.
The seven 640×360 WebP plates all loaded. GitHub's max-width behavior shrinks
the fixed-width image cells rather than forcing page-level horizontal scrolling.
The selected responsive source was the mobile light hero/telemetry/tech strip.

## Links and asset checks

The rendered README contains the exact restored destinations for LinkedIn,
email, CareerPilot's demo video, StrikeCaller's live demo and System Down
Simulator's live demo. The seven project links and seven plate images were also
present in the actual rendered page.

The repository validator passes:
`python3 scripts/verify_archive_readme.py`. It checks local assets, seven
WebP plate limits, restored links, responsive dark/light/mobile/reduced-motion
sources, infinite animation declarations and static fallbacks without network
requests.

## Motion and scope

The archive's animated desktop SVGs were inspected in local Chrome preview with
two screenshots 169 seconds apart; the masthead gear and telemetry trace visibly
changed. The SVG animation rules are infinite, and reduced-motion source
variants are static. GitHub's own OS-level reduced-motion preference was not
available through the browser preview control, so the reduced-motion check is
asset/source validation plus the local preview's static-mode check, not an iOS
or physical-device test.

No profile avatar or default-branch content was changed. Full-resolution masters
are preserved locally outside this repository; only optimized WebP cutaway
plates and compressed QA screenshots are committed.
