# Visual overhaul — synthesis criteria (pre-brief)

**Updated:** 2026-12-11T05:50Z  
Awaiting DIR-A / DIR-B / DIR-C briefs. This file records how Cursor will choose and combine.

## Status snapshot (pre-overhaul)

| Item | State |
|------|--------|
| Candidate tip | `d8d8f10` on `portfolio/v2-candidate` |
| Live `main` | frozen |
| Prior work | Recruiter honesty + Option A incremental — still reads as conventional README |
| Gap vs Mukund604 | Mukund leads with full-bleed product media + architecture diagrams as first-class visuals; our tables/secondary systems underplay screenshots |

## Selection rubric (Taste / Emil / UI UX Pro Max principles)

1. **One idea per section** (Taste) — flagship, live products, evidence systems, research each get one job.
2. **Motion only if it explains** (Emil) — prefer static; any SVG motion must respect `prefers-reduced-motion` (generator already does).
3. **Hierarchy & contrast** (UI UX Pro Max) — name/role/proof in first viewport at 390px light+dark; type contrast ≥4.5:1.
4. **Product screenshots as primary visual plane** for CareerPilot + StrikeCaller (Mukund-level ambition).
5. **Architecture diagrams** as first-class bands, not afterthought links.
6. **Expandable depth** via `<details>` — no wall of engineering on first scan.
7. **No shields, snakes, fake metrics, template badge rows.**

## Planned synthesis (unless briefs overturn)

Combine:
- **A Studio Showcase:** full-bleed product bands + premium section frames
- **B Signal Architecture:** system-map index + “what you can check / does not show” honesty lines
- **C Editorial Monument:** stronger hero typography / whitespace (without losing real-text identity)

Avoid: Direction 3-style primary table; film-forward hero (blocked on owner media).

## Implementation path

1. Extend `scripts/generate_editorial_svgs.py` for new section frames / project cards / hero.
2. Rewrite README IA on candidate only.
3. `gh api markdown` + html_preview / screenshots for light+dark+mobile.
4. Independent CODDEX recruiter + Composer visual review.
5. Owner approval before any `main` change.
