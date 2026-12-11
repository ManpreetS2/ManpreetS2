# Visual overhaul — synthesis (chosen)

**Updated:** 2026-12-11T05:55Z  
**Candidate:** `portfolio/v2-candidate` · **`main` frozen**  
**Briefs:** [DIR-A](directions/DIR-A-STUDIO-SHOWCASE.md) · [DIR-B](directions/DIR-B-SIGNAL-ARCHITECTURE.md) · [DIR-C](directions/DIR-C-EDITORIAL-MONUMENT.md)

## Verdict

Implement **hybrid Studio–Signal Monument** (not a pure copy of A, B, or C).

| Take from | Element |
|-----------|---------|
| **C Editorial Monument** | Cover-first composition; one cropped still per feature; WHOAMI as selectable Markdown; **no primary project tables**; magazine feature order CareerPilot → StrikeCaller → System Down; avoid StrikeCaller home (shows nonexistent v1.5.0) and System Down HUD crop that looks like real traffic |
| **A Studio Showcase** | Letterbox / matte frames around product stills; “Now playing” dual live demos immediately after flagship; product-cinema pacing |
| **B Signal Architecture** | Fixed proof contract under each product (`What you can check` / `What this does not show`); elevate `system-map` as index after WHOAMI; architecture diagram as a first-class band inside CareerPilot `<details>`; signal accent for LIVE |

## Explicitly rejected

- Bodoni / `fontTools` outlining (C) — needs owner tool approval; use **large system mono** for monument scale instead (zero cost).
- Direction-3 style primary index table as the page’s visual identity.
- Film-forward hero MP4 (blocked on owner media).
- Shields, snakes, fake metrics, version numbers baked into hero SVGs.

## Information architecture (implement)

1. **Cover** — monumental mono name SVG (light/dark/mobile) + Markdown identity / role / education / proof / contact  
2. **WHOAMI** — locked wording as real Markdown (not only SVG)  
3. **System map** — existing `system-map.svg` elevated  
4. **I · CareerPilot** — opener + one still + proof contract + links; depth + architecture in `<details>`  
5. **II · StrikeCaller** — opener + session still (not home v1.5.0) + Try live + proof contract; depth in `<details>`  
6. **III · System Down** — opener + cropped incident still + Play live + proof contract; depth in `<details>`  
7. **Evidence systems** — PagePulse / IntegrationLab / EquityTrace as short Markdown cells with proof contracts; screenshots only in `<details>`  
8. **Research** — honesty lines kept visible  
9. **Colophon** — toolkit + Java evidence + education + contact  

## Asset work

Extend `scripts/generate_editorial_svgs.py`:

- `cover-monument.{light,dark}` + mobile  
- `opener-{careerpilot,strikecaller,systemdown}.{light,dark}` + mobile  
- `letterbox-frame.{light,dark}` (+ mobile)  
- `live-duo-header.{light,dark}` (+ mobile)  
- Keep existing system-map / toolkit / footer; retire redundant image link-button row from first viewport  

## Gate

Independent recruiter + visual review of **rendered** GitHub preview before any `main` change.
