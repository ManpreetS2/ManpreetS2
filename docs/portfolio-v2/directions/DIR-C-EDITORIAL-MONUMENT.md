# Direction C — Editorial Monument

Design brief only. No README or asset changes. `main` stays frozen.

## Thesis

Treat the profile as one issue of a magazine about one person's work: a cover with the name set very large, three feature stories each opened by a single product still, and a quiet back section for everything else. The premium feel comes from scale contrast, space and cropping, not from badges, widgets or effects.

Three rules carry it:

1. **Only four things are monumental:** the name and the three feature titles. Everything else is ordinary GitHub text.
2. **One still per feature,** cropped to the part that shows the idea. Whole-app screenshots go inside `<details>`.
3. **Caveats are captions.** A magazine says what a picture shows, so "synthetic sample data" reads as editorial care.

Principles borrowed (nothing installed): one idea per section and no decorative gradients (Taste Skill); motion only where it explains something, so none here (Emil Kowalski); type scale, contrast and 390 px checks (UI UX Pro Max).

## First viewport

```
┌──────────────────────────────────────────┐
│                                          │
│  M A N P R E E T      ← full measure     │
│  S I N G H            ← same size, flush │
│                          left, open right│
│  ──                   ← short accent rule│
│  Software engineering · AI systems · Fintech
└──────────────────────────────────────────┘
  Seeking software engineering and solutions engineering internships.
  Computer Science · De Anza College → San José State University (Spring 2027)
  CareerPilot v1.0.0 · StrikeCaller live demo · LinkedIn · Email
```

- Desktop cover: `viewBox="0 0 1000 500"`, about 420 px tall in a profile column of roughly 850 px. `MANPREET` is fitted to x 48–952.
- Mobile cover: `viewBox="0 0 390 300"`, name fitted to x 20–370. It is smaller than on desktop but still by far the largest thing on screen.
- The three lines under the cover are real Markdown. The first proof link is the CareerPilot release, the second the live demo.
- Remove from today's first screen: the image link buttons (they duplicate the text links), the "Index Nº 001" line and the version row inside the hero.
- On a phone, GitHub's own profile header takes much of the first screen. Judge the 10-second scan from the top of the README, and check the real profile page too.

## Information architecture

| Order | Section | Visible | Inside `<details>` |
| --- | --- | --- | --- |
| Cover | Name, role sought, school, proof links | all | — |
| WHOAMI | Locked content, new setting (below) | all | — |
| I | **CareerPilot** | opener, still, problem, one engineering decision, role, links | Fit pipeline, fingerprint invalidation, extension boundary, two or three more screens, licence note |
| II | **StrikeCaller** | opener, still, **Try it live**, what it does, activity-not-accuracy, role | session engine, combination tests, builder and mobile screens |
| III | **System Down** | opener, still, **Play live**, two lines, role | scenario mechanics, full dashboard |
| Index | PagePulse, IntegrationLab, EquityTrace | one short paragraph each: name, problem, differentiator, link, caveat | screenshots and engineering notes |
| From the lab | Minecraft AI Civilization, R.E.A.C.T., Agent Mindmap | one line each with its limit | research approach |
| Colophon | Toolkit, Java evidence, education, contact | contact and education | toolkit list |

No layout tables. GitHub draws borders on every table, which is the most template-looking element on the current page.

### WHOAMI setting

All wording below is today's, unchanged. It moves from an SVG to real text, so it reflows on phones and can be selected.

```markdown
## Whoami

### Building end-to-end software, from backend systems to user-facing products.

My projects span career tools, AI experimentation, and financial research.
I care about clear interfaces, reliable systems, and results I can explain.

**Focus** · Full-stack engineering · Applied AI · Quantitative research<br>
**Status** · Seeking software engineering and solutions engineering internships<br>
**Education** · Computer Science · De Anza College → SJSU (Spring 2027)
```

## Type and colour

**Type.** SVGs loaded through `<img>` cannot fetch web fonts, so display lettering is converted to **outlined paths** once and committed. Proposed face: **Bodoni Moda** (SIL OFL), large optical size, regular weight, uppercase for the name, mixed case for feature titles. It gives masthead contrast and is unlike the mono hero common on developer profiles.

| Role | Setting | Size (desktop units) |
| --- | --- | --- |
| Name | Bodoni Moda outlines, caps, tight tracking | fitted to measure (about 160) |
| Feature title | Bodoni Moda outlines | about 96 |
| Folio (I, II, III) | Bodoni Moda outlines, accent | about 40 |
| Standfirst, kicker | system sans `<text>` | 18–22, never under 14 |
| Body | GitHub Markdown | — |

Outlining needs a one-off tool such as `fontTools`; store the resulting path data in the existing generator so normal rebuilds need no dependency. Adding that tool is an owner or lead decision. Zero-dependency fallback: a system serif stack, accepting that the cover then looks different per operating system.

**Colour.** Opaque plates, so a client that ignores the dark `<source>` still shows readable lettering.

| Token | Light | Contrast | Dark | Contrast |
| --- | --- | --- | --- | --- |
| Plate | `#F4F4F1` | — | `#101114` | — |
| Ink | `#111214` | 17.0:1 | `#F1F1EC` | 16.7:1 |
| Secondary | `#45474C` | 8.4:1 | `#B4B6BC` | 9.3:1 |
| Accent (rule, folios) | `#A32D14` | 6.5:1 | `#FF8A6B` | 8.2:1 |

One accent only. The cyan, lavender and coral trio is retired from this direction. Margins stay at 48 / 952. No animation.

## Required new assets

**Vector (16 files):** cover and three feature openers (`opener-careerpilot`, `opener-strikecaller`, `opener-systemdown`), each in desktop and mobile, light and dark. Each opener carries folio, title and a short kicker, with generous empty space above it inside the `viewBox`, because the README cannot set margins.

**Stills (5 WebP files):** real screenshots only, cropped and placed on a `#101114` matte that works in both themes. No device mock-ups, generated imagery or retouched values. Crop boxes were trial-cut from the current files (source pixels, left, top, right, bottom):

| Still | Source and crop | Caption in Markdown |
| --- | --- | --- |
| CareerPilot, desktop | Diptych: verdict card from `02-discover` (648, 443, 1416, 900) beside the evidence drawer from `04-match-evidence` (992, 0, 1440, 560) | Match verdict and the evidence behind one requirement. Synthetic sample data. |
| CareerPilot, mobile | Evidence drawer only | same |
| StrikeCaller, desktop | `03-session-desktop` (0, 0, 1440, 720) | A live round: the current call, the next one and the clock. |
| StrikeCaller, mobile | `08-session-mobile` (0, 0, 390, 660) | same |
| System Down | `incident-dashboard` (80, 213, 1027, 752), all widths | A simulated incident. Every figure is part of the game. |

Two traps these crops avoid:

- The StrikeCaller home screenshot prints **v1.5.0** in large type, and no such release exists. Do not use it as a still, here or in `<details>`.
- The System Down top row shows game values such as active users and revenue. At a glance they read as real traffic, so the crop leaves them out.

CareerPilot's in-app "Synthetic demo · not a real posting" label stays visible in the still.

**Budget:** each SVG at most 40 KB and each WebP at most 150 KB, about 1.4 MB added to the repository; one visitor loads one variant of each. These are targets to measure, not results. Remove superseded `assets/editorial` files only after the new page is approved.

## Why it should look better than the reference profile

The reference leads with a dense banner of metrics, then a film, a diagram, an app grid and lists. This direction competes on composition:

| | Reference | Direction C |
| --- | --- | --- |
| First impression | many facts in one raster banner | one name, a lot of space |
| Project openings | Markdown headings | a drawn title and a cropped still for each feature |
| Screenshots | grid of app screens | one large, legible detail per project |
| Phone | one banner image | separate mobile compositions |
| Live proof | video and store links | two things a reader can use in the browser |

It does **not** match the reference on traction, published research or video, and must not imitate them. No user counts, no paper-style results and none of its text or assets. "Looks better" is a hypothesis until checked: compare both pages at 1280 px and 390 px, light and dark, and ask a few people what they remember after five seconds.

## GitHub sanitizer and rendering risks

| Risk | Handling |
| --- | --- |
| `<style>`, `style=`, `class=`, inline `<svg>` stripped or printed | All styling lives in asset files. Today's README still has `style=` on its link buttons, which has no effect. |
| No web fonts inside image SVGs | Outlined display type; short system-sans lines only. |
| No margins or full-bleed layout | "Full-bleed" means `width="100%"` of the profile column, never the window. Space is baked into `viewBox`es. |
| `<img>` is auto-linked to its own file | Wrap each still in an `<a>` to the product. A linked `<picture>` survived GitHub's Markdown API in a test for this brief. |
| `<source>` order and combined width plus theme queries | Put mobile-dark first, as the README does now; verify on a phone browser and in the GitHub mobile app, which may differ. |
| Text in images is invisible to search and selection | Every title is repeated as a Markdown heading or link; `alt` describes the picture. A heading directly under its drawn title looks doubled, so put the project name in the links line instead of a second large heading. |
| Branch preview differs from the profile column | Check the candidate on the branch view, then at the profile width, before approval. |
| GitHub adds rules under `#` and `##` | Use `###` or images inside features; keep `##` for the back-section breaks. |
| Collapsed `<details>` hides proof | Links, caveats and the live demos stay outside. |

## Cost and trade-offs

- More asset work than the other options in `DESIGN_PROPOSALS.md`: 16 SVGs and 5 stills.
- Outlined lettering cannot be edited by hand; a wording change means regenerating.
- The page is longer. If it must shrink, merge System Down into the Index and keep two features.
- Stills go stale when the apps change; record the source commit for each.

## Acceptance checks

1. Nothing outside the constructs listed as kept in `TOOL_DECISIONS.md` §1.
2. Name, role sought, one release link and one live link readable at the top of the README at 390 px, both themes.
3. Versions appear only in Markdown and only where a release exists (CareerPilot `v1.0.0`, StrikeCaller `v1.4.0`, EquityTrace `v0.3.2`).
4. Role and caveat wording carried over from the candidate README and `CLAIMS_AUDIT.md` without strengthening.
5. All links resolve; asset sizes measured against the budget.
