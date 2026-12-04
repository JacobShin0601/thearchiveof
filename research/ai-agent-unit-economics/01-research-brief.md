# Research findings — working draft

Research accessed: 2026-12-04. Status: preliminary; not publication-ready. Evidence relates to AI tools generally unless explicitly described as agents. Do not treat pilot productivity results as enterprise agent ROI.

## Verified initial findings

1. McKinsey's 2026 survey (1,719 respondents, 97 countries; May 4–June 8, GDP-weighted) reports 80% of respondents saying AI improved their own productivity and 37% attributing a positive EBIT contribution to AI at their organization. Different outcomes and wording: these numbers are not stages of a measured conversion funnel, a causal effect, or average ROI. The 6% high-performer category requires both at least 5% EBIT attribution and significant impact. The data are self-reported, not independently audited corporate results. [M1](https://www.mckinsey.com/capabilities/quantumblack/our-insights/the-state-of-ai).
2. Brynjolfsson, Li and Raymond's published 2025 QJE article studies a staggered rollout at one customer-support organization: 5,172 agents, 15% more issues resolved per hour on average, 30% for less experienced and lower-skilled agents. This is an assistant, not autonomous agent ROI. An earlier working-paper version reports 5,179 and 14% / 34%; avoid mixing versions. Firm selection, spillovers and generalizability matter. [M2](https://doi.org/10.1093/qje/qjae044).
3. METR's 2025 randomized experiment found tasks took 19% longer when AI was allowed for 16 experienced open-source developers and 246 tasks on familiar mature projects. This is neither evidence that AI generally slows developers nor a forecast for current models. METR's February 2026 follow-up warns that selection biases render its later estimate unreliable, and suggests improvement is plausible without reliably quantifying it. [M3](https://metr.org/blog/2025-07-10-early-2025-ai-experienced-os-dev-study/), [M4](https://metr.org/blog/2026-02-24-uplift-update/).
4. FinOps Foundation describes use-case economics in terms of total cost per business outcome, beyond tokens. Our proposed cost per verified outcome is an adaptation with an explicit verification standard, not a newly invented standard. [M5](https://www.finops.org/wg/finops-for-ai-tools-services-considerations/).

## Interpretation and decisions

- H1: supported as an accounting distinction, not empirically established as a universal gap. Redeployment, hiring avoidance and wage savings need separate validation; freed time is capacity.
- H2: supported conceptually by FinOps, conditional on comparable outcome quality and complete numerator. Verification costs and failed attempts belong in resource cost.
- H3–H7: not yet adjudicated; seek causal studies, disconfirming evidence, actual alternative architectures and independent operational cases. The survey's correlation between redesign and performance is not evidence of redesign causing profitability.
- Default fictional oracle is independently reproduced by `06-ai-roi-reference-model.py` and tests: 12,000 tasks, 4,100 net hours, KRW 205m potential capacity, KRW 82m modeled benefit, KRW 98m year-one cost, -16.33% year-one ROI, 17.65 months simple payback under constant annual net benefit. Those assumptions do not establish actual cash flows.
- Negative capacity is retained as a resource-equivalent burden; the current model's ROI in that case explicitly assumes a cash-equivalent burden. Actual incremental labor cash must be modeled separately before a financial business case is approved.

## Source log and unresolved work

- M1 original survey open; methodology and sample verified; more detail on survey exclusions and exact individual-productivity denominator should be confirmed before publication.
- M2 published QJE original open; working and final editions differ; the published paper controls claims above.
- M3 and M4 original research organization pages open; article and follow-up reviewed.
- M5 original FinOps page open; publication date not yet verified; check page history against research cutoff before publication.
- NBER 33795 landing page returned an access error on direct open; search excerpts and revisions differ. Do not use its numerical estimate until a particular version and original text are verified.
- Remaining planned McKinsey agent cost case, BCG, Tokenomics Foundation, Noy–Zhang, Dell'Acqua, Cui, causal measurement, benchmark and industry deployment sources are unverified. No claims based on them are cleared for publication.
- Phase 1 and 2 remain in progress; article, lab, workbook, full model, evidence review, mobile and CI checks remain outstanding. No production publication authorized.

## Additional findings (2026-12-04)

- **Quality can move in the opposite direction to speed.** The published Dell’Acqua et al. experiment randomized 758 BCG consultants across two distinct task arms. Within a selected set of capabilities, assisted participants completed 12.2% more subtasks and finished 25.1% faster; on a separately selected case beyond the GPT-4 frontier, assisted participants were about 19 percentage points less likely to reach the correct answer. That outside case was deliberately selected, not a representative sample of tasks; it is not evidence of a general decline in decision quality. [M6](https://doi.org/10.1287/orsc.2025.21838).
- **Track value without claiming causality.** BCG reports that 95% of its “future-built” subgroup used clear KPIs **or** directly tracked AI P&L value. The OR is material, and the subgroup is defined by BCG's maturity framework. Association is not proof that tracking caused better outcomes. Its 39% agentic share by 2030 is a projection, not realized value; definition, weighting and field dates remain open. [M7](https://www.bcg.com/publications/2026/the-formula-for-agentic-ai-value).
- **Multi-firm randomized evidence is available, with disclosure.** The November 2025 revision of Bick et al. studies 7,137 knowledge workers across 66 early-adopter firms. Microsoft's involvement and employees among authors are disclosed. The revision differs from earlier versions, so choose one version and estimand before using any specific time-saved figure. [M8](https://www.nber.org/system/files/working_papers/w33795/w33795.pdf).

## Modeling update and boundaries

The reference model now includes unclipped first-year break-even thresholds, verified-outcome cost with undefined zero denominator, annual cash-flow scenarios, NPV, simple and discounted payback, and a deliberately limited IRR solver for conventional cash flows only. Non-conventional streams return an explicit no-unique-result status. Payback interpolates within a year and assumes cash accrues evenly within that year; NPV assumes end-of-year cash flows. Year-by-year scenario cash flows require explicit incremental cash inputs: negative capacity does not automatically imply additional cash expense. Taxes and working capital are not calculated automatically; supply net cash effects explicitly and avoid overlapping benefits. These are analytical examples, not accounting advice. Further work: cross-check thresholds against independent numeric examples, expand boundary tests, and reconcile a browser model and workbook.

## Additional source verification (2026-12-04)

- McKinsey's banking customer-service example attributes 20–25% of variable run cost to tokens and 70–75% to human oversight. These are its context-specific estimates, not measurements of all agent costs, not total cost of ownership, and the article does not disclose a representative sample. [M9](https://www.mckinsey.com/capabilities/quantumblack/our-insights/where-ai-agents-pay-off-a-practical-guide-to-the-economics-of-agentic-workflows).
- The Linux Foundation announced the Tokenomics Foundation on 2026-08-04, with a roadmap for frameworks and standards. The announcement does not establish that the roadmap was already a finalized standard. [M10](https://www.linuxfoundation.org/press/linux-foundation-launches-the-tokenomics-foundation-to-define-the-economics-and-roi-of-ai-value).
- Cui et al. report a combined estimate of 26.08% more completed tasks among coding-assistant users across three field experiments and 4,867 developers (standard error 10.3%). Microsoft is both a participating company/tool vendor and an author affiliation. This is a pooled tool-user effect with noisy individual studies, not enterprise ROI or proof that METR's different setting is wrong. [M11](https://www.microsoft.com/en-us/research/publication/the-effects-of-generative-ai-on-high-skilled-work-evidence-from-three-field-experiments-with-software-developers/).
