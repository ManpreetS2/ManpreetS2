# GP-V21-COMPACT-REVIEW — Composer (visual / sanitizer)

**Reviewer:** Composer 2.5 Medium (visual / sanitizer lane)  
**When:** 2026-12-11T22:52Z (amended 2026-12-11T23:02Z)  
**Branch:** `portfolio/v2.1-candidate`  
**Impl commit:** `969accd` · **Content reviewed @:** `5f00f46` (CODDEX REVISE copy) · **Review doc tip:** *(branch HEAD after amend commit)*  
**Compare base:** `origin/main` (Portfolio 2.0 @ `cb85347`)  
**Draft PR:** https://github.com/ManpreetS2/ManpreetS2/pull/5 (`main` frozen)  
**Brief:** [V2_1_COMPACT_BRIEF.md](../V2_1_COMPACT_BRIEF.md)

## Verdict: **APPROVE**

Portfolio 2.1 meets the compact brief: materially less scroll via editorial density (not typographic shrink), Monument anchors retained, progressive disclosure intact, and sanitizer-safe constructs. Honesty caveats from 2.0 are mostly preserved in inline copy, table cells, and research bullets; one StrikeCaller omission rationale moved out of the primary scan — ranked P2 polish only, not a block.

**Amendment @ `5f00f46`:** Independent re-check after [CODDEX REVISE](V21_COMPACT_REVIEW-CODDEX.md) copy landed (`fix(portfolio): restore CareerPilot licence boundary and focus line`). Verified hero **Focus** line and CareerPilot “not an open-source licence” wording; `gh api markdown` smoke on `5f00f46:README.md` unchanged (no script/style). [CODDEX re-review](V21_COMPACT_REREVIEW-CODDEX.md) **APPROVE** on same tip. Verdict remains **APPROVE**.

---

## 1. Scroll reduction (density vs cramped)

| Metric | Portfolio 2.0 (`main`) | 2.1 candidate | Delta |
| --- | --- | --- | --- |
| README lines | 293 | 156 @ `5f00f46` | **−47%** |
| README bytes | ~19.5 KB | ~9.5 KB @ `5f00f46` | **−51%** |
| `<picture>` bands (above fold + sections) | 16 | 4 | By design (brief) |

Composition removes duplicate WHOAMI, decorative openers/letterbox/live-header/section mats (`s04`/`s05`), and folds system map + extra flagship UI into `<details>`. Body copy remains full sentences with role links and proof URLs — not micro-type or bullet-only stubs. **Pass** for “density not cramped shrink.”

---

## 2. Monument identity

Per [V2_1_COMPACT_BRIEF.md](../V2_1_COMPACT_BRIEF.md), Monument identity = cover + toolkit + footer SVGs with four-source light/dark/mobile wiring.

| Asset | 2.1 | Four-source `<picture>` |
| --- | --- | --- |
| `cover-monument.svg` | Hero | **Yes** |
| `toolkit.svg` | Pre-footer | **Yes** |
| `footer.svg` | Closing | **Yes** |
| `system-map.svg` | Inside optional `<details>` | **Yes** |

Local paths referenced from `README.md` resolve on disk. Intentional removals (`opener-*`, `letterbox-*`, `live-duo-header`, `s04-evidence`, `s05-research`) match the brief; colophon renamed `## Toolkit` but same editorial asset. **Pass.**

---

## 3. Recruiter 15–30s path

Observed above-the-fold / first-scroll order on candidate `README.md`:

1. Monument cover + centered identity band  
2. Role sought, education path, verifiable **Proof** links, contact row  
3. CareerPilot headline + one hero screenshot (synthetic caveat visible)  
4. **Live demos** two-column table (StrikeCaller still + System Down crop + simulation caveat)  
5. **Evidence systems** compact three-row table with “Check” column  

System map and deep screens sit behind `<details>`. Aligns with brief path: cover → role/proof/contact → flagship still → live grid → evidence table. **Pass.**

---

## 4. Progressive disclosure / deep content

| Block | Primary view | Depth |
| --- | --- | --- |
| CareerPilot | Discover still + italic honesty | `<details>`: extra UI still, bullets, architecture SVG |
| Live duo | Table + primary stills | `<details>`: more StrikeCaller screens, full System Down dashboard, v1.4.0 vs `main` note |
| Evidence | Markdown table | `<details>`: PagePulse + IntegrationLab screenshots |
| Research | Three honesty-forward bullets | Optional system map in `<details>` |

No loss of linked architecture or extra screenshots versus 2.0 — only demoted. **Pass.**

---

## 5. Tables / grids on mobile

Rendered via `gh api markdown` (GFM, `ManpreetS2/ManpreetS2` context): `<table>` output wrapped as `markdown-accessiblity-table`; `<details>` preserved.

- **Live demos** `50%` / `50%` cells: on narrow viewports GitHub stacks cells; content is short (links + one image each) — readable per brief’s “stack less gracefully” allowance.  
- **Evidence** three-column table: column headers may wrap; cells are one line each — acceptable at ~390px.  
- **Nested** two-up table inside StrikeCaller details: same stacking behavior as 2.0 letterbox pairs.

**Pass** (owner should still spot-check GitHub preview at 390px light/dark).

---

## 6. Render smoke (`gh api markdown`)

**Date:** 2026-12-11

| Check | Result |
| --- | --- |
| `<picture>` → `themed-picture` | **Pass** |
| `<details>` / `<table>` kept | **Pass** |
| No `<script>` / `<style>` / escaped script in render | **Pass** |
| README source: no `<script>`, `<style>`, `style=`, inline `<svg>` | **Pass** (`rg`) |

---

## 7. Honesty caveats vs Portfolio 2.0

2.0 used six **What you can check / What this does not show** pairs (12 labeled lines). 2.1 compresses into hero proof, italics, table “Check” column, and research bullets.

| Topic | 2.0 | 2.1 | Status |
| --- | --- | --- | --- |
| CareerPilot synthetic / licence / not hosted SaaS | Proof contract | Italic: synthetic + not open-source licence + not SaaS | **Met** @ `5f00f46` |
| WHOAMI focus (full-stack / applied AI / quant) | `## Whoami` block | Hero **Focus** line @ `5f00f46` | **Met** |
| StrikeCaller activity vs technique | Body + contract | Table subtitle | **Met** |
| StrikeCaller live vs tag / MMA counts | Contract + details | Details only | **Met** (depth) |
| StrikeCaller omitted home / `package.json` versions | **What this does not show** | Not stated in primary view | **Gap** (P2) |
| System Down simulation metrics | Contract + caption | Italic + alt | **Met** |
| PagePulse no release tag | Contract | Table + hero proof parenthetical | **Met** |
| IntegrationLab staged data | Contract | Table + alt | **Met** |
| EquityTrace not advice | Contract | Table | **Met** |
| Minecraft / REACT / Agent Mindmap limits | Visible + details | Bullet honesty lines | **Met** |

No new invented metrics spotted; numbers (**225**, **300**, **12** scenarios, **v0.3.2**) match prior README usage.

---

## 8. Comparison to [V2_1_COMPACT_BRIEF.md](../V2_1_COMPACT_BRIEF.md)

| Brief item | Status |
| --- | --- |
| ~40–50% scroll cut | **Met** (~47% lines) |
| Remove duplicate Whoami | **Met** (status/education in hero; **Focus** line restores intent @ `5f00f46`) |
| Remove decorative bands listed | **Met** |
| System map in `<details>` | **Met** |
| Flagship one hero + depth in `<details>` | **Met** |
| StrikeCaller + System Down two-column table | **Met** |
| Evidence compact table + screenshots in `<details>` | **Met** |
| Research short bullets | **Met** |
| Desktop + mobile light/dark sources on Monument assets | **Met** |

---

## Ranked fixes (optional — not required for APPROVE)

| Pri | Item | Action |
| --- | --- | --- |
| P2 | StrikeCaller screen-selection honesty | Add one italic line under the live-demo table (or StrikeCaller cell): home dashboard omitted; unreleased version labels not shown — mirrors 2.0 proof contract |
| P3 | LIVE visual accent | Brief removed `live-duo-header`; optional micro “LIVE” text in `### Live demos` if scan feels too quiet vs 2.0 |
| P4 | Evidence table on 320px | Owner preview only; consider shortening “Check” header if wrap looks noisy |

---

## Sign-off

**APPROVE** for compact editorial @ `5f00f46` from the visual/sanitizer lane. CODDEX compact re-review **APPROVE** on the same impl tip; owner GitHub preview and measured scroll/mobile gates remain owner-side. No merge to `main` without owner auth.