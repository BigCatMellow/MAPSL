# Capability Status

The [capability checklist](../../work/roadmaps/CAPABILITY_CHECKLIST.md) owns
source-reported status, successor evidence, next action and finish test.
The wiki is an orientation surface, not another mutable backlog.

| Category | Meaning |
| --- | --- |
| VERIFIED | Evidence meets the scoped finish test; recheck on path changes. |
| VERIFY | Code, design or tests exist; targeted proof is required. |
| FINISH | Known implementation or evidence gap with a closure step. |
| CONDITIONAL | Revisit on the named trigger. |
| RETIRED | Explicit retirement decision preserves evidence. |

Source DONE, exact transfer, unit tests, disposable end-to-end exercise and
live production operation are different kinds of evidence.

## Verify before relying on a capability

For a fresh assessment, pin a dated subsystem inventory and identify the
applicable revision via [live-state recovery](Development.md#recover-live-authority-and-state).
Read the current roadmap/checklist (CAPABILITY_CHECKLIST.md), including source
status, successor evidence, finish test and trigger. Inspect the production call path / real behavior:
verify the real caller/path, not only a unit test. Record exact code, tests,
actual exercise, review and remaining UNKNOWNs; reconcile discrepancies with
the canonical owner, not a second wiki ledger. Preserve dated evidence links.

For example, 6.21 is source IN PROGRESS / successor VERIFY; 6.4 is source IN
PROGRESS / successor FINISH; H5 is source DONE / successor VERIFY; H4 and E5
are source IN PROGRESS / successor VERIFIED for scoped proof. The columns
are distinct; historical DONE is not production proof.

## Snapshot — December 3, 2026 inspection

The [November 30 integration checklist](https://github.com/BigCatMellow/MAPSL/blob/d246353d88c7dda11fb193516b165897570e4809/work/roadmaps/CAPABILITY_CHECKLIST.md)
contains 80 rows: 18 VERIFIED, 32 VERIFY, 11 FINISH, 19 CONDITIONAL.
These are scoped evidence categories, not a percentage complete. The batch is
ahead of PR #2 and integrated verification/review remains outstanding.

| Area | Examples and limits |
| --- | --- |
| Direction | Canonical task truth and explainable waits exercised locally; fresh-session ordinary-work proof remains. |
| Execution | Atomic startup and exact-run submission exercised locally; opt-in validation and recovery compatibility have component proof. |
| Safety | Self-review refusal and exact evidence binding demonstrated; universal consequential-call guards and successor governance open. |
| Context | Explicit-first selection and guarded send seam exercised; context budgets and broader supply-chain/tool enforcement open. |
| Learning | Governed lesson decisions exercised; authenticated identity and ordinary harness configuration wiring open. |
| Portability | Disposable Linux setup tested; external target/comparative work needs separate authority and proof. |

Navigate to the checklist's [direction](../../work/roadmaps/CAPABILITY_CHECKLIST.md#direction-and-continuity),
[execution](../../work/roadmaps/CAPABILITY_CHECKLIST.md#execution-and-reliability),
[safety](../../work/roadmaps/CAPABILITY_CHECKLIST.md#safety-and-evidence),
[reasoning](../../work/roadmaps/CAPABILITY_CHECKLIST.md#reasoning-and-context),
[learning](../../work/roadmaps/CAPABILITY_CHECKLIST.md#learning-and-evaluation)
or [portability](../../work/roadmaps/CAPABILITY_CHECKLIST.md#usability-and-portability)
group. Check exact revision and actual caller before relying on a capability.

Back to [Home](Home.md). See [Development](Development.md) for branch status.

## Complete capability navigation

Every checklist ID has a route to its explanatory wiki page. The canonical
checklist remains the owner of status, evidence, finish tests and triggers;
this table deliberately does not maintain a second status ledger. Shared
IDs refer to overlapping capabilities, not separate implementation projects.

| Checklist IDs | Concepts | Wiki route |
| --- | --- | --- |
| `6.1`, `6.21` | Task ownership and deterministic lifecycle | [Explanation](Task,-Run-and-Flow-Lifecycle.md) |
| `6.7`, `6.19`, `6.20` | Waits, helper continuity, advisory stall detection | [Explanation](Orchestration-and-Worker-Routing.md) |
| `6.34` | Parent goals and conditional mission object | [Explanation](Work-System-and-Research.md) |
| `H1`, `H2`, `H3`, `H5`, `H6`, `6.2`, `6.3`, `6.4`, `6.6`, `6.15` | Harness, ACI, Hooks, lineage, compute separation | [Explanation](Runtime-Architecture-and-Controls.md) |
| `H4`, `E4`, `6.5` | Validation boundaries and evidence tiers | [Explanation](Runtime-Architecture-and-Controls.md) |
| `E1`, `E2`, `E3`, `6.13`, `6.14` | Environment specification, fingerprint, run binding | [Explanation](Runtime-Architecture-and-Controls.md) |
| `E5`, `E6`, `6.16` | Recovery compatibility and isolation | [Explanation](Execution,-Recovery-and-Worktrees.md) |
| `E7`, `6.17` | Conditional environment reconstruction experiments | [Explanation](Evaluation-and-Controlled-Improvement.md) |
| `SEC1`, `SEC2`, `SEC3`, `SEC4`, `SEC6`, `SEC7`, `6.18`, `6.23`, `6.24`, `6.25` | Threats, enforcement, review and conditional credential brokering | [Explanation](Review,-Authority-and-Merge-Safety.md) |
| `SEC5`, `6.22` | Memory trust and scoped learning security | [Explanation](Context,-Memory,-Skills-and-Capabilities.md) |
| `6.26`, `L1`, `L6` | Run Records and harness identity | [Explanation](Runtime-Architecture-and-Controls.md) |
| `S1`, `S2`, `S3`, `S4`, `S5`, `S6`, `S7`, `6.8`, `6.9`, `6.10`, `6.11`, `6.12`, `6.33` | Information classes, Skills, context budgets, conditional retrieval/packs | [Explanation](Context,-Memory,-Skills-and-Capabilities.md) |
| `L2`, `L5`, `6.27`, `6.28`, `6.30` | Incidents, regression cases and governed lessons | [Explanation](Emergence,-Triage-and-Learning.md) |
| `L3`, `L4`, `L7`, `L8`, `L9`, `6.29`, `6.31`, `6.32` | Evaluation, experiments and conditional refinement/forking | [Explanation](Evaluation-and-Controlled-Improvement.md) |
| `D0`, `D1`, `D2a`, `D2b`, `D2c`, `D3`, `D4`, `D5`, `D6`, `6.35` | Portable setup, pilots and conditional extensions | [Explanation](Operator-and-Developer-Tools.md) |
