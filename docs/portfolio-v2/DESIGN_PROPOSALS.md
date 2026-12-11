# Portfolio 2.0 — Design proposals (Composer fallback)

**Status:** Option **A** implemented on `portfolio/v2-candidate` while Claude 1 design lane is in flight.  
**Reference (structure only):** https://github.com/Mukund604 — no copied copy or assets.

## Option A — Conservative v1 candidate (**chosen**)

- **Hero:** Replace generic BUILD/TEST/SHIP strip with **verifiable public proof** (CareerPilot v1.0.0, StrikeCaller v1.5.0, PagePulse v1.1.1); education line unchanged.
- **IA:** Keep locked WHOAMI block and content order; wire existing editorial **02 FLAGSHIP** and **03 PROJECTS** section SVGs into README for recruiter scan.
- **CareerPilot:** Flagship meta SVG + screenshot first; engineering honesty unchanged (no auto-submit, source-visible, not a hosted service).
- **Private apps:** Omitted from the public profile (no public URL).
- **Metrics:** Only release tags and facts already stated in public READMEs/releases.

## Option B — Product-first fold (deferred)

- Move WHOAMI below flagship + StrikeCaller; add system-map SVG before research table.
- Higher visual churn; needs owner sign-off on WHOAMI placement.

## Option C — Film-forward hero (deferred)

- Hosted intro clip for CareerPilot (Mukund604-style); blocked on owner-produced media and hosting preference (zero extra cost).
---

# Design directions (Claude 1)

Added alongside the options above, which are left as written. One correction to Option A: its hero row is not all release-backed. StrikeCaller `v1.5.0` and PagePulse `v1.1.1` are not published releases (see [CLAIMS_AUDIT.md](CLAIMS_AUDIT.md)).

**Shared by all three**

- Keep the editorial SVG system, light/dark/mobile variants, and the locked WHOAMI block.
- From the reference profile take only structure: products before biography detail, depth inside `<details>`, real media. It leads with user counts and papers; there is no evidence for either here, so neither appears.
- Identity, role sought and contact links also exist as real text, not only inside images.
- CareerPilot stays the flagship. Its one-line description and links come **before** its screenshot.
- Versions and counts live in Markdown text, never in images.

## Direction 1 — Proof first (recommended)

Order a reader by what they can check fastest.

1. Hero (without the version row) and a text line: role, availability, contact.
2. WHOAMI (unchanged).
3. **Flagship:** CareerPilot — sentence, links, screenshot, one visible engineering decision; the rest in `<details>`.
4. **Try it now:** StrikeCaller and System Down side by side, both playable in a browser.
5. **Evidence-first systems:** PagePulse, IntegrationLab, EquityTrace — one problem line, one differentiator, one link each; screenshots in `<details>`.
6. Research table with its status column.
7. Toolkit and education, with `JavaBankingSystem` linked as the Java evidence.

*Asset work:* edit the hero SVGs; two new section headers. *Risk:* low. *Weakness:* the least distinctive of the three.

## Direction 2 — The case file

Make the shared idea the structure: *every result can be inspected*.

- A short thesis line under WHOAMI, then the existing system-map figure as the index.
- Each project is a numbered figure with two fixed lines: **What you can check** and **What it does not show**. Existing caveats (staged data, unverified demo, no rankings) become a design feature.
- Order: CareerPilot, PagePulse, IntegrationLab, EquityTrace, then StrikeCaller and System Down, then research.

*Asset work:* the system map in four variants and figure captions. *Risk:* medium; long page, and the live demos move down. *Strength:* distinctive and true to how the projects are written.

## Direction 3 — The index

One screen that lists everything, with depth on request.

- Hero, contact, then a single table: project, one line, status (Live / Release / Prototype), proof link.
- Below it, one `<details>` per project with screenshots and engineering notes. CareerPilot's is open by default.

*Asset work:* almost none. *Risk:* low. *Weakness:* little visual product proof on first view; tables are cramped on phones, so check at narrow width.

## Recommendation

Direction 1, borrowing Direction 2's "What it does not show" line for the three research prototypes. It puts the two clickable demos near the top and needs the least new artwork.

**Before building any of them:** fix the two broken links, and decide whether to publish the StrikeCaller and PagePulse releases. A short silent animation of the CareerPilot demo would be a worthwhile later addition at no cost; a linked `.mp4` does not play inline in a README.
