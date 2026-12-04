# First Task Walkthrough

A concrete MAPS_L execution path for a fresh agent. This page is intentionally
portable: use it whether the target is MAPSL itself or another project using
MAPS_L methods.

Back to [Home](Home.md). For the current executable lifecycle, see
[Task, Run and Flow Lifecycle](Task,-Run-and-Flow-Lifecycle.md). For recovery and worktree behavior, see
[Execution, Recovery and Worktrees](Execution,-Recovery-and-Worktrees.md). Check [Capability Status](Capability-Status.md) before
depending on a runtime feature.

---

## Step 0 — Establish the target and authority

Answer these before acting:

```text
What project am I operating on?
What observable outcome does the human want?
What source defines project authority?
What roadmap/task scope is already approved?
What would require fresh human reauthorization?
```

If the target project has local agent instructions, read them. If working inside
MAPSL, [recover live authority and state](Development.md#recover-live-authority-and-state) first. The pinned candidate entry route is
[`docs/FIRST_RUN.md`](../../docs/FIRST_RUN.md)
and the sole repository-wide contract is
[`AGENTS.md`](../../AGENTS.md).

Do not transplant MAPSL-specific permissions into another repository.

---

## Step 1 — Recover reality before planning

Inspect current evidence instead of starting from memory or a stale summary.
Depending on the project, that may include:

- current code/product behavior;
- live repository/PR/CI state;
- approved roadmap and active task;
- current handoff/continuation state;
- relevant data, logs, tests, or user-visible output.

Separate `VERIFIED`, `REPORTED`, `ASSUMED`, and `UNKNOWN` when the distinction
matters.

If authoritative sources materially disagree, freeze only the affected work.
Record both claims and evidence; inspect the actual lease, decision or revision.
Resolve inside authority or escalate the true boundary; keep independent safe
work moving. Two ownership claims do not license either worker to overwrite
the other. See [Execution Integrity](../../playbook/EXECUTION_INTEGRITY.md).

A fresh operator should know what is true **now** before deciding what happens
next.

---

## Step 2 — Define DONE and shape the work

If the project spans sessions, multiple tasks, or multiple agents, first use
[`PROJECT_BOOTSTRAP.md`](../../playbook/PROJECT_BOOTSTRAP.md)
to inspect reality, define the parent DONE condition, plan backward, build the
working roadmap, and identify the first wave. Do not jump straight into isolated
child tasks without a coherent parent destination.

For a small low-risk task, a concise working contract may be enough.

For consequential, multi-agent, or durable work, use the MAPS_L task contract
shape:

```text
GOAL / observable result
SOURCE OF TRUTH
OWNER
ALLOWED OUTPUTS / NON-GOALS
INHERITED AUTHORITY
DEPENDENCIES
ACCEPTANCE CRITERIA
VERIFICATION / EVIDENCE
REVIEW REQUIREMENT
FAILURE / RECOVERY / ESCALATION
```

Inside MAPSL, the canonical template is
[`templates/task.md`](../../templates/task.md)
and consequential work must be `AGI READY` under
[`playbook/AGI_STANDARD.md`](../../playbook/AGI_STANDARD.md).

The purpose is not longer prompts. It is removing consequential ambiguity.

---

Use [THINK](Methods-and-Protocols.md#think-and-plan) if the frame is uncertain;
use PLAN only to the useful horizon. A broken report may need reproduction,
a bounded fix and an output check rather than a multi-agent project.

Before durable work proceeds, connect the task to its parent outcome, relevant decisions and evidence. At a meaningful handoff or work-arc boundary, [Spiderweb](Spiderweb-and-Information-Architecture.md) helps recover missing relationships without inventing dependencies.

## Step 3 — Choose the smallest useful operating depth

### Method-only

Use when one capable agent can own the task safely. Apply the contract, one
relevant method, verification, and stop conditions. Do not add a control plane
for ceremony.

### Orchestrated

Use when work benefits from multiple bounded workers, parallel investigation,
independent review, or multi-task continuity.

The orchestration operator keeps parent ownership and creates **agent slots**
with narrow jobs such as:

```text
worker A → inspect/reproduce
worker B → implement bounded change
worker C → independent review
operator → reconcile all results and decide next action
```

Give every slot a bounded question/output, relevant context, evidence target,
stop condition, and integration owner.

### Runtime-backed

Use when concurrent/resumable work needs durable machine coordination. Then the
active runtime can supply task claims/lifecycle, routing, communication,
recovery, and execution-integrity state. Verify the needed capability is
actually wired before depending on it; see [Capability Status](Capability-Status.md).

The current `maps flow` commands are bounded compositions, not a one-command
autonomous lifecycle. In particular, `flow start` stops before provider/session
launch, `flow handoff` stops before the replacement claim, and `flow
release-check` stops before the verdict. See [Task, Run and Flow Lifecycle](Task,-Run-and-Flow-Lifecycle.md).

---

## Step 4 — Orchestrate; do not merely delegate

The operator's loop is:

```text
inspect parent state
→ choose highest-value eligible action
→ act directly OR dispatch bounded slot(s)
→ observe returned evidence/results
→ reconcile into parent state
→ verify what is now true
→ select the next action
```

Delegation is not a handoff of accountability. If a worker fails, stalls, or
returns incomplete work, responsibility returns to the operator for retry,
reassignment, re-planning, scope correction, research, or escalation.

Do not let parallelism create duplicate edits or multiple owners for the same
output surface.

---

## Step 5 — Execute against evidence

Prefer the smallest change that satisfies the observable requirement.

During execution:

- inspect before changing uncertain systems;
- keep work inside the task/roadmap boundary;
- amend/re-shape an in-scope task when evidence reveals a necessary dependency
  or output path;
- use tests, logs, screenshots, benchmarks, database state, or other direct proof
  appropriate to the work;
- do not hide failed assumptions or unresolved uncertainty.

A task is not complete because the implementation “looks right.”

---

## Step 6 — Verify and review proportionally

Use the smallest proof that is strong enough for the risk:

| Risk | Typical minimum |
| --- | --- |
| Low | accountable owner verifies observable result |
| Medium | relevant tests/reproduction + independent review |
| High | explicit criteria + reproduced evidence + independent review + operator-visible completion summary |

An independent reviewer checks the task, outputs, criteria, and evidence. Review
routes back to the orchestration operator:

```text
APPROVED          → reconcile and continue
CHANGES_REQUESTED → correct and re-review as needed
BLOCKED           → recover/research/reassign or escalate a true boundary
```

Repeatable work MUST satisfy [operational independence](Methods-and-Protocols.md#operational-independence)
before parent DONE: first-time instructions, reproducible implementation when
feasible, portable secret-free configuration, provenance and clean/sample
reproduction proof. If automation is infeasible or disproportionate, only that
component may be N/A; preserve a verified manual path. Whole-gate N/A is only
for genuinely one-off work.

Review is a quality gate, not a routine human permission gate.

---

## Step 7 — Reconcile the child task into the parent

When a child task reaches DONE, the orchestration operator must not stop merely
because one unit of work finished.

It should:

1. record/reconcile what became true;
2. update parent/roadmap state where appropriate;
3. identify newly unblocked or highest-value eligible work;
4. shape/check the next task;
5. dispatch or execute it; and
6. continue until the **parent scope** is genuinely complete or a true authority
   boundary blocks further progress.

A status report, commit, PR, checkpoint, or review verdict is visibility, not a
request for permission to continue inside approved scope.

---

## Step 8 — Know the terminal state

There are only a few legitimate reasons for the operator to stop driving:

### COMPLETE

Parent acceptance criteria, required verification/review and any triggered operational independence gate are satisfied. Stop;
do not manufacture additional scope.

### BLOCKED

A specific unresolved dependency or safety condition prevents productive in-scope work. Name it.

### REAUTHORIZATION REQUIRED

Fresh human reauthorization is appropriate when the next action would materially
leave the approved permission envelope or requires a human-only preference or
authority. It is **not** the default response to ordinary uncertainty: inspect,
research, use helpers/challenge, and decide inside authority first.

### ACTIVE WAIT

Waiting is legitimate only when a specific active dependency is expected to
return (for example a running worker/job). The operator should know what it is
waiting for and what happens when it returns or times out.

---

## Worked example — repeatable CSV report

Illustrative, not a reported run. Parent DONE: regenerate a weekly report from
approved CSV inputs with correct grouped totals, duplicate handling and malformed
input rejected without overwriting the previous report. No source-row changes,
external transfer or new spending.

- Inspect the header and current output; define expected fixture totals and a
  negative case. Use method-only if one agent can safely execute.
- Build the smallest script/config or manual process. Test valid, duplicate
  and malformed input. A failed header assumption triggers source inspection
  and task reshaping, not automatic scope expansion.
- If parallel work earns its cost, isolate parser and fixture edits; for
  medium-risk work an independent reviewer reproduces totals and denial.
  The operator owns integration.
- On interruption record input identity, output, failed test, next action and
  owner. Replacement reads actual task/branch evidence first.
- Close only after verified acceptance, applicable review, first-time README
  with prerequisites/steps/expected result/recovery, reusable implementation
  or justified automation N/A, placeholder config, input provenance and clean
  sample rerun proof. No recurring job is authorized by repeatability alone.

### Example evidence and reconciliation

Sample input (all values and outcomes below are illustrative, not executed):

| Record ID | Group | Amount |
| --- | --- | ---: |
| 001 | Alice | 10 |
| 002 | Alice | 15 |
| 003 | Bob | 20 |
| 002 | Alice | 15 |

The repeated identical ID must count once. Expected report: Alice 25,
Bob 20 (grand total 45). Negative fixture: replace the amount in record 003
with `bad`; reject input and leave the previous output unchanged.

| Evidence / decision | Example result |
| --- | --- |
| Parser child submission | Observed Alice 25, Bob 20; total 45. Worker claims completion. |
| Independent review | Reproduces totals; malformed-input fixture overwrites output. CHANGES_REQUESTED. |
| Operator reconciliation | Preserve parser evidence and original submission; validation criterion remains open. Route a bounded correction, not a new project. |
| Corrective reproduction and re-review | Negative fixture rejected; previous output unchanged; valid rerun reproduces totals. Example reviewer APPROVED on corrected artifact. |
| Parent closeout | Reconcile both child results; confirm reproduction package and clean rerun proof before DONE. |

A passing positive case never cancels a failed negative case. Retain the
original claim, later verdict and corrective evidence separately.

## Quick self-check before you call the work done

A fresh operator should be able to answer:

- What parent outcome am I accountable for?
- What is the live source of truth?
- What work is pending, active, returned-but-unreconciled, or blocked?
- Which worker owns each bounded execution slot?
- What evidence proves each completed criterion?
- What review is still required?
- What is the next authorized action?
- If I am stopping, is the parent complete or is there an exact blocker?

If those answers are unclear, the orchestration state is not yet healthy.

---

## When the target is the MAPSL repository

Do not rely on this wiki for repo-specific commands or current queue state.
Discover the applicable live revision using [Development](Development.md#recover-live-authority-and-state). The following are pinned candidate references:

- [`docs/FIRST_RUN.md`](../../docs/FIRST_RUN.md)
- [`AGENTS.md`](../../AGENTS.md)
- [`playbook/INDEX.md`](../../playbook/INDEX.md)
- [`docs/CHECKS_AND_BALANCES.md`](../../docs/CHECKS_AND_BALANCES.md)
- live GitHub/CI and the active roadmap/task

Repository mechanics change faster than this orientation page. The actual applicable contract and live state win, not these pinned links.
