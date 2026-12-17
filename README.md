<p align="center"><picture><source media="(prefers-reduced-motion: reduce) and (max-width: 600px) and (prefers-color-scheme: dark)" srcset="./assets/living/hero-mobile-dark-static.webp"><source media="(prefers-reduced-motion: reduce) and (max-width: 600px)" srcset="./assets/living/hero-mobile-light-static.webp"><source media="(prefers-reduced-motion: reduce) and (prefers-color-scheme: dark)" srcset="./assets/living/hero-desktop-dark-static.webp"><source media="(prefers-reduced-motion: reduce)" srcset="./assets/living/hero-desktop-light-static.webp"><source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="./assets/living/hero-mobile-dark.webp"><source media="(max-width: 600px)" srcset="./assets/living/hero-mobile-light.webp"><source media="(prefers-color-scheme: dark)" srcset="./assets/living/hero-desktop-dark.webp"><source media="(prefers-color-scheme: light)" srcset="./assets/living/hero-desktop-light.webp"><img src="./assets/living/hero-desktop-light-static.webp" alt="Manpreet Singh — software systems, AI and quantitative research" width="810"></picture></p>

<p align="center"><b>Software systems · AI · Quantitative research</b><br>De Anza College → San José State University · Spring 2027 transfer</p>

## Engineering profile

I build software that keeps its evidence: data that is correct as of a point in time, experiments scored by a simulator instead of a model, and tools that never present a guess as an observation. The same habits run through the projects below.

- **Time-correct data:** EquityTrace filters every SEC fact by `available_at <= as_of`, so a backtest never sees a filing before it was public.
- **Controlled evaluation:** R.E.A.C.T. freezes a controller before sealed held-out runs, keeps held-out scores out of prompts, and replays flights deterministically.
- **Evidence with provenance:** IntegrationLab keeps provider calls, webhook deliveries, simulations and SDK reports apart. PagePulse alerts only with verbatim old and new evidence.
- **People stay in control:** CareerPilot scores fit deterministically and drafts materials, but never submits an application.

<p align="center"><img src="./assets/arcade/ui/divider.webp" width="810" alt=""></p>

## Flagship systems

### [EquityTrace](https://github.com/ManpreetS2/EquityTrace): point-in-time SEC fundamentals research

<p align="center"><a href="https://github.com/ManpreetS2/EquityTrace"><picture><source media="(prefers-reduced-motion: reduce)" srcset="./assets/arcade/equitytrace-static.webp"><img src="./assets/arcade/equitytrace.webp" alt="EquityTrace card: a retro workstation reads SEC filings, a red as-of line reveals only facts that were already public, factor bars and a ranking update, then a sample backtest curve draws gains and losses. Illustrative data." width="810"></picture></a></p>

Turns official SEC filings into point-in-time financial statements, transparent fundamental factors and reproducible research backtests. Every normalized value traces back to its SEC concept, filing accession, reporting period and public availability time.

```text
ticker → SEC CIK → submissions + XBRL company facts
  → normalize: Issuer · Security · Filing · Fact
  → DuckDB, every fact stamped with available_at
  → as-of snapshot: available_at <= as_of
  → fundamental factors → company ranking
  → weight-return research backtest with costs
```

**Engineering decision:** A backtest that treats a period-end date as the day a number became known quietly cheats. EquityTrace stores the SEC acceptance time as `available_at` and filters on it everywhere. When the acceptance time is missing, it falls back to the end of the filing day in Eastern time, never the start. Derived values such as free cash flow are computed only when every input exists.<br>
**Stack:** Python 3.12 · DuckDB · Polars · Pydantic · Typer + Rich · HTTPX · pytest · Ruff · mypy (strict)<br>
**Status:** Latest release v0.3.2. v1.0 is in development and not yet released. This is an experimental research tool, not investment advice.<br>
**Evidence:** [Architecture](https://github.com/ManpreetS2/EquityTrace/blob/main/docs/architecture.md) · [Data model](https://github.com/ManpreetS2/EquityTrace/blob/main/docs/data-model.md) · [Factor definitions](https://github.com/ManpreetS2/EquityTrace/blob/main/docs/metrics.md) · [Releases](https://github.com/ManpreetS2/EquityTrace/releases)

### [R.E.A.C.T.](https://github.com/ManpreetS2/R.E.A.C.T): reward-feedback controller experiments

<p align="center"><a href="https://github.com/ManpreetS2/R.E.A.C.T"><picture><source media="(prefers-reduced-motion: reduce)" srcset="./assets/arcade/react-static.webp"><img src="./assets/arcade/react.webp" alt="R.E.A.C.T. card: a lunar lander descends toward a pad, tilts, fires corrective side thrusters, steadies and touches down, then the flight rewinds for a deterministic replay. Illustrative telemetry." width="810"></picture></a></p>

A research prototype that asks whether seeing numerical rewards changes how a language model revises a constrained controller, compared with an otherwise identical no-feedback condition. Adaptation happens in context with fixed model weights, and a physics simulator assigns every score.

```text
YAML config → preflight → ModelClient.propose
  → schema validation → simulator
    (Gymnasium LunarLander · ApolloLander)
  → SQLite: revisions and episodes kept apart
  → freeze last valid controller
  → sealed held-out starts, no model calls
  → reports · deterministic .flight.json replay
```

**Engineering decision:** Development and evaluation are separate stages. The last valid controller is frozen before sealed held-out starts run, and held-out scores never re-enter prompts. Paired configs share simulator settings and seed lists, so the feedback condition is the only thing that differs.<br>
**Stack:** Python · Gymnasium (Box2D) · ApolloLander physics on Node.js · SQLite · PyYAML · NumPy, SciPy and Matplotlib for analysis · pytest<br>
**Status:** Research prototype. The offline pipeline is demonstrated with scripted, non-LLM controllers. No real model adaptation results and no model rankings have been published.<br>
**Evidence:** [Interfaces](https://github.com/ManpreetS2/R.E.A.C.T/blob/main/docs/INTERFACES.md) · [Final evaluation protocol](https://github.com/ManpreetS2/R.E.A.C.T/blob/main/docs/FINAL_EVALUATION_PROTOCOL.md) · [Limitations](https://github.com/ManpreetS2/R.E.A.C.T/blob/main/docs/LIMITATIONS.md)

### [IntegrationLab](https://github.com/ManpreetS2/IntegrationLab): investigating integration failures with stored evidence

<p align="center"><a href="https://github.com/ManpreetS2/IntegrationLab"><picture><source media="(prefers-reduced-motion: reduce)" srcset="./assets/arcade/integrationlab-static.webp"><img src="./assets/arcade/integrationlab.webp" alt="IntegrationLab card: packets travel a network map between GitHub, Stripe, the API, the database and an SDK; a simulated Stripe link fails, beacons flash, a diagnostic scan checks each node, and the evidence is pinned to a support case." width="810"></picture></a></p>

A self-hosted console for investigating integration failures. It connects a GitHub OAuth App, receives signed Stripe test-mode webhooks, runs labeled failure simulations, and records HTTP outcomes that other applications report through Python and Node SDKs.

```text
Stripe webhook → verify signature on the raw body
  → store delivery (a repeat counts as duplicate)
  → process later, as a separate recorded attempt
GitHub OAuth (PKCE) · SDK reports · Failure Lab
  → PostgreSQL → evidence → support case + audit trail
```

**Engineering decision:** Evidence keeps its source. Provider calls, webhook deliveries, simulations and SDK-reported observations are stored and shown separately. A simulation never counts toward provider health, an SDK report is never presented as an independent probe, and a window with no data reads as unknown rather than healthy.<br>
**Stack:** FastAPI · Pydantic · SQLAlchemy · Alembic · PostgreSQL 18 · React 19 + TypeScript + Vite · Docker Compose · GitHub Actions<br>
**Status:** Local portfolio application, not a hosted service. The SDKs are not published. Terraform is validated in CI but has never been applied. Webhook processing is triggered by an operator, with no always-on worker.<br>
**Evidence:** [Architecture](https://github.com/ManpreetS2/IntegrationLab/blob/main/docs/architecture.md) · [Stripe webhooks](https://github.com/ManpreetS2/IntegrationLab/blob/main/docs/stripe-webhooks.md) · [Failure Lab](https://github.com/ManpreetS2/IntegrationLab/blob/main/docs/failure-lab.md) · [External acceptance](https://github.com/ManpreetS2/IntegrationLab/blob/main/docs/external-acceptance.md)

<p align="center"><img src="./assets/arcade/ui/divider.webp" width="810" alt=""></p>

## Applications and experiments

<a href="https://github.com/ManpreetS2/CareerPilot"><picture><source media="(prefers-reduced-motion: reduce)" srcset="./assets/arcade/careerpilot-static.webp"><img src="./assets/arcade/careerpilot.webp" align="right" width="480" alt="CareerPilot card: résumés and folders ride a conveyor through a red scanner gate, the monitor lists matched evidence and a fit bar, then asks for human approval before the packet drops into a review tray."></picture></a>

### [CareerPilot](https://github.com/ManpreetS2/CareerPilot)

A local, self-hostable job-search copilot. It turns a résumé into a grounded profile, ranks jobs with a deterministic, explainable Fit score, and drafts materials that stay drafts until you approve them. It never submits an application.

**Engineering decision:** Fit scoring does not need an LLM, and a skill counts only if it appears in stored résumé or posting text. When the résumé changes, its Fit scores, match evidence and reviewed packages are invalidated instead of reused. LLM providers are optional, and Fit never depends on them.<br>
**Stack:** FastAPI · SQLAlchemy + SQLite · Pydantic · React + TypeScript + Vite · Tailwind · Chromium side-panel extension<br>
**Links:** [Demo video](https://github.com/ManpreetS2/CareerPilot/blob/main/docs/showcase/video/careerpilot-demo.mp4) · [Architecture](https://github.com/ManpreetS2/CareerPilot/blob/main/docs/showcase/architecture.md) · [Earlier hackathon prototype (Devpost)](https://devpost.com/software/careerpilot-vco4nf)<br>
<sub>v1.0.0 release · source-visible, not open source · no hosted demo</sub>

<br clear="all">

<a href="https://github.com/ManpreetS2/PagePulse"><picture><source media="(prefers-reduced-motion: reduce)" srcset="./assets/arcade/pagepulse-static.webp"><img src="./assets/arcade/pagepulse.webp" align="left" width="480" alt="PagePulse card: six monitors are scanned one by one; cosmetic and off-intent changes are tagged ignored, while the main screen compares the baseline and current page, highlights a minimum GPA change from 3.20 to 3.40 and raises an alert."></picture></a>

### [PagePulse](https://github.com/ManpreetS2/PagePulse)

Monitors public webpages for changes that matter to you. You describe what to watch, it saves a baseline of the confirmed section, and on each re-check it alerts only when a matching fact changes, showing old and new values with verbatim evidence.

**Engineering decision:** Server-side fetches resolve DNS once, reject private addresses, and pin the connection to the validated addresses so DNS cannot rebind mid-request. Changes are compared as extracted facts rather than raw text diffs, so rewording and boilerplate do not trigger alerts.<br>
**Stack:** React + TypeScript + Vite · Tailwind · Express on Node.js · SQLite<br>
**Links:** [Evaluation Lab](https://github.com/ManpreetS2/PagePulse#evaluation-lab) · [Guided demo](https://github.com/ManpreetS2/PagePulse#guided-demo-v11)<br>
<sub>runs locally · local semantic comparator, not a hosted LLM · metrics come from a small controlled scenario set</sub>

<br clear="all">

<a href="https://github.com/ManpreetS2/StrikeCaller"><picture><source media="(prefers-reduced-motion: reduce)" srcset="./assets/arcade/strikecaller-static.webp"><img src="./assets/arcade/strikecaller.webp" align="right" width="480" alt="StrikeCaller card: a fighter steps into range as the coach calls jab, cross and kick; each strike lands on a heavy bag that swings on its chain and settles while the round timer runs."></picture></a>

### [StrikeCaller](https://github.com/ManpreetS2/StrikeCaller)

A local-first spoken combo coach for Boxing, Muay Thai and MMA striking. It calls curated combinations during timed rounds and paces them so kicks and committed strikes get more time than jabs.

**Engineering decision:** Curated combinations come first. A rule-based generator may assemble new ones only under explicit compatibility rules for stance, side, weight transfer, range, recovery and exits. Each technique carries its own execution, recovery and transition timing.<br>
**Stack:** React · TypeScript · Vite · Web Speech and Web Audio APIs · IndexedDB + localStorage · offline app shell<br>
**Links:** [Live demo](https://manpreets2.github.io/StrikeCaller/)<br>
<sub>no account or backend · tracks training activity, not technique quality</sub>

<br clear="all">

<a href="https://github.com/ManpreetS2/System-Down-Simulator"><picture><source media="(prefers-reduced-motion: reduce)" srcset="./assets/arcade/system-down-static.webp"><img src="./assets/arcade/system-down.webp" align="left" width="480" alt="System Down card: in a server room, one cooling fan slows and stops, the console raises SEV1, the operator checks logs and metrics, chooses failover, and the fan spins back up. An illustration of the game, not real telemetry."></picture></a>

### [System Down](https://github.com/ManpreetS2/System-Down-Simulator)

A browser strategy game in which you play the on-call engineer. You triage incidents against a countdown while balancing system health, revenue, customer trust and budget, then read a postmortem of your decisions.

**Engineering decision:** One reducer owns timers, investigation, metric drains, delayed consequences and win/lose conditions. Incidents, rubrics and difficulty settings live in data files. Free-text answers in Senior mode are graded in the browser by a deterministic `LocalRubricGrader`, so no API keys are needed.<br>
**Stack:** React 18 · TypeScript (strict) · Vite · Web Audio · localStorage · GitHub Actions + Pages<br>
**Links:** [Live demo](https://manpreets2.github.io/System-Down-Simulator/)<br>
<sub>runs entirely in the browser · no server, database or LLM grader</sub>

<br clear="all">

<p align="center"><img src="./assets/arcade/ui/divider.webp" width="810" alt=""></p>

## Technical loadout

<p align="center"><picture><source media="(prefers-reduced-motion: reduce) and (max-width: 600px)" srcset="./assets/arcade/ui/loadout-mobile-static.webp"><source media="(prefers-reduced-motion: reduce)" srcset="./assets/arcade/ui/loadout-desktop-static.webp"><source media="(max-width: 600px)" srcset="./assets/arcade/ui/loadout-mobile.webp"><img src="./assets/arcade/ui/loadout-desktop.webp" alt="Technical loadout: Python, TypeScript, React, FastAPI, Node.js, Pydantic, PostgreSQL, SQLite, DuckDB, Polars, Docker and Vite, each with the projects that use it" width="810"></picture></p>

- **Languages:** Python, TypeScript, SQL
- **Services and APIs:** FastAPI, Pydantic, SQLAlchemy and Alembic, Express on Node.js, OAuth (PKCE), signed webhooks
- **Data:** DuckDB, Polars, PostgreSQL, SQLite
- **Interfaces:** React, Vite, Tailwind CSS, browser extensions, Web Speech and Web Audio
- **Simulation and evaluation:** Gymnasium, deterministic replays, sealed held-out evaluation
- **Delivery and quality:** Docker Compose, GitHub Actions, GitHub Pages, pytest, Ruff, mypy

<p align="center"><picture><source media="(prefers-reduced-motion: reduce) and (max-width: 600px)" srcset="./assets/arcade/ui/footer-mobile-static.webp"><source media="(prefers-reduced-motion: reduce)" srcset="./assets/arcade/ui/footer-desktop-static.webp"><source media="(max-width: 600px)" srcset="./assets/arcade/ui/footer-mobile.webp"><img src="./assets/arcade/ui/footer-desktop.webp" alt="Thanks for visiting" width="810"></picture></p>
<p align="center"><a href="https://github.com/ManpreetS2">GitHub</a> · <a href="https://github.com/ManpreetS2?tab=repositories">Repositories</a> · <a href="https://www.linkedin.com/in/manpreet-singh-1018b3299/">LinkedIn</a> · <a href="mailto:manpreetsm2@gmail.com">Email</a></p>
