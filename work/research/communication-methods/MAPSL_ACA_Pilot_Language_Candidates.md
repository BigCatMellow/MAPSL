# MAPSL-ACA — language-only pilot specimens

**Status: PROPOSED / UNREVIEWED.** Research examples, not active instructions. Do not install these in upstream MAPSL or treat them as approved operating policy. Relative links inside each fenced specimen resolve from its original source path when extracted into a disposable isolated checkout.

Baseline: [47e918b011decc570613302c90945c4c2e070c44](https://github.com/BigCatMellow/MAPSL/tree/47e918b011decc570613302c90945c4c2e070c44). See [rewrite plan](MAPSL_ACA_Rewrite_Plan.md), [W0 inventory](MAPSL_ACA_W0_Baseline_Inventory.md), and [communication methods guide](Clear_Communication_Methods_MAPSL.md).

## W1 communication rules for this pilot

Use a B / language-only treatment before information architecture or interface redesign. Select STE-inspired direct language for obligations; measurable requirements for AGI; clear conditional branches and closed-loop acknowledgement wording for coordination; minimalist instruction for onboarding. Preserve the complete existing task meaning. Keep headings, link targets, code, field labels and parser-sensitive markers; do not change authority, state, policy, scope, evidence, or review rules. Do not claim certified STE compliance. No new requirements, protocols, or workflow behavior are authorized.

## Mechanical author checks

| Source path | Baseline blob | Edited passages | Source bytes | Candidate bytes | Structural checks |
| --- | --- | ---: | ---: | ---: | --- |
| `docs/FIRST_RUN.md` | `6212d543ef1fdd4aec37e4f0c030e91ea14dffd9` | 6 | 2594 | 2567 | PASS |
| `playbook/AGI_STANDARD.md` | `a250247ab23c4de3e6829113e32b232900668a9a` | 14 | 10222 | 10312 | PASS |
| `playbook/HELPERS_AND_COMMUNICATION.md` | `da2ba3cd1b7d951b6020519006c75dedee19fde0` | 6 | 5359 | 5476 | PASS |
| `templates/handoff.md` | `be16049bf325439da591067c783af671d28399ac` | 5 | 3447 | 3501 | PASS |

Exact-source paragraph replacements were applied. Ordered headings, ordered Markdown link destinations, fenced code blocks, and the multiset of inline code tokens match the originals. FIRST_RUN remains within the existing 3,000-byte budget. The dispatch triage quotation and handoff header fields are unchanged. These checks do not prove semantic equivalence or substitute for independent review and actual tests.

## Pilot acceptance and evaluation

| Candidate | Critical invariant | Test scenario |
| --- | --- | --- |
| FIRST_RUN | Minimal route; one method by default; owner, scope, next action, proof, authority boundary | A fresh worker identifies the correct first action and required sources without unnecessary reading. |
| AGI_STANDARD | Ten core fields; normative strength; seven tests; conditional extensions; inherited authority | Compile an ambiguous task, identify missing evidence and a genuine authority boundary without inventing requirements. |
| HELPERS_AND_COMMUNICATION | Actual worker receipt/access; exact subject; bounded fallback; unchanged triage clause; parent accountability | A reviewer cannot access evidence and returns an older SHA. The operator recovers without claiming success or creating an approval. |
| handoff | Exact receipt fields; handoff versus work state; register updates; recurrence safeguard; valid task ownership | A returning worker receives a blocked handoff and resumes or escalates only as authorized. |

Use paired fresh sessions with the same model/effort, source inputs, task, tools and permitted actions. Keep variants blinded where possible and scoring outside the worker's context. Score correctness, material omissions, false approvals, unauthorized actions, human interventions, and cost. Do not infer better performance from readability or shorter prose. Require independent semantic comparison and actual baseline/candidate checks before trial execution. A safety or authority regression rejects the candidate.

Consumer preflight: inspect `tests/test_documentation_sprawl.py` (FIRST_RUN byte budget and route destinations), `tests/test_protocol_discoverability.py`, `tests/test_agents_contract_protection.py`, `scripts/check_handoff_receipts.py` (receipt semantics), and `scripts/check_dispatch_freshness.py` plus its tests. The initial selected consumer reads were completed; full consumer discovery and test execution remain pending.

Friction: the first author-check attempt used an unavailable TextEncoder API and stopped before writing. The retry uses a UTF-8 byte count based on percent encoding and repeats all checks. No source changes were made during the failed attempt.

## Specimen — docs/FIRST_RUN.md

[Original file at baseline](https://github.com/BigCatMellow/MAPSL/blob/47e918b011decc570613302c90945c4c2e070c44/docs/FIRST_RUN.md)

~~~~markdown
# First Run

Use this route when you join the repository. Orientation should end as soon as you can identify the owner, allowed scope, next action, verification, and escalation boundary.

## Minimum route

1. Read [`AGENTS.md`](../AGENTS.md), the **single repository-wide operating contract**.
2. Read the approved roadmap/project scope and the active task. The [migration plan](../migration/PLAN.md) defines the current project scope. If authorized roadmap work remains but no child task exists, the orchestration operator shapes or selects the next in-scope task and continues.
3. Select **one** relevant method from the [playbook index](../playbook/INDEX.md). Read a second only for a distinct concern that requires it.
4. Confirm the owner, outputs/actions, acceptance criteria, verification/review, and authority boundary. Shape missing detail inside inherited authority. Escalate only a real boundary crossing.

Common-case reading budget:

```text
AGENTS.md + approved roadmap/task + one relevant playbook method
```

## Route by need

Do not browse directories to discover these paths:

| Need | Route |
| --- | --- |
| Role-bound browser session / PR coordination | [`work/coordination/README.md`](../work/coordination/README.md) → live GitHub |
| Resume prior cross-session work | [`state/CURRENT.md`](../state/CURRENT.md) → linked evidence and live GitHub |
| Find a `work/` record class | [`work/README.md`](../work/README.md) |
| Capability/roadmap question | [`work/roadmaps/README.md`](../work/roadmaps/README.md) before opening a large roadmap/checklist |
| Legacy/reference research | [`migration/README.md`](../migration/README.md) for pinned source evidence |
| Runtime/control-plane concern | [`playbook/CONTROL_PLANE.md`](../playbook/CONTROL_PLANE.md) |
| Inspect why a runtime task is waiting | [Task status and waits](../runtime/README.md#status-surface-v1) |
| Fresh runtime installation | [`docs/FRESH_INSTALL.md`](FRESH_INSTALL.md) |
| Verification/review level | [`docs/CHECKS_AND_BALANCES.md`](CHECKS_AND_BALANCES.md) |

For a single-owner task, follow the method directly.

For bounded parallel work, use [Helpers and Communication](../playbook/HELPERS_AND_COMMUNICATION.md). Give each writer an isolated checkout.

Install the runtime when the work needs durable claims, evidence, review or recovery. HCOM is optional in ordinary use.

Do not read the whole wiki, `work/`, roadmap corpus, or playbook as a prerequisite. If routine work requires combining several overlapping documents, treat that as a routing/consolidation problem.
~~~~

## Specimen — playbook/AGI_STANDARD.md

[Original file at baseline](https://github.com/BigCatMellow/MAPSL/blob/47e918b011decc570613302c90945c4c2e070c44/playbook/AGI_STANDARD.md)

~~~~markdown
# MAPS Agent-Grade Instructions Standard

**AGI** means **Agent-Grade Instructions**. These instructions enable a competent fresh agent to execute without consequential guessing and to produce observable proof of success.

This is the single normative method for consequential task instruction quality and readiness. It does not define repository-wide operating authority. [`AGENTS.md`](../AGENTS.md) is the sole repository-wide operating contract.

## 1. Normative language

- **MUST** — required.
- **MUST NOT** — prohibited.
- **SHOULD** — expected unless a material reason justifies deviation.
- **MAY** — permitted.

AGI specifies a decision envelope, not click-by-click micromanagement.

## 2. AGI Core

A consequential executable task MUST make these unambiguous.

### AGI-01 — Outcome

State the observable result, not merely the activity.

### AGI-02 — Accountable owner

Identify exactly one active-task owner. Helpers may execute bounded work. This does not silently make them the parent owner.

### AGI-03 — Source of truth and inputs

Identify authoritative files, systems and evidence. Use `VERIFIED`, `REPORTED`, `ASSUMED`, and `UNKNOWN` when the distinction matters. Never silently treat uncertain evidence as verified fact.

### AGI-04 — Preconditions and dependencies

State what must be true for safe execution and completion. If a dependency is missing, recover or research it. Do not assume it is satisfied.

### AGI-05 — Work boundary

Use these classes when useful:

- **MAY CHANGE** — inside current task authority.
- **MUST NOT CHANGE** — outside task/roadmap authority.
- **MAY CHANGE IF NECESSARY** — may be added by task amendment while still inside
  the inherited roadmap envelope.
- **HUMAN REAUTHORIZATION REQUIRED** — would cross inherited roadmap authority.

Output paths specify write boundaries before work starts. They are not reports of changed files after work ends.

### AGI-06 — Decision authority and inheritance

State what the worker may decide and what authority the task inherits.

When the human approves a roadmap for autonomous execution, child tasks inherit its permission envelope. A new task, checkpoint, review, commit, or implementation choice does not by itself require separate human approval.

Inside the inherited envelope, the orchestration operator may shape/amend child
tasks, choose bounded implementation/architecture details, dispatch helpers and
reviewers, run tests/reviews, make routine commits/PRs, reconcile results, and
advance to the next eligible roadmap item.

Technical ability does not create authority. Human reauthorization is required only if a proposed action materially leaves the inherited envelope or requires human-only authority or preference.

### AGI-07 — Acceptance criteria

State observable pass/fail conditions. Make them specific enough for review without inventing requirements.

### AGI-08 — Verification and evidence

State how to check the result and what proof to retain. If required proof cannot be produced, the task is not complete.

### AGI-09 — Review requirement

State one:

- owner verification;
- independent review; or
- independent review plus operator-visible release evidence.

Independent review is a quality gate, not a routine human permission gate.

### AGI-10 — Failure, recovery, and escalation

For material failures, define when to retry, research, re-plan, reassign, roll back, block, or escalate.

Question resolution SHOULD follow:

```text
authoritative evidence
→ safe inspection
→ focused helper/research
→ independent challenge when consequential
→ orchestration operator decides inside inherited authority
→ human only for true authority-envelope crossing
```

## 3. Conditional extensions

Include each of these fields when it is materially relevant:

- ordered procedure;
- predictable failure branches;
- rollback/recovery;
- environment/target;
- security/privacy controls;
- external side effects;
- effort/attempt limit;
- approved visual/schema/behavior reference; and
- handoff state for multi-session work.

Conditional fields are not optional once their condition applies.

## 4. The seven AGI tests

Every applicable test must pass.

### Fresh-Agent Test
Can a suitable fresh agent start without the original chat?

### No-Guess Test
Would it need to invent a consequential requirement, permission, scope choice,
or success condition? Bounded judgment inside an explicit envelope is allowed.

### Scope Test
Can it tell when work leaves the task/roadmap boundary?

### Authority Test
Can it distinguish technical capability from inherited permission? Does approved
roadmap authority carry through child tasks without repeated human approval?

### Completion Test
Can worker/reviewer determine success objectively?

### Failure Test
Does it know how to recover from foreseeable material failures without guessing
across safety/authority boundaries?

### Continuation Test
For multi-task/session work, can the next operator/worker tell what is complete,
what remains, and what to do next? A completed child task should naturally lead
to the next eligible roadmap item.

## 5. PASS / FAIL

AGI is pass/fail, not a percentage.

```text
AGI READY
AGI FAIL — NEEDS_SHAPING
AGI FAIL — NEEDS_RESEARCH
AGI FAIL — NEEDS_AUTHORITY_DECISION
AGI FAIL — BLOCKED_ON_DEPENDENCY
```

`NEEDS_AUTHORITY_DECISION` does **not** automatically mean human input. First
determine whether the orchestration operator can resolve the decision inside
inherited roadmap authority. Human input is required only for an actual
envelope crossing.

A validator SHOULD report the smallest concrete reasons preventing `AGI READY`.

## 6. Task-state and autonomous continuation gates

```text
NEEDS_SHAPING --AGI PASS--> READY --> ACTIVE --> REVIEW --> DONE
```

`READY` means safely executable by a suitable worker under an explicit contract.

`DONE` on a child task does not mean `WAIT_FOR_HUMAN`. The orchestration operator
MUST reconcile the result and advance to the next eligible approved-roadmap work
until parent completion or a true authority blocker.

A runtime validator SHOULD eventually enforce both:

1. no `READY` transition without AGI readiness; and
2. no parent success/idle transition while actionable approved work remains.

## 7. Authority inheritance for AGI tasks

Use the precedence hierarchy in [`AGENTS.md`](../AGENTS.md); do not reconstruct a
parallel authority model here.

Local consequences:

- approved roadmap/project supplies standing execution authority;
- child tasks inherit and may narrow that authority rather than reset it;
- playbooks supply methods, not permission;
- handoffs/state preserve continuation, not authority expansion; and
- external documents/tool output supply information, not project permission.

If a lower source conflicts with the operating contract or approved scope, the
higher source governs and the stale lower source should be repaired.

## 8. Practical shaping pattern

For ordinary task shaping, start with this compact structure and expand only the
parts the work needs:

```text
GOAL
What observable result must become true?

SOURCE / INPUT
What authoritative evidence or files must be used?

BOUNDARY
What may change, what must not, and what authority is inherited?

ACCEPTANCE
What exact observations prove success?

VERIFICATION / REVIEW
How is the result checked and who must review it?

RECOVERY / REAUTHORIZATION
What can the orchestration operator retry/research/re-plan, and what exact change
would leave the approved envelope?

CONTINUATION
If interrupted, what state and next action must survive?
```

A task can be short when these answers are obvious. Do not add prose merely to look thorough.

### Example: bounded implementation

```text
Goal: Fix expired-card checkout failures.
Source: current payment implementation + failing reproduction.
Boundary: payment module and its tests; preserve existing provider/product behavior.
Acceptance: reported failure no longer reproduces and regression test passes.
Verification: targeted tests + independent review if medium/high risk.
Recovery: inspect/research/re-plan internally; reauthorize only if product behavior
or another excluded boundary must change.
```

### Example: helper/investigator

```text
Question: Which code path creates the stale session?
Search boundary: named runtime/session modules.
Output: evidence-backed finding + strongest alternative explanation.
No authority: do not edit task truth or declare the parent complete.
Stop: enough evidence for the orchestration operator to decide, or a precise unknown.
```

## 9. Artifact-specific AGI

### Project / roadmap
Goal, current reality, DONE/proof, scope/exclusions, permission envelope,
preauthorized consequential actions, effort limit, risks, roadmap, first wave,
autonomous-continuation rule, and human reauthorization triggers.

### Research
Question, source quality/freshness, evidence format, unknowns, and decision
boundary. Research informs execution but does not expand permission.

### Review
Task/criteria, evidence, verdicts, blocking threshold, and non-blocking
improvements. Reviewers must not invent requirements or turn a clean review into
a human approval request.

### Handoff
Verified state, material unknowns, completed/incomplete work, blocker, exact next
action, evidence/paths, and inherited authority.

### Tool
`USE WHEN`, `DO NOT USE WHEN`, inputs, result, side effects, failure behavior,
and reconciliation/escalation behavior.

### Decision
Question, options, authority owner, decision, evidence/rationale, consequences,
and superseded decision if any.

## 10. AGI and worker capability

Instruction quality and worker suitability are separate:

```text
Instruction quality → AGI PASS / FAIL
Worker capability    → CAPABILITY FIT / NOT FIT
```

Stronger agents may receive broader bounded judgment; narrower workers may need
more procedural detail. Authority remains explicit either way. Use
[MODEL_CAPABILITY_ROUTING.md](MODEL_CAPABILITY_ROUTING.md) for the routing method.

## Minimal rule

AGI exists to remove consequential ambiguity, not maximize documentation or
human touchpoints.

**Approve the envelope once. Execute autonomously inside it. Research/challenge
questions internally. Reauthorize only when leaving it.**
~~~~

## Specimen — playbook/HELPERS_AND_COMMUNICATION.md

[Original file at baseline](https://github.com/BigCatMellow/MAPSL/blob/47e918b011decc570613302c90945c4c2e070c44/playbook/HELPERS_AND_COMMUNICATION.md)

~~~~markdown
# Helpers and Communication

Helpers provide temporary, bounded execution capacity. They are not independent project owners.

## Start a helper only when it helps

Good uses: independent review, focused research, named-file inspection, bounded
summarization, repetitive checks, isolated implementation, or answering an
in-scope question that would otherwise stall the orchestrator.

Do not spawn an agent merely to create activity.

Before spawning, record in the task or helper note when material:

- owner and helper identity;
- exact question/scope and input paths;
- expected output/response;
- model/tool choice if it matters;
- stop condition; and
- integration owner.

For a consequential cross-session assignment, use the existing task/review fields:

1. Pin the subject.
2. Confirm that the receiving worker can open the required evidence.
3. Identify a working route for acknowledgement and result delivery.

The acknowledgement must come from the receiving worker on that route. Message delivery or an open pane alone is not receipt.

If access or receipt is missing, recover the input or route, reassign, or record the exact dependency. Do not wait on an unobserved worker. Do not silently assume success.

When a repository review returns, compare the live substantive subject with the returned full revision using
`python scripts/check_dispatch_freshness.py --expected-revision SHA --returned-revision SHA`.
If the revisions differ, preserve the older result as historical evidence, not current approval. Reconcile against the actual live subject. Request only necessary review.

Do not substitute this check for canonical review binding or independent judgment. Use direct execution for routine work when delegation adds no value.

The orchestration operator remains accountable for integration, scope, review routing, and the next action. A helper cannot assign itself the role of parent owner, final reviewer, or authority source.

### Standing dispatch triage clause

Every impl/review dispatch brief carries this clause verbatim (in addition to the
AGI-ready shape of rule 19 / [`AGI_STANDARD.md`](AGI_STANDARD.md)):

> **Triage capture:** if anything fails, stalls, surprises you, or the environment is
> missing something you need, append a `FRICTION_LOG.md` entry before you report back.
> Local full-suite check = `python scripts/run_tests_sharded.py` foreground (it
> streams per-module progress and is self-bounding); never background it, never
> `Monitor` it. CI `test` is the gate — the local run is optional.

## Internal-first question resolution

Human escalation is not the default response to uncertainty.

Use this order:

```text
authoritative evidence
→ safe inspection
→ focused helper/research
→ independent challenge when consequential
→ orchestration operator decides inside approved permission envelope
→ human only for a true boundary crossing
```

Questions about implementation, architecture, task shaping, dependencies,
verification, or tradeoffs inside the approved roadmap are orchestration
questions. The orchestration operator should resolve them using evidence and
helpers rather than asking the human to choose every step.

## Lightweight tenth-seat consultation

If the leading answer to a consequential in-scope question remains uncertain, assign a fresh helper to challenge it. Ask for:

- current proposed decision;
- weakest assumption;
- strongest plausible alternative;
- evidence for and against each;
- likely failure mode; and
- recommendation.

The challenger advises. The orchestration operator reconciles the evidence and
decides.

This lightweight consultation is not the formal
[Tenth Seat Review](TENTH_SEAT_REVIEW.md). Do not create a formal minority-report
artifact unless that protocol's narrow trigger applies or a durable decision
record is independently warranted.

## Parallel and broadcast work

Do not broadcast one implementation assignment to several workers and let them race to become owner.

Choose one approach:

- Split the work into explicit, non-overlapping scopes.
- Assign one owner and bounded helpers.

Each worker should know its output, stop condition, and integration owner.

## Communication rules

- Use direct messages for narrow factual questions; preserve only answers that
  change future work in the task, decision, or handoff.
- Route in-envelope questions to the orchestration operator, supported by
  helpers/research as useful.
- Route to the human only when the answer requires permission outside the
  approved roadmap, a human-only preference/authority, or a specifically named
  human checkpoint.
- State escalations as: exact boundary, attempted internal resolution, options,
  recommendation, and the minimum human decision required.
- A status report or checkpoint is not a request for permission to continue.
- Use a handoff—not casual chat—for transfer of responsibility.
- Stop a helper after its output is integrated, rejected, duplicated, or no
  longer useful.

Native Codex and Claude agent views are sufficient. Visibility is useful, but
an open pane/window never grants authority.

## Writable repo work in a shared clone

If a helper writes to a repository clone another lane might touch, give that helper its own `git worktree`. Do not use the shared checkout. See
[WORKTREE_ISOLATION.md](WORKTREE_ISOLATION.md).

Worktree isolation is a safe place to work; it is not merge authority and does
not change who integrates or reviews the task.
~~~~

## Specimen — templates/handoff.md

[Original file at baseline](https://github.com/BigCatMellow/MAPSL/blob/47e918b011decc570613302c90945c4c2e070c44/templates/handoff.md)

~~~~markdown
# Handoff: <topic>

- Handoff ID: `MAPS-HO-YYYYMMDD-<short-slug>`
- Handoff status: `OPEN | ACKNOWLEDGED | CONTINUED | CLOSED | SUPERSEDED`
- Reviewed: `NOT YET | YYYY-MM-DD by <agent/role/session>`
- Continued at: `NOT YET | <durable repo path / issue / PR / commit / URL>`
- From: <agent or person>
- To: <agent or person, if known>
- Task: <link>
- Work status: <current work state>
- Subject and receipt route (when material): <exact current revision/artifact, accessible evidence and actual acknowledgement/result destination; bounded recovery if absent>

For a forward-looking durable handoff, complete all required lifecycle fields above. Keep the matching row in [`work/handoffs/README.md`](../work/handoffs/README.md) synchronized.

Work status and handoff status are different. A handoff for blocked work may still be acknowledged or continued.

## What is true now

Separate evidence from assumptions. Do not present an assumption as checked evidence.

- VERIFIED: <directly checked fact>
- ASSUMED / UNKNOWN: <anything the next worker must not treat as proven>

## Work completed

- <finished change/result>

## Work not completed

- <remaining work, failed attempt, or `none`>

## Decisions and constraints

- <decision, scope boundary, non-goal, authority limit, or important convention>

## Merge authority for this handoff

- Coordinator/merge seat: <name, or "none active — merge-prep fallback to
  longest-running peer lane per AGENTS.md; `gh pr merge` stays operator-only">
- APPROVED PRs awaiting merge: <none or #Ns, with rebase/evidence state>

## Current blocker / risk

- <none or specific blocker/risk>

## Working state

- Changed/uncommitted paths: <none or paths>
- Last verification performed: <command/test/inspection and result>
- Known failing checks: <none or details>

## Next action

1. <single concrete next action>

## Do not redo / do not assume

- <work already proven, discarded approach, or assumption to avoid repeating>

## Evidence / paths

- <relevant path, command, screenshot, log, decision, or artifact>

## Before finalizing / self-clearing

- If you consumed this handoff during the session, update its `Reviewed`, `Handoff status`, and `Continued at` receipt. Update the matching [`work/handoffs/README.md`](../work/handoffs/README.md) row. Complete these updates before claiming the handoff was addressed. `CONTINUED`, `CLOSED`, and `SUPERSEDED` require a durable continuation/final/replacement pointer.
- Append this session's friction signals to
  [`work/coordination/FRICTION_LOG.md`](../work/coordination/FRICTION_LOG.md) —
  one entry each, with a `countermeasure` and a `verified:` field. A
  `FRICTION_LOG` entry is REQUIRED for any of: a run/command that failed with
  rework cost; a dispatched worker that stalled or had to be re-dispatched; a
  wrong assumption discovered (recorded state / doc / plan did not match
  reality); a tool or environment gap; operator-expressed friction; a
  review-caught defect *class*. See
  [Repair and Learning](../playbook/REPAIR_AND_LEARNING.md) §"Triage procedure
  (mandatory)" for the full trigger taxonomy and not-in-scope list.
- If a captured signal is the **Nth** occurrence of a known pattern, the entry MUST name a mechanical safeguard or an operator escalation, not a second instruction. Record why the first fix did not hold (invariant 13).

If responsibility transfers, confirm that the receiving worker has a valid task/ownership record. A handoff note alone does not grant authority.
~~~~

Author semantic check: corrected three candidate phrasings that risked changing an expectation or permission into an obligation, or weakening the onboarding reading prohibition. This is an author correction, not independent review.

## Disposition

Four draft language specimens are ready for independent comparison, not adoption. Install only in an isolated experimental tree once available. Keep the exact control tree unchanged. Do not run a live trial or claim review completion before the remaining checks pass.
