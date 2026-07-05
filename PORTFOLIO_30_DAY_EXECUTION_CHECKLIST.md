# Portfolio 30-Day Execution Checklist

Status: drafted on 2026-07-05
Date window: 2026-07-05 through 2026-08-03
Primary command repo: `D:\a1-program-manager`

## Goal

Close the highest-value public portfolio gaps without inventing unnecessary new projects.

By 2026-08-03, the public surface should show:

- a clearer split between `AI/Internal Tools` and `Quant/Trading Systems`
- a visibly deployed fintech interactive demo
- one public-safe, runnable market-data / streaming / API system
- one developer-facing package or SDK surface
- refreshed outreach and resume materials tied to the new proof

## Current Truths

- The general portfolio in `D:\a1-program-manager\site` already tells the messy-workflow-to-system story well.
- The fintech portfolio in `D:\fintech-portfolio` already has a local `MA-Anchor Analyzer` demo path under `demos/ma-anchor/`.
- `D:\MarketDataPipline` already contains the strongest missing proof pattern: async ingest, live streaming, Parquet, DuckDB, FastAPI, scheduler, and tests.
- `D:\MarketDataPipline` is not currently a local git worktree, so public packaging is a real task.
- Resume variants already exist in `D:\a1-program-manager\site\Eric_Irwin_Resume_Enterprise.md` and `D:\a1-program-manager\site\Eric_Irwin_Resume_AI_Lab.md`.
- Any Local Deep Research positioning must use exact authorship/contribution language before it becomes a featured proof item.

## Non-Goals

- Do not build a brand-new flagship from scratch in this 30-day window.
- Do not expose proprietary strategy rules, broker credentials, account data, or private client artifacts.
- Do not spend time polishing stale Netlify when GitHub Pages or Vercel already cover the live proof need.

## Success Metrics

- General portfolio homepage and outreach copy clearly route reviewers by audience.
- Fintech portfolio has at least one verified public interactive demo.
- Market Data Pipeline has a public-safe repo shape, launch path, screenshots, and case-study copy.
- At least one package or SDK install story exists with docs and a clean example.
- Resume package and outreach package reflect the new proof instead of older generic claims.

## Week 1: Narrative and Routing

Target window: 2026-07-05 through 2026-07-11

- [ ] Audit current live and local portfolio copy before changing positioning.
  - General portfolio: `D:\a1-program-manager\site`
  - Fintech portfolio: `D:\fintech-portfolio`
- [ ] Add explicit cross-routing between the two portfolio surfaces.
  - General portfolio should say where to go for deeper fintech/quant proof.
  - Fintech portfolio should say where to go for AI/internal-tools proof.
- [ ] Refine the existing resume variants instead of rewriting from scratch.
  - Review `site\Eric_Irwin_Resume_Enterprise.md`
  - Review `site\Eric_Irwin_Resume_AI_Lab.md`
  - Decide whether a third quant-specific resume file is needed or whether the fintech site can carry that role.
- [ ] Refresh `OUTREACH_PACKAGE.md` with a default "open these three links first" path for each audience.
- [ ] Add one concise "default narrative" note for recruiters and one for fintech hiring managers.

Week 1 deliverables:

- `D:\a1-program-manager\site\index.html` updated
- `D:\fintech-portfolio\index.html` updated
- `D:\a1-program-manager\OUTREACH_PACKAGE.md` updated
- resume variants reviewed and either updated or explicitly deferred

Week 1 verification:

- Open local general portfolio and confirm the audience-routing links are visible.
- Open local fintech portfolio and confirm the AI/internal-tools back-link is visible.
- Re-read both resume variants and make sure they no longer compete with each other.

## Week 2: Fintech Demo and Publish Proof

Target window: 2026-07-12 through 2026-07-18

- [ ] Verify the local `MA-Anchor Analyzer` demo works from `D:\fintech-portfolio\demos\ma-anchor`.
- [ ] Confirm the fintech homepage links to the demo prominently enough on first screen and in the related case area.
- [ ] Publish or re-publish the fintech portfolio with the demo link verified live.
- [ ] Capture a public-safe screenshot or animated proof for the demo.
- [ ] Add one short architecture blurb describing what the demo proves:
  - explore
  - discover
  - prove
  - cross-instrument validation
- [ ] Update the gap story to reflect that the fintech portfolio now has live interactive proof.

Week 2 deliverables:

- verified public fintech demo link
- screenshot or proof asset in `D:\fintech-portfolio\media` if needed
- updated fintech homepage copy in `D:\fintech-portfolio\index.html`

Week 2 verification:

- Open the live fintech site.
- Click through to the MA-anchor demo from the live site.
- Confirm the link works, the page loads, and the first-screen proof is obvious.

## Week 3: Market Data Pipeline Productization

Target window: 2026-07-19 through 2026-07-25

- [ ] Establish clean source control for `D:\MarketDataPipline`.
  - If no repo exists, initialize one or move the code into a proper public repo path.
  - Remove local-only state, secrets, generated logs, and private data before first public push.
- [ ] Add a public-safe launch story that does not require Rithmic credentials.
  - Preferred: synthetic feed or replay mode
  - Acceptable: canned sample data plus API and query walkthrough
- [ ] Add Docker or Docker Compose so the project visibly closes part of the cloud/infrastructure gap.
- [ ] Add a README section that separates:
  - live broker-backed mode
  - public-safe demo mode
  - API mode
  - test mode
- [ ] Capture at least three proof surfaces:
  - API docs or health page
  - live/simulated stream evidence
  - DuckDB or Parquet query proof
- [ ] Record exact startup commands and expected screenshots.

Week 3 deliverables:

- cleaned `D:\MarketDataPipline` repo state
- public-safe README and runbook
- synthetic or replay demo path
- Docker or Compose file
- public-safe screenshots

Week 3 verification:

- Fresh start from a clean shell using only documented commands.
- Local API starts and returns healthy responses.
- Demo mode runs without broker credentials.
- At least one automated test pass is re-run and recorded.

## Week 4: Portfolio Integration for Market Data Pipeline

Target window: 2026-07-26 through 2026-08-01

- [ ] Add a dedicated Market Data Pipeline case study to the general portfolio.
- [ ] Decide whether it also appears in the fintech portfolio as a flagship-stage `Ingest` proof.
- [ ] Write concise proof-first copy:
  - async ingest
  - live stream
  - storage layout
  - query layer
  - API surface
  - public-safe demo mode
- [ ] Add architecture diagram or simplified flow graphic.
- [ ] Add links to code, demo, and docs if the repo is public by then.
- [ ] Update `PORTFOLIO_INVENTORY.md` and `NEXT_ACTIONS.md` to reflect the new asset.

Week 4 deliverables:

- new general portfolio case page
- homepage card or supporting-system entry
- inventory and next-actions updates

Week 4 verification:

- Open the new case page locally and confirm assets, copy, and links render correctly.
- Re-run the local static portfolio verification flow.
- If published, check the live GitHub Pages or Vercel result directly.

## Days 29-30: SDK, Outreach, and Final Audit

Target window: 2026-08-02 through 2026-08-03

- [ ] Choose one developer-facing extraction candidate.
  - preferred: a small TA Foundation analyzer or utility
  - backup: a Market Data Pipeline helper package
- [ ] Create a minimum viable package surface:
  - install command
  - one example
  - API usage snippet
  - tests
  - versioned release note or tagged release plan
- [ ] Refresh `OUTREACH_PACKAGE.md` to lead with the strongest new proof.
- [ ] Refresh resume variants with any newly verified public links.
- [ ] Run a final publish audit across both portfolio sites and key linked demos.

Final deliverables:

- one developer-facing package or SDK story
- updated outreach package
- updated resume package
- final verification notes

Final verification:

- general portfolio live
- fintech portfolio live
- MA-anchor demo live
- Market Data Pipeline proof live or clearly shareable
- resume links valid
- GitHub links valid

## Priority Order If Time Gets Tight

1. Finish routing and positioning.
2. Finish the fintech live-demo publish/verification.
3. Finish Market Data Pipeline public-safe productization.
4. Add the Market Data Pipeline case page.
5. Only then spend time on the SDK extraction.

## Decision Rules

- If a task creates proof but not polish, ship the proof first.
- If a task risks exposing private data, stop and create a sanitized or synthetic substitute.
- If a task requires net-new architecture beyond the missing proof, defer it unless it directly improves the public signal.
- If Local Deep Research is used in this plan, write down the exact authorship/contribution framing before adding it to any homepage or resume.

## Suggested Working Files

- `D:\a1-program-manager\OUTREACH_PACKAGE.md`
- `D:\a1-program-manager\PORTFOLIO_INVENTORY.md`
- `D:\a1-program-manager\NEXT_ACTIONS.md`
- `D:\a1-program-manager\site\index.html`
- `D:\a1-program-manager\site\Eric_Irwin_Resume_Enterprise.md`
- `D:\a1-program-manager\site\Eric_Irwin_Resume_AI_Lab.md`
- `D:\fintech-portfolio\index.html`
- `D:\fintech-portfolio\demos\ma-anchor`
- `D:\MarketDataPipline\README.md`

## End State

If this checklist is completed, the public story changes from:

- "strong builder with many private or partially packaged systems"

to:

- "senior engineer with clear audience routing, visible live demos, public-safe streaming/data infrastructure proof, and at least one reusable developer-facing surface"
