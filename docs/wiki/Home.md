# MAPSL — Project Wiki

**AI provides the intelligence. MAPS_L provides the structure through which
that intelligence performs work.**

MAPS_L is a provider-neutral operating framework designed to help capable AI
workers complete complex projects reliably, with less unnecessary human
intervention and within human-defined authority. MAPSL is the successor
repository; MAPS_L is the operating method.

## Why it exists

An AI can perform individual tasks well while losing track of earlier decisions,
stopping before the larger objective is achieved, or accepting plausible results
without sufficient evidence. A more capable model alone does not guarantee
continuity, coordination or accountability.

MAPS_L shifts the emphasis from **assigning individual tasks to assigning
responsibility for an outcome**. The human defines the objective, success
criteria and boundaries; the AI manages authorized work toward that outcome.

| Principle | What it means in practice |
| --- | --- |
| Direction | Understand the objective, current reality and what success requires. |
| Execution | Plan, act, delegate when useful, adapt and continue within scope. |
| Reliability | Check results against evidence, recover from failures and use independent review where required. |
| Improvement | Preserve useful knowledge and turn recurring failures into preventive safeguards. |

These are explanatory categories, not additional operating rules.

## How it works

The framework combines an operating contract, reusable methods, durable work
records and optional runtime controls. It can guide one AI worker or coordinate
multiple workers. It is not a new AI model, a model-training system, a guarantee
of correctness or a grant of unrestricted autonomy.

For example, when asked to improve an application, an AI using MAPS_L would
inspect its current state, establish acceptance criteria, make bounded changes,
test the results, address review findings as required and continue until the
approved objective is met or a genuine blocker prevents progress. A recurring
defect calls for a preventive safeguard, not simply another reminder.

The intended benefit is less human effort spent managing each step, without
giving up control of the objective or authority. Comparative performance against
competent ordinary agent-assisted work remains unproven.

## About this Wiki

This Wiki is the **orientation surface for a fresh agent** and an explanation
layer. It is **not an authority store** or a source of live task state. For work
in this repository, the applicable live target contract (candidate snapshot:
[`AGENTS.md`](../../AGENTS.md)),
approved roadmap/task scope, runtime state, merged code/tests, and current
GitHub evidence take precedence.

> **Development status:** MAPSL is the controlled successor to [MAPS_Lean](https://github.com/BigCatMellow/MAPS_Lean), still a migration candidate rather than a released or cut-over system. See [Development](Development.md) for branch status and [Capability Status](Capability-Status.md) for scoped evidence.

## Start here

1. Understand [What MAPS_L Is](What-MAPS_L-Is.md).
2. Apply it with the [First Task Walkthrough](First-Task-Walkthrough.md).

Before acting, [recover live authority and state](Development.md#recover-live-authority-and-state).
Read only the relevant specialist page: [Methods](Methods-and-Protocols.md),
[Spiderweb and Information Architecture](Spiderweb-and-Information-Architecture.md),
[Work System and Research](Work-System-and-Research.md),
[Orchestration and Worker Routing](Orchestration-and-Worker-Routing.md),
[Runtime Architecture and Controls](Runtime-Architecture-and-Controls.md),
or [Capability Status](Capability-Status.md). The sidebar owns the complete navigation.

The candidate [docs/FIRST_RUN.md](../../docs/FIRST_RUN.md) and other projected
repository links are **pinned snapshots**, not live authority. The normal
repository reading budget is:

```text
target authority + approved roadmap/task + one relevant MAPS_L method
```

Do not read the whole Wiki or repository as a prerequisite.

## The system in one view

```text
human owner approves objective and permission envelope
                         |
                         v
orchestration operator recovers truth and selects bounded work
                         |
             acts or dispatches agent slots
                         |
                         v
              evidence returns to operator
                         |
       reconcile -> verify/review -> continue or stop
```

The operator owns the parent outcome. A worker owns only its bounded task.
**Delegation transfers execution, never ownership.** A finished child task is a
reconciliation point, not proof that the larger project is complete.

## Operating depths

Use only as much MAPS_L as the work needs.

| Depth | Appropriate use | Typical mechanisms |
| --- | --- | --- |
| **Method-only** | Small or single-agent work | objective, DONE condition, boundary, verification, one playbook method |
| **Orchestrated** | Multi-task, multi-agent, or long-lived work | roadmap, bounded workers, task records, handoffs, independent review |
| **Runtime-backed** | Concurrent or resumable work needs machine-enforced state | SQLite, LangGraph, run binding, Hooks, optional hcom session transport for Rise & Shine (RnS) recovery |

The existence of a runtime feature is not a reason to use it. Choose the
smallest mechanism that removes a real coordination, authority, recovery, or
verification failure mode.

## Rules that prevent common failures

- Capability is not permission.
- Evidence outranks prose, summaries, and confidence.
- Forward-relevant knowledge should have meaningful relationships, not become isolated or duplicated. See [Spiderweb](Spiderweb-and-Information-Architecture.md).
- SQLite owns mutable task truth; Markdown records human-readable intent and
  evidence. Do not maintain a second hand-edited task database.
- LangGraph recommends routes; it does not create scope or authority.
- hcom transports messages and controls sessions; it does not own task truth.
- RnS recovers known active work; it does not invent or reassign work.
- A context plan assembles what may be read. It is not the same as delivering
  that context to a provider session.
- An open PR or proposal is not current behavior.
- Production code may exist while a successor capability remains **VERIFY** or **FINISH** because
  its required real-world exercise or evidence has not occurred.

## Optional `/pilot` entry point

The repository includes a thin Agent Skill at
[`/.claude/skills/pilot/SKILL.md`](../../.claude/skills/pilot/SKILL.md).
When a client discovers it, `/pilot` invokes the MAPS_L operating method. It is
not another authority source and does not import MAPSL-specific permission
into the target project.
