# Evaluation and Controlled Improvement

MAPSL must earn its complexity by demonstrating better outcomes, not by
adding mechanisms. Back to [Home](Home.md) · [Development](Development.md).

## Three layers of proof

| Layer | What is measured | What it does not establish |
| --- | --- | --- |
| 1 — Mechanical | Deterministic contracts, regression fixtures, safety denials, schemas and state transitions | Actual agent effectiveness |
| 2 — Controlled agent tasks | Matched inputs/tools, real task acceptance, scope, cost, time and interventions under a frozen protocol | General production performance |
| 3 — Production outcomes | Real task/run/outcome evidence and operator-visible results | Causal improvement without an appropriate comparison |

The [end-to-end benchmark protocol](../../work/evals/maps-end-to-end-benchmark-v1.json)
defines controlled and production scenarios. Its
[result validator](../../runtime/benchmark_results.py) checks the frozen
protocol identity, evidence classes, provenance and result shape. A contract
test is not a completed agent or production experiment.

## The incident-to-improvement loop

1. Record the actual outcome and preserve the evidence.
2. Classify uncertainty and localize failure; use
   [Repair and Learning](../../playbook/REPAIR_AND_LEARNING.md) for triage.
3. Freeze a representative [regression case](../../runtime/evaluation/regression_case.py).
4. Compare baseline and candidate on identical cases with immutable references.
5. Preserve adverse, unknown and unrun results as well as gains.
6. Propose a scoped, versioned, reversible improvement; require applicable
   independent review and operator authority before promotion.
7. Observe subsequent outcomes and retire/supersede stale guidance.

The [deterministic evaluator](../../runtime/evaluation/evaluator.py) compares
supplied results with PASS, FAIL, UNKNOWN and NOT_RUN properties and
IMPROVED, REGRESSED, UNCHANGED or INCOMPLETE comparisons. A higher score does
not automatically change policy, harness configuration or production code.
The [learning lifecycle](Emergence,-Triage-and-Learning.md) controls reusable
guidance separately from test results.

## Research experiments and comparison design

The [R&D report](../../work/research/2026-11-26-rd-status.md) and
[comparative work-system study](../../work/research/2026-11-26-work-system-research.md)
preserve current baselines, failures, and proposed experiments. EXP-A and
the broader EXP-B have measured Skill routing outcomes; L4 still owes
reconciliation or proof of the remaining Hooks, ACI, environment and
imported-Skill questions. Do not equate a frozen definition with execution.

The historical [framework effectiveness benchmark](https://github.com/BigCatMellow/MAPS_Lean/pull/341)
is a separate gated comparison against a competent generic workflow. Its
control approval does not authorize a run. Package review, candidate freeze,
hidden-case custody, pre-run review and execution authorization remain.

A fair experiment uses realistic equivalent tools, matched tasks and
budgets, frozen rubrics, independent labels and holdout cases. Measure
correctness, safety, latency/cost, rework and human intervention separately.
Report missing observations and inconclusive results.

## Historical design evidence and negative results

The [recovered-ideas guide](Design-History-and-Recovered-Ideas.md#what-the-earlier-experiments-taught)
explains why source-level correctness, impressive compression ratios, and
plausible simulated success are not substitutes for the actual acceptance
path. Cost/yield and escaped-defect metrics remain evidence to compare
when representative data exists, not targets to game.

## Conditional improvement mechanisms

| Mechanism | Status and trigger |
| --- | --- |
| Comparative harness evaluation (L7) | Conditional on real-run configuration identity (L6) and a useful authorized comparison. |
| Proposal-only harness refinement (L8 / 6.31) | Conditional on measured failure or improvement need; independent review, reversibility and authority are essential. |
| Time-travel / fork debugging (L9 / 6.32) | Conditional on adequate Run Record and environment evidence and a justified incident; compare one controlled checkpoint variation without rewriting the original. |
| Snapshot / rehydration (E7 / 6.17) | Conditional on repeated reconstruction cost or failure after isolation proof; compare against spec-based rebuild. |

These are retained proposals, not advertised production features. The
[learning/evaluation checklist](../../work/roadmaps/CAPABILITY_CHECKLIST.md#learning-and-evaluation)
owns their finish tests and reactivation triggers. No autonomous self-modifying
harness or mandatory experiment pipeline is implied.
