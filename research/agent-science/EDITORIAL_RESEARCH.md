# Agent Science — editorial and research notes

Status: proposed essay and experiment; no empirical agent study was run. Research review: 2026-12-04. Source and feature status must be rechecked before publication. The 23rd series position follows the repository's existing continuous ordering and is a draft editorial placement; existing positions are unchanged.

## Evidence and claim register

| Claim | Classification | Source / scope | Limit |
|---|---|---|---|
| Sessions reduce some custom persistence work | Author account and documented integration | [Google sessions with ADK](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/sessions/manage-with-adk) | Does not guarantee workflow recovery, streaming, or eliminate backends; author to verify their own implementation. |
| Structured and natural-language profiles coexist; structured retrieval must be explicitly requested; adding or editing schemas does not backfill | Technical documentation | [Memory profiles](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/profiles) | Recheck availability, release status, access, schema support and regions before publication. Scope alone does not establish authorization. |
| Evaluation supports cases, traces, raters, user/environment simulation | Technical documentation | [Agent evaluation](https://docs.cloud.google.com/gemini-enterprise-agent-platform/optimize/evaluation/agent-evaluation) | Product announcement of overall GA does not establish GA for every feature; author has not tested it extensively. |
| AWS provides managed agent runtime and memory | Cross-vendor fact check | [Runtime](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/runtime-how-it-works.html), [memory](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/memory-get-started.html) | No claim of equivalent capabilities, regions, status or cost to Google. |
| Reliability is multidimensional | Research finding | [Rabanser et al.](https://proceedings.mlr.press/v306/rabanser26a.html) | Findings concern the paper's 15 models and two benchmarks; avoid universal claims. |
| pass@k and pass^k ask different questions | Research methodology | [Anthropic](https://www.anthropic.com/research/demystifying-evals-for-ai-agents) | Individual tasks, repetitions, estimators and correlations require care. |
| Serverless analogy and changing developer attention | Author hypothesis | [Lambda announcement](https://aws.amazon.com/about-aws/whats-new/2014/11/13/introducing-aws-lambda/) | Neither interoperability nor lower total costs is established. |
| 95% independent success repeated 20 times | Mathematical illustration | 0.95^20 = 0.3584859224 | Not an empirical agent measurement. |

## Proposed experiment

2×2 configurations: no persistent memory; natural-language only; structured only; hybrid. All groups receive the same current-session context. Feed equivalent past-session scenarios during memory formation, then withhold prior transcripts during evaluation. Reset user scopes and memory state. Compare complete systems under realistic budgets separately from controlled representation ablations; differing extraction, retrieval and prompts prevent attributing system effects to schema alone. A numerically best hybrid does not prove a statistical interaction.

Prespecify task success as the primary outcome, preference application as a key secondary outcome, retrieval/update as diagnostic, and leakage and severe failures as guardrails. Record latency, failed runs, tool/model calls, review, retries and cost. Compare paired tasks, account for clustering, uncertainty and multiplicity. Split by task, user or environment according to the intended generalization. Human-check graders and protect a holdout.

100 scenarios × five repetitions × four groups = 2,000 agent executions, not total model calls or an adequate power calculation. Memory formation, multi-turn calls, graders, pilots, simulation and retries add costs. Preserve code/configuration, exact available model identifiers, prompts, scopes, state, data, graders, run times and traces under appropriate privacy rules. Hosted components may not be fully reproducible.

## Editorial and implementation limits

The bilingual draft is based on the author's v2 perspective, not a newly performed study. The numerical graphic is synthetic. Research cases are fictional. Confirm the author's personal description and exact memory-profile feature availability before publication. A completed build does not validate product claims. Existing series currently enforces a contiguous learning order; this article is appended as draft 23 under the existing delivery/operations stage rather than changing any earlier post. A separate Agent Science series was not created.

## Reader-focused revision

The Korean and English titles now point toward 2027. The opening condenses Google's naming history into a brief aside: Google's [current product page](https://cloud.google.com/gemini/platform) says Gemini platform, and its [free-program documentation](https://docs.cloud.google.com/free/docs/free-cloud-features) lists Gemini Enterprise Agent Platform and Vertex AI as former names. Other official documentation still uses the longer name; the exact rebrand date has not been verified. The independent Agent Engine naming history is omitted from the opening.

The revised article uses the conditional preference example to connect memory representation and evaluation. The memory visual follows the input, alternative representations and a new task; the responsibility and experimental-loop graphics clarify decisions and sequence. Detailed experimental methods remain in the notes above. The calculator now server-renders its default 95% curve and 20-run point; its default is correct before client JavaScript runs. Interaction tests cover synchronization and bounds. An actual device/browser visual review and author confirmation of personal experience remain necessary before publication.
