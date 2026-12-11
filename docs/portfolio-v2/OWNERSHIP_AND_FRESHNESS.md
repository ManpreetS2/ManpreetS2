# Ownership and link freshness — profile README

Checked: 2026-12-11 UTC · candidate branch (recruiter change **#5**)

**Method:** GitHub contributor counts via public API (`gh api repos/ManpreetS2/<repo>/contributors`). Human/bot accounts are listed; bots (`dependabot`, `cursoragent`, `cursor[bot]`) are excluded from ownership wording unless they dominate (none do on featured work). Role labels on the README link to a representative implementation file when claiming a design decision.

**Not verified here:** internship availability, school dates, LinkedIn deliverability, or whether collaborator commits imply co-design vs. tooling.

## Featured projects

| Project | README role statement | Evidence |
| --- | --- | --- |
| CareerPilot | Primary author and maintainer; largest share of public commits; additional collaborator commits | `ManpreetS2` 183 · `jatink1302` 48 · bots · [Fit scoring](https://github.com/ManpreetS2/CareerPilot/blob/main/backend/services/scoring_orchestrator.py) |
| StrikeCaller | Author and maintainer; sole human author | `ManpreetS2` 83 · `cursoragent` 5 · [session engine](https://github.com/ManpreetS2/StrikeCaller/blob/main/src/engines/sessionEngine.ts) · [300-combo test](https://github.com/ManpreetS2/StrikeCaller/blob/main/src/test/mmaStriking.v15.test.tsx) |

## Secondary systems and research

| Project | README role | Evidence (public GitHub commits) |
| --- | --- | --- |
| PagePulse | Author (repository owner) | Owner account; small repo — do not infer user adoption |
| IntegrationLab | Primary author | `ManpreetS2` 28 · `cursoragent` 19 |
| System Down | Sole author | `ManpreetS2` 5 only |
| EquityTrace | Sole author | `ManpreetS2` 17 only |
| Minecraft AI Civilization | Sole author; research prototype | `ManpreetS2` 28 only; design-intent wording in README |
| R.E.A.C.T. | Primary author | `ManpreetS2` 37 · `cursoragent` 7 |
| Agent Mindmap | Sole author | `ManpreetS2` 15 only |

## Link freshness (README outbound)

Re-checked with `curl -s -o /dev/null -w '%{http_code}' -L` (30s timeout) after recruiter #5 edits. All profile proof links returned **200** except [LinkedIn](https://www.linkedin.com/in/manpreet-singh-1018b3299/) (**999** — automated access restriction; unchanged from [ASSET_AUDIT.md](ASSET_AUDIT.md)).

Confirmed **200** on: CareerPilot repo, `v1.0.0` release, demo video, architecture SVG; StrikeCaller repo, `v1.4.0` release, GitHub Pages demo; PagePulse, IntegrationLab, System Down (case-sensitive Pages URL), EquityTrace; research repos and anchor targets; raw screenshot assets; JavaBankingSystem.

No `v1.5.0` or wrong-case System Down URLs remain on the candidate README (see [CLAIMS_AUDIT.md](CLAIMS_AUDIT.md) fix list).

## Caveats preserved on README

- CareerPilot: self-hostable / source-visible; not hosted SaaS or OSS license
- IntegrationLab: staged local dashboard data
- StrikeCaller: tracks activity, not technique accuracy
- Minecraft: no verified public multi-agent live demo
- R.E.A.C.T.: no published LLM rankings
- Agent Mindmap: read-only; not hosted