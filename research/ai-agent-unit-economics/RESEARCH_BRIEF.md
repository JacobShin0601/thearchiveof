# The Archive — Flagship Research I: The Unit Economics of AI Agents

> Research & Content Production Brief v0.2 | 2026-12-04 | Approved direction, research hypotheses not yet verified | Execution handoff for Work / coding agents
>
> Status: **Ready to start research; not publication-ready.** This is a public-repository planning document, not an article or a report of actual company results. All illustrative business data are fictional.

## 0. Execution order and scope

Start actual research and production, not another planning-only response. Read repository AGENTS.md, README.md, docs/EDITORIAL_WORKFLOW.md, docs/ARTICLE_BRIEF_TEMPLATE.md, docs/editorial-localization.md, docs/interactivity.md, docs/AGENT_ACCESS.md, and relevant existing research/Lab code first. Work on content/ai-agent-unit-economics from develop; inspect its current head before changing anything. Keep unrelated site changes separate.

This brief consolidates the detailed v0.1 proposal and the subsequent decision to split the series. **The scope clarification below overrides any older instruction to recommend specific investment allocations or implement a portfolio optimizer in Research I.**

- Research I (this project): how to measure, validate and realize the economic value of enterprise AI. Unit economics, reliability, operational versus financial benefits, causal measurement, TCO, ROI, project-level NPV and basic governance. Deliver a reproducible ROI Lab and business-case workbook.
- Research II (future, not authorized for implementation here): **Where Should Enterprises Invest in AI? — A Capital Allocation Framework for the Agentic Enterprise.** Compare functions and industries, rank investment opportunities, model budget and labor constraints, implement portfolio optimization (MIP/knapsack, dependencies, shared benefits, scenario risks). Do not give unvalidated industry allocation recommendations in Research I. Capture supporting evidence in a follow-up backlog.
- Research I may introduce capital budgeting, risk-adjusted cash flows, marginal ROI, real options, and a conceptual project-screening matrix, but reserve detailed allocation and optimization for Research II.
- Future series candidates: Building the AX P&L, The Economics of Agent Reliability, Build vs. Buy, AI and Sustainable Competitive Advantage. Eventually combine into The Enterprise AI Investment Playbook.

## 1. Editorial purpose

Working title (KO): **AI Agent는 정말 돈을 벌어주는가?**
Subtitle: 2027년 AX 사업계획을 위한 AI Agent의 Unit Economics와 ROI

Working title (EN): **The Unit Economics of AI Agents: From Productivity Gains to Realized ROI**
Subtitle: Measuring the Economics of Enterprise AI Transformation in 2027

Alternative titles: Beyond Tokens; From AI Adoption to AI Accountability; Why AI Productivity Does Not Automatically Become Profit.

One-sentence question: How can enterprises convert AI capability into measurable, sustainable, financially defensible business value?

2027 is a forward-looking editorial framing, not a fact about every enterprise. The opening tension is familiar in annual planning: agent counts, users and hours saved can be easy to forecast; the CFO's question about incremental cash flows is much harder. Do not make up personal anecdotes or use employer names, internal budgets, plans, project figures, customers, private infrastructure, unpublished analytics, credentials or other confidential data. Even feature branches of this public repository are public.

The Archive's differentiator is AI Engineering × Investment Research × Applied Mathematics. Combine the perspective of an engineer (technical cost/reliability), data scientist (causal measurement), and capital allocator (cash flow and investment decisions). Avoid hype or generic consulting prose. Primary readers: CEO/CFO/CIO/CTO/CDO, AX and strategy teams, AI engineers, data scientists, product/deployment teams; secondary readers: finance professionals, investors, founders, consultants. Explain AX as AI transformation for international readers.

Central message to preserve: **Saving time is not the same as saving money. The economics of AI should not be measured by how cheaply intelligence can be generated, but by how profitably it can be converted into business outcomes.**

## 2. Falsifiable hypotheses

Treat all as testable, not predetermined conclusions; collect contradictory evidence.

1. Productivity ≠ profitability: time freed × loaded wage is resource value, not automatically cash savings or EBIT.
2. Cost per token/run is insufficient: cost per verified business outcome captures failure, human intervention, quality and overhead.
3. Workflow redesign can amplify value, but lightweight Copilot or process automation may be better for some tasks.
4. Not every workflow needs an agent: deterministic software, RPA, classical ML/optimization, LLM workflows and agents have different economics.
5. AX is a capital allocation problem; individual project cash flow and risk matter, but detailed portfolio selection belongs to Research II.
6. Reliability, autonomy and cost can have nonlinear trade-offs; a more expensive model may be cheaper per good outcome, or the opposite.
7. AI value is not limited to labor replacement: process quality, procurement, working capital, yield, revenue and risk may dominate in some situations. Test rather than assert general superiority.

## 3. Research protocol and starting sources

Research cutoff 2026-12-04; prioritize 2025–2026, include foundational earlier work where useful. If execution occurs later, explicitly state the actual search and data-through date and distinguish later evidence. Investigate enterprise adoption, productivity, agent reliability, FinOps/tokenomics, TCO, process redesign, benefits realization, causal inference, IT investment and corporate finance, manufacturing/SCM.

### Initial source leads (verify original titles, URLs, dates and every numerical claim)

These are leads from preliminary planning, NOT an already-verified evidence base. No fabricated citations; if a source cannot be accessed or a number cannot be verified, replace or omit it and document the issue.

- McKinsey, State of AI: https://www.mckinsey.com/capabilities/quantumblack/our-insights/the-state-of-ai — check latest 2026 edition, adoption, EBIT impact, high performer definitions, survey design and comparable prior-year figures. Preliminary leads: 37% positive enterprise EBIT contribution, about 6% high performers, ~80% personal productivity improvement, ~60% investment expansion. Verify denominator and wording separately; do not call these average ROI.
- McKinsey, search for “Where AI Agents Pay Off” and “Cost Versus Value” — verify bank customer-service example, scope of variable costs, indicative 20–25% token cost and 70–75% human review cost; do not extrapolate to all agents. Investigate procurement-related agent research.
- BCG, Applied AI Index / The Formula for Agentic AI Value (2026): https://www.bcg.com/publications/2026/the-formula-for-agentic-ai-value — verify sample, KPI/P&L tracking, workflows, governance, 95% high-performer KPI/P&L lead, 17%/22% agentic value share 2025/2026 and 39% 2030 forecast; distinguish survey association and forecast from causality.
- FinOps Foundation Unit Economics: https://www.finops.org/framework/capabilities/unit-economics/
- FinOps Total Cost of AI: https://www.finops.org/wg/total-cost-of-ai-tca/
- FinOps Token Economics: https://www.finops.org/insights/token-economics-the-atomic-unit-of-ai-value/
- FinOps for AI: https://www.finops.org/wg/finops-for-ai-overview/
- Linux Foundation / Tokenomics Foundation: https://www.linuxfoundation.org/press/linux-foundation-launches-the-tokenomics-foundation-to-define-the-economics-and-roi-of-ai-value — verify launch date, State of Tokenomics survey (preliminary lead: 472 organizations, 43% ROI/value measurement challenge, about three quarters lack confidence linking spend to CFO-accepted outcomes), Classifying and Measuring Realized Value from AI, AI Value Data Layer. Distinguish release candidates from formal standards.
- NBER, Shifting Work Patterns with Generative AI: https://www.nber.org/papers/w33795 — verify 66 firms/7,137 workers lead and effects on email time versus work quantity/composition.
- Brynjolfsson, Li, Raymond, Generative AI at Work.
- Noy and Zhang, Experimental Evidence on the Productivity Effects of Generative Artificial Intelligence.
- Dell'Acqua et al., Navigating the Jagged Technological Frontier.
- Cui et al., The Effects of Generative AI on High-Skilled Work — verify 4,867 developers and 26.08% completed tasks lead, publication date, scope and heterogeneity.
- METR developer productivity studies, including negative or mixed effects, experimental design and follow-ups.
- Acemoglu, The Simple Macroeconomics of AI; literature on IT business value, organizational complements, benefits realization, causal inference and capital budgeting.
- Agent reliability benchmarks and primary model/system evaluation research; identify task distribution and external validity.
- Public deployment cases in manufacturing, procurement, SCM, banking, insurance, customer support, software engineering, R&D, finance. Seek independent studies first, audited corporate disclosures second; distinguish vendor testimonials. Initial lead: AWS/Infor Xpress Boats case (2026), verify process diagnosis, returns and expedited shipping metrics; do not infer all-in ROI from operational KPIs.

### Evidence matrix and quality control

For each material claim record Claim ID, exact claim, source title/author, publication date, observation period, direct URL/DOI, page/exhibit/section, sample, methodology, metric definition, unit and denominator, numerical finding, caveats, conflicts of interest, evidence grade and intended article section. Keep a source log with accessed dates and failed links.

Indicative grading: A credible RCT/causal design; B independent empirical/quasi-experimental or audited data; C survey/observational; D vendor case/interview; E forecast, conceptual or author hypothesis. Grade applicability and methodology separately, not just source prestige.

Compare like with like. No combining unrelated percentages as a single funnel. Distinguish task-level productivity, enterprise EBIT, vendor revenue, resource cost and incremental cash flow. Self-reported time savings are weaker than logs or measured outcomes. Document null/adverse results and study heterogeneity. Distinguish agent, copilot, deterministic automation, ML and RPA.

## 4. Detailed article outline (Explain → Model → Test → Interpret)

### 4.1 From AI adoption to AI accountability

Use 2023 exploration, 2024 Copilot/RAG, 2025 agent PoC, 2026 scaling, 2027 value realization as conceptual narrative, not definitive historical periodization. Show the gap between personal productivity and enterprise performance using independently verified evidence.

Replace “how many agents/users/tokens?” with “how many verified outcomes, at what cost, with what incremental cash flow and confidence?” Begin with an AnswerBlock and executive summary. The reader should understand the answer without running JavaScript.

### 4.2 Productivity–profitability gap

Define gross vs net time savings, capacity creation, hard savings, cost avoidance, revenue uplift, operational improvements, expected risk reduction and cash realization. Example: 1,000 employees × 0.5 h/day × 240 days × KRW 50,000/h = KRW 6 billion (60억 원) potential capacity value. Unchanged payroll and output do not imply KRW 6 billion of financial benefit.

AX Value Realization Funnel: theoretical productivity → eligible workload → actual adoption → quality-adjusted net capacity → value conversion → financial realization. Explain losses at each step: coverage, adoption, errors, review/rework, labor rigidity and inability to redeploy.

Define value realization factor lambda as a simplified fraction of positive potential capacity value converted to defensible financial benefit. Not an industry standard or a universal factor. Advanced version should separate hard savings, hiring avoidance and productive redeployment, each with an accountable owner and evidence; avoid overlapping use of the same hours. Do not multiply a genuinely negative workload impact by lambda to hide added resource burden. Actual incremental cash costs depend on whether additional labor is hired/paid.

### 4.3 The true cost of an AI agent

Build an activity-based TCO taxonomy:
- Inference/runtime: input/output/cached/reasoning tokens, embedding, reranking, tool/API calls, routing, loops, retries, multi-agent exchanges.
- Infrastructure/data: compute, database/vector store, storage, network, search, licenses, logging, observability, integrations.
- Human oversight: reviews, approvals, exception handling, fallback, rework, training, domain expertise.
- Lifecycle engineering: build, FDE, evaluation data, regression testing, migrations, maintenance, technical debt.
- Governance/risk: IAM, security/privacy, audit, compliance, incident response, continuity, expected operational losses.

Classify one-time, fixed, semi-variable and variable; distinguish sunk from incremental and shared allocated cost. Resource view and cash-flow view must reconcile, not double count. Track both stand-alone and portfolio/platform marginal economics where relevant.

Proposed metric **Cost per Verified Outcome (CPVO) = total workflow resource cost / verified outcomes**. Define quality, policy, timing and human approval requirements. Count failed attempts and manual fallback costs in numerator. Define denominator consistently across alternatives; if zero verified outcomes, CPVO is undefined, not zero. Contrast cost/run, cost/successful run, cost/autonomous completion and goodput. Attribute this label as a proposed analytical metric related to existing cost-per-outcome concepts, not a new industry standard.

### 4.4 Quantitative agent unit economics

Use consistent units; times in hours internally, UI may use minutes.

Definitions:
- N: total annual task volume; e: eligible fraction; a: adoption among eligible; n = N × e × a.
- t_H: baseline human hours/task; t_R: expected human review hours per AI-applied task; t_F: additional fallback hours conditional on failure (beyond review).
- p: probability of completion without manual fallback at required quality; w: loaded hourly wage.
- c_A: expected non-labor variable AI cost per applied task including retry/tool costs as specified; F: annual incremental fixed non-labor operating cost; I0: up-front investment; lambda: realization factor.
- C_H = w × t_H; E[C_A] = c_A + w × [t_R + (1-p)t_F].
- H_net = n × [t_H - t_R - (1-p)t_F].
- V_potential = H_net × w.
- Simplified benefit B_labor = lambda × V_potential for nonnegative value; negative value is fully reported as resource burden (if treating as financial burden, explicitly state cash-equivalent assumption and test actual incremental spend separately).
- B_total = B_labor + B_revenue + B_operations + B_risk (nonoverlapping; revenue measured as incremental contribution margin, risk as expected avoided loss reported separately).
- C_year1 = I0 + F + n × c_A; ROI_year1 = (B_total - C_year1) / C_year1 (undefined when zero denominator).
- Annual operating net benefit = B_total - F - n × c_A; simple payback = I0 / positive operating net benefit (only under constant cash-flow assumptions).

Avoid double-counting review and fallback labor already netted from capacity benefit. Explicitly reconcile resource-based costs with incremental cash-flow model. Include actual paid extra labor and overhead not covered by netting as appropriate. The simplified model is not accounting EBIT.

Derive break-even volume, eligibility/adoption, success probability, maximum variable cost/review time and minimum realization factor; report impossible thresholds rather than clipping. Use marginal analysis of model choice, retry budget, selective LLM routing and deterministic vs multi-agent architecture. Evaluate conditional expectations when review and failure are correlated. Compare cost versus verified quality, not cost alone.

### 4.5 Reliability economics

Illustration: identical independent sequential stages give P_success = p^k; 0.99^30 ≈ 74%. Not a predictive law for real agents. Address correlation, heterogeneous steps, branches, partial success, checkpoint/recovery, retries, approvals, tool determinism, validation and rollback. Explore state transitions/Monte Carlo in advanced appendix if warranted. Optimize goodput and quality-adjusted cost subject to hard safety/compliance constraints. Reserve full standalone reliability study for future series.

### 4.6 Not every workflow needs an agent

Compare manual process, conventional software, RPA, classical ML/optimization, Copilot, deterministic LLM workflows, autonomous agents and multi-agent systems. Evaluate build/run/maintenance cost, variability, data availability, complexity, exceptions, quality, latency, auditability and scale. Show illustrative alternatives for same task; an agent need not win. Include architecture decision matrix, not a universal technology ranking.

### 4.7 Enterprise value chain: examples, not allocation advice

Demonstrate distinct benefit measurement:
- Labor: reports, documents, meetings, translation, knowledge lookup → hours, overtime/outsourcing, hiring avoidance, output.
- Operations: procurement, inventory, logistics, production, quality, energy → COGS, yield, OEE, carrying cost, working capital.
- Decision intelligence: market analysis, supplier risk, forecasts, investment decisions → benchmark-adjusted economic value.
- Revenue: conversion, retention, pricing, sales enablement → incremental contribution margin.
- Risk: errors, fraud, compliance → expected loss reduction under defensible probabilities.

Fictional manufacturing procurement example: KRW 1 trillion eligible spend × 0.1% attributable price improvement = KRW 1 billion (10억 원), holding volume/quality/terms constant. Separate inventory working-capital release (one-off) and annual carrying-cost reduction. These examples teach measurement; do not rank functions or prescribe investment percentages. Put industry comparisons and investment recommendations in Research II backlog.

### 4.8 Measuring causal impact

Explain why naive before/after and self-reported savings can be misleading (selection bias, seasonality, workload changes, learning, external markets, overlapping initiatives, quality changes).
Methods: randomized A/B, phased rollout, matched controls, difference-in-differences (parallel trends, staggered adoption concerns), interrupted time series, synthetic controls and benchmark-adjusted performance.
Fictional example: actual purchase price drops 5%, market benchmark drops 7%. This does not alone establish an AI loss or gain. Control timing, contract duration, FX, grade/quality, freight, suppliers, quantity and benchmark lag; estimate counterfactual. Prefer ERP and process logs where available, using only public or synthetic data for publication.
Report point estimates and uncertainty intervals when empirical design supports them; distinguish confidence intervals from assumed scenario ranges. Bayesian updating after pilot can be an illustrative model with explicit priors and likelihood. Track probability of positive ROI/NPV only under stated assumptions.

### 4.9 Project-level capital budgeting

Teach first-year/steady-state ROI, benefit-cost ratio, NPV, IRR, payback, discounted payback, marginal ROI and uncertainty. NPV = -I0 + sum(FCF_t/(1+r)^t) for t=1...T. Use annual ramp-up, cost changes, maintenance/replacement, termination, taxes/working capital/depreciation when appropriate; avoid tax shields unless modeled correctly. Compare 3- and 5-year scenarios. Use consistent nominal/real discount rates and cash flows. IRR can be absent or nonunique. Risk adjust cash flow or discount rate without double-counting. Risks: technology, adoption, realization, cost overruns, lock-in, obsolescence, security/compliance.

Introduce real options (pilot, expand, defer, abandon, switch) and information value of PoC at concept level. Brief project screening based on economic potential, confidence, feasibility and time-to-value. **No detailed industry allocation, portfolio selection optimization, budget shares or Portfolio Optimizer here.** Capture ideas for the follow-up.

### 4.10 AX P&L (management reporting, not GAAP financial statement)

Introduce practical Financial Value Register and accountable roles:
- Project/benefit IDs, business/technical/finance owners, baseline and counterfactual, eligible workload/adoption, success/quality, net hours, hard saving, cost avoidance, incremental contribution, operational improvement, expected risk reduction, initial/direct/shared costs, forecast/actual ROI, NPV, payback, evidence grade, Finance approval.
- Forecast → committed target → observed operational impact → finance-validated benefit → realized cash impact; variance analysis.
- Shared platform costs: direct vs allocated, usage-based showback/chargeback, incremental vs fully allocated cost, avoid counting platform investment multiple times; distinguish sunk costs.
- Benefit IDs and attribution rules to avoid overlap; shared benefits must reconcile to enterprise total.
- RACI: business owns baseline/benefits, engineering owns performance/cost, Finance validates cash impact, HR owns redeployment/avoidance, IT/security and Risk/Compliance own controls, executives approve decisions.
- Stage gates: idea → economic screening → PoC → controlled pilot → production → scale/stop. Mandatory regulatory/safety projects may have non-ROI criteria.
A full AX P&L operating playbook can be a later article.

## 5. Original framework: AX Value Realization Framework (AX-VRF)

Make a central static diagram with five linked layers:
1. Technical: accuracy, reliability, completion, latency, evaluation, compliance.
2. Operational: coverage, adoption, cycle time, net hours, intervention, rework.
3. Economic: resource unit cost, CPVO, TCO, marginal cost, goodput, capacity.
4. Financial: validated savings/avoidance, incremental contribution, EBIT bridge, cash flows, NPV.
5. Strategic: scalability, optionality, marginal return, competitive advantage.

Each layer answers a separate question and has explicit transition conditions. Compare against FinOps, IT business value, benefits realization and Tokenomics Foundation. Claim originality for the integration and worked model, not invention of existing concepts. State limitations and falsifiers.

## 6. Interactive Lab: Enterprise AI Agent ROI Lab

Suggested slug: enterprise-ai-agent-roi-lab. Link from main article and vice versa. Build using existing Astro/Lab components and repository conventions. No SSR, React, unnecessary external APIs, new tracking, auth or data collection. Client-side calculations; static HTML states key finding and assumptions. Mobile-first, dark/light, both languages, accessible labels, keyboard controls, readable charts and explicit sign/units; no color-only signals.

### 6.1 Basic scenario (fictional) and test oracle

| Input | Default |
|---|---:|
| Annual volume N | 20,000 |
| Eligible fraction e | 100% |
| Adoption a | 60% |
| Baseline human time | 30 min |
| Review time | 5 min |
| Additional fallback time on failure | 30 min |
| Success p | 85% |
| Loaded hourly wage | KRW 50,000 |
| AI variable cost per applied task | KRW 1,500 |
| Value realization lambda | 40% |
| Initial investment | KRW 50,000,000 |
| Annual fixed operating cost | KRW 30,000,000 |
| FTE annual hours | 1,920 |

Expected independent calculation:
- Applied tasks 12,000; net time per task 20.5 min; total 4,100 h; 2.1354167 FTE-equivalent capacity (not headcount reduction).
- Potential resource value KRW 205,000,000; realized benefit KRW 82,000,000.
- Variable cost KRW 18,000,000; recurring cost KRW 48,000,000.
- First-year cost KRW 98,000,000; net benefit -KRW 16,000,000; ROI -16.3265306%.
- Steady annual net benefit KRW 34,000,000; simple payback 17.6471 months (constant rate, investment upfront).
- First-year break-even lambda = 98/205 ≈ 47.8049%.
- No revenue, tax, working capital or risk benefit in basic scenario; all values hypothetical, not market benchmarks.

### 6.2 Basic UI

Inputs: volume, eligibility, adoption, baseline/review/fallback minutes, success, wage, cost, lambda, fixed/initial cost. Outputs: net time, FTE capacity, potential vs realized benefits, operating and total cost, first-year ROI, steady net benefit, break-even thresholds, payback. Tooltips explain meanings; reset defaults.

### 6.3 Advanced UI and reference model

Add year-by-year volume and adoption ramp, variable pricing, review policy, fixed cost escalation, model replacement, incremental contribution, operations/risk effects, shared platform cost, taxes/discount rate/analysis horizon. Output year 0–5 cash flow, cumulative cash flow, NPV, IRR where meaningful, discounted payback, scenario results. Optional Monte Carlo with justified distributions, correlations, seed, iteration count and explicit assumptions. Hypothetical probability is not empirically calibrated forecast.

Presets: document processing agent, customer service agent, software coding copilot, procurement intelligence, manufacturing quality, financial research. Distinct economics and risk; explicitly hypothetical, not investment recommendations.

### 6.4 Visualizations

- Human vs AI resource unit cost; verified outcomes cost comparison.
- Potential-to-realized value waterfall; TCO breakdown.
- ROI vs realization factor; ROI vs success rate.
- 2D heatmaps: review time × success; volume × variable cost; color legend and numeric values.
- Cumulative 5-year cash flow; tornado sensitivity.
- If negative net capacity, show negative values accurately, no clamping to zero.
- Do not force all nine charts into initial page if mobile experience suffers; prioritize the core decision and move advanced ones below.

### 6.5 Tests and acceptance

Create Python reference implementation, deterministic fixtures and equivalent UI tests. Check default oracle, unit conversions, rounding and boundary cases: N=0, e/a=0/100%, p=0/100%, lambda=0/100%, I0=0, total cost=0, negative time savings, break-even >100% or undefined, negative recurring cash flow, no payback, review exceeding baseline, discount rate=0, invalid inputs, NaN/infinite outputs, nonunique IRR. Compare Python vs UI outputs with documented tolerance. Ensure status text and charts agree. Validate fixed costs even when volume is zero if incurred. Test both locales and narrow viewport.

## 7. Business Case Workbook

Create generic .xlsx workbook with input styling and formulas, no employer data. Sheets: README, Assumptions, Project Register, Unit Economics, Benefit Register, TCO, Cash Flow, Scenario Analysis, Project Summary, Actual vs Forecast. Portfolio Summary may aggregate selected projects and reconcile common costs without optimizing their selection. Include data validation, units, notes, formula checks, no double counting, transparent assumptions, input/output separation; avoid external links/macros. Provide fictional sample rows and reconcile default oracle. If binary artifact is not appropriate for repo, keep generation script and document output location.

## 8. Visual/editorial production

Candidate figures:
1. AI productivity–profitability gap (real sources; no incompatible denominators).
2. AX Value Realization Funnel.
3. Agent TCO taxonomy.
4. Reliability vs verified outcome cost.
5. Human intervention cost curve.
6. Realization factor vs ROI.
7. Architecture selection matrix.
8. Enterprise value chain / measurement map.
9. Causal impact/counterfactual.
10. Conceptual project screening matrix (illustrative, no ranked allocation).
11. AX-VRF five layers.
12. AX management reporting stages.

Use static SVG/accessible existing chart components and reproducible data/code; label empirical, conceptual or hypothetical. Don't put indispensable claims only in charts or widgets. Write Korean source first, then idiomatic English adaptation, not literal translation. Preserve thesis, factual figures, assumptions, limitations and caveats; illustrative localization can differ if transparent and internally consistent. Surface material thesis changes for author review per editorial rules.

Main research target ~4,000–6,000 English words if justified; split excess into technical appendix or later articles, not scope creep. Executive summary for CFOs. Clear opening answer and Explain → Model → Test → Interpret. Use correct units, citations, references, data-through date, method, limitations and change log. Show failure cases and contradictory evidence. Avoid hype, unsourced causal claims, promises of ROI or headcount replacement.

Existing internal link candidates (verify paths, titles, language and actual relevance): agent platform early lessons; agent tool idempotency/approval/retry; conversation vs run; agent architecture map/patterns/state; LangGraph removal; AI handoff queue Lab; FDE economics Wonderful/Reflection; AWS/Palantir FDE; Bayesian efficient markets; GPU economic life; CoreWeave valuation. Do not invent paths or link solely for SEO.

## 9. Repository and publishing conventions

- Read current topic registry and nearby content before deciding section/subsection. Likely AI & AX / AX (research) and Lab / Experiments (implementation); check schema. Suggested main slug ai-agent-unit-economics. Use existing taxonomy rather than inventing topics.
- Korean source under src/content/posts/<section>/..., English under src/content/posts/en/<section>/...; follow actual existing layout. Paired MDX with same translationKey, matching structural frontmatter, draft: true, comments: true in both. Choose 2–5 tags, registered primaryTopic included in topics, freshness/review date. Use AnswerBlock and accessible HTML. Optional social image only if valid existing asset added.
- Inspect and reuse interactivity patterns. Do not add SSR/React or new telemetry. Keep noindex/preview policies, canonical/hreflang, crawler access and privacy rules intact. No unrelated site redesign.
- Branch content/ai-agent-unit-economics; do not commit directly to develop/main. Draft PR to develop; do not merge without review/CI and user authorization. Production requires separate explicit approval. No publication, external submissions, purchases, private data transfer or destructive changes.
- Run npm test, npm run check:pages, npm run check:functions, npm run check:cloudflare, npm run build (confirm scripts exist); report failures and exact commands. Review responsive layout, language switch, formulas, links, static HTML, draft exclusion from production and noindex in Preview.

SEO/AEO: target AI Agent ROI, Enterprise AI ROI, AI Agent Unit Economics, cost per outcome, AI productivity vs profitability, AI value realization, AI TCO, AI investment evaluation; KO: AI 도입 효과, AX ROI, AX 사업계획, AI Agent 운영비, AI 투자수익률, AI 성과 측정. Do not claim search volume without data or guarantee citations. Clear definitions, direct answers, citations, metadata and schema using existing site conventions.

FAQ candidates: how calculate AI agent ROI? Is employee time saving financial benefit? What is agent TCO? What is CPVO? How measure realized value? When is AI more expensive than manual work? How should CFOs evaluate investments? Productivity vs profitability?

Prepare Korean and English LinkedIn drafts with “Saving time is not the same as saving money”; optional short CFA Institute AI Hub adaptation after verifying current requirements. No external posting/submission.

## 10. Deliverables (keep research artifacts separate from publishable MDX)

Recommended project folder research/ai-agent-unit-economics/; follow repo practices and document any changes to paths. This brief is the source of truth for execution.

| File | Deliverable |
|---|---|
| 01-research-brief.md | findings, validated figures, hypothesis outcomes, contrary evidence, limits, contribution |
| 02-evidence-matrix.csv or .xlsx | claim-level evidence and primary sources |
| 03-article-outline.md | final structure, claims, evidence IDs, figures, formulas, links |
| 04-ai-agent-unit-economics-ko.md | Korean draft (plus paired draft MDX when ready) |
| 05-ai-agent-unit-economics-en.md | natural English adaptation (plus paired MDX) |
| 06-ai-roi-reference-model.py | unit economics, ROI, cash flow, NPV, IRR, payback, scenarios/sensitivity and tests |
| 07-ai-agent-roi-lab-spec.md | UX, formulas, architecture, presets, visualizations, acceptance tests, prototype/implementation |
| 08-ax-business-case-template.xlsx | reusable workbook; include reproducible generator if needed |
| 09-visual-assets/ | editable figures, data, reproducible source code |
| 10-publishing-package.md | metadata, FAQ, links, reference list, social drafts, update plan |
| 11-editorial-review.md | changed/rejected hypotheses, evidence limits, financial/technical tests, critique, open issues |
| 12-follow-up-research-backlog.md | Research II evidence: industry P&L, AI use cases by function, project returns, implementation feasibility, allocation/optimization methods, source leads and falsifiable hypotheses |

Research II backlog is a research inventory, not a mandate to develop that article or Portfolio Optimizer now. Suggested follow-up methodology: start from sector P&L/value chain, identify addressable economic pools, assess technology feasibility and adoption, estimate risk-adjusted incremental FCF, constrain by budget/developer/domain experts, model shared platform dependencies and overlapping benefits, optimize with MIP/knapsack and test scenarios. Treat all initial ideas about industry rankings as unverified.

## 11. Execution phases and review

- [ ] Phase 1 — discover research, inspect existing content and site conventions, log sources.
- [ ] Phase 2 — validate evidence, counterexamples, denominators and dates; evidence matrix.
- [ ] Phase 3 — refine thesis, AX-VRF, value realization, CPVO and assumptions; surface material changes for review.
- [ ] Phase 4 — Python model, oracle verification, break-even, sensitivity, cash flows, tests.
- [ ] Phase 5 — Korean source then English adaptation, visual assets, citation and internal link audit.
- [ ] Phase 6 — ROI Lab, workbook, responsive UX and reproducible artifacts.
- [ ] Phase 7 — independent finance, engineering, data science, editorial, confidentiality and UX review; fix issues.
- [ ] Phase 8 — draft PR and CI status, handoff for author/Preview review; no production merge.

Review finance: resource vs cash, EBIT vs ROI, incremental cost, no duplicate benefits, valid payback/NPV. Engineering: costs, retries, review/fallback, reliability and architecture. Data science: causal design, uncertainty, denominator and extrapolation. Editorial: coherent Korean and English, original argument, readable figures, limitations. Risk: public data only, no confidential claims, no misleading certainty. UX: mobile, accessibility, parity.

## 12. Definition of done

- All important external numbers linked to verified original evidence, data dates and limitations.
- Clear distinction between capacity, financial benefits, expected risk benefits, cash flow and accounting EBIT.
- Complete cost layers, consistent units, documented assumptions and non-duplicated costs/benefits.
- Economic comparisons against alternative automation; negative ROI cases and conditions explicitly shown.
- Causal validation and uncertainty framework; project-level capital budgeting without unauthorized sector allocation advice.
- Default reference results independently reproduced; edge cases, workbook and Lab calculation parity verified.
- Original AX-VRF diagram and article claim visible without JS.
- Bilingual draft MDX conforming to repo conventions; accessible visualizations and references.
- All deliverables or explicit blockers recorded. CI commands/results reported accurately; no invented execution success.
- No internal employer data, private analytics, unintended website changes or production deployment.
- Draft PR review-ready only after checks; human review before publishing.

Final report: summary of findings, artifacts with paths, hypothesis revisions, source verification, financial and technical validation, test results, blockers and Research II backlog. Do not report task complete if required outputs are absent.

**Start Phase 1 now when an execution agent is explicitly assigned this project. Creating this brief alone does not mean research, implementation or publication has started.**
