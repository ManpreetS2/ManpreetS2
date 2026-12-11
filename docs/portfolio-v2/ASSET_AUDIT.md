# Portfolio v2 asset and link audit

Checked: 2026-12-11 05:00 UTC  
Readme commit: `a7b15af5efffebcf34fb94e7b20343981c4adab5`

## Findings

- **404:** [StrikeCaller v1.5.0 release](https://github.com/ManpreetS2/StrikeCaller/releases/tag/v1.5.0).
- **404:** [System Down live demo](https://manpreets2.github.io/system-down-simulator/).
- **HTTP 999:** [LinkedIn profile](https://www.linkedin.com/in/manpreet-singh-1018b3299/) returned an access restriction to the automated request; this does not establish whether the profile is broken.
- **Email:** `mailto:manpreetsm2@gmail.com` is syntactically present; mailbox delivery and ownership were not tested.

## Local assets

All 25 unique README `assets/**` references exist as regular files:

- `assets/editorial/dark/hero.svg`
- `assets/editorial/dark/link-email.svg`
- `assets/editorial/dark/link-linkedin.svg`
- `assets/editorial/dark/link-repos.svg`
- `assets/editorial/dark/s01.svg`
- `assets/editorial/dark/whoami.svg`
- `assets/editorial/flagship-detail-side.webp`
- `assets/editorial/light/hero.svg`
- `assets/editorial/light/link-email.svg`
- `assets/editorial/light/link-linkedin.svg`
- `assets/editorial/light/link-repos.svg`
- `assets/editorial/light/s01.svg`
- `assets/editorial/light/whoami.svg`
- `assets/editorial/mobile/dark/hero.svg`
- `assets/editorial/mobile/dark/link-email.svg`
- `assets/editorial/mobile/dark/link-linkedin.svg`
- `assets/editorial/mobile/dark/link-repos.svg`
- `assets/editorial/mobile/dark/s01.svg`
- `assets/editorial/mobile/dark/whoami.svg`
- `assets/editorial/mobile/light/hero.svg`
- `assets/editorial/mobile/light/link-email.svg`
- `assets/editorial/mobile/light/link-linkedin.svg`
- `assets/editorial/mobile/light/link-repos.svg`
- `assets/editorial/mobile/light/s01.svg`
- `assets/editorial/mobile/light/whoami.svg`

## HTTP results

GET requests made with system curl, following redirects (30-second timeout). Status codes and response content types are recorded below. GitHub blob responses establish page availability, not playback or visual correctness. The R.E.A.C.T. `#architecture` target was also checked against its README heading.

- **200** `text/html;` — charset=utf-8 https://github.com/ManpreetS2/CareerPilot
- **200** `text/html;` — charset=utf-8 https://github.com/ManpreetS2/CareerPilot/blob/main/docs/showcase/architecture/careerpilot-architecture.svg
- **200** `text/html;` — charset=utf-8 https://github.com/ManpreetS2/CareerPilot/blob/main/docs/showcase/video/careerpilot-demo.mp4
- **200** `text/html;` — charset=utf-8 https://github.com/ManpreetS2/CareerPilot/releases/tag/v1.0.0
- **200** `text/html;` — charset=utf-8 https://github.com/ManpreetS2/EquityTrace
- **200** `text/html;` — charset=utf-8 https://github.com/ManpreetS2/IntegrationLab
- **200** `text/html;` — charset=utf-8 https://github.com/ManpreetS2/Minecraft-Ai-Civilization
- **200** `text/html;` — charset=utf-8 https://github.com/ManpreetS2/Minecraft-Ai-Civilization/blob/main/project.md
- **200** `text/html;` — charset=utf-8 https://github.com/ManpreetS2/PagePulse
- **200** `text/html;` — charset=utf-8 https://github.com/ManpreetS2/R.E.A.C.T
- **200** `text/html;` — charset=utf-8 https://github.com/ManpreetS2/R.E.A.C.T#architecture
- **200** `text/html;` — charset=utf-8 https://github.com/ManpreetS2/StrikeCaller
- **404** `text/html;` — charset=utf-8 https://github.com/ManpreetS2/StrikeCaller/releases/tag/v1.5.0
- **200** `text/html;` — charset=utf-8 https://github.com/ManpreetS2/System-Down-Simulator
- **200** `text/html;` — charset=utf-8 https://github.com/ManpreetS2/agent-mindmap
- **200** `text/html;` — charset=utf-8 https://github.com/ManpreetS2?tab=repositories
- **200** `image/svg+xml;charset=utf-8` — https://img.shields.io/badge/EquityTrace-SEC%20filings%20%7C%20Factors%20%7C%20Backtests-334155?style=for-the-badge
- **200** `text/html;` — charset=utf-8 https://manpreets2.github.io/StrikeCaller/
- **404** `text/html;` — charset=utf-8 https://manpreets2.github.io/system-down-simulator/
- **200** `image/webp` — https://raw.githubusercontent.com/ManpreetS2/CareerPilot/main/docs/showcase/screenshots/02-discover.webp
- **200** `image/png` — https://raw.githubusercontent.com/ManpreetS2/IntegrationLab/main/design/stage2/overview-light-desktop.png
- **200** `image/png` — https://raw.githubusercontent.com/ManpreetS2/PagePulse/main/docs/screenshots/dashboard.png
- **200** `image/png` — https://raw.githubusercontent.com/ManpreetS2/StrikeCaller/main/docs/screenshots/01-home-desktop.png
- **200** `image/png` — https://raw.githubusercontent.com/ManpreetS2/StrikeCaller/main/docs/screenshots/03-session-desktop.png
- **200** `image/png` — https://raw.githubusercontent.com/ManpreetS2/StrikeCaller/main/docs/screenshots/05-builder-desktop.png
- **200** `image/png` — https://raw.githubusercontent.com/ManpreetS2/System-Down-Simulator/main/docs/screenshots/incident-dashboard.png
- **999** `text/html` — https://www.linkedin.com/in/manpreet-singh-1018b3299/

Checks do not verify image rendering, video playback, link destination content, email delivery, or access from every region or account.

## Recruiter change #5 re-check (2026-12-11 UTC)

Rechecked every outbound URL in the candidate README; all returned **200** except LinkedIn **999** (unchanged). Ownership deep links (`scoring_orchestrator.py`, `sessionEngine.ts`, `mmaStriking.v15.test.tsx`) returned **200**. Contributor evidence and role wording: [OWNERSHIP_AND_FRESHNESS.md](OWNERSHIP_AND_FRESHNESS.md).

## Link corrections

- Replaced the unavailable StrikeCaller v1.5.0 release link with the published [v1.4.0 release](https://github.com/ManpreetS2/StrikeCaller/releases/tag/v1.4.0), and removed v1.5.0 claims. A follow-up GET returned **200**.
- Corrected the case-sensitive [System Down demo URL](https://manpreets2.github.io/System-Down-Simulator/); a follow-up GET returned **200**.
