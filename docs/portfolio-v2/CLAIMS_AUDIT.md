# Claims audit — profile README

Checked 2026-12-11 UTC. Profile: live `main` `4466740` (frozen); candidate ownership/freshness pass on `portfolio/v2-candidate` (see [OWNERSHIP_AND_FRESHNESS.md](OWNERSHIP_AND_FRESHNESS.md)). Earlier full pass at candidate `d6c097e`.

**What "supported" means here:** the claim has evidence in a public repository (code, tests, files or a published release). Code was read, not built or run, so it does not mean the feature was seen working.

## Fix first

| # | Where | Problem | Fix |
| --- | --- | --- | --- |
| 1 | Live and candidate: StrikeCaller **Release** link | `releases/tag/v1.5.0` returns 404; there is no `v1.5.0` tag or release. The newest published release is `v1.4.0`. | Publish a `v1.5.0` release, or remove the link. |
| 2 | Live and candidate: System Down **Play live** link and screenshot link | `…github.io/system-down-simulator/` returns 404. | Use `…github.io/System-Down-Simulator/` (200; the path is case-sensitive). |
| 3 | Candidate only: hero image and its alt text | The new "proof" row lists StrikeCaller `v1.5.0` and PagePulse `v1.1.1`. Neither is a published release. The live hero has no version numbers. | Remove those two versions, or publish both releases first. Prefer no versions inside images. |

Items 1 and 2 are visible on the live profile today. Changing `main` needs the owner's approval.

## CareerPilot (`0b9943d`)

| Claim | Verdict | Evidence |
| --- | --- | --- |
| Local, self-hostable; explainable matches; human-approved materials | Supported | README |
| Browser assistance never submits | Supported | README, extension description |
| Python · FastAPI · React · TypeScript · SQLite · Chromium extension | Supported | README, source, `browser-extension/manifest.json` |
| `v1.0.0` release; demo video; architecture diagram; screenshot | Supported | Release and files exist |
| Deterministic Fit scoring, source-traced evidence, explicit unknowns | Supported | README; `backend/services/scoring_orchestrator.py` |
| Fingerprint-based invalidation of stale results | Supported | README |
| User-scoped data | Supported | API queries filter by user id (sampled, not exhaustively) |
| Greenhouse/Lever form assistance | Supported | README |
| Source-visible; not an open-source licence or hosted service | Supported | `LICENSE` is a proprietary source notice |

## StrikeCaller (`969df7e`)

| Claim | Verdict | Evidence |
| --- | --- | --- |
| Free, local-first; boxing, Muay Thai, MMA striking | Supported | MIT licence, live site, tests |
| 300 curated combinations, 3 disciplines | Supported | Tests assert 100 + 125 + 75 = 300 |
| Spoken cues, offline training, browser-local history | Supported | Speech engine; service worker (live `sw.js` returns 200); IndexedDB |
| Stance-aware, technique-dependent timing, activity not accuracy | Supported | README |
| React · TypeScript · Vite · IndexedDB · Web Speech API | Supported | Source |
| `v1.5.0` | **Partly** | In `package.json` and `CHANGELOG.md`; not released (see Fix first) |

The repository's own description names only boxing and Muay Thai. Updating it would match the profile.

## PagePulse (`cb1d520`)

| Claim | Verdict | Evidence |
| --- | --- | --- |
| Shows old and new facts; alerts and filtered noise both explained | Supported | README, `CHANGELOG.md` |
| DNS-pinned fetch protection; user-confirmed scope; structured fact extraction | Supported | README, `CHANGELOG.md`, create-monitor flow |
| Local full-stack app | Supported | README |
| `v1.1.1` | **Partly** | In `package.json` and README; no tag or release |

## IntegrationLab (`8e8ee40`)

| Claim | Verdict | Evidence |
| --- | --- | --- |
| Signed Stripe test webhooks, duplicate handling | Supported | `stripe.Webhook.construct_event`; README |
| GitHub OAuth, SDK telemetry, operator audit trail | Supported | Config, `sdk/`, audit tables |
| Distinguishes observed, application-reported and simulated | Supported | README |
| Self-hosted; screenshots are staged local data | Supported | Compose setup; profile already says "staged" |

## System Down (`72a1ebb`)

| Claim | Verdict | Evidence |
| --- | --- | --- |
| 12 incident scenarios; timed triage; investigation; delayed consequences; postmortems | Supported | README, `src/data/incidents.ts` |
| MIT | Supported | `LICENSE` |
| Playable in the browser | Supported, **link broken** | See Fix first |

## EquityTrace (`c368864`)

| Claim | Verdict | Evidence |
| --- | --- | --- |
| Point-in-time SEC data with filing provenance; look-ahead protection | Supported | README, point-in-time and leakage tests |
| Factor ranking; reproducible backtesting | Supported | `rank` command, tests |
| `v0.3.2` · Python · DuckDB | Supported | Release exists. `main` already says `1.0.0.dev0`. |
| Research tool, not investment advice | Supported | Report footer |

## Research prototypes

| Claim | Verdict | Evidence and caution |
| --- | --- | --- |
| Minecraft: "Research prototype; public multi-agent demo not yet verified" | Supported | Matches that README. Keep this wording. |
| Minecraft: persistent citizens, bounded tools, isolated memory, survival; "separates observations, decisions, identity and actions" | **Design intent** | The public README says the demo has not been run or verified and that later multi-agent work is not on `main`. "What it explores" is a fair heading; the detail bullet reads as achieved and should say "is designed to separate". |
| R.E.A.C.T.: simulator-scored, feedback vs. none, sealed held-out; no published LLM rankings | Supported | README "What is proven vs empty": proven offline with a scripted model only |
| Agent Mindmap: read-only; does not write ledgers or store GitHub credentials | Supported | README; uses the local `gh` login. A search found no write calls (not a security review). |

## Toolkit

Every listed item appears in at least one public repository: Java, JavaFX and JUnit mainly in `JavaBankingSystem` (`362bf43`), which the README does not link; PostgreSQL and Docker in IntegrationLab; DuckDB in EquityTrace. Consider linking `JavaBankingSystem`, otherwise a reader sees no Java work.

## Statements only the owner can confirm

Internship availability; De Anza College → San José State University and the Spring 2027 date; "Bay Area". Nothing public in these repositories proves or disproves them.

## Rules for the redesign

1. A version number appears only if a release or tag with that name exists.
2. No user, revenue or adoption numbers: none are evidenced.
3. Work without a public repository is left out entirely.
4. Keep the existing caveats next to their claims: staged screenshots, not-yet-verified demo, no published rankings, source-visible licence.
5. Keep versions in Markdown text, not inside images, so they can be corrected without regenerating four SVG variants.
