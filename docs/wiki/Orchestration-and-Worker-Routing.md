# Orchestration and Worker Routing

The orchestration operator retains the parent outcome while bounded workers
execute child work. The system uses the cheapest competent lane, not the most
agents or strongest available model for every task. Back to [Home](Home.md).

## Choosing depth and workers

Method-only work is appropriate when one agent can safely deliver and verify
the outcome. Orchestration earns its cost through useful parallelism,
specialization or independent challenge. Runtime-backed coordination is
appropriate for durable concurrent ownership/recovery, not every request.

[Model Capability Routing](../../playbook/MODEL_CAPABILITY_ROUTING.md) separates
model, harness and runtime: a model reasons, a harness supplies interaction
and tool behavior, and a runtime provides execution. Competence belongs to
the actual combination plus context and tools. The retained historical Human-Paced Orchestration Model (HPOM)
heuristic was consolidated into this method, not a required standalone system.
[Source catalog](../../playbook/SOURCE_CATALOG.md) preserves provenance.

| Worker class | Best fit |
| --- | --- |
| Core | Broad integration, uncertain architecture, difficult debugging and consequential review |
| Bounded implementer | Clear outputs, isolated edits and tests |
| Helper/investigator | Focused research, reproduction, alternatives or scans |
| Mechanical/local | Repetitive constrained work with direct proof |

Choose reasoning effort separately. Assess instruction following, tool
reliability, context discipline and ability to verify; cost is secondary to
competence. A worker unable to observe necessary proof cannot close the task.

## Delegation and handoff

[Helpers and Communication](../../playbook/HELPERS_AND_COMMUNICATION.md)
owns bounded assignments, evidence targets, explicit stop conditions and
communication. [Worktree Isolation](../../playbook/WORKTREE_ISOLATION.md)
separates writable concurrent work. The operator inspects returned evidence,
resolves conflict, corrects/reassigns stalled work and continues until the
parent outcome is complete or a true boundary blocks it. A child finishing
does not finish the parent. See [Task Lifecycle](Task,-Run-and-Flow-Lifecycle.md).

The [handoff register](../../work/handoffs/README.md) preserves forward
continuation and receipts; session or message presence is not authority.

## Optional helper lanes

The [bounded helper runtime](../../runtime/helpers/README.md) offers one-shot
Ollama for scoped text/drafts and Aider for bounded edits. The parent task
must already be ACTIVE; output paths cannot exceed its contract. Aider checks
clean targets and out-of-scope changes without auto-reverting unrelated work.
Helper result and continuity metadata are evidence, not task truth. Reuse
requires a current compatible context and actual provider health; no helper
inherits review or completion authority.

hcom is optional session/message transport; RnS recovers known active work.
[Execution and Recovery](Execution,-Recovery-and-Worktrees.md) explains
the limits. Provider-specific instructions belong in
[Provider and Tool Guidance](../../playbook/PROVIDER_AND_TOOL_GUIDANCE.md).

## DecisionBroker and Jev

The optional [DecisionBroker](../../runtime/decision/README.md) is a bounded
semantic judgment seam after deterministic eligibility checks. It can rank
eligible tasks, reviews, workers and reviewers. Review evidence preflight and
recovery suggestions remain advisory. It cannot invent candidates or
override policy, dependencies, halt, independence or authorization.

| Mode | Behavior |
| --- | --- |
| off | Deterministic selection; no provider call (default absent configuration) |
| shadow | Observe provider judgments, keep deterministic choice |
| active | Use a valid sufficiently confident eligible choice; deterministic fallback otherwise |

Jev is an optional adapter. External calls may transmit bounded task metadata
and cost money, so enabling them requires applicable authority. Repository
file bodies are not sent by the routing integration; optional content
features have separate explicit gates. Context relevance remains
evaluation-only. No external provider was exercised by this wiki update.

## Detecting stalled work

Read-only [status and waits](../../runtime/README.md#status-surface-v1) derive
canonical ownership and dependency, approval and review waits. The
[NO_PROGRESS advisory](../../runtime/no_progress.py) exists, but its production
signal feed is not wired; capability 6.20 is conditional. Do not treat a
message, silent session or advisory as proof that a worker is stuck. Inspect
actual state and use the bounded recovery or reassignment route.

## Human-paced design and historical browser roles

The [design history](Design-History-and-Recovered-Ideas.md) explains why the
old fixed model tiers, Command Center cockpit and browser roles
(TOWER, ANVIL/FOUNDRY, SENTINEL, SWITCHYARD) are not universal MAPSL
requirements. Their useful principles survive in bounded worker routing,
explicit role binding, separate feature/integrated review and dependency-first
coordination. Current authority and the actual target project determine the
applicable roles, not a historical label.
