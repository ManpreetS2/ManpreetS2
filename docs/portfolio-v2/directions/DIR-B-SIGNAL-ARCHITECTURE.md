# Direction B — Signal Architecture

**Status:** Design brief (docs only; do not edit `README.md` in this assignment)  
**Branch target:** `portfolio/v2-candidate` (`main` frozen)  
**Constraints:** [TOOL_DECISIONS.md](../TOOL_DECISIONS.md) · [CLAIMS_AUDIT.md](../CLAIMS_AUDIT.md) · WHOAMI intent locked · zero extra cost  
**Reference (ambition only):** [Mukund604](https://github.com/Mukund604) — structure and visual density, not copy, metrics, or assets  
**Distinct from:** Direction A (Studio Showcase / product-cinema) and Direction C (Editorial Monument / typographic minimalism)

---

## Thesis

Treat the profile README as an **inspectable engineering dossier**: bold mono-editorial frames, architecture diagrams as first-class bands (not link footnotes), and a recurring **proof contract** on every product—“what you can check” vs “what this page does not show.”

The visual language reads like a systems diagram you can scroll: numbered figures, signal-colored borders (cyan = live or release-backed, lavender = research, coral = integrations / ops), and dense hierarchy inside fixed 1000×(variable) SVG canvases. Screenshots sit **inside** framed “signal cells,” not floating between paragraphs.

Honesty is the aesthetic: no user counts, no fake velocity, no version glyphs baked into images ([CLAIMS_AUDIT.md](../CLAIMS_AUDIT.md)). Identity, role, contact, and release tags stay **real Markdown text** above the fold.

**Principles applied (review-only, not installed):**

| Source | Borrow |
|--------|--------|
| Taste | One idea per section; decoration must explain structure; reject generic gradient “AI slop” |
| Emil Kowalski | Motion only on strokes that imply data flow; `ease-out` on draw animations; resting CSS = final state; no gratuitous GIF/SMIL |
| UI UX Pro Max | Clear type scale (display → label → body mono); contrast ≥4.5:1 (7:1 on 11–12px labels) |
| Ponytail | Extend `scripts/generate_editorial_svgs.py`; no new build pipelines or badge widgets |

---

## Viewport composition (first screen)

**Desktop (~1280px) and light/dark** — reader sees, without scrolling:

1. **Signal header band** (`hero-signal.svg`): name as display mono, single-line role thesis, no version numbers in the image. Below the image (Markdown): **Manpreet Singh**, internship intent, education line, **verifiable proof** links (CareerPilot `v1.0.0` release only where tagged; StrikeCaller `v1.4.0`; PagePulse repo link without inventing a tag).
2. **Contact rail** (existing `link-*.svg` or slim `contact-strip.svg`): LinkedIn · Email · All repositories — duplicate as text links (already required).
3. **Top of WHOAMI frame** (`whoami` section SVGs): locked intent — full-stack builder, CareerPilot/AI/fintech span, internship + De Anza → SJSU — presentation reskinned to match signal frames (heavier rules, FIG. label).

**Mobile (390px, `max-width: 500px` sources):** stack header + proof line; collapse contact to one row of chips; WHOAMI body type +4px vs desktop file; **no table** in first viewport.

**Recruiter 10s test** ([TOOL_DECISIONS.md](../TOOL_DECISIONS.md) §3): name, role sought, availability, one verifiable proof — all readable in Markdown text, not only in `alt`.

---

## Section order (information architecture)

Signal Architecture **reorders for inspectability**, not for hiding live demos:

| # | Section label (SVG) | Content job |
|---|---------------------|-------------|
| 00 | `SIGNAL / INDEX` | Hero + contact (Markdown proof line immediately under hero) |
| 01 | `FIG. 01 — WHOAMI` | Locked WHOAMI copy (SVG + same text in `alt`; intent unchanged) |
| 02 | `FIG. 02 — SYSTEM MAP` | Elevated `system-map.svg` — index of flagship, products, integrations, quant, research spokes |
| 03 | `FIG. 03 — FLAGSHIP` | **CareerPilot** — architecture band + screenshot inside frame; engineering decision in Markdown |
| 04 | `FIG. 04 — LIVE SIGNALS` | **StrikeCaller** + **System Down** side-by-side framed cards; live URLs prominent |
| 05 | `FIG. 05 — EVIDENCE SYSTEMS` | **PagePulse**, **IntegrationLab**, **EquityTrace** — each a “signal cell” SVG + two-line proof contract in Markdown |
| 06 | `FIG. 06 — RESEARCH CHANNEL` | Minecraft / R.E.A.C.T. / Agent Mindmap table (caveats visible; not buried) |
| 07 | `FIG. 07 — TOOLKIT` | Languages + link to JavaBankingSystem |
| — | Footer contact | Repeat LinkedIn · Email · Repos |

**Featured products (truthful only):** CareerPilot (flagship), StrikeCaller (live), System Down (live), PagePulse, IntegrationLab, EquityTrace. Research stays separated so “inspectable proof” is not diluted by unverified demos.

**Per-project Markdown pattern (fixed):**

```markdown
**What you can check:** <one public artifact — release, test file, live URL, repo README claim with link>
**What this does not show:** <staged data, unreleased tag, no rankings, unverified demo — from CLAIMS_AUDIT>
```

---

## Typography and color tokens (SVG)

Hardcode in SVG files only (no `style=` on HTML). Reuse generator stacks from [generate_editorial_svgs.py](../../../scripts/generate_editorial_svgs.py).

### Font stacks

| Token | Value |
|-------|--------|
| `font.mono` | `ui-monospace,"SFMono-Regular","SF Mono",Menlo,Consolas,"Liberation Mono",monospace` |
| `font.sans` | `ui-sans-serif,"Segoe UI",Roboto,Helvetica,Arial,sans-serif` |

### Type scale (desktop 1000px canvas)

| Role | Family | Size | Tracking | Use |
|------|--------|------|----------|-----|
| `type.display` | mono | 28–32px | -0.5 | Hero surname / flagship name |
| `type.section` | mono | 11px | 3px | `FIG. 0N` / `SIGNAL` labels |
| `type.title` | mono | 20–22px | -0.5 | Project names in cells |
| `type.label` | mono | 11–12px | 2–3px | `LIVE` / `RELEASE` / `RESEARCH` |
| `type.body` | mono | 13–14px | 0 | Differentiators inside frames |
| `type.caption` | mono | 11–12px | 1.5 | Footer thread line on system map |

Mobile: +2–4px on `type.body` and `type.title`; section labels stay 11px but gain 1px stroke on frames for legibility.

### Color tokens

Extend existing `PALETTE` / `HERO_COLORS` — do not introduce new hues without contrast check.

**Light mode**

| Token | Hex | Role |
|-------|-----|------|
| `ink` | `#0F1729` | Primary text |
| `muted` | `#4E596E` | Secondary / FIG labels |
| `dim` | `#6E7890` | Tertiary |
| `rule` | `#B8C2D4` | Frames, connectors |
| `ghost` | `#C5CEE0` | Section numerals |
| `signal.live` | `#0B8F8A` | Live demos, flagship accent |
| `signal.release` | `#0B8F8A` | Release-backed (same hue; label distinguishes) |
| `signal.research` | `#5F4F8F` | AI / research spokes |
| `signal.ops` | `#B85040` | Integration / incident systems |
| `fill.node` | `#EEF2F8` | Map cells |
| `fill.soft` | `#E4EAF5` | Hub background |

**Dark mode**

| Token | Hex | Role |
|-------|-----|------|
| `ink` | `#E8EEF8` | Primary text |
| `muted` | `#8A96AB` | Secondary |
| `dim` | `#6A768C` | Tertiary |
| `rule` | `#3A4F6C` | Frames |
| `ghost` | `#2A3D5C` | Numerals |
| `signal.live` | `#3DDBD9` | Live / flagship |
| `signal.research` | `#B8A9E8` | Research |
| `signal.ops` | `#E08A7A` | Integrations / ops |
| `fill.node` | `#1A2A44` | Map cells |
| `fill.soft` | `#243652` | Hub |

**Motion:** stroke `draw` only on connectors; `prefers-reduced-motion: no-preference` gates animation; opacity never animates from 0 on content groups (GitHub full-page capture safety — already in generator).

---

## New and revised asset list

Generate via `python3 scripts/generate_editorial_svgs.py` after template additions. Each asset: **4 variants** (desktop light/dark, mobile light/dark) unless noted.

### New

| Asset path | Purpose |
|------------|---------|
| `assets/editorial/{light,dark}/hero-signal.svg` | Direction B hero — display name, role thesis, signal frame (no versions) |
| `assets/editorial/mobile/{light,dark}/hero-signal.svg` | 390px stacked hero |
| `assets/editorial/{light,dark}/s00-index.svg` | Section `00 — SIGNAL INDEX` header |
| `assets/editorial/{light,dark}/contact-strip.svg` | Optional compact contact chips (or retain `link-*.svg`) |
| `assets/editorial/{light,dark}/proof-rail.svg` | Decorative only — **must not** contain version numbers; optional omit if Markdown-only proof |
| `assets/editorial/{light,dark}/frame-live-split.svg` | Dual cell header for StrikeCaller + System Down |
| `assets/editorial/{light,dark}/cell-strikecaller.svg` | Motif + title band (screenshot stays Markdown `<img>`) |
| `assets/editorial/{light,dark}/cell-system-down.svg` | Same |
| `assets/editorial/{light,dark}/cell-pagepulse.svg` | Evidence systems row |
| `assets/editorial/{light,dark}/cell-integrationlab.svg` | Ops/coral accent |
| `assets/editorial/{light,dark}/cell-equitytrace.svg` | Quant accent |
| `assets/editorial/{light,dark}/arch-careerpilot-band.svg` | Cropped/adapted visual band pointing to external architecture SVG (link in Markdown) |
| Mobile mirrors under `assets/editorial/mobile/...` for all new cells + hero |

### Revised (restyle to Signal frames)

| Asset | Change |
|-------|--------|
| `s01.svg` / `whoami.svg` | Align to FIG. numbering, stronger double-rule frame |
| `system-map.svg` | Move earlier in README order; add `INDEX` subtitle; optional click-target legend (text in Markdown, not hotspots) |
| `s02.svg`, `flagship-meta.svg`, flagship frame pair | Architecture-first layout; cyan hub stroke |
| `s03.svg`, `projects_dir.svg` | Deprecate dense table-first layout in favor of cells + slim summary table |

### Reuse unchanged (link only)

- CareerPilot screenshot / demo / architecture URLs from public repo
- StrikeCaller, PagePulse, IntegrationLab, System Down remote screenshots (already audited)
- `flagship-detail-side.webp`

**Weight budget:** target &lt;+300 KB to `assets/`; compress new SVGs; no new animated GIFs.

---

## How this surpasses Mukund604 visually (without copying)

| Mukund604 pattern | Mukund risk | Signal Architecture response |
|-------------------|-------------|------------------------------|
| Full-bleed product cinema | Implied scale via user metrics | **Full-bleed frames with explicit proof contracts** — visual ambition without invented numbers |
| Architecture diagrams prominent | Papers / citations not portable here | **System map + per-flagship architecture band** using CareerPilot’s public diagram (linked, not pasted inline) |
| Long scroll of cohesive brand | Single-product narrative | **Multi-product signal grid** — shows breadth (fintech, live web, ops sim, quant) with consistent FIG. language |
| Dark, premium contrast | — | Match contrast discipline but with **mono editorial** and **labeled signal colors** (live vs research vs ops) — reads engineer-first, not influencer-first |
| Depth in sections | — | `<details>` for screens; **honesty lines** visible outside details so caveats are design, not disclaimers |

We exceed the reference on **intellectual honesty as layout**: Mukund’s page sells authority; this page sells **inspectability** — a rarer and more defensible premium for an internship-facing engineering profile.

---

## Sanitizer and rendering risks

From [TOOL_DECISIONS.md](../TOOL_DECISIONS.md) §1 — re-verify with `gh api markdown` before ship.

| Risk | Mitigation |
|------|------------|
| Inline `<svg>` stripped | All graphics as `<picture>` + `<img src="assets/...svg">` |
| `style=` / `class=` on HTML stripped | Styling only inside `.svg` files |
| SVG in `<img>`: no web fonts | Keep system mono/sans stacks only |
| Text in images not selectable | Name, role, contact, versions **in Markdown**; `alt` summarizes, does not replace |
| Animated opacity breaks offscreen SVG | Generator rule: resting `opacity:1`; animate strokes only |
| `picture` + `source` media queries | Keep `max-width: 500px` and `prefers-color-scheme: dark` pattern |
| Remote `raw.githubusercontent.com` images | Already audited 200; prefer repo-relative assets for frames |
| Tables cramped on mobile | Primary project story in **cell SVGs**; research table stays but below fold |
| Version in hero/proof SVG | **Forbidden** until release exists — Markdown only |
| Broken live URLs | System Down: `…/System-Down-Simulator/` (case-sensitive); StrikeCaller Pages OK per audit |
| LinkedIn 999 in automation | Keep link; do not claim “verified profile” |
| Total page weight | Cap new assets; lazy psychological load via `<details>` for screenshot galleries |

---

## Implementation notes (for lead agent)

1. Add generator functions: `hero_signal`, `signal_cell`, `frame_live_split`, `section_fig` (FIG. 0N labels).
2. Rewrite README IA on candidate only; do not touch `main`.
3. Run TOOL_DECISIONS §3 checklist + `gh api markdown` on a sample of new HTML.
4. Cross-check every “What you can check” line against [CLAIMS_AUDIT.md](../CLAIMS_AUDIT.md).

---

## COORD_CHECKPOINT

`assignmentId=GP-DIR-B-SIGNAL-ARCHITECTURE` `status=READY` `sha=d8d8f10` `dedupeKey=GP-DIR-B-SIGNAL-ARCHITECTURE:d8d8f10`  
**Brief path:** [docs/portfolio-v2/directions/DIR-B-SIGNAL-ARCHITECTURE.md](DIR-B-SIGNAL-ARCHITECTURE.md)  
**Scope:** docs only; `README.md` untouched.