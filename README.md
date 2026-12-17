<p align="center"><picture><source media="(prefers-reduced-motion: reduce) and (max-width: 600px) and (prefers-color-scheme: dark)" srcset="./assets/living/hero-mobile-dark-static.webp"><source media="(prefers-reduced-motion: reduce) and (max-width: 600px)" srcset="./assets/living/hero-mobile-light-static.webp"><source media="(prefers-reduced-motion: reduce) and (prefers-color-scheme: dark)" srcset="./assets/living/hero-desktop-dark-static.webp"><source media="(prefers-reduced-motion: reduce)" srcset="./assets/living/hero-desktop-light-static.webp"><source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="./assets/living/hero-mobile-dark.webp"><source media="(max-width: 600px)" srcset="./assets/living/hero-mobile-light.webp"><source media="(prefers-color-scheme: dark)" srcset="./assets/living/hero-desktop-dark.webp"><source media="(prefers-color-scheme: light)" srcset="./assets/living/hero-desktop-light.webp"><img src="./assets/living/hero-desktop-light-static.webp" alt="Manpreet Singh — software systems, AI and quantitative research" width="810"></picture></p>

<p align="center">I build systems that keep their evidence: data that is correct as of a point in time,<br>experiments scored by a simulator instead of a model, and tools that never pass off a guess as an observation.<br><sub>De Anza College → San José State University · Spring 2027 transfer</sub></p>

<p align="center"><img src="./assets/arcade/ui/divider.webp" width="810" alt=""></p>

<p align="center"><a href="https://github.com/ManpreetS2/EquityTrace"><picture><source media="(prefers-reduced-motion: reduce) and (max-width: 600px)" srcset="./assets/arcade/equitytrace-mobile-static.webp"><source media="(prefers-reduced-motion: reduce)" srcset="./assets/arcade/equitytrace-static.webp"><source media="(max-width: 600px)" srcset="./assets/arcade/equitytrace-mobile.webp"><img src="./assets/arcade/equitytrace.webp" width="810" alt="EquityTrace: a retro workstation reads SEC filings; a bronze as-of line on an emerald screen reveals only facts that were already public, factor bars and a ranking update, then a sample backtest draws gains and losses. The architecture rail below lights SEC, DuckDB, as-of filter and backtest in turn. Illustrative data."></picture></a></p>

**01 · [EquityTrace](https://github.com/ManpreetS2/EquityTrace)** — point-in-time SEC fundamentals research
- **Purpose:** turns official SEC filings into point-in-time statements, transparent factors and reproducible research backtests.
- **Engineering:** every fact keeps its SEC acceptance time as `available_at`, and every query filters on `available_at <= as_of`. A missing acceptance time falls back to the end of the filing day, never the start, so no backtest sees a number before it was public.
- **Stack:** Python 3.12 · DuckDB · Polars · Pydantic · Typer · pytest · mypy (strict)
- **Status:** [v0.3.2](https://github.com/ManpreetS2/EquityTrace/releases) · research tool, not investment advice
- **Explore:** [Architecture](https://github.com/ManpreetS2/EquityTrace/blob/main/docs/architecture.md) · [Data model](https://github.com/ManpreetS2/EquityTrace/blob/main/docs/data-model.md) · [Factors](https://github.com/ManpreetS2/EquityTrace/blob/main/docs/metrics.md)

<p align="center"><a href="https://github.com/ManpreetS2/R.E.A.C.T"><picture><source media="(prefers-reduced-motion: reduce)" srcset="./assets/arcade/react-static.webp"><img src="./assets/arcade/react.webp" width="404" alt="R.E.A.C.T.: a lunar lander descends, tilts, fires corrective thrusters and touches down, then the flight rewinds for a replay. The rail lights LLM, simulator, SQLite and replay in turn. Illustrative telemetry."></picture></a>
<a href="https://github.com/ManpreetS2/IntegrationLab"><picture><source media="(prefers-reduced-motion: reduce)" srcset="./assets/arcade/integrationlab-static.webp"><img src="./assets/arcade/integrationlab.webp" width="404" alt="IntegrationLab: packets cross a map of GitHub, Stripe, the API, the database and an SDK; a simulated Stripe failure is scanned node by node and pinned to a support case. The rail lights Stripe, signature check, database and case."></picture></a></p>

**02 · [R.E.A.C.T.](https://github.com/ManpreetS2/R.E.A.C.T)** — does reward feedback change how a model revises a controller?
- **Purpose:** a language model revises a constrained lunar-lander controller in context, and a physics simulator assigns every score.
- **Engineering:** the last valid controller is frozen before sealed held-out starts, held-out scores never re-enter prompts, and paired runs share seeds so feedback is the only variable.
- **Stack:** Python · Gymnasium (Box2D) · ApolloLander on Node.js · SQLite · NumPy/SciPy
- **Status:** research prototype · pipeline shown with scripted controllers, no model results published
- **Explore:** [Interfaces](https://github.com/ManpreetS2/R.E.A.C.T/blob/main/docs/INTERFACES.md) · [Evaluation protocol](https://github.com/ManpreetS2/R.E.A.C.T/blob/main/docs/FINAL_EVALUATION_PROTOCOL.md) · [Limitations](https://github.com/ManpreetS2/R.E.A.C.T/blob/main/docs/LIMITATIONS.md)

**03 · [IntegrationLab](https://github.com/ManpreetS2/IntegrationLab)** — investigating integration failures with stored evidence
- **Purpose:** connects a GitHub OAuth App (PKCE), verifies signed Stripe test-mode webhooks on the raw body, runs labeled failure simulations and records what SDKs report.
- **Engineering:** evidence keeps its source: a simulation never counts toward provider health, and a window with no data reads as unknown, not healthy.
- **Stack:** FastAPI · SQLAlchemy + Alembic · PostgreSQL · React + TypeScript · Docker Compose
- **Status:** local app, not a hosted service
- **Explore:** [Architecture](https://github.com/ManpreetS2/IntegrationLab/blob/main/docs/architecture.md) · [Stripe webhooks](https://github.com/ManpreetS2/IntegrationLab/blob/main/docs/stripe-webhooks.md) · [Failure Lab](https://github.com/ManpreetS2/IntegrationLab/blob/main/docs/failure-lab.md) · [External acceptance](https://github.com/ManpreetS2/IntegrationLab/blob/main/docs/external-acceptance.md)

<p align="center"><a href="https://github.com/ManpreetS2/CareerPilot"><picture><source media="(prefers-reduced-motion: reduce)" srcset="./assets/arcade/careerpilot-static.webp"><img src="./assets/arcade/careerpilot.webp" width="404" alt="CareerPilot: résumés ride a conveyor through a violet scanner; the monitor lists matched evidence and a fit bar, then asks for approval. The rail lights résumé, match, fit and you."></picture></a>
<a href="https://github.com/ManpreetS2/PagePulse"><picture><source media="(prefers-reduced-motion: reduce)" srcset="./assets/arcade/pagepulse-static.webp"><img src="./assets/arcade/pagepulse.webp" width="404" alt="PagePulse: six monitors are scanned; cosmetic and off-intent changes are ignored, while the main screen catches a minimum GPA change from 3.20 to 3.40 and raises an alert. The rail lights fetch, facts, diff and alert. Illustrative values."></picture></a></p>

**04 · [CareerPilot](https://github.com/ManpreetS2/CareerPilot)** — a local job-search copilot that never submits for you
- **Purpose:** turns a résumé into a grounded profile, ranks jobs with a deterministic, explainable Fit score and drafts materials that stay drafts until approved.
- **Engineering:** a skill counts only if it appears in stored résumé or posting text, and a changed résumé invalidates its scores and reviewed packages instead of reusing them.
- **Stack:** FastAPI · SQLAlchemy + SQLite · React + TypeScript · Tailwind · Chromium extension
- **Status:** v1.0.0, source-visible
- **Explore:** [Demo video](https://github.com/ManpreetS2/CareerPilot/blob/main/docs/showcase/video/careerpilot-demo.mp4) · [Architecture](https://github.com/ManpreetS2/CareerPilot/blob/main/docs/showcase/architecture.md) · [Hackathon prototype (Devpost)](https://devpost.com/software/careerpilot-vco4nf)

**05 · [PagePulse](https://github.com/ManpreetS2/PagePulse)** — alerts only when a fact you care about changes
- **Purpose:** saves a baseline of the section you confirm and compares extracted facts, not raw text, so rewording and boilerplate never alert.
- **Engineering:** server-side fetches resolve DNS once, reject private addresses and pin the connection to the validated address so DNS cannot rebind mid-request.
- **Stack:** React + TypeScript + Vite · Tailwind · Express on Node.js · SQLite
- **Status:** runs locally · local comparator rather than a hosted LLM
- **Explore:** [Evaluation Lab](https://github.com/ManpreetS2/PagePulse#evaluation-lab) · [Guided demo](https://github.com/ManpreetS2/PagePulse#guided-demo-v11)

<p align="center"><a href="https://github.com/ManpreetS2/StrikeCaller"><picture><source media="(prefers-reduced-motion: reduce)" srcset="./assets/arcade/strikecaller-static.webp"><img src="./assets/arcade/strikecaller.webp" width="404" alt="StrikeCaller: a fighter steps in as the coach calls jab, cross and kick; each strike lands on a heavy bag that swings and settles while the round clock runs. The rail lights combo, rules, pace and voice."></picture></a>
<a href="https://github.com/ManpreetS2/System-Down-Simulator"><picture><source media="(prefers-reduced-motion: reduce)" srcset="./assets/arcade/system-down-static.webp"><img src="./assets/arcade/system-down.webp" width="404" alt="System Down: in a navy server room a cooling fan stops, crimson emergency lights come on, the console raises SEV1, the operator checks logs and metrics, fails over and the fan spins back up as the emergency lighting fades. The rail lights event, reducer and state. An illustration of the game, not real telemetry."></picture></a></p>

**06 · [StrikeCaller](https://github.com/ManpreetS2/StrikeCaller)** — a spoken combo coach for Boxing, Muay Thai and MMA
- **Purpose:** calls curated combinations during timed rounds.
- **Engineering:** a rule-based generator may add new ones only under explicit stance, side, weight-transfer, range and recovery rules, and each technique carries its own timing so kicks get more time than jabs.
- **Stack:** React · TypeScript · Vite · Web Speech + Web Audio · IndexedDB · offline app shell
- **Status:** live web app · no account or backend
- **Explore:** [Live demo](https://manpreets2.github.io/StrikeCaller/) · [Architecture](https://github.com/ManpreetS2/StrikeCaller#architecture)

**07 · [System Down](https://github.com/ManpreetS2/System-Down-Simulator)** — an on-call incident strategy game
- **Purpose:** you triage incidents against a countdown while balancing health, revenue, trust and budget, then read a postmortem.
- **Engineering:** one reducer owns timers, metric drains and delayed consequences; incidents live in data files, and Senior-mode answers are graded in the browser by a deterministic rubric grader.
- **Stack:** React 18 · TypeScript (strict) · Vite · Web Audio · GitHub Actions + Pages
- **Status:** live web app · no server, database or LLM
- **Explore:** [Live demo](https://manpreets2.github.io/System-Down-Simulator/) · [Architecture](https://github.com/ManpreetS2/System-Down-Simulator#architecture) · [Design decisions](https://github.com/ManpreetS2/System-Down-Simulator#design-decisions)

<p align="center"><img src="./assets/arcade/ui/divider.webp" width="810" alt=""></p>

<p align="center"><picture><source media="(prefers-reduced-motion: reduce) and (max-width: 600px)" srcset="./assets/arcade/ui/loadout-mobile-static.webp"><source media="(prefers-reduced-motion: reduce)" srcset="./assets/arcade/ui/loadout-desktop-static.webp"><source media="(max-width: 600px)" srcset="./assets/arcade/ui/loadout-mobile.webp"><img src="./assets/arcade/ui/loadout-desktop.webp" width="810" alt="Loadout, grouped by role. Language: Python, TypeScript. Services: FastAPI, Pydantic, Node.js. Data: PostgreSQL, SQLite, DuckDB, Polars. Interface: React, Vite, Tailwind. Delivery: Docker, GitHub Actions, pytest. Selecting each one lights the numbered projects that use it."></picture></p>

**Language** Python · TypeScript · SQL<br>
**Services** FastAPI · Pydantic · SQLAlchemy + Alembic · Express on Node.js · OAuth (PKCE) · signed webhooks<br>
**Data** PostgreSQL · SQLite · DuckDB · Polars<br>
**Interface** React · Vite · Tailwind CSS · browser extensions · Web Speech + Web Audio<br>
**Evaluation** Gymnasium · deterministic replays · sealed held-out runs<br>
**Delivery** Docker · GitHub Actions · GitHub Pages · pytest · Ruff · mypy

<p align="center"><picture><source media="(prefers-reduced-motion: reduce) and (max-width: 600px)" srcset="./assets/arcade/ui/footer-mobile-static.webp"><source media="(prefers-reduced-motion: reduce)" srcset="./assets/arcade/ui/footer-desktop-static.webp"><source media="(max-width: 600px)" srcset="./assets/arcade/ui/footer-mobile.webp"><img src="./assets/arcade/ui/footer-desktop.webp" width="810" alt="Closing scene: the BMW from the opening starts up and drives off down the garage, the lights go out, a shutter rolls down and reads: see you at the next build."></picture></p>

<p align="center"><a href="https://github.com/ManpreetS2">GitHub</a> · <a href="https://github.com/ManpreetS2?tab=repositories">Repositories</a> · <a href="https://www.linkedin.com/in/manpreet-singh-1018b3299/">LinkedIn</a> · <a href="mailto:manpreetsm2@gmail.com">Email</a></p>
