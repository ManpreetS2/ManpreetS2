# Portfolio 2.0 — Tool decisions and README rendering constraints

**Date:** 2026-12-11. **Scope:** this repo only (the public profile README). Engineering decisions for other private apps are recorded in those repos; a decision here does not carry over.
**Policy:** zero extra cost; nothing installed or run for this review. License, last-commit and description facts are from each project's public GitHub metadata and README read on 2026-12-11 (`gh api repos/<owner>/<repo>`). The authors' benchmark and savings claims are theirs and unverified. Prefer principles over installs; no third-party skill, hook or CLI is added to any agent config without owner approval.

## 1. What GitHub actually renders (measured, not assumed)

Test: a fixed Markdown/HTML sample was rendered through GitHub's own endpoint,
`gh api markdown -f mode=gfm -f context=ManpreetS2/ManpreetS2 -f "text=<sample>"`, on 2026-12-11. It uses the same sanitizer family as the profile page; image proxying (`camo`) and `themed-picture` wrapping are visible in the output. Re-run it before relying on any construct not listed here.

| Construct | Result | Design consequence |
|---|---|---|
| `<script>`, `<style>`, `<iframe>` | **Escaped and shown as visible text** | No JavaScript, no embedded CSS, no embeds. A stray tag would print literally |
| `style=`, `class=`, `onclick=` attributes | **Stripped** (`id` kept, prefixed `user-content-`) | All styling must live inside image files, not in the README |
| `javascript:` links | Link removed | n/a |
| `target="_blank"` | Removed (links open in same tab) | Do not rely on new-tab behavior |
| Inline `<svg>` | **Removed entirely** | SVG only as a file via `<img>` or `<picture>` |
| `<video>`, `<form>`, `<input>`, `<button>` | Removed / text only | No inline video player: use a linked image, a GIF, or a link to the release asset |
| `<picture>` with `<source media="(prefers-color-scheme: dark)">` and `media="(max-width: …)"` | **Kept** (wrapped as `themed-picture`) | Dark/light and mobile image variants work and are already used by this README |
| `<img>` | Kept; wrapped in a link to the image; width/height kept; remote images go through `camo` | Provide `alt` text; remote hosts must stay reachable |
| Animated GIF | Kept (`data-animated-image`) | Allowed, but heavy and not pausable: use sparingly (reduced-motion users cannot opt out) |
| `<details>/<summary>`, `<table>` (with `align`, `width`), `<kbd>`, `<sub>`, `<sup>`, `<mark>`, `<ins>`, `<div align>` | Kept | Usable for structure and progressive disclosure |
| `<font>` | Tag dropped, text kept | Do not use for color |

Known properties of SVG files loaded through `<img>` (browser behavior, not shown by the API sample; confirm on a preview before relying on a new effect): scripts do not execute, external resources and web fonts do not load, so text must use system font stacks (this repo already does: `ui-monospace, …`). SMIL / CSS animation inside the SVG file can run. Text inside an image is not selectable and is read only through `alt`, so **identity, role, versions and contact stay as real Markdown text** (as `DESIGN_PROPOSALS.md` already requires).

Implications: "React components", custom JS, scroll effects, hover states and live widgets are impossible in the README. Visual quality has to come from typography, spacing, composition and well-made static or lightly animated SVG/WebP assets, with real text for everything that matters.

## 2. Decisions

| Candidate | Decision | License / ref | Permissions if installed | Measurable use for the README | Review / rollback |
|---|---|---|---|---|---|
| **Taste Skill** | **Review only: use as an art-direction checklist** | MIT · `952435f` | Skill (+ optional desktop app) | It targets full marketing websites (HTML/CSS/JS), which GitHub cannot render. Borrow only direction: one clear idea per section, restraint, real content over decoration, no generic gradient/"slop" look. Judged by recruiter scan test below, not by taste claims | Not installed. Bounded to a one-page note per design option |
| **Emil Kowalski skills** | **Select principles** | MIT · `8191efe` | `npx skills add` / plugin writes agent config | Relevant rules: motion only where it explains something, `ease-out` for entrances, respect reduced motion (so no gratuitous GIF/SMIL), `break-ui` (long names, empty lists) applied to hero/flagship layouts at 390 px, mobile-first checks. Skip JS-gesture/animation-library skills (not renderable) | Applied by hand against the checklist in §3; no install |
| **UI UX Pro Max** | **Consider as one-off layout/typography reference** | MIT · `95b29e8` | CLI writes into the project | Hierarchy, type scale, contrast pairs. Overlaps the existing editorial SVG system; use at most to sanity-check type sizes and contrast ratios | Not installed; contrast verified directly (§3) |
| **Impeccable** | **Skipped for this repo (owner-approved pilot, no value found)** | Apache-2.0 · `bc91dce` | Detector is a platform binary the CLI downloads (sha256-checked); `install` adds a design hook and live mode edits source — both stay off | Source inspected read-only in an isolated clone: the detector only scans `.html .htm .css .scss .sass .less .jsx .tsx .js .ts .mjs .cjs .vue .svelte .astro .blade.php`. This repository is Markdown + SVG, so a scan would cover zero files. Nothing was installed or executed; the clone was deleted. Revisit only if the candidate gains HTML/CSS | None |
| **Ponytail** | **Select principles** | MIT · `14f133a` | Skill alters agent replies; no install needed | Anti-overengineering rules for this repo: no build pipeline beyond the existing `scripts/generate_editorial_svgs.py`; reuse the existing section SVGs; do not add sections, badges, stat widgets or generators that are not needed. Never cut accessibility (alt text, real text) or claim honesty | Principles only |
| **Recordly** | **Future product demos only** | AGPL-3.0 · `da792f3` | Desktop screen/mic capture app | For a later CareerPilot/StrikeCaller walkthrough once real media is wanted (Option C is blocked on owner-produced media). Use it as an application only; never vendor its code here (AGPL). Record synthetic or public data only; output hosted via a GitHub release asset or linked image, not an inline video | Owner decision: installation deferred until product demo recordings are actually needed; ask for approval before any screen or microphone access. Not installed |
| Spec Kit / Superpowers / Trail of Bits | **Not needed here** | MIT / MIT / CC-BY-SA-4.0 | n/a | A README has no tests or security surface beyond link/asset checks, which `ASSET_AUDIT.md` and `CLAIMS_AUDIT.md` already cover | none |

## 3. Measurable checks used instead of "taste"

Run these on every candidate change; they are the reason a tool would be justified:

1. **Renders on GitHub:** every HTML construct in the diff appears in the §1 table as kept. No `<script>`, `<style>`, inline `<svg>`, `<video>`, `style=`/`class=`.
2. **Recruiter 10-second scan:** name, role sought, availability, and one verifiable proof are visible in the first screen on a 390 px phone and on desktop, in light and dark.
3. **Real text:** identity, versions, contact and links exist as Markdown text, not only inside images (`DESIGN_PROPOSALS.md`).
4. **Accessibility:** every image has meaningful `alt`; text contrast in each SVG at least 4.5:1 (7:1 preferred for small mono text) in both light and dark variants; no animation that cannot be avoided, so any motion in SVG respects `prefers-reduced-motion` or is omitted.
5. **Claims honesty:** every number and version traces to `CLAIMS_AUDIT.md`; no invented metrics.
6. **Weight:** total `assets/` stays small enough for fast mobile load (currently 1.4 MB); new media is compressed and has a dark/light/mobile variant only where the layout differs.
7. **Links and assets resolve** (`ASSET_AUDIT.md` procedure).

## 4. What this does not do

No design change, no asset change and no claim change is made by this document. `main` stays frozen; any visual work still goes through `portfolio/v2-candidate` and a draft PR for owner review.
