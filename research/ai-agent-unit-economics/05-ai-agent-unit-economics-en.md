# The Unit Economics of AI Agents: From Productivity Gains to Realized ROI

> Working research draft | Evidence checked through December 4, 2026 | Numerical business examples are fictional and are not market benchmarks. Source, financial and editorial review remain open.

Faster work does not automatically produce higher profits. Freed time becomes financial value only when it supports a defensible change in spending, avoided hiring, or incremental contribution. Review, errors, rework and operating costs can absorb part of that gain. The relevant question is how many outcomes meet an agreed quality standard, at what total cost, and with what incremental cash flow compared with the alternative.

## 1. The question in an annual plan

A budget can count users, deployed agents, token consumption or hours a tool might save. A business case must go further: what changed because of the system, what would have happened otherwise, and what financial results can be verified?

McKinsey's 2026 survey reports that 80% of respondents said AI improved their individual productivity, while 37% reported a positive contribution from AI to their organization's EBIT. Its sample comprised 1,719 respondents across 97 countries. The questions measure different things: these figures are not stages of one conversion funnel, an audited financial result, or an average return on investment. They do, however, illustrate why individual productivity and enterprise financial outcomes deserve separate measurement. [M1](https://www.mckinsey.com/capabilities/quantumblack/our-insights/the-state-of-ai)

## 2. Capacity is not cash

Imagine 1,000 employees each save 30 minutes a day over 240 working days, at a fully loaded labor rate of KRW 50,000 per hour. The arithmetic produces 120,000 hours, or KRW 6 billion of potential capacity value. It does not establish KRW 6 billion in savings: if payroll and output remain unchanged, there may be no corresponding financial benefit.

Begin with eligible work and actual adoption. Deduct review, correction and fallback to obtain net capacity. Then identify a distinct conversion mechanism: less paid overtime, reduced outsourcing, a substantiated change in a hiring plan, or additional output that earns incremental contribution. Revenue benefits should exclude the incremental costs needed to generate that revenue. A hiring-avoidance claim needs a credible baseline plan, and the same freed hour cannot be counted simultaneously as an outsourcing saving and as capacity for extra revenue.

We use λ, the **value realization factor**, as a simplified assumption for the fraction of positive potential capacity value that becomes defensible financial benefit. It is an illustrative analytical input, not an industry standard or a universal conversion rate. A real business case should assign owners and evidence separately to each benefit.

## 3. From token costs to verified outcomes

An AI workflow uses more than inference. Retrieval, storage, tool calls, retries, monitoring, evaluation, security, maintenance, training, human approval and exception handling all consume resources. A cheaper model call can still result in a more expensive workflow if it increases review and rework.

We propose an analytical measure related to existing FinOps outcome-cost concepts:

> **Cost per verified outcome (CPVO) = total workflow resource cost within the comparison boundary ÷ outcomes meeting the agreed quality, policy and timing criteria.**

The numerator includes failed runs, retries, human review and manual fallback. Manual and AI-assisted alternatives must produce comparable outcomes. If there are no verified outcomes, CPVO is undefined. This is an adaptation of an established cost-per-outcome approach, not a new industry standard. [M5](https://www.finops.org/wg/finops-for-ai-tools-services-considerations/)

In one banking customer-service example, McKinsey estimates tokens at 20–25% of variable run costs and human oversight at 70–75%. This consultancy estimate is specific to that workflow; it is not a representative breakdown of all agent costs or total cost of ownership. [Source](https://www.mckinsey.com/capabilities/quantumblack/our-insights/where-ai-agents-pay-off-a-practical-guide-to-the-economics-of-agentic-workflows)

A resource-cost view is useful for comparing workflows. It is not automatically the same as incremental cash flow. Time spent by an existing salaried employee uses capacity even if payroll does not change; paid overtime or a new contractor, by contrast, can create incremental cash expense.

## 4. A fictional business case

Suppose an organization handles 20,000 tasks a year; all are eligible and the system is used on 60%, or 12,000. A task takes 30 minutes manually. Each AI-assisted task requires five minutes of review. In 85% of cases it completes without manual fallback; in the remaining 15%, fallback adds 30 minutes beyond review.

Net time freed per applied task is `30 − 5 − (1 − 0.85) × 30 = 20.5 minutes`, or 4,100 hours a year. At KRW 50,000 per hour, potential capacity value is KRW 205 million. Assume, solely for illustration, that 40% converts to financial benefit: KRW 82 million.

At KRW 1,500 in variable AI cost per applied task, KRW 30 million of annual fixed operating cost and KRW 50 million of initial investment, first-year cost is KRW 98 million. First-year ROI is `(82 − 98) / 98 = −16.3%`. Annual operating net benefit after the first year is KRW 34 million. If that amount persists at a constant rate, simple payback is about 17.6 months. The first-year break-even realization factor is approximately 47.8%.

The calculation does not establish that a company can realize 40%. Taxes, working capital, revenue effects and risk benefits are excluded. The next step is to connect each assumed benefit to a baseline, owner and observable cash mechanism.

## 5. Reliability changes the economics

Suppose a workflow has 30 sequential stages, each with a 99% success rate, and assume the stages are independent and identical. The probability that all succeed is `0.99^30`, approximately 74%. Real workflows have different steps, correlated errors, retries, checkpoints and partial recovery, so this simple calculation is an illustration rather than a system forecast.

The relevant optimization is quality-adjusted cost, not the cheapest inference. Completion without manual fallback is also distinct from final verified completion: a human may repair a failed run and still produce a valid result. Record these rates separately.

## 6. An agent is one alternative

Compare the same task and quality bar across manual work, deterministic software, RPA, traditional predictive models, human-led copilots, fixed LLM workflows and more autonomous agents. Consider setup cost, volume, exceptions, latency, approvals, auditability and maintenance. The most autonomous architecture is not necessarily the most economical.

Evidence on productivity is context-dependent. In a published study of customer support, access to an assistant increased issues resolved per hour by an average of 15%; the study concerns an assistant at one organization, not autonomous-agent ROI. In METR's 2025 randomized experiment, 16 experienced open-source developers took 19% longer on 246 familiar-repository tasks when AI tools were allowed. That is not evidence that all developers are slower or that today's tools have the same effect. [M2](https://doi.org/10.1093/qje/qjae044), [M3](https://metr.org/blog/2025-07-10-early-2025-ai-experienced-os-dev-study/)

In a separate experiment, AI helped consultants complete selected tasks faster, yet reduced correctness on a different task deliberately chosen to be difficult for the model. A persuasive answer can be wrong; evaluation must check outcomes, not just fluency or speed. The task and model choices limit generalization. [M6](https://doi.org/10.1287/orsc.2025.21838)

## 7. Measure beyond labor

The value register can include verified overtime savings, changes in quality and rework, incremental contribution, working capital, and expected loss reduction. Keep expected risk benefits distinct from cash already realized, and assign each benefit a unique owner and identifier.

Take a fictional procurement example. A 5% fall in purchase prices does not establish that AI saved 5% if a comparable market benchmark fell 7%. Nor does it alone prove an AI loss. Contract timing, specification, volume, freight, suppliers, foreign exchange and benchmark lag all affect the counterfactual.

## 8. Test against a counterfactual

Where feasible, randomly assign comparable tasks or users to access and control groups. A phased rollout can randomize the order of adoption. If randomization is impractical, matched controls or difference-in-differences can help, but require attention to selection, pre-intervention trends and concurrent changes.

Measure workload and quality together, and distinguish self-reported time savings from system logs. Statistical confidence intervals from an appropriate design are different from management's hypothetical downside and upside scenarios. A randomized multi-firm study of access to Microsoft 365 Copilot provides an example of a research design, not an estimate of agent ROI. [M8](https://www.nber.org/system/files/working_papers/w33795/w33795.pdf)

## 9. From outcomes to cash flow

Separate the initial investment from annual incremental cash flows. Net present value discounts those cash flows and subtracts the initial outlay. Use nominal cash flows with a nominal rate, or real cash flows with a real rate. Model taxes and working capital explicitly if they matter; do not assume a tax shield without supporting calculations.

Simple payback is intuitive but ignores cash flows after recovery and the time value of money. Internal rate of return may be absent or nonunique when cash flows change sign more than once, so interpret it alongside NPV. A staged pilot also creates options to expand, defer, stop or switch architecture as evidence improves.

## 10. The AX Value Realization Framework

Treat AI transformation as five connected layers, each with a different decision and owner:

1. **Technical:** Does the system meet reliability, security and evaluation requirements?
2. **Operational:** Is it used on eligible work, and are net hours or other process outcomes improved after review and rework?
3. **Economic:** What do verified outcomes and the entire workflow cost relative to alternatives?
4. **Financial:** Which benefits and costs are validated in contribution, savings and incremental cash flow?
5. **Strategic:** Can the capability scale or create useful future options?

Passing one layer does not guarantee the next. Record forecasts, observed operational effects, Finance-validated benefits and realized cash impact as separate stages. In BCG's survey, 95% of its selected “future-built” group reported using clear KPIs **or** directly tracking AI P&L value. That does not mean they all did both, and the survey association does not establish that tracking caused better outcomes. [M7](https://www.bcg.com/publications/2026/the-formula-for-agentic-ai-value)

Saving time is a starting point. A defensible investment decision requires verified outcomes, a credible counterfactual and incremental cash flows after the full cost of achieving them. Decisions about allocating budgets across industries and functions belong to a separate portfolio research project.
