# Methods and Protocols

MAPS_L has many procedures, but they do not all carry the same authority.

This page is **orientation only**, not another operating contract. Current
[`AGENTS.md`](../../AGENTS.md),
approved project/roadmap/task scope, canonical runtime/task state, and direct
evidence remain stronger.

The canonical reusable-method router is
[`playbook/INDEX.md`](../../playbook/INDEX.md).
Use its **Route by situation** table rather than treating this wiki page as a
second method catalog.

## Authority hierarchy

```text
human authority
→ AGENTS.md global operating contract
→ approved project / roadmap
→ active task contract
→ canonical runtime / task state
→ one relevant MAPS_L method
→ project-specific protocol when needed
→ evidence / review / handoff
```

A method may define how its own job is performed. It does not create new project
scope merely because it exists.

## THINK and PLAN

These native methods do not require another system or planning ledger.

| Method | Purpose | Trigger |
| --- | --- | --- |
| [THINK](../../playbook/DECISIONS_AND_SAFETY.md#think--reasoning-and-judgment) | Test the frame, competing explanations, alternatives and counterexamples. | Material ambiguity, competing evidence or a failing strategy. |
| [PLAN](../../playbook/PROJECT_BOOTSTRAP.md#plan--proportional-adaptive-planning) | Define observable DONE and near-term executable work; adapt to evidence. | Durable project, material plan change or a real dependency/readiness gap. |

For example, when a migration test fails, THINK distinguishes a missing
dependency from a regression or invalid assumption. PLAN determines what that
evidence changes about the next eligible action. If the fix is obvious,
direct work is sufficient. Neither method grants permission.

THINK: execute directly if the next safe action is clear; otherwise separate
observations and plausible explanations and seek the smallest discriminating
test. Challenge consequential confidence with a real counterexample; reframe
when repeated material failures indicate a shared false assumption. Stop
reasoning when another step will not change the authorized action. Record
chosen/rejected material alternatives, assumptions, decisive evidence and
reversal conditions.

PLAN: make DONE and final proof precise, current phase detailed enough for
dependencies, first wave owned and testable, later phases directional. State
expected observations for consequential steps. A failed validation may require
local DO recovery, reshaping, research, reprioritization or THINK reframing.
Speculative alternatives are not live tasks. Dynamic method routing and shallow
multi-branch search were not justified as defaults.

PLAN continues through steering, task lifecycle and trajectory checks.
[Research](../../playbook/RESEARCH.md) supplies evidence; [Emergence](Emergence,-Triage-and-Learning.md)
surfaces improvement candidates, not authorization. The
[native method router](../../playbook/INDEX.md#native-think-and-plan-routes)
owns the operating routes and historical provenance.

## Choosing a method

Start with the concern, then use the one trigger row in the
[playbook index](../../playbook/INDEX.md)
that matches it.

### Method map

The following routes cover the candidate's 24 playbook owners. THINK and PLAN are native sections in existing owners, not extra files.

| Situation | Canonical method |
| --- | --- |
| Frame a durable project | [Project Bootstrap](../../playbook/PROJECT_BOOTSTRAP.md) |
| Turn concise intent into bounded work | [Request Compilation](../../playbook/REQUEST_COMPILATION.md) |
| Decide whether consequential work is ready | [AGI Standard](../../playbook/AGI_STANDARD.md) |
| Execute/review/finish a bounded task | [Task Lifecycle](../../playbook/TASK_LIFECYCLE.md) |
| Delegate or communicate across agents | [Helpers and Communication](../../playbook/HELPERS_AND_COMMUNICATION.md) |
| Preserve exact run/review integrity | [Execution Integrity](../../playbook/EXECUTION_INTEGRITY.md) |
| Choose the next task | [Program Steering](../../playbook/PROGRAM_STEERING.md) |
| Recheck the roadmap itself | [Roadmap Trajectory Check](../../playbook/ROADMAP_TRAJECTORY_CHECK.md) |
| Handle failure, friction, drift, or recurrence | [Repair and Learning](../../playbook/REPAIR_AND_LEARNING.md) |
| Test consequential consensus with formal dissent | [10th Seat Review](../../playbook/TENTH_SEAT_REVIEW.md) |
| Find disconnected or misleading records | [Spiderweb Audit](../../playbook/SPIDERWEB_AUDIT.md) |
| Keep active knowledge and history navigable | [Information Lifecycle](../../playbook/INFORMATION_LIFECYCLE.md) |
| Distinguish authority, facts, Skills and context | [Information Classes](../../playbook/INFORMATION_CLASSES.md) |
| Surface new ideas and cross-root insights | [Emergence](../../playbook/EMERGENCE.md) |
| Gather evidence or evaluate alternatives | [Research](../../playbook/RESEARCH.md) |
| Make consequential or safety-sensitive decisions | [Decisions and Safety](../../playbook/DECISIONS_AND_SAFETY.md) |
| Assess blast radius and reversibility | [Risk and Change](../../playbook/RISK_AND_CHANGE.md) |
| Match work to model/harness capability | [Model Capability Routing](../../playbook/MODEL_CAPABILITY_ROUTING.md) |
| Adapt to provider-specific tools | [Provider and Tool Guidance](../../playbook/PROVIDER_AND_TOOL_GUIDANCE.md) |
| Locate runtime/control-plane responsibilities | [Control Plane](../../playbook/CONTROL_PLANE.md) |
| Isolate concurrent writable work | [Worktree Isolation](../../playbook/WORKTREE_ISOLATION.md) |
| Test a workflow in a bounded simulation | [Simulation Design](../../playbook/SIMULATION_DESIGN.md) |
| Represent a project in ProjectUpdater | [Roadmap and ProjectUpdater](../../playbook/ROADMAP_AND_PROJECTUPDATER.md) |
| Recover retained historical provenance | [Source Catalog](../../playbook/SOURCE_CATALOG.md) |

The playbook index remains the canonical trigger/boundary map. For the
relationships between Spiderweb, information lifecycle and route-cost
analysis, see [Spiderweb and Information Architecture](Spiderweb-and-Information-Architecture.md).

Do not invoke a method merely because it exists. Capability, tools, diagnostics,
review, and historical precedent do not create permission.

## Named mechanisms beyond the method map

The [Work System and Research](Work-System-and-Research.md) page explains
THINK, PLAN, DO, JUDGE and LEARN and the supporting context/research functions.
[Orchestration and Worker Routing](Orchestration-and-Worker-Routing.md)
explains the retained HPOM concept, bounded workers and decision providers.
[Spiderweb and Information Architecture](Spiderweb-and-Information-Architecture.md)
covers knowledge integrity and Digital Fungus. The [runtime map](Runtime-Architecture-and-Controls.md)
covers deterministic control and evidence. These are orientation routes, not
additional operating contracts.

## Important subprotocols and enforced gates

Some operationally important procedures live inside broader owners rather than as
separate top-level methods.

### Operational independence

The [Task Lifecycle operational independence gate](../../playbook/TASK_LIFECYCLE.md#operational-independence-gate)
is REQUIRED for repeatable results: first-time rerun/rebuild/refresh/troubleshoot
instructions, reproducible implementation when feasible, portable secret-free
configuration, provenance and clean/sample reproduction proof when safe and
feasible. OIG-DONE makes this part of parent success. OIG-NA-WHOLE is only for
genuinely one-off work; OIG-NA-AUTO permits only automation to be N/A, retaining
the best manual reproduction path and proportional proof. Record the reason.
See [worked example](First-Task-Walkthrough.md#worked-example--repeatable-csv-report).

### Independent review and revision binding

Consequential review must be genuinely independent when required and bound to the
exact substantive revision. See
[Execution Integrity](../../playbook/EXECUTION_INTEGRITY.md)
and [Checks and Balances](../../docs/CHECKS_AND_BALANCES.md).

### MAPS_L merge gate

Every merge to `main` uses `scripts/opcmd_merge.py`, not an ordinary GitHub
merge path. The canonical rule lives in
[`AGENTS.md`](../../AGENTS.md).

### Handoff loop closure

Forward-looking handoffs are registered and reconciled through
[`work/handoffs/README.md`](../../work/handoffs/README.md).
A handoff transfers continuation context, not authority.

### Repeat-failure escalation

Failures and friction route through
[Repair and Learning](../../playbook/REPAIR_AND_LEARNING.md).
A repeated same-root-cause failure requires a stronger mechanical countermeasure
where feasible rather than another instruction paragraph.

## Project-specific protocols

A project or experiment may own narrower procedures such as frozen evaluation
rules, review prompts, execution runners, scoring packages, custody rules, or a
project-specific state machine.

Those stay with the owning project unless reuse and evidence justify promotion to
a broader MAPS_L method. Project-specific protocol text cannot outrank
`AGENTS.md` or expand approved scope.

For cross-repository project/protocol discovery in Pilot Projects, start at the
[project-control map](https://github.com/BigCatMellow/Pilot_Projects/blob/main/project-control/README.md).
That surface is navigation only.

## Shortest useful read path

Normal work should usually need:

```text
AGENTS.md + approved roadmap/task + one relevant method
```

Add a project-specific protocol, runtime state, evidence, review, or handoff only
when the work actually requires it.

If routine work requires chain-reading several overlapping methods or searching
directories just to find the correct procedure, treat that as a routing or
consolidation defect rather than normal operating cost.
