# Enterprise AI Agent ROI Lab — implementation notes (draft)

## Contract

Static Astro component with browser-only calculations, no server API or telemetry. Two language editions share formula semantics. The main article and Lab must remain understandable without JavaScript. Values are fictional, not recommendations or estimates of actual projects. Time input in minutes is converted once to hours; model and output use annual volume and KRW. Accessible text labels, keyboard operation, units and non-color status signals are required. User input remains in browser memory.

## Math

`n=N*eligibility*adoption`; `net_hours=n*(baseline-review-(1-success)*fallback)` where fallback is incremental hours *conditional on failure*, additional to review. Potential capacity value is `net_hours*wage`. For positive capacity only, modeled converted benefit is `potential*realization`. First-year cost is initial + fixed + n*variable, and year-one ROI `(benefit-cost)/cost` if cost > 0. Negative capacity remains visible; cash impact of extra paid labor requires explicit user input. Never silently call capacity an EBIT or cash benefit. See `06-ai-roi-reference-model.py` for scenario, threshold and cash-flow contract.

The success input is the fraction completing without fallback, not necessarily the fraction of finally verified outcomes. CPVO needs a distinct measured count of finally verified outcomes, including successful manual fallback if it meets the same quality standard. Numerator must cover all resource costs including failed attempts and human work; undefined at zero verified outcomes. Avoid adding human review a second time to an ROI whose saved hours already net review.

## Default regression fixture

20,000 volume × 100% eligible × 60% adoption = 12,000. Baseline 30 min, review 5 min, 30 min fallback when failure, success 85%, wage 50,000 KRW/hour, variable 1,500 KRW/task, realization 40%, initial 50m, fixed 30m. Expected 4,100 hours, 205m capacity value, 82m converted benefit, 98m first-year cost, −16.3265306% ROI, 34m steady annual net and 17.6471 months simple payback. Break-even realization 47.8049%. All are illustrative.

## Required implementation and QA still open

- Basic controls and outputs, cash vs resource caveats, accessible status, safe numeric validation, reset, both locales.
- Advanced annual ramp and incremental cash flow, NPV/IRR constraints and payback, alternative assumptions, useful scenario presets, visualizations as scope and mobile layout permit.
- Independently compare UI, Python and workbook for default and edge cases; ensure no divide-by-zero/NaN, undefined thresholds, no payback, zero volume and negative capacity. Display impossible thresholds without clamping.
- Build, test narrow and wide viewports, localization, static/no-JS content and draft exclusion. Do not mark implemented merely because this specification exists.

## Implementation update — 2026-12-04

Basic inputs, accessible labels and status messages, a five-year adoption sequence, other annual benefits, explicit extra labor and NPV are implemented. Default UI and workbook agree on five-year NPV KRW 78,886,750.16 at 10% and year-one operating net of KRW 34m. Four JavaScript tests cover the default, zero costs/volume, negative capacity, infeasible realization threshold, invalid inputs and five-year cash flow; the Python suite has six tests. The current five-year UI holds annual volume, success, costs, benefit and wage constant except for adoption; it does not yet implement the full year-by-year advanced specification, IRR, discounted payback, all six presets or visualizations. This is a partial Lab, not final acceptance. A browser-based responsive/accessibility review and automated cross-runtime comparisons are still required.

## 2026-12-04 follow-on implementation

Six fictional presets are available; they are not sector benchmarks. The five-year scenario now has per-year task volume, adoption, per-task AI cost and fixed cost, plus common other cash benefit, incremental paid labor and a discount rate. A signed annual cash-flow display and bars contain numeric labels rather than relying on color alone. Each year is independent of the basic first-year display; selecting a preset seeds both. Python and JS cash flows agree for a five-year varying volume/adoption/fixed-cost fixture. IRR, discounted payback, interactive mobile/accessibility checks and additional visualizations remain open.

## 2026-12-04 capital budgeting and sensitivity

The Lab displays IRR only for an initial outlay followed by nonnegative cash flows and at least one positive flow. A nonconventional stream displays an explicit unavailable/nonunique warning. First-crossing discounted payback interpolates within a year, assuming evenly accruing cash; it returns unavailable when there is no crossing during five years. Five-year net cash flows are discounted at year end. The basic case now presents a labeled resource-value/assumed-benefit/first-year-cost/net comparison, a realization-factor versus ROI table, and a review-time versus success-rate ROI matrix. Empty denominators and negative capacity are shown as unavailable; signs appear in text and do not depend on color. These are not causal forecasts or empirical probabilities. The saved workbook was reopened and input changes recalculated in Artifact Tool, not Microsoft Excel. Browser/mobile and no-JS rendering remain to be verified after a suitable preview exists.
