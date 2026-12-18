<p align="center"><picture><source media="(prefers-reduced-motion: reduce) and (max-width: 600px) and (prefers-color-scheme: dark)" srcset="./assets/living/hero-mobile-dark-static.webp"><source media="(prefers-reduced-motion: reduce) and (max-width: 600px)" srcset="./assets/living/hero-mobile-light-static.webp"><source media="(prefers-reduced-motion: reduce) and (prefers-color-scheme: dark)" srcset="./assets/living/hero-desktop-dark-static.webp"><source media="(prefers-reduced-motion: reduce)" srcset="./assets/living/hero-desktop-light-static.webp"><source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="./assets/living/hero-mobile-dark.webp"><source media="(max-width: 600px)" srcset="./assets/living/hero-mobile-light.webp"><source media="(prefers-color-scheme: dark)" srcset="./assets/living/hero-desktop-dark.webp"><source media="(prefers-color-scheme: light)" srcset="./assets/living/hero-desktop-light.webp"><img src="./assets/living/hero-desktop-light-static.webp" alt="Manpreet Singh — software systems, AI and quantitative research" width="810"></picture></p>

<p align="center"><b>Computer Science student focused on software systems, applied AI and quantitative research.</b><br>I build tools that keep their evidence: point-in-time financial data, simulator-scored model experiments,<br>and integrations that record what actually happened.<br><sub>De Anza College → San José State University · Spring 2027 transfer</sub></p>

<p align="center"><img src="./assets/arcade/ui/divider.webp" width="810" alt=""></p>

<p align="center"><a href="https://github.com/ManpreetS2/EquityTrace"><picture><source media="(prefers-reduced-motion: reduce) and (max-width: 600px)" srcset="./assets/arcade/equitytrace-mobile-static.webp"><source media="(prefers-reduced-motion: reduce)" srcset="./assets/arcade/equitytrace-static.webp"><source media="(max-width: 600px)" srcset="./assets/arcade/equitytrace-mobile.webp"><img src="./assets/arcade/equitytrace.webp" width="810" alt="EquityTrace: a retro workstation reads SEC filings; a bronze as-of line on an emerald screen reveals only facts that were already public, factor bars and a ranking update, then a sample backtest draws gains and losses. The architecture rail below lights SEC, DuckDB, as-of filter and backtest in turn. Illustrative data."></picture></a></p>

### <img src="./assets/arcade/ui/plate-01.webp" width="26" height="16" alt="01"> [EquityTrace](https://github.com/ManpreetS2/EquityTrace)
Point-in-time SEC fundamentals research: filings in, look-ahead-free factors and backtests out.

**Core engineering**
- Every fact keeps its SEC acceptance time; every query filters on `available_at <= as_of`.
- A missing acceptance time falls back to the end of the filing day, never the start.
- Raw XBRL tags map to canonical statements; conflicts resolve deterministically, with provenance.
- Backtests are weight-return with transparent costs; they never invent fill prices or share counts.

**Stack:** Python 3.12 · DuckDB · Polars · Pydantic · Typer · pytest · mypy (strict)<br>
**Status:** [v0.3.2](https://github.com/ManpreetS2/EquityTrace/releases) · research tool, not investment advice

[Repository](https://github.com/ManpreetS2/EquityTrace) · [Architecture](https://github.com/ManpreetS2/EquityTrace/blob/main/docs/architecture.md) · [Data model](https://github.com/ManpreetS2/EquityTrace/blob/main/docs/data-model.md) · [Factors](https://github.com/ManpreetS2/EquityTrace/blob/main/docs/metrics.md)

<br>

<p align="center"><a href="https://github.com/ManpreetS2/R.E.A.C.T"><picture><source media="(prefers-reduced-motion: reduce)" srcset="./assets/arcade/react-static.webp"><img src="./assets/arcade/react.webp" width="404" alt="R.E.A.C.T.: a lunar lander descends, tilts, fires corrective thrusters and touches down, then the flight rewinds for a replay. The rail lights LLM, simulator, SQLite and replay in turn. Illustrative telemetry."></picture></a>
<a href="https://github.com/ManpreetS2/IntegrationLab"><picture><source media="(prefers-reduced-motion: reduce)" srcset="./assets/arcade/integrationlab-static.webp"><img src="./assets/arcade/integrationlab.webp" width="404" alt="IntegrationLab: packets cross a map of GitHub, Stripe, the API, the database and an SDK; a simulated Stripe failure is scanned node by node and pinned to a support case. The rail lights Stripe, signature check, database and case."></picture></a></p>

### <img src="./assets/arcade/ui/plate-02.webp" width="26" height="16" alt="02"> [R.E.A.C.T.](https://github.com/ManpreetS2/R.E.A.C.T)
Does reward feedback change how a language model revises a controller? A physics simulator keeps score.

**Core engineering**
- Paired runs share seeds and simulator settings, so feedback is the only variable.
- The last valid controller is frozen before sealed held-out starts; held-out scores never re-enter prompts.
- Model proposals pass schema validation before an episode runs; live calls sit behind spend gates.
- Flights are saved as `.flight.json` manifests and replay deterministically.

**Stack:** Python · Gymnasium (Box2D) · ApolloLander physics on Node.js · SQLite · NumPy/SciPy<br>
**Status:** research prototype · pipeline shown with scripted controllers, no model results published

[Repository](https://github.com/ManpreetS2/R.E.A.C.T) · [Interfaces](https://github.com/ManpreetS2/R.E.A.C.T/blob/main/docs/INTERFACES.md) · [Evaluation protocol](https://github.com/ManpreetS2/R.E.A.C.T/blob/main/docs/FINAL_EVALUATION_PROTOCOL.md) · [Limitations](https://github.com/ManpreetS2/R.E.A.C.T/blob/main/docs/LIMITATIONS.md)

### <img src="./assets/arcade/ui/plate-03.webp" width="26" height="16" alt="03"> [IntegrationLab](https://github.com/ManpreetS2/IntegrationLab)
A self-hosted console for investigating third-party integration failures from stored evidence.

**Core engineering**
- GitHub OAuth App with PKCE; tokens stay on the server.
- Stripe webhooks are verified on the raw body and processed in a separate, recorded attempt.
- Simulated failures are labelled and never count toward provider health.
- An empty window reads as unknown, not healthy; p95 is withheld below 20 observations.

**Stack:** FastAPI · SQLAlchemy + Alembic · PostgreSQL · React + TypeScript · Docker Compose<br>
**Status:** local app, not a hosted service

[Repository](https://github.com/ManpreetS2/IntegrationLab) · [Architecture](https://github.com/ManpreetS2/IntegrationLab/blob/main/docs/architecture.md) · [Stripe webhooks](https://github.com/ManpreetS2/IntegrationLab/blob/main/docs/stripe-webhooks.md) · [Failure Lab](https://github.com/ManpreetS2/IntegrationLab/blob/main/docs/failure-lab.md)

<br>

<p align="center"><a href="https://github.com/ManpreetS2/CareerPilot"><picture><source media="(prefers-reduced-motion: reduce)" srcset="./assets/arcade/careerpilot-static.webp"><img src="./assets/arcade/careerpilot.webp" width="404" alt="CareerPilot: résumés ride a conveyor through a violet scanner; the monitor lists matched evidence and a fit bar, then asks for approval. The rail lights résumé, match, fit and you."></picture></a>
<a href="https://github.com/ManpreetS2/PagePulse"><picture><source media="(prefers-reduced-motion: reduce)" srcset="./assets/arcade/pagepulse-static.webp"><img src="./assets/arcade/pagepulse.webp" width="404" alt="PagePulse: six monitors are scanned; cosmetic and off-intent changes are ignored, while the main screen catches a minimum GPA change from 3.20 to 3.40 and raises an alert. The rail lights fetch, facts, diff and alert. Illustrative values."></picture></a></p>

### <img src="./assets/arcade/ui/plate-04.webp" width="26" height="16" alt="04"> [CareerPilot](https://github.com/ManpreetS2/CareerPilot)
A local job-search copilot that ranks roles, drafts materials and never submits for you.

**Core engineering**
- A skill counts only when it appears in stored résumé or posting text.
- Fit is deterministic and explainable, and never needs an LLM; model providers are optional.
- Changing the résumé invalidates its Fit scores and reviewed packages instead of reusing them.
- A Chromium side panel fills Greenhouse and Lever forms; EEO questions and Submit stay with you.

**Stack:** FastAPI · SQLAlchemy + SQLite · React + TypeScript · TanStack Query · Tailwind · Chromium extension<br>
**Status:** [v1.0.0](https://github.com/ManpreetS2/CareerPilot/releases/tag/v1.0.0) · source-visible, runs locally

[Repository](https://github.com/ManpreetS2/CareerPilot) · [Demo video](https://github.com/ManpreetS2/CareerPilot/blob/main/docs/showcase/video/careerpilot-demo.mp4) · [Architecture](https://github.com/ManpreetS2/CareerPilot/blob/main/docs/showcase/architecture.md) · [Hackathon prototype (Devpost)](https://devpost.com/software/careerpilot-vco4nf)

### <img src="./assets/arcade/ui/plate-05.webp" width="26" height="16" alt="05"> [PagePulse](https://github.com/ManpreetS2/PagePulse)
Watches public pages and alerts only when a fact you care about changes.

**Core engineering**
- Compares extracted facts (dates, prices, GPA, availability), not raw text, so a reworded sentence does not alert.
- Intent filtering: a GPA monitor ignores a fee change; an XL-availability monitor ignores Medium.
- Server-side fetches resolve DNS once, reject private addresses and pin the validated address.
- An Evaluation Lab mutates fictional pages to measure missed changes and false alerts.

**Stack:** React + TypeScript + Vite · Tailwind · Express on Node.js · SQLite · Zod · Vitest<br>
**Status:** runs locally · local comparator, no hosted LLM or paid APIs

[Repository](https://github.com/ManpreetS2/PagePulse) · [Evaluation Lab](https://github.com/ManpreetS2/PagePulse#evaluation-lab) · [Guided demo](https://github.com/ManpreetS2/PagePulse#guided-demo-v11)

<br>

<p align="center"><a href="https://github.com/ManpreetS2/StrikeCaller"><picture><source media="(prefers-reduced-motion: reduce)" srcset="./assets/arcade/strikecaller-static.webp"><img src="./assets/arcade/strikecaller.webp" width="404" alt="StrikeCaller: a fighter steps in as the coach calls jab, cross and kick; each strike lands on a heavy bag that swings and settles while the round clock runs. The rail lights combo, rules, pace and voice."></picture></a>
<a href="https://github.com/ManpreetS2/System-Down-Simulator"><picture><source media="(prefers-reduced-motion: reduce)" srcset="./assets/arcade/system-down-static.webp"><img src="./assets/arcade/system-down.webp" width="404" alt="System Down: in a navy server room a cooling fan stops, crimson emergency lights come on, the console raises SEV1, the operator checks logs and metrics, fails over and the fan spins back up as the emergency lighting fades. The rail lights event, reducer and state. An illustration of the game, not real telemetry."></picture></a></p>

### <img src="./assets/arcade/ui/plate-06.webp" width="26" height="16" alt="06"> [StrikeCaller](https://github.com/ManpreetS2/StrikeCaller)
A spoken combo coach for Boxing, Muay Thai and MMA striking that runs in the browser.

**Core engineering**
- Curated combinations come first; generated ones must pass explicit stance, side, range and recovery rules.
- Each technique carries its own execution and recovery timing, so kicks get more time than jabs.
- Calls use Web Speech with on-screen captions as a fallback; bells and tones use Web Audio.
- Workout history lives in IndexedDB; the installable app shell works offline after the first load.

**Stack:** React · TypeScript · Vite · Tailwind · Web Speech + Web Audio · IndexedDB · Vitest + Playwright<br>
**Status:** live web app · no account or backend

[Repository](https://github.com/ManpreetS2/StrikeCaller) · [Live demo](https://manpreets2.github.io/StrikeCaller/) · [Architecture](https://github.com/ManpreetS2/StrikeCaller#architecture)

### <img src="./assets/arcade/ui/plate-07.webp" width="26" height="16" alt="07"> [System Down](https://github.com/ManpreetS2/System-Down-Simulator)
An on-call incident strategy game: triage under a countdown, then read the postmortem.

**Core engineering**
- One reducer owns timers, metric drains, delayed consequences and win/lose conditions.
- Incidents, investigations and rubrics live in data files, not in components.
- Evidence is labelled Confirmed, Indicator, Assumption or Unknown, separating facts from guesses.
- Senior-mode free-text answers are graded in the browser by a deterministic rubric grader.

**Stack:** React 18 · TypeScript (strict) · Vite · Web Audio · GitHub Actions + Pages<br>
**Status:** live web app · no server, database or LLM

[Repository](https://github.com/ManpreetS2/System-Down-Simulator) · [Live demo](https://manpreets2.github.io/System-Down-Simulator/) · [Architecture](https://github.com/ManpreetS2/System-Down-Simulator#architecture) · [Design decisions](https://github.com/ManpreetS2/System-Down-Simulator#design-decisions)

<p align="center"><img src="./assets/arcade/ui/divider.webp" width="810" alt=""></p>

<p align="center"><picture><source media="(prefers-reduced-motion: reduce) and (max-width: 600px)" srcset="./assets/arcade/ui/loadout-mobile-static.webp"><source media="(prefers-reduced-motion: reduce)" srcset="./assets/arcade/ui/loadout-desktop-static.webp"><source media="(max-width: 600px)" srcset="./assets/arcade/ui/loadout-mobile.webp"><img src="./assets/arcade/ui/loadout-desktop.webp" width="810" alt="Loadout, grouped by role. Language: Python, TypeScript. Services: FastAPI, Pydantic, Node.js. Data: PostgreSQL, SQLite, DuckDB, Polars. Interface: React, Vite, Tailwind. Delivery: Docker, GitHub Actions, pytest. Selecting each one lights the numbered projects that use it."></picture></p>

- **Languages:** Python · TypeScript · SQL
- **Backend & APIs:** FastAPI · Pydantic · SQLAlchemy + Alembic · Express on Node.js · Typer · Zod · OAuth 2.0 (PKCE) · Stripe webhooks
- **Databases & Data Processing:** PostgreSQL · SQLite · DuckDB · Polars · NumPy/SciPy · SEC XBRL
- **Frontend:** React · Vite · Tailwind CSS · TanStack Query · Chromium extensions · Web Speech + Web Audio · IndexedDB
- **Testing & Research:** pytest · Vitest · Playwright · Gymnasium (Box2D)
- **Infrastructure & Delivery:** Docker + Compose · GitHub Actions · GitHub Pages · uv · Ruff · mypy

**Engineering methods:** point-in-time data · paired-seed experiments with sealed held-out evaluation · deterministic replays · evidence provenance

<p align="center"><picture><source media="(prefers-reduced-motion: reduce) and (max-width: 600px)" srcset="./assets/arcade/ui/footer-mobile-static.webp"><source media="(prefers-reduced-motion: reduce)" srcset="./assets/arcade/ui/footer-desktop-static.webp"><source media="(max-width: 600px)" srcset="./assets/arcade/ui/footer-mobile.webp"><img src="./assets/arcade/ui/footer-desktop.webp" width="810" alt="Closing scene: the BMW from the opening starts up and drives off down the garage, the lights go out, a shutter rolls down and reads: see you at the next build."></picture></p>

<p align="center"><a href="https://github.com/ManpreetS2">GitHub</a> · <a href="https://github.com/ManpreetS2?tab=repositories">Repositories</a> · <a href="https://www.linkedin.com/in/manpreet-singh-1018b3299/">LinkedIn</a> · <a href="mailto:manpreetsm2@gmail.com">Email</a></p>
