# Direction A — Studio Showcase

**Status:** Design brief only (no README implementation in this pass).  
**Base branch:** `portfolio/v2-candidate` (`main` frozen).  
**Constraints:** [TOOL_DECISIONS.md](../TOOL_DECISIONS.md), [CLAIMS_AUDIT.md](../CLAIMS_AUDIT.md), locked WHOAMI intent.  
**Reference (structure/appeal only — no copied claims or assets):** https://github.com/Mukund604  
**Principles applied (not installed):** Taste Skill (restraint, one idea per beat), Emil Kowalski (motion explains, `ease-out`, reduced motion, `break-ui` at 390px), UI UX Pro Max (hierarchy and contrast sanity checks).

---

## 1. Visual thesis (one sentence)

Treat the profile README as a **premium product studio’s release page compressed into GitHub’s static canvas**: widescreen “feature presentation” frames, a flagship film-still moment for CareerPilot, and side-by-side “now playing” tiles for the two browser demos—always with identity, proof links, and caveats in selectable Markdown, never inside images.

---

## 2. First-viewport composition (390px + desktop)

Design goal: pass **recruiter 10-second scan** in light and dark at **390px** and at **≥1000px** ([TOOL_DECISIONS.md](../TOOL_DECISIONS.md) §3).

### Mobile (390px, portrait)

| Stack (top → bottom) | What the reader sees |
| --- | --- |
| **A. Title card** | Full-width SVG (`hero-title-card`, mobile crop ~390×320). Monospace name at ~34–38px equivalent, role line, single cyan accent rule. **No version numbers in the image.** |
| **B. Real text band** (Markdown, not image) | **Manpreet Singh** · role cluster · internship availability · De Anza → SJSU / Spring 2027. **Verifiable proof row:** CareerPilot [v1.0.0 release](https://github.com/ManpreetS2/CareerPilot/releases/tag/v1.0.0) · StrikeCaller [live demo](https://manpreets2.github.io/StrikeCaller/) · PagePulse [repository](https://github.com/ManpreetS2/PagePulse). Text links for LinkedIn · Email · Repositories (keep or simplify icon row). |
| **C. WHOAMI entry** | Locked **01 — WHOAMI** header (`s01.svg`, unchanged geometry/colors per lock). First lines of WHOAMI body visible before fold via compact studio matte (`whoami-studio.svg` mobile variant) or existing `whoami.svg` if matte adds height without gain. |
| **D. Flagship hook** | One Markdown sentence on CareerPilot + **full-bleed screenshot** (existing CareerPilot discover webp) inside a **letterbox frame SVG** (thin matte + corner ticks only in the frame file). Architecture link as text, not in frame. |

**Mobile break-ui rules:** no dual-column demos above the fold; live-demo duo stacks vertically with **StrikeCaller first** (strongest interactive proof), System Down second; table columns wrap or move to `<details>` per project.

### Desktop (≥1000px)

| Region | Composition |
| --- | --- |
| **Hero row** | Title card SVG (`viewBox` 1000×400, same editorial mono rhythm as today’s hero). Markdown text band centered beneath (same content as mobile). Optional: three **text-only** proof chips in Markdown (not SVG) aligned center. |
| **WHOAMI** | Full-width locked `s01` + `whoami` (presentation may gain subtle letterbox rails in `whoami-studio.svg` desktop variants; **copy and intent unchanged**). |
| **Above the fold (with WHOAMI)** | **CareerPilot** one-liner + primary screenshot in letterbox frame—this is the “studio feature” still. Reader sees **name, role, availability, one flagship visual, and a release-backed link** without scrolling on typical laptop viewports (~768px height). |
| **Immediate below fold** | **“Now playing”** band: StrikeCaller and System Down in **50/50 table or paired pictures**, each with framed screenshot and **Try live** as Markdown links. |

Whitespace: generous vertical rhythm between “acts” (hero → WHOAMI → feature → demos). Horizontal rules inside SVGs at x=48…952 mirror the existing editorial system for continuity.

---

## 3. Section order and media treatment

Order is fixed for narrative pacing (product cinema → biography → depth):

| # | Section | Markdown / structure | Screenshots & diagrams |
| --- | --- | --- | --- |
| 0 | **Title + contact** | Centered hero picture + text band + text contact links | Hero SVG only |
| 1 | **WHOAMI (locked intent)** | Existing `s01` + body picture; intent = current `whoami.svg` alt (end-to-end builder, domains, internship seek, education) | Optional studio matte wrapper SVGs; **do not move WHOAMI below flagship** in this direction |
| 2 | **Feature presentation — CareerPilot** | Section header SVG · problem sentence · engineering decision · role/ownership · links (repo, **v1.0.0**, demo MP4, architecture) **before** images | Full-width discover screenshot in letterbox frame; `flagship-detail-side.webp` in `<details>`; architecture diagram linked and shown in `<details>` as full-width image from CareerPilot repo (not inlined SVG) |
| 3 | **Now playing — interactive products** | Header SVG · short intro line | **StrikeCaller:** live link, v1.4.0 release (or published tag only), home screenshot in device frame · **System Down:** correct-case GitHub Pages URL, incident dashboard in frame · extra screens in `<details>` |
| 4 | **In production — evidence systems** | Header SVG · compact table: PagePulse, IntegrationLab, EquityTrace (status, role, one-line differentiator, proof link) | One framed screenshot each inside the **collapsed** `<details>` “Screenshots and engineering details” (PagePulse dashboard, IntegrationLab staged shot with **staged** caveat in text, EquityTrace optional diagram/release link only—no fake performance charts) |
| 5 | **AI systems & research** | Existing honesty table + caveats | No new imagery required; optional small “special features” monospace header SVG only |
| 6 | **Toolkit & education** | Table + JavaBankingSystem link + education line | None |

**Screenshot rules:** always `<a href="…"><img … width="100%"></a>` or picture-wrapped repo assets; alt describes content and synthetic/staged data where applicable. **Architecture diagrams** appear as linked repository images (CareerPilot SVG, R.E.A.C.T. anchor), never inline SVG in README.

**Depth pattern:** Mukund-style `<details>` for engineering bullets and secondary screens; CareerPilot details **open by default** on desktop only if it does not push live demos below two viewports on mobile—otherwise closed by default on mobile.

---

## 4. Typography and color language (new SVG assets)

All new SVGs are loaded via `<picture>` / `<img>` only. Use **system stacks inside SVG text** (no web fonts):

```text
ui-monospace, "SFMono-Regular", "SF Mono", Menlo, Consolas, "Liberation Mono", monospace
```

| Token | Light | Dark | Use |
| --- | --- | --- | --- |
| **Ink** (primary text) | `#0F1729` | `#E8ECF4` | Names, section titles in SVG |
| **Muted** | `#5A6578` | `#8B96A8` | Metadata, timecode labels |
| **Rule** | `#B0BACC` | `#3D4A5F` | Letterbox lines, mats |
| **Cyan** (accent) | `#0B8F8A` | `#3DDBD9` | Scene labels, “LIVE”, corner accents (from existing hero) |
| **Lavender** (secondary accent) | `#6B5B95` | `#9B8EC4` | Alternate chip accent sparingly |
| **Matte** (letterbox fill) | `#F4F6FA` at 40–60% opacity | `#12182A` at 50–70% | Widescreen bars; page background still shows at edges |

**Type scale (inside SVG):**

| Role | Size (desktop SVG) | Mobile SVG |
| --- | --- | --- |
| Scene label (`FEATURE · 02`) | 11px, tracking 3–3.5 | 10px, tracking 2.5 |
| Section title | 14px, tracking 6 | 12px, tracking 3 |
| Product name on slate | 19–22px | 16–18px |
| Meta / stack line | 12.5px | 11px |

**Motion (optional, inside SVG files only):** reuse existing hero pattern—stroke draw + fade/rise, `cubic-bezier(.6,0,.2,1)` / `(.2,.7,.2,1)`, stagger ≤1.7s; **static final state when `prefers-reduced-motion: reduce`** (match `generate_editorial_svgs.py` fail-safe). No gratuitous GIFs.

**Contrast:** small mono text ≥4.5:1 against matte; cyan on matte verified in both themes.

---

## 5. New assets required (paths)

Generate **light / dark / mobile/light / mobile/dark** variants wherever layout differs (headers and duo layouts). Prefer extending `scripts/generate_editorial_svgs.py` in implementation; new root:

`assets/studio-showcase/`

### Hero & sections

| Path | Purpose |
| --- | --- |
| `assets/studio-showcase/light/hero-title-card.svg` | Desktop title card (replaces proof strip in hero; versions live in Markdown only) |
| `assets/studio-showcase/dark/hero-title-card.svg` | Dark counterpart |
| `assets/studio-showcase/mobile/light/hero-title-card.svg` | 390×320 crop, larger relative name |
| `assets/studio-showcase/mobile/dark/hero-title-card.svg` | Dark mobile |
| `assets/studio-showcase/light/section-feature.svg` | `02 — FEATURE PRESENTATION` header |
| `assets/studio-showcase/dark/section-feature.svg` | |
| `assets/studio-showcase/mobile/light/section-feature.svg` | |
| `assets/studio-showcase/mobile/dark/section-feature.svg` | |
| `assets/studio-showcase/light/section-now-playing.svg` | `03 — NOW PLAYING` header |
| `assets/studio-showcase/dark/section-now-playing.svg` | |
| `assets/studio-showcase/mobile/light/section-now-playing.svg` | |
| `assets/studio-showcase/mobile/dark/section-now-playing.svg` | |
| `assets/studio-showcase/light/section-in-production.svg` | `04 — IN PRODUCTION` header |
| `assets/studio-showcase/dark/section-in-production.svg` | |
| `assets/studio-showcase/mobile/light/section-in-production.svg` | |
| `assets/studio-showcase/mobile/dark/section-in-production.svg` | |

### Frames & WHOAMI presentation (optional but recommended)

| Path | Purpose |
| --- | --- |
| `assets/studio-showcase/light/frame-letterbox.svg` | Transparent 16:9 matte (top/bottom bars + corner brackets); screenshot sits in Markdown **below or composited in README as adjacent img** |
| `assets/studio-showcase/dark/frame-letterbox.svg` | |
| `assets/studio-showcase/mobile/light/frame-letterbox.svg` | Taller aspect for mobile full-bleed |
| `assets/studio-showcase/mobile/dark/frame-letterbox.svg` | |
| `assets/studio-showcase/light/whoami-studio.svg` | Matte rails around WHOAMI body (same text content as locked whoami) |
| `assets/studio-showcase/dark/whoami-studio.svg` | |
| `assets/studio-showcase/mobile/light/whoami-studio.svg` | |
| `assets/studio-showcase/mobile/dark/whoami-studio.svg` | |

### Product slates (metadata only — **no version numbers**)

| Path | Purpose |
| --- | --- |
| `assets/studio-showcase/light/slate-careerpilot.svg` | Stack + role tags |
| `assets/studio-showcase/dark/slate-careerpilot.svg` | |
| `assets/studio-showcase/light/slate-strikecaller.svg` | Includes `LIVE` badge |
| `assets/studio-showcase/dark/slate-strikecaller.svg` | |
| `assets/studio-showcase/light/slate-systemdown.svg` | Includes `PLAY` badge |
| `assets/studio-showcase/dark/slate-systemdown.svg` | |
| `assets/studio-showcase/light/slate-pagepulse.svg` | |
| `assets/studio-showcase/dark/slate-pagepulse.svg` | |
| `assets/studio-showcase/light/slate-integrationlab.svg` | |
| `assets/studio-showcase/dark/slate-integrationlab.svg` | |
| `assets/studio-showcase/light/slate-equitytrace.svg` | |
| `assets/studio-showcase/dark/slate-equitytrace.svg` | |

### Layout glue

| Path | Purpose |
| --- | --- |
| `assets/studio-showcase/light/duo-live-demos.svg` | Desktop paired device silhouettes (decorative; demos are real screenshots + links) |
| `assets/studio-showcase/dark/duo-live-demos.svg` | |
| `assets/studio-showcase/mobile/light/duo-live-stack.svg` | Single column “ticket stack” ornament |
| `assets/studio-showcase/mobile/dark/duo-live-stack.svg` | |

**Reuse without regeneration:** locked `assets/editorial/**/s01.svg`; CareerPilot/StrikeCaller/PagePulse screenshots from upstream repos; `assets/editorial/flagship-detail-side.webp`.

**Weight budget:** target **≤250 KB added** (compressed SVG + no new local raster); keep total `assets/` reasonable per [TOOL_DECISIONS.md](../TOOL_DECISIONS.md) §3.

---

## 6. How this beats Mukund604 visually while staying truthful

| Mukund604 effect | Studio Showcase equivalent | Honesty guard |
| --- | --- | --- |
| Immediate **cinematic scale** (film + huge product still) | Letterboxed **CareerPilot** screenshot as first “feature still” + optional link to existing demo MP4 (`Watch demo` text link) | No implied user counts; no sound/auto-play; MP4 is link-out, not inline video |
| **Product-before-bio** pacing | Flagship + live demos before research table; WHOAMI stays early but **compact** | WHOAMI locked intent preserved; not buried below entire page |
| **App grid** with device visuals | “Now playing” **dual live demos** (StrikeCaller + System Down) with framed screenshots | Only **verified live** URLs; System Down uses correct `System-Down-Simulator` casing |
| Dense **engineering bullets** under collapses | `<details>` per product; CareerPilot shows **one** visible engineering decision above fold | Caveats (staged IntegrationLab, unverified Minecraft demo, no LLM rankings) stay adjacent |
| Social proof via **metrics** | **Release-backed** proof row (CareerPilot v1.0.0) + public repos | No invented adoption, revenue, or paper counts |
| Cohesive **dark polish** | Systematic **light/dark/mobile** `<picture>` variants | Already a differentiator vs reference’s mostly single-theme stills |

**Distinctive edge:** monospace editorial “studio slate” art direction (scene numbers, letterbox mats, cyan/live badges) reads more **designed** than a generic README with raw screenshots, while Mukund’s strength is narrative copy—we match visual drama with **frames and pacing**, not with unverifiable scale claims.

---

## 7. Risks under the GitHub sanitizer

| Risk | Mitigation |
| --- | --- |
| `<script>`, `<style>`, inline `<svg>` in **README** | All styling/animation stays **inside `.svg` files**; README uses only allowed tags per [TOOL_DECISIONS.md](../TOOL_DECISIONS.md) §1 |
| `style=` / `class=` on README anchors stripped | Do not rely on inline link styling; use SVG link chips or plain bold Markdown links |
| Versions frozen in images | **Never** embed release numbers in new SVGs; versions only in Markdown ([CLAIMS_AUDIT.md](../CLAIMS_AUDIT.md) #3) |
| External images via camo | Keep using `raw.githubusercontent.com` and GitHub Pages URLs already returning 200 in [ASSET_AUDIT.md](../ASSET_AUDIT.md) |
| Animated GIF / SMIL | Avoid GIF; if SMIL in SVG, provide static end state + respect `prefers-reduced-motion` |
| `<picture>` mistakes | Test mobile+dark source order matches existing editorial pattern (`max-width: 500px` + `prefers-color-scheme`) |
| Page weight | Cap new assets; prefer SVG over PNG; collapse secondary screenshots |
| Accessibility | Meaningful `alt` on every image; identity/contact/proof in **selectable text** |
| Inline video expectation | GitHub removes `<video>`; demo remains **link** to CareerPilot release asset |
| Table cramped on 390px | Keep flagship + demos as stacked images; narrow tables only for “In production” with short cells |

---

## Implementation handoff (out of scope here)

1. Fix any outstanding link/version issues per [CLAIMS_AUDIT.md](../CLAIMS_AUDIT.md) before shipping hero slates.  
2. Implement on `portfolio/v2-candidate` via draft PR; do not merge to `main` without owner approval.  
3. Re-run `gh api markdown` spot-check on any new HTML constructs.  
4. Run recruiter 10-second scan checklist in [TOOL_DECISIONS.md](../TOOL_DECISIONS.md) §3.