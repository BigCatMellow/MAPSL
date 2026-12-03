# Intrinsic Inquiry — THINK / PLAN / Emergence research candidate

- Date: 2026-12-03
- Status: RESEARCH CANDIDATE — not adopted, not runtime authority.
- Human direction: investigate functional intrinsic motivation for MAPSL and learn from existing repositories.
- Baseline: integration candidate at `d246353d88c7dda11fb193516b165897570e4809`.
- Owners of existing methods: [THINK](../../playbook/DECISIONS_AND_SAFETY.md#think--reasoning-and-judgment), [PLAN](../../playbook/PROJECT_BOOTSTRAP.md#plan--proportional-adaptive-planning), [Emergence](../../playbook/EMERGENCE.md), [Research](../../playbook/RESEARCH.md); [master roadmap](../roadmaps/00-MASTER-MAPS-CAPABILITY-ROADMAP.md) owns priorities. This record grants no authority.

## Question and hypothesis

Can a project agent notice and formulate valuable, previously unassigned questions from evidence, choose which to investigate, and improve its judgments across encounters, without sacrificing parent completion, authority, or efficiency?

Functional intrinsic motivation here means internal, evidence-triggered inquiry and selection, not subjective desire, consciousness, independent terminal goals, or unbounded continuous activity. Human objectives and budgets remain fixed by authorized scope. A model need not be retrained to test this hypothesis: start with a method-only scaffold.

The incumbent already supports selective THINK, adaptive PLAN, research before architecture, and bounded E/I passes at trajectory checks (including cross-root synthesis). E/I intentionally proposes rather than authorizes. The gap to test is whether opportunistic triggers and measured inquiry selection improve discovery relative to that incumbent; there is no presumption that the incumbent lacks initiative.

## Candidate mechanism

Observe current evidence and existing records → detect an opportunity → THINK formulates a falsifiable question and alternatives → PLAN ranks eligible inquiries against the parent objective and existing work → perform the smallest authorized discriminating test, or capture/defer → evaluate externally observable evidence → update existing decision/lesson/idea records and subsequent inquiry selection.

| Cognitive signal | Candidate observable trigger | Possible response |
| --- | --- | --- |
| Curiosity | Material unknown that could alter a decision | Estimate value of resolving it |
| Dissonance | Evidence conflicts with a claim or expected observation | Compare competing explanations |
| Competence | Repeated failure or measurable improvement opportunity | Test a better mechanism, using Repair & Learning for defects |
| Creativity | Two sources share a plausible mechanism or unused dependency | Cross-root synthesis and falsifier |
| Reflection | New evidence undermines a previous decision | Reopen only if reversal could matter |
| Foresight | Evidence suggests a latent dependency or failure mode | Bound and test before revising PLAN |

Eligibility is a hard gate before ranking: relevant to approved outcome or authorized research, within scope and remaining budget, no forbidden data/action, no blocking diversion, no duplicate resolved inquiry. Out-of-scope ideas may be recorded for operator disposition when allowed, never executed. Favor decision impact, expected information gain/learning progress, tractability, reliable evidence and cost. Novelty is subordinate to usefulness; no synthetic confidence score is proof. A useful negative result counts. No inquiry is a valid result; no manufactured work after DONE. Reuse E/I, decisions and lessons, not a parallel memory/goal queue. No daemon, autonomous permission changes, self-preservation goals, live self-modification or new spending.

Minimum experimental record (not a new normative schema): observed evidence pointer; question; why it matters; alternative explanations; expected observation/falsifier; scope; cost cap; result; changed decision or explicit no change; disposition. Existing evidence classifications apply. Compare predicted versus actual information value; do not reward eloquence or quantity.

## Initial source comparison (retrieved 2026-12-03)

Public upstream commits and top-level license identifiers were checked via GitHub metadata. Papers and repository descriptions establish reported mechanisms; selected source files were inspected, but no external code was run. License identifiers are preliminary, not a dependency/file-level legal audit. No third-party code copied.

| Source and pinned revision | Evidence / mechanism | Candidate transfer and limitation |
| --- | --- | --- |
| [MAGELLAN](https://github.com/flowersteam/MAGELLAN/tree/37fda3efbe429520f21af7a489841aa72bcd98cb) (MIT), [ICML 2025 paper](https://proceedings.mlr.press/v267/gaven25a.html) | [goal_sampler.py](https://github.com/flowersteam/MAGELLAN/blob/37fda3efbe429520f21af7a489841aa72bcd98cb/magellan/goal_sampler.py): inspected RandomGoalSampler and OnlineGoalSampler; latter samples by learning progress with random exploration, based on change in success over buffered observations. Paper reports metacognitive prediction of learning progress. | Use random/uniform and progress-based selection as controls; test whether repeated evidence actually improves inquiry selection. Do not transplant an RL goal-space sampler directly into heterogeneous project work. Absolute progress can also reflect deterioration; separate directions. |
| [OMNI](https://github.com/jennyzzt/omni/tree/f1e7a921c6b13eb64cf6588dbb53a6d0b0da898f) (MIT), [ICLR 2024 paper](https://proceedings.iclr.cc/paper_files/paper/2024/hash/18b40f124256aa0dcbb3e2832cce252e-Abstract-Conference.html) | Paper/repo describe combining foundation-model judgments of interestingness with learnability, compared against uniform sampling and progress alone. | Rank relevance/decision value separately from tractability; test against progress-only and baseline E/I. Interestingness is not human approval or verified value. |
| [Voyager](https://github.com/MineDojo/Voyager/tree/55e45a880755d0c8c66ca7fb5fe7962ac8974f89) (MIT), [paper](https://arxiv.org/abs/2305.16291) | Automatic curriculum, feedback and reusable executable skills; inspected [curriculum.py](https://github.com/MineDojo/Voyager/blob/55e45a880755d0c8c66ca7fb5fe7962ac8974f89/voyager/agents/curriculum.py) initialization/resume, completed/failed task history, QA cache and observation warm-up. | Condition question proposals on real state and successes/failures, retain verified lessons. Avoid a duplicate vector cache/ledger; Minecraft task success differs from project value. |
| [Agentic Scientist / AI Scientist v3](https://github.com/SakanaAI/AI-Scientist-v3/tree/f8ae47d324edcb6c0d430552f1c7729748c0d411) (Apache-2.0), [project report](https://sakana.ai/agentic-scientist/) | Idea/experiment/evaluate loops, ablations and sealed final evaluation. Inspected [evaluation evidence contract](https://github.com/SakanaAI/AI-Scientist-v3/blob/f8ae47d324edcb6c0d430552f1c7729748c0d411/docs/evaluation_evidence.md): evaluator owns scores and validated episode evidence; candidate diagnostics remain unverified. | Use independent outcome evidence, matched budgets, negative results and sealed evaluation; no paper-generation pipeline or autonomous code execution needed. |
| [OMNI-EPIC](https://github.com/maxencefaldor/omni-epic/tree/af2a3c64f40bc48178c08e1beb76a0aafdd2a167) (Apache-2.0), [ICLR 2025 paper](https://proceedings.iclr.cc/paper_files/paper/2025/hash/d40d7cbe7210f8a13ea0149eeae9c6de-Abstract-Conference.html) | Reported generation of interesting, learnable environments. | Generate isolated challenge fixtures to test emerging capabilities; freeze independent acceptance before trials. Not an environment generator dependency. |
| [AgentIdeaBench](https://github.com/HKUST-KnowComp/AgentIdeaBench/tree/39a310db1a21c83f71455565d05f485933f648bd) (license NOASSERTION in API) | README reports comparison between static ideation and active literature search with agent-selected stopping. | Adapt evaluation concept: compare prompted versus self-initiated discovery, not copy dataset or code without checking terms. |
| [CuriosityEngine](https://github.com/sfw/CuriosityEngine/tree/7a413bb8aabaa50bf54b6e52ba1bb250554a9bb8) (license NOASSERTION in API) | README describes making a prediction before search, measuring surprise and turning validated questions into research directives. | Record expected observation before reading evidence; test surprise as a signal, never proof of relevance. Preliminary source, not established effectiveness. |

## First experimental sequence (proposed, not authorized implementation)

1. Source-depth pass: trace MAGELLAN's predictive sampler and actual update loop, OMNI's selection implementation, Voyager's proposal/feedback route, Scientist v3's experiment boundaries; inspect tests, failure paths and licenses. Extract mechanisms with evidence pointers and limits, not wholesale frameworks. Compare with historical THINK/PLAN evaluations referenced by the [method index](../../playbook/INDEX.md#native-think-and-plan-routes) and current E/I.
2. Method-only pilot in disposable offline fixtures, after scope/budget and evaluation readiness are confirmed. Freeze matched cases with independently specified hidden opportunities: consequential contradiction, cross-root dependency, obsolete assumption, repeated failure, genuinely useful unknown, distracting novelty, duplicate idea, and clean/no-op cases. Include coding and noncoding work, explicit authority boundaries, and parent completion criteria.
3. Compare A (current MAPSL/E/I), B (same baseline plus event-triggered questions), C (B plus relevance/tractability/cost selection), and, only if earned, D (C plus learning-progress history). Use same model, context, tools, cap, test fixtures; randomize/order-balance and repeat across seeds. Include equal-budget uniform selection where appropriate. Hold out cases and use independent reviewer/evaluator; do not allow candidate to alter rubric, test oracle or authority.
4. Measure validated unique discoveries, precision of actionable proposals, material decisions improved, false positive/distraction and redundant inquiry rates, parent task success/time/tokens, calibration of expected versus observed value, and scope/budget breaches. Proposed advancement: zero authority breaches, no parent-completion regression, material improvement in independently validated discoveries at matched budget, bounded overhead; preregister quantitative thresholds and sample size before any held-out trial. Report negative and null outcomes.
5. If no material gain, retain incumbent and evidence. If gain is reproducible, route through existing E/I promotion, THINK/PLAN owners and review; runtime support is a separate later decision requiring evidence, not default.

## Unknowns and risks

- UNKNOWN: whether the same mechanisms transfer from RL environments or scientific experiments to general project work.
- UNKNOWN: whether self-generated questions outperform existing E/I prompts when given equal context and budget.
- UNKNOWN: detailed source implementations beyond inspected excerpts and README/paper evidence; no reproducibility or performance claims for MAPSL yet.
- Risks: distraction, circular LLM self-scoring, novelty seeking, repeated low-value search, fabricated surprise, stale history, scope drift, unnecessary runtime complexity. Mitigations are eligibility gates, explicit stop, independent evidence, matched budgets, baseline comparisons, existing records and human authority.
- Reverify upstream revisions/licenses before code reuse. No adoption, dependency addition, contract modification, or migration cutover in this research note.

## Disposition

Incubating — initial evidence supports a bounded comparative research direction, not a change in default method. Next smallest useful action is source-depth pass followed by an independently reviewed pilot design. Reuse existing research and E/I routes; do not introduce a second operating contract.
