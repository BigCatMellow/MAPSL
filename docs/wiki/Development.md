# Development

MAPSL is a controlled successor migration, not a released product. The
[migration plan](../../migration/PLAN.md) owns acceptance, the
[master roadmap](../../work/roadmaps/00-MASTER-MAPS-CAPABILITY-ROADMAP.md)
owns priorities, and the applicable revision's state/CURRENT.md owns the restart route ([dated candidate reference](../../state/CURRENT.md)).

## Recover live authority and state

All pinned GitHub links are dated evidence, not live assignments.
For another target, inspect its actual checkout and applicable instructions,
approved task and permission envelope; do not import MAPSL permissions.

For MAPSL itself:

1. Open [live main](https://github.com/BigCatMellow/MAPSL/tree/main) and
   [live branches](https://github.com/BigCatMellow/MAPSL/branches). Before
   cutover, main holds migration custody, not the complete runtime contract.
2. Inspect [open PRs](https://github.com/BigCatMellow/MAPSL/pulls), exact heads,
   bases, review and CI. Identify the authorized candidate for the task; inspect
   its AGENTS.md, state/CURRENT.md, roadmap, active task and handoff at that
   head. Do not blindly substitute main or select the newest branch by date.
3. Reconcile actual implementation, completion record, PR/CI and local
   claim/run/session state when available. A stale restart pointer, green CI,
   preview publication or candidate contract cannot authorize cutover or
   merge. Record UNKNOWN if local state is unavailable.

## Repository snapshot — December 4, 2026

| Surface | Meaning |
| --- | --- |
| [main](https://github.com/BigCatMellow/MAPSL/tree/6eab0d5dd65eac6b6f8f6e35d63eb76ab640f2d3) | Migration plan and initial inventory, not an accepted runtime. |
| [PR #1](https://github.com/BigCatMellow/MAPSL/pull/1) | Open foundation candidate. |
| [PR #2](https://github.com/BigCatMellow/MAPSL/pull/2) | Open stacked integration candidate; head e407462 at inspection. |
| [Wiki-source PR #3](https://github.com/BigCatMellow/MAPSL/pull/3) | Documentation candidate. At prior corrective head `54d80f9`, [configured tests and migration coverage passed](https://github.com/BigCatMellow/MAPSL/actions/runs/47347558837); [review evidence failed](https://github.com/BigCatMellow/MAPSL/actions/runs/47347558809) for missing receipt. Final corrections require exact-head re-review; inspect live checks before publication. |
| [Inquiry PR #4](https://github.com/BigCatMellow/MAPSL/pull/4) | Separate unadopted research candidate; no real model trial; review receipt outstanding at audit. |
| [Publisher](https://github.com/BigCatMellow/MAPSL/tree/docs/wiki-publish) and [snapshot exporter](https://github.com/BigCatMellow/MAPSL/tree/docs/wiki-audit-snapshot) | Wiki projection/custody only. |
| [November 30 integration batch](https://github.com/BigCatMellow/MAPSL/tree/d246353d88c7dda11fb193516b165897570e4809) | 22 commits ahead of PR #2; component reviews reported, integrated verification/review outstanding. |

The batch adds scoped boundary validation, recovery compatibility, environment
proof, governed lesson operations and harness configuration binding. The
[framework completion record](../../work/tasks/framework-completion-orchestration.md#resume-here)
names component reviews and remaining tests. No check runs were returned for
the integration head at inspection; that does not establish failure or success.

## Direction

The six outcome programs cover direction/continuity, reasoning/context,
execution/reliability, safety/evidence, learning/evaluation and
usability/portability. Read the [roadmap](../../work/roadmaps/00-MASTER-MAPS-CAPABILITY-ROADMAP.md#delivery-order)
for dependency order, not a parallel wiki backlog.

## Research and development

The [R&D report](../../work/research/2026-11-26-rd-status.md), updated November
27, describes the preceding candidate. The
[work-system study](../../work/research/2026-11-26-work-system-research.md)
and [research router](../../work/research/README.md) route to underlying work.

Explicit-first Skill selection has measured strengths but misses synonym and
fine-ambiguity cases. Semantic retrieval remains evaluation-only after failed
frozen tests. The comparative benchmark in
[MAPS_Lean PR #341](https://github.com/BigCatMellow/MAPS_Lean/pull/341) remains
unexecuted and gated. More tests or capabilities do not establish overall
comparative benefit in autonomy, correctness, time or cost.

For the full system loop, research areas, historical concept routes and
unadopted inquiry work, see [Work System and Research](Work-System-and-Research.md).
The [source catalog](../../playbook/SOURCE_CATALOG.md) and
[history audit](../../migration/history-evidence.md) preserve older mechanisms
without implying they are current dependencies.

The [design history and recovered ideas](Design-History-and-Recovered-Ideas.md)
guide connects the historical architecture, source audit, future-ideas
backlog and competitor research to their current owners. It also identifies
unresolved historical evidence rather than silently converting it into
finished capability claims.

## Where to verify

| Question | Source |
| --- | --- |
| Live PR/CI | [Pull requests](https://github.com/BigCatMellow/MAPSL/pulls) and [Actions](https://github.com/BigCatMellow/MAPSL/actions) |
| Capability proof and finish tests | [Checklist](../../work/roadmaps/CAPABILITY_CHECKLIST.md) |
| Historical provenance | [Migration reconciliation](../../migration/reconciliation.md) |
| Runtime implementation | [Runtime map](../../runtime/README.md#how-the-framework-connects) |
| Cutover and bootstrap | [Checks and balances](../../docs/CHECKS_AND_BALANCES.md#successor-merge-controls) |

Protected integration, trusted bootstrap, actual successor branch protection
and owner cutover remain outstanding. The owner approved a separate
[development-preview wiki publication](../../migration/PLAN.md#wiki-publication-before-cutover-owner-decision-2026-12-03)
on December 3. Publication is not runtime acceptance or merge authorization.

Back to [Home](Home.md).
