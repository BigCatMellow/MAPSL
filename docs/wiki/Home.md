# MAPSL — Project Wiki

MAPS_L is a provider-neutral operating system around capable AI workers. It
combines task truth, bounded authority, orchestration, reusable methods,
verification, recovery, and durable evidence. It does not replace agent
judgment, and it is not tied to one model, provider, terminal, or user
interface.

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
