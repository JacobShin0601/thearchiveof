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
