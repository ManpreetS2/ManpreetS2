# Portfolio 2.1 compact editorial — independent review

**COORD_CHECKPOINT GP-V21-COMPACT-REVIEW status=REVISE tip=969accd72b9cd504edea7b4b3286289915694076**  
Compared candidate `969accd` with `main` and `V2_1_COMPACT_BRIEF.md`. Review only; no merge.

## Assessment

The candidate removes much repeated visual chrome, puts CareerPilot immediately after the cover, and retains the cover/toolkit/footer picture variants, explicit internship interest, contact links, meaningful project evidence and visible simulation/prototype caveats. The 15–30 second narrative is easier to scan in document order. GitHub's `gh api markdown` GFM output preserves the two-column table, links, headings, details and responsive picture elements; it contains real rendered links and text inside the table cells.

The target **40–50% less scroll is not yet verified**. Fewer source lines and removed images show a plausible reduction, but they are not rendered height measurements. The API renderer is not a browser viewport: desktop and 390px light/dark GitHub previews must measure collapsed-page height and check table readability, content clipping, link targets and the first-screen path before the goal can be marked met. Narrow GitHub tables may scroll horizontally; verify both cards and evidence table without assuming they stack.

## Required revisions

1. **Restore CareerPilot's licence boundary in visible copy.** Main says the source-visible project is not an open-source licence or hosted SaaS. The compact version retains only “not a hosted SaaS.” Add “not open-source licensed” beside the source-visible qualifier, so viewers do not mistake available source for an open-source grant. Preserve the synthetic screenshot caveat.
2. **Preserve the WHOAMI focus intent as selectable text.** The removed block explicitly named full-stack engineering, applied AI and quantitative research and the end-to-end backend-to-product focus. The hero names software engineering, AI systems and fintech, but does not actually state the full-stack and quantitative-research focus. Retain a compact one-line statement; the goal is the established identity, not the full former block.

## Checks and gates

- StrikeCaller links v1.4.0 without asserting its 225-count is 300; the detailed distinction between v1.4.0 and current-main MMA remains in `<details>`. The claim that the live site tracks main still needs a deployed-build check, not just a link response.
- System Down is explicitly a simulator and its visible crop is labelled; IntegrationLab screenshots are described as staged; research entries retain the no-verified-demo / no-published-ranking / not-hosted boundaries. No invented user or adoption metrics observed. Owner-confirmed education/availability remain owner facts.
- No README inline script, style or SVG was found; external SVG image assets remain legitimate. The GitHub renderer may add its own attributes; this is distinct from author-supplied inline CSS. No shields or snake widget found.
- Preserve the requested owner visual preview as a separate gate after the copy revisions. Check both Pages demos and current screenshots as well; this review did not exercise those deployments.
