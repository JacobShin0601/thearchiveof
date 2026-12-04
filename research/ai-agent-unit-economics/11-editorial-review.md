# Editorial and implementation review — in progress

As of 2026-12-04; not ready for approval or publication.

## Review completed so far

- Separate self-reported individual productivity from enterprise EBIT; do not interpret survey figures as a conversion funnel or ROI.
- M2 published and earlier working-paper figures differ; use published article consistently. M6 and M3 are task-specific, not representative universal effects.
- CPVO is an adaptation of FinOps cost-per-outcome, not a new standard. Verified outcome must include qualifying manual fallback and count failures in the numerator.
- Basic browser calculations tested against brief oracle and boundaries. Unlike the original resource-equivalent Python `calculate` function, the UI deliberately withholds financial benefit/ROI for negative capacity until paid additional labor is known; the Python scenario cash-flow function uses the same cash treatment. Full cross-runtime parity remains to be automated.
- Avoid double-counting review/fallback labor: they are already deducted from net hours; include them in resource cost when computing CPVO, not twice in cash ROI.
- Cash benefit is a scenario assumption; it is not GAAP EBIT. Simple payback assumes constant positive cash flow; NPV assumes year-end timing. Nonconventional IRR must not be interpreted as unique.
- Source and sample data are public or fictional; do not add employer data.

## Open before author review

- Verify all references and full literature coverage, source dates and cutoff, study versions and tables. Complete seven hypothesis assessments.
- Paired draft MDX and basic interactive Lab were added, but browser build, mobile rendering, no-JS, language switch and accessibility have not been verified. Advanced Lab, charts and scenario presets remain incomplete.
- Workbook and generator, workbook/Python/UI parity, and independent financial and editorial reviews remain incomplete.
- `node --test tests/enterprise-ai-roi.test.mjs`: 3 passed; Python suite: 6 passed previously. `npm run check:pages`: passed. `npm test`: 165 passed, 1 failed because `astro/config` is missing. `npm run build`: failed because `astro` is missing. `npm run check:functions`: failed because `wrangler` is missing. `npm run check:cloudflare`: missing required Cloudflare credentials. Local Node 24 does not meet repo's Node 22 requirement. Re-run in supported environment with installed dependencies and CI secrets; do not assert CI success.
- No develop/main merge, preview release, production deployment, or external posting.

## 2026-12-04 second implementation update

- The previous commit e5717d9c passed GitHub Actions CI (run 868). It predates the new scenario and workbook; do not infer status for newer commits.
- Source matrix M9–M11 adds a narrow banking cost estimate, the foundation announcement, and three-company coding-assistant study. Additional research and source-version checks remain necessary.
- Five-year UI scenario and a 10-sheet single-project workbook were added. Workbook includes editable assumptions, unit economics, five-year cash flow, benefit and cost registers, sensitivity and forecast/actual inputs. It is a template for one project, not portfolio aggregation or optimization; expected risk changes are separate and not automatic cash benefits.
- Workbook default recalc: 4,100 hours, -16.3265% first-year ROI, 34m annual net cash flow and 78,886,750.16 KRW five-year NPV at 10%. Input realization was changed from 40% to 50%, checked against 4.5918% ROI, then restored; formula error scan and saved formula/style checks passed. Excel-native recalculation and mobile browser rendering remain unverified.
- The JS scenario includes 5 yearly adoption rates but constant underlying volume, wage, review, costs and recurring other benefits. Advanced pricing, presets, visualizations, IRR and discounted payback remain open. No empirical Monte Carlo claims.

## Follow-on checks

The latest prior head 1f15d92 passed GitHub Actions CI run 869. Later changes require a separate run. Basic ROI, schedules and six fictional presets passed JavaScript tests; Python tests include a multi-year cross-runtime parity case. The workbook's Portfolio Summary links the modeled project's incremental cash benefits and direct first-year costs, adds four manually entered projects, and subtracts separately entered shared platform costs. A test changes one additional project and shared cost and checks the aggregate; it does not deduplicate overlapping benefits or allocate costs automatically. The report is a financial aggregation, not a portfolio recommendation. Excel-native, browser/mobile and full independent editorial checks remain open.

## Source and finance review follow-up

See `13-source-and-finance-audit.md` for primary-source claim-by-claim checks and unresolved items. The FinOps page's stated update date predates the launch of a foundation it references, so an archived version is required before publication. NBER 33795 direct PDF could not be accessed in this session; no quantitative treatment-effect claim from it is used. BCG subgroup sample denominator also remains open. The article and Lab are not author-approved for publication.

The Lab now includes conventional-only IRR, discounted payback, a potential-to-net value comparison and numeric sensitivity tables; negative capacity and nonconventional cash flows remain explicit. JavaScript and Python reference code were compared for annual flows, NPV, IRR and payback under the common tested scenario. Saved XLSX was reopened and recalculated after input changes with Artifact Tool; native Microsoft Excel was unavailable. Mobile, keyboard, bilingual preview and draft exclusion were not validated in a deployed preview. Check latest CI separately; do not infer it from an earlier commit.
