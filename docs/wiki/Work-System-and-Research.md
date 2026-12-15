# Work System and Research

MAPSL is a coherent work system, not just a task runner. The original
[system map and comparative study](../../work/research/2026-11-26-work-system-research.md)
describe THINK → PLAN → DO → JUDGE → LEARN, supported throughout by research,
context, memory and governance. These are functions, not five mandatory
separate agents, daemons or runtime commands.

Back to [Home](Home.md).

## The operating cycle

| Function | Purpose and existing owner |
| --- | --- |
| THINK | Question the frame, test alternatives, expose uncertainty. [Decisions and Safety](../../playbook/DECISIONS_AND_SAFETY.md#think--reasoning-and-judgment). |
| PLAN | Define DONE and proof, plan backward, shape the next wave and adapt. [Project Bootstrap](../../playbook/PROJECT_BOOTSTRAP.md#plan--proportional-adaptive-planning). |
| DO | Execute within a bounded task; recover from failure. [Task Lifecycle](../../playbook/TASK_LIFECYCLE.md) and [Execution Integrity](../../playbook/EXECUTION_INTEGRITY.md). |
| JUDGE | Verify observable evidence, evaluate independently when required, correct blocking findings. [Checks and Balances](../../docs/CHECKS_AND_BALANCES.md). |
| LEARN | Capture failures, derive reusable lessons, freeze regressions and evaluate candidates. [Repair and Learning](../../playbook/REPAIR_AND_LEARNING.md) and [Emergence](../../playbook/EMERGENCE.md). |
| RESEARCH | Resolve material questions with authoritative sources, provenance, disagreements and explicit uncertainty. [Research](../../playbook/RESEARCH.md). |
| CONTEXT / MEMORY | Deliver required inputs and trusted guidance with provenance and bounded retrieval. [Context, Memory, Skills and Capabilities](Context,-Memory,-Skills-and-Capabilities.md). |
| GOVERNANCE | Keep every decision, action and promotion inside human-approved authority. [Review and Authority](Review,-Authority-and-Merge-Safety.md). |

A local failure returns to DO; a dependency or granularity problem returns
to PLAN; evidence against the strategy returns to THINK. JUDGE and LEARN
do not create permission to take new actions. Clear low-risk work need not
invoke every named method.

## Request compilation and AGI

[Request Compilation](../../playbook/REQUEST_COMPILATION.md) converts a
normal-language request plus current project state into an existing bounded
task contract. It carries forward approved authority, narrows output scope,
identifies dependencies, acceptance and evidence, and marks real escalation
boundaries. The rendered prompt is a view, not a competing source of truth.

AGI stands for Agent-Grade Instructions. Its ten core fields are outcome,
owner, sources, preconditions, work boundary, inherited decision authority,
acceptance criteria, verification, review and recovery/escalation. Conditional
extensions cover material environment, rollback, side effects and other
constraints. The [AGI Standard](../../playbook/AGI_STANDARD.md) owns readiness
and the [task template](../../templates/task.md) records it. Readiness is not
authorization.

## From strategy to execution

[Project Bootstrap](../../playbook/PROJECT_BOOTSTRAP.md) begins with reality
and defines the destination. [Roadmap and ProjectUpdater](../../playbook/ROADMAP_AND_PROJECTUPDATER.md)
describes backward planning, forward phases, dependency-aware first waves and
mission-meeting challenge for consequential projects. ProjectUpdater is a
checklist representation/import route, not canonical mutable task truth.
[Program Steering](../../playbook/PROGRAM_STEERING.md) chooses the next eligible
task. [Trajectory Check](../../playbook/ROADMAP_TRAJECTORY_CHECK.md) asks whether
accumulated evidence changes the whole roadmap; it is not routine task selection.
[Simulation Design](../../playbook/SIMULATION_DESIGN.md) provides bounded
scenario tests rather than assuming plausible output is production proof.

A separate mission/multi-task goal object (6.34) is conditional on real loss
of parent intent despite existing project/task references. Use the existing
roadmap, decisions and task dependencies first. The
[direction checklist](../../work/roadmaps/CAPABILITY_CHECKLIST.md#direction-and-continuity)
owns the trigger; do not create a duplicate lifecycle.

Steering selects the next eligible action; an empty queue is not parent DONE
if a criterion, verification or blocker remains. For reusable mechanisms
inspect current owners/tests and prior art; choose reuse, adapt, evaluate or
build custom. Routine repairs need no broad scan. Trajectory checks assess
actual work arcs from commit ranges (not hand-listed PR intervals), consume
friction, handoffs and Emergence, and decide whether to continue, reprioritize,
research, narrow scope, add in-envelope work or stop. Use actual candidate
revision evidence when no merged-main arc exists.

## Research program

The [comparative work-system study](../../work/research/2026-11-26-work-system-research.md)
examines RESEARCH, CONTEXT/MEMORY, DO, JUDGE, LEARN and governance using
pinned upstream evidence and matched controls. It preserves negative results.
Examples include ReAct's evidence-driven reasoning, source-linked compaction,
earlier failure diagnosis and scoped lessons. Adoption depends on measured
benefit, safety and review. The original THINK/PLAN research remains provenance.

| Research area | Evidence or next question |
| --- | --- |
| Skill routing | EXP-A 11/12 exact, F1 .941; EXP-B 19/25, F1 .867, zero false activations but all synonym/fine-ambiguity cases missed. Scoped explicit-first retained; trust/quarantine gates remain separate. |
| Semantic retrieval | Top-1 11/16, precision .64; both hard negatives failed, one forbidden temporal source selected, vocabulary shift missed. Evaluation only; lexical enrichment also failed the frozen gate. |
| Handoff/context | Test preservation of required authority and evidence with fewer irrelevant inputs. |
| Runtime/evaluation | Bind actual harness configuration to real runs before comparative claims. |
| Overall effectiveness | [Benchmark PR #341](https://github.com/BigCatMellow/MAPS_Lean/pull/341) remains gated and unexecuted. |

The [R&D report](../../work/research/2026-11-26-rd-status.md) and
[research router](../../work/research/README.md) own measured results and
historical routes, not this summary.

### Emerging research, not operating policy

The separate [Intrinsic Inquiry research candidate](https://github.com/BigCatMellow/MAPSL/blob/d3751d728579803445645253d47ba6d19ca90185/work/research/2026-12-03-intrinsic-inquiry.md)
explores evidence-triggered curiosity and selection of worthwhile questions
under an approved objective. It is not adopted and does not imply consciousness, independent
terminal goals or continuous autonomous activity. The December 3 research
branch records scripted development fixtures, not actual agent performance.
The batch-edit sensitivity check shows that apparent inquiry savings can vanish
when the direct baseline has realistic tools. Independent held-out fixture
review and a real model trial remain pending. The existing THINK, PLAN,
Emergence and Research methods are its incumbent control. Prime, competitor
mechanisms and proposed GROW remain research inputs; do not introduce another
operating stage without evidence and review.

See [Evaluation and Controlled Improvement](Evaluation-and-Controlled-Improvement.md)
for the distinction between deterministic tests, controlled agent work and
production outcomes, and the conditions for promoting a tested change.

At the inspected [research PR #4](https://github.com/BigCatMellow/MAPSL/pull/4),
30 scripted checks across two fixtures are development evidence only. Actual
comparative model evaluation is NOT_RUN; independent held-out oracle review,
model trial and review receipt remain pending. Proposed observable signals
(curiosity, dissonance, competence, creativity, reflection, foresight) are
candidate reasons to investigate, not independent goals. Compare direct
action/no-op and inquiry using identical realistic tools and budgets, actual
acceptance and independent sealed oracle; stop when optional inquiry will not
improve the next authorized action.

**Continuation at the inspected research head `d3751d7`:** the earlier
research-index edit violated its adapted-file inventory hash; commit
[744d39b](https://github.com/BigCatMellow/MAPSL/commit/744d39bdeb42bbb13bf54f4109c167ea2633d337)
restored the index byte-for-byte. At this exact head,
[migration coverage and tests passed](https://github.com/BigCatMellow/MAPSL/actions/runs/47192193336)
and [review evidence failed](https://github.com/BigCatMellow/MAPSL/actions/runs/47192193367)
because the independent receipt was missing. The pending thread-only handoff
on [PR #4](https://github.com/BigCatMellow/MAPSL/pull/4) requires an independent
reviewer with a disposable workspace and an authorized model/harness to
reproduce the prototype, challenge fixture bias, and author sealed realistic
held-out cases and an independent oracle. Further scripted toy variants are
not the required next step. Recover the live PR head and handoff before acting;
no trial, spending, adoption or merge is authorized by this summary.

## Historical names and provenance

For original names, their rationale and successor routes, see [Design History and Recovered Ideas](Design-History-and-Recovered-Ideas.md).

The [source catalog](../../playbook/SOURCE_CATALOG.md),
[history evidence](../../migration/history-evidence.md) and
[branch evidence](../../migration/branch-evidence.md) map prior mechanisms to
their current owners or retained reference. The Harada full-map candidate
reinforces acceptance dimensions, not a parallel backlog; see the
[master roadmap](../../work/roadmaps/00-MASTER-MAPS-CAPABILITY-ROADMAP.md#full-system-acceptance-dimensions).
Historical HPOM routing is consolidated into model capability routing.
Older architectures and project-specific pilots are not required dependencies.
