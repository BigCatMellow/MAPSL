# ICM Architect — technical evaluation and candidate dispositions

Date: 2026-12-26. Status: research evidence; not adopted policy or implementation authority. Plan owner: [master roadmap — ICM improvement arc](../roadmaps/00-MASTER-MAPS-CAPABILITY-ROADMAP.md#icm-inspired-improvement-arc-proposed). Planning record: [ICM evaluation and roadmap](../tasks/2026-12-26-icm-evaluation-roadmap.md).

## Question and recommendation

Can Interpretable Context Methodology (ICM) make MAPS_L easier to operate while preserving its established authority, autonomy, task truth, verification, recovery and learning? **Evaluate selected patterns, not a replacement architecture.** ICM's physical workspace design complements MAPS_L's agent operating method. A useful outcome can be either measured adoption or a reviewed decision to retain the incumbent.

## Source and evidence boundary

- MAPSL main inspected: [c306e7738d150f32b6a2efbdb2d9759ead34a454](https://github.com/BigCatMellow/MAPSL/commit/c306e7738d150f32b6a2efbdb2d9759ead34a454), the accepted successor (Dec 15 cutover). [Current state](../../state/CURRENT.md) records protected-main controls and revoked standing merge authority. Use live GitHub for current PR/CI facts.
- ICM Architect main inspected: [8bc2f5610d3843b3ffa31a142effe6b6337fef3c](https://github.com/RinDig/icm-architect/commit/8bc2f5610d3843b3ffa31a142effe6b6337fef3c). Primary sources: [README](https://github.com/RinDig/icm-architect/blob/8bc2f5610d3843b3ffa31a142effe6b6337fef3c/README.md), [skill](https://github.com/RinDig/icm-architect/blob/8bc2f5610d3843b3ffa31a142effe6b6337fef3c/SKILL.md), [core](https://github.com/RinDig/icm-architect/blob/8bc2f5610d3843b3ffa31a142effe6b6337fef3c/references/core.md), [forms](https://github.com/RinDig/icm-architect/blob/8bc2f5610d3843b3ffa31a142effe6b6337fef3c/references/forms.md), [system map](https://github.com/RinDig/icm-architect/blob/8bc2f5610d3843b3ffa31a142effe6b6337fef3c/references/system-map.md), [link checker](https://github.com/RinDig/icm-architect/blob/8bc2f5610d3843b3ffa31a142effe6b6337fef3c/scripts/links.py), [index generator](https://github.com/RinDig/icm-architect/blob/8bc2f5610d3843b3ffa31a142effe6b6337fef3c/scripts/index.py). MIT-licensed skill; no upstream code imported.
- Van Clief & McDermott, [ICM paper, arXiv:2603.16021v2](https://arxiv.org/html/2603.16021v2), March 18, 2026. Sections 3 (architecture), 4.5–4.6 (reports and limitations), 5 (applicability), 6 (future directions).
- VERIFIED: source contents, selected implementations, and four isolated link checker fixture results below from the preceding read-only evaluation. REPORTED: authors' practitioner experience and MAPSL's historical [practical checks](../../migration/operation-evidence.md) and [framework evidence](../tasks/framework-operating-workflow.md). ASSUMED: candidate patterns can improve MAPSL usability. UNKNOWN: actual comparative effect size, cross-model performance, live target lifecycle performance. No full comparative benchmark, full MAPSL regression run, or independent replication of paper performed. Popularity (~15.7k public stars at inspection) is not proof.

## What ICM does

Three composable primitives: sequence (ordered processing), shelf (homogeneous records), catalog (small navigational pointers). Five forms: pipeline, record library, knowledge bundle, context map, system map. The hierarchy separates root identity/routing, workspace routing, local stage contracts, stable references and per-run artifacts. Contracts identify precise inputs, process, outputs and a check; output of one stage feeds the next. Factory (reusable methods/templates/reference) is separate from product (run-specific data/results). Default small context, roughly 8k tokens per stage, and ~60 lines at the entry point are design heuristics, not experimentally established thresholds.

Build mode extracts a real workflow before selecting a form; restructure inventories, classifies files, checks internal and external consumers, obtains migration approval, detects case-folded collisions, copies/verifies parity then removes obsolete paths; scripts support links, graph/index generation and quote checking. A cold walk tests whether a fresh agent can locate a task, identify inputs/output/checks, determine status and avoid irrelevant material. ICM avoids scaffolding for one-off jobs. Its system map adds source-backed objects/processes, live/leftover/ghost distinctions, and first-order change hits/non-hits. External consumers may be invisible; mapping is not a substitute for source truth.

## Comparative assessment (design-level, not performance scores)

| Capability | ICM strength / limit | MAPSL incumbent / disposition |
| --- | --- | --- |
| Simple workspace scaffolding | Vocabulary and concrete physical patterns | [Project Bootstrap](../../playbook/PROJECT_BOOTSTRAP.md) already frames outcome and minimum structure; test a small pattern selection aid only if needed. |
| Selective context | Explicit stage inputs, references and exclusions | [Information Classes](../../playbook/INFORMATION_CLASSES.md), [Execution Integrity](../../playbook/EXECUTION_INTEGRITY.md), [Context Builder](../../runtime/context_builder.py) already distinguish authority, required context, guidance, hashes and on-demand resources. Reuse 6.11/#248; don't duplicate routing. |
| Navigation | Small catalogs and links; cold orientation | [First Run](../../docs/FIRST_RUN.md), [method index](../../playbook/INDEX.md), [Information Lifecycle](../../playbook/INFORMATION_LIFECYCLE.md) and [Digital Fungus](../../tools/digital_fungus.py) already route/measure graph and read-cost proxies. Test real navigation, not just valid links. |
| Task/workflow readiness | Inputs, outputs and checks | [AGI Standard](../../playbook/AGI_STANDARD.md), [task template](../../templates/task.md) and [Task Lifecycle](../../playbook/TASK_LIFECYCLE.md) are richer: authority, risk, preconditions, recovery, ownership, continuation. Retain. |
| Fresh-agent usability | Workspace walk test | [Simulation Design](../../playbook/SIMULATION_DESIGN.md) already has cold/returning-agent scenarios and failure categories; [Operational independence gate](../../playbook/TASK_LIFECYCLE.md#operational-independence-gate) handles repeatability. Extend existing proof, no parallel gate. |
| Change impact | Maps hits/non-hits, real vs unwired, incoming consumers | [Spiderweb Audit](../../playbook/SPIDERWEB_AUDIT.md) and [Risk and Change](../../playbook/RISK_AND_CHANGE.md) cover related information and blast radius. Test precise, cited impact sampling rather than a second graph/spec. |
| Canonical status | Output files and check verdicts | [Work router](../README.md) and [runtime](../../runtime/README.md) separate durable records from canonical task truth and volatile GitHub facts. Keep state store when needed; no disk existence = success assumption. |
| Factory/product | Intuitive reusable vs per-run split | [Information Classes](../../playbook/INFORMATION_CLASSES.md) is more granular; physical layout may help target projects but must not blur evidence/authority/Skills. |
| Sequencing | Especially accessible repeatable steps | MAPSL adaptive PLAN, steering and lifecycle support changing dependencies, independent work and recovery. Numbered stages only where actual fixed order exists. |
| Review/authority/recovery | Readable checks, human or tool review; manual retries | MAPSL explicit scope, AGI, isolation, guarded transitions, immutable bindings and independent exact-revision review are distinct protections. Never substitute a pass file or ordinary human check as authority. |
| Portability | Plain text and local scripts | MAPSL method-only default and optional runtime; [capability checklist](../roadmaps/CAPABILITY_CHECKLIST.md) D0/D2b/D2c/6.35 distinguish target setup proof from broader lifecycle. |
| Learning | Structural refactoring and iterative improvement | MAPSL [Repair and Learning](../../playbook/REPAIR_AND_LEARNING.md) and existing regression/evaluation mechanisms govern promotion and recurrence. Reuse, not new learning ledger. |

### Root-entry cost

At inspected main, AGENTS.md had 276 lines and 15,115 characters (~3,779 tokens at MAPSL's four-character proxy), compared with ICM's ~60-line routing guideline. These files have different jobs: MAPSL's root is binding authority, not just a catalog. This is a diagnostic question about ordinary low-risk startup cost, not a cut target. No contract change is authorized by this evaluation; test routes before assuming size is the problem.

### Validator experiment

The actual pinned ICM links.py was executed with Python isolated mode against temporary fixtures (neither repository was changed). Each fixture was separately substituted into CONTEXT.md; output/ existed and check.md contained either a pass or fail verdict. The printed exit/result was:

| Fixture | Exit | Findings |
| --- | --- | --- |
| Inputs: Working `output/missing.md`, parent directory exists | 0 | 0 broken; permitted during construction |
| Inputs: Reference `references/missing.md` | 1 | 1 broken; missing mandatory reference detected |
| Link `references/guide.md#missing-anchor`, guide exists | 0 | 0 broken; anchors not checked |
| Stage with output/check.md saying `fail: incorrect output` | 0 | 0 broken; stage verdict outside link check scope |

Reproduce by fetching the pinned script, placing it in a disposable directory with references/guide.md and output/check.md, writing one case at a time, and running `python -I links.py .`. The checker is structural preflight, not readiness/review proof. A working-input false acceptance during execution could matter; use mode-specific validation if a demonstrated gap requires it. Generated indexes can also be stale between rebuilds; do not confuse generated with current. No claim of an ICM software defect for its documented checks.

## Research paper assessment

The preprint reports practical content/training workflows, early research and policy deployments, and informal practitioner observations. 30 of 33 respondents reported a U-shaped pattern of editing (more at direction and final alignment); the wider community was 52, invite-only and self-selected. This is self-report, not instrumented measurement. Tests used a single model family (Claude Opus/Sonnet 4.6). No controlled equivalent-prompt comparison, cross-model evaluation or detailed outcome data for many external deployments. The authors acknowledge real-time collaboration, high concurrency and automated branching as poor fits. Sections 6.1–6.3 discuss incremental recompilation, semantic debugging and source integrity as future directions; do not present them as proven runtime features.

Evidence judgment: practical feasibility of sequential files is supported; improved quality, reduced end-to-end cost, generality across models and superiority to frameworks remain unproven. The comparison table in the paper is an architectural tradeoff, not measured benchmark. MAPSL's own broad superiority is likewise not established from documentation alone.

## Candidate disposition

- High: cold-start and interrupted-run navigation measurement using existing simulation/routing tools; test workspace form selection in bootstrap if baseline reveals a gap; test scoped hits/non-hits and incoming consumer discovery if change impact misses occur.
- Medium/conditional: physical factory/product separation where real repeated workflows mix references and outputs; dependency invalidation/reexecution only after demonstrated stale downstream outputs, verify semantic dependencies and permissions (hash or timestamp alone is insufficient).
- Conditional: generated catalog indexes only if existing manual hubs repeatedly drift. Prefer one existing owner/derived index, not new live state. Root compaction only if actual overhead is proven and separate contract-change authorization and independent review are obtained.
- Reject now: wholesale ICM migration, fixed pipeline for adaptive work, extra global AGENTS/CONTEXT authority, rigid size/line budgets, replacing canonical runtime/review/authority with folder status, parallel playbook/graph, moving target files merely for consistency, importing external Skill or scripts by default.
- See [master roadmap](../roadmaps/00-MASTER-MAPS-CAPABILITY-ROADMAP.md#icm-inspired-improvement-arc-proposed) for backward-derived proof, test design and next action. No new capability IDs until a distinct gap cannot be addressed within an existing row.
