<!-- Profile portfolio — Portfolio 2.1 compact editorial (candidate). -->

<div align="center">

<picture>
  <source media="(max-width: 500px) and (prefers-color-scheme: dark)" srcset="assets/editorial/mobile/dark/cover-monument.svg"/>
  <source media="(max-width: 500px)" srcset="assets/editorial/mobile/light/cover-monument.svg"/>
  <source media="(prefers-color-scheme: dark)" srcset="assets/editorial/dark/cover-monument.svg"/>
  <img src="assets/editorial/light/cover-monument.svg" alt="Manpreet Singh — software engineering, AI systems, fintech" width="100%"/>
</picture>

**Manpreet Singh** · Software engineering, AI systems, and fintech

Seeking **software engineering** and **solutions engineering** internships · CS — De Anza → SJSU (Spring 2027)

**Focus:** full-stack engineering · applied AI · quantitative research — backend systems through user-facing products.

**Proof:** [CareerPilot v1.0.0](https://github.com/ManpreetS2/CareerPilot/releases/tag/v1.0.0) · [StrikeCaller demo](https://manpreets2.github.io/StrikeCaller/) · [StrikeCaller v1.4.0](https://github.com/ManpreetS2/StrikeCaller/releases/tag/v1.4.0) · [PagePulse](https://github.com/ManpreetS2/PagePulse) (repo; no release tag)

<p align="center">
<a href="https://www.linkedin.com/in/manpreet-singh-1018b3299/"><b>LinkedIn</b></a> &nbsp;·&nbsp;
<a href="mailto:manpreetsm2@gmail.com"><b>Email</b></a> &nbsp;·&nbsp;
<a href="https://github.com/ManpreetS2?tab=repositories"><b>Repositories</b></a>
</p>

</div>

## Selected work

### CareerPilot — explainable job-match workspace

Deterministic **Fit** scoring with source-traced evidence and explicit unknowns — materials the candidate can approve, not opaque auto-submit.

**Role:** Primary author · Fit pipeline in [`scoring_orchestrator.py`](https://github.com/ManpreetS2/CareerPilot/blob/main/backend/services/scoring_orchestrator.py) · [v1.0.0](https://github.com/ManpreetS2/CareerPilot/releases/tag/v1.0.0) · [repo](https://github.com/ManpreetS2/CareerPilot) · [demo video](https://github.com/ManpreetS2/CareerPilot/blob/main/docs/showcase/video/careerpilot-demo.mp4)

*Screenshots use synthetic sample data. Source-visible portfolio project — not an open-source licence and not a hosted SaaS.*

<a href="https://github.com/ManpreetS2/CareerPilot"><img src="https://raw.githubusercontent.com/ManpreetS2/CareerPilot/main/docs/showcase/screenshots/02-discover.webp" width="100%" alt="CareerPilot Discover — match verdict with synthetic sample data"/></a>

<details>
<summary><b>Architecture, evidence UI, engineering notes</b></summary>

<p align="center"><img src="assets/editorial/flagship-detail-side.webp" width="100%" alt="CareerPilot evidence and preparation workflows — synthetic sample data"/></p>

- Fingerprint invalidation of stale recommendations/drafts
- User-scoped data; Greenhouse/Lever assistance never auto-submits

<p align="center"><a href="https://github.com/ManpreetS2/CareerPilot/blob/main/docs/showcase/architecture/careerpilot-architecture.svg"><img src="https://raw.githubusercontent.com/ManpreetS2/CareerPilot/main/docs/showcase/architecture/careerpilot-architecture.svg" width="100%" alt="CareerPilot architecture diagram"/></a></p>

</details>

### Live demos

<table>
<tr>
<td width="50%" valign="top">

**StrikeCaller** — local-first striking coach (activity, not technique accuracy).

[Live](https://manpreets2.github.io/StrikeCaller/) · [v1.4.0](https://github.com/ManpreetS2/StrikeCaller/releases/tag/v1.4.0) · [repo](https://github.com/ManpreetS2/StrikeCaller)

Sole author · [`sessionEngine.ts`](https://github.com/ManpreetS2/StrikeCaller/blob/main/src/engines/sessionEngine.ts)

<a href="https://manpreets2.github.io/StrikeCaller/"><img src="https://raw.githubusercontent.com/ManpreetS2/StrikeCaller/main/docs/screenshots/03-session-desktop.png" width="100%" alt="StrikeCaller training session"/></a>

</td>
<td width="50%" valign="top">

**System Down** — on-call triage simulator · **12** scenarios · MIT.

[Live](https://manpreets2.github.io/System-Down-Simulator/) · [repo](https://github.com/ManpreetS2/System-Down-Simulator)

Sole author · [`incidents.ts`](https://github.com/ManpreetS2/System-Down-Simulator/blob/main/src/data/incidents.ts)

*UI metrics are in-game simulation values.*

<a href="https://manpreets2.github.io/System-Down-Simulator/"><img src="assets/editorial/systemdown-incident-crop.webp" width="100%" alt="System Down incident triage (simulation crop)"/></a>

</td>
</tr>
</table>

<details>
<summary><b>More screens — StrikeCaller + System Down</b></summary>

<table>
<tr>
<td width="50%"><img src="https://raw.githubusercontent.com/ManpreetS2/StrikeCaller/main/docs/screenshots/05-builder-desktop.png" alt="StrikeCaller combination builder"/></td>
<td width="50%"><img src="https://raw.githubusercontent.com/ManpreetS2/StrikeCaller/main/docs/screenshots/08-session-mobile.png" alt="StrikeCaller mobile session"/></td>
</tr>
</table>

v1.4.0 ships boxing + Muay Thai (**225** combinations per release notes). Current `main` adds MMA striking tests (**300** across three disciplines) in [`mmaStriking.v15.test.tsx`](https://github.com/ManpreetS2/StrikeCaller/blob/main/src/test/mmaStriking.v15.test.tsx). Live site tracks `main` (may differ from the tag).

<a href="https://manpreets2.github.io/System-Down-Simulator/"><img src="https://raw.githubusercontent.com/ManpreetS2/System-Down-Simulator/main/docs/screenshots/incident-dashboard.png" width="100%" alt="Full System Down dashboard — in-game stats only"/></a>

</details>

### Evidence systems

| Project | One line | Check |
|---|---|---|
| **[PagePulse](https://github.com/ManpreetS2/PagePulse)** | Substantive page-change monitor with DNS-pinned fetch + confirmed scope | Repo / README (no release tag) |
| **[IntegrationLab](https://github.com/ManpreetS2/IntegrationLab)** | Self-hosted integration diagnostics (webhooks, OAuth, audit trail) | Repo — screenshots are staged local data |
| **[EquityTrace](https://github.com/ManpreetS2/EquityTrace)** | Point-in-time SEC research + reproducible backtests (**v0.3.2**) | [Release](https://github.com/ManpreetS2/EquityTrace/releases) — **not investment advice** |

<details>
<summary><b>Screenshots — PagePulse + IntegrationLab</b></summary>

<a href="https://github.com/ManpreetS2/PagePulse"><img src="https://raw.githubusercontent.com/ManpreetS2/PagePulse/main/docs/screenshots/dashboard.png" width="100%" alt="PagePulse monitoring dashboard"/></a>

<a href="https://github.com/ManpreetS2/IntegrationLab"><img src="https://raw.githubusercontent.com/ManpreetS2/IntegrationLab/main/design/stage2/overview-light-desktop.png" width="100%" alt="IntegrationLab staged evidence dashboard"/></a>

</details>

### Research prototypes

- **[Minecraft AI Civilization](https://github.com/ManpreetS2/Minecraft-Ai-Civilization)** — persistent agents / bounded tools in Minecraft · **no verified public multi-agent live demo yet** · [charter](https://github.com/ManpreetS2/Minecraft-Ai-Civilization/blob/main/project.md)
- **[R.E.A.C.T.](https://github.com/ManpreetS2/R.E.A.C.T)** — offline LLM-controller harness with sealed held-out eval · **no published rankings / production deploy** · [architecture](https://github.com/ManpreetS2/R.E.A.C.T#architecture)
- **[Agent Mindmap](https://github.com/ManpreetS2/agent-mindmap)** — read-only ledger/GitHub observability via local `gh` · **not hosted; does not store credentials**

<details>
<summary><b>System map (optional overview)</b></summary>

<picture>
  <source media="(max-width: 500px) and (prefers-color-scheme: dark)" srcset="assets/editorial/mobile/dark/system-map.svg"/>
  <source media="(max-width: 500px)" srcset="assets/editorial/mobile/light/system-map.svg"/>
  <source media="(prefers-color-scheme: dark)" srcset="assets/editorial/dark/system-map.svg"/>
  <img src="assets/editorial/light/system-map.svg" alt="System map — CareerPilot connected to products, integrations, AI experimentation, and quant research" width="100%"/>
</picture>

</details>

## Toolkit

<picture>
  <source media="(max-width: 500px) and (prefers-color-scheme: dark)" srcset="assets/editorial/mobile/dark/toolkit.svg"/>
  <source media="(max-width: 500px)" srcset="assets/editorial/mobile/light/toolkit.svg"/>
  <source media="(prefers-color-scheme: dark)" srcset="assets/editorial/dark/toolkit.svg"/>
  <img src="assets/editorial/light/toolkit.svg" alt="Technical toolkit — languages, backend, frontend, data, engineering tooling" width="100%"/>
</picture>

**Java:** [JavaBankingSystem](https://github.com/ManpreetS2/JavaBankingSystem) (Java, JavaFX, JUnit) · Open to SE / solutions engineering internships.

<p align="center">
<a href="https://www.linkedin.com/in/manpreet-singh-1018b3299/"><b>LinkedIn</b></a> &nbsp;·&nbsp;
<a href="mailto:manpreetsm2@gmail.com"><b>Email</b></a> &nbsp;·&nbsp;
<a href="https://github.com/ManpreetS2?tab=repositories"><b>Repositories</b></a>
</p>

<picture>
  <source media="(max-width: 500px) and (prefers-color-scheme: dark)" srcset="assets/editorial/mobile/dark/footer.svg"/>
  <source media="(max-width: 500px)" srcset="assets/editorial/mobile/light/footer.svg"/>
  <source media="(prefers-color-scheme: dark)" srcset="assets/editorial/dark/footer.svg"/>
  <img src="assets/editorial/light/footer.svg" alt="Manpreet Singh — open to software engineering internships. Bay Area · De Anza → SJSU / 2027." width="100%"/>
</picture>
