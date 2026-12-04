# MAPSL — Wiki publication process retrospective

Date: 2026-12-04. Owner: wiki implementation/orchestration session.
Disposition: observed operational learning case; proposed improvements are not adopted policy.
Parent outcome: independent-reviewed development-preview wiki published. No runtime acceptance, merge, or cutover.

## Executive assessment

Effective at producing a trustworthy result, inefficient at coordinating it.
A successful reliability exercise but only a partially successful autonomy
exercise. The process protected quality better than the human owner's time.
The human repeatedly acted as a message bus between sessions. The workflow
was manually orchestrated, not a demonstration of autonomous multi-agent
runtime coordination. The goal is to make capable agents easier to operate,
not turn the human into a full-time manager of agents.

This record preserves the retrospective requested by the owner after
publication. It is a learning/repair record, not an additional operating
contract, task ledger, or authorization to implement the proposals below.

## Evidence and limitations

- [Wiki PR #3](https://github.com/BigCatMellow/MAPSL/pull/3): initial source,
  correction and review history; draft and unmerged.
- [Original live snapshot](https://github.com/BigCatMellow/MAPSL/actions/runs/47343117094):
  source wiki d12cd28d81dafbcaf99de3e1bc26dafe3186ec7a, 19 tracked Markdown files.
- [Original failed test](https://github.com/BigCatMellow/MAPSL/actions/runs/47193313882/job/144564450562):
  missing capability-verification maintenance procedure.
- [First corrective commit](https://github.com/BigCatMellow/MAPSL/commit/54d80f917f81f61e36bf01ed9e4ffb76dcf55d1f)
  and [validation-only publisher](https://github.com/BigCatMellow/MAPSL/actions/runs/47347686045).
- [Final substantive correction](https://github.com/BigCatMellow/MAPSL/commit/3bd713dec7aef004858b553d3b7b2a6e6faa051f)
  and [review handoff](https://github.com/BigCatMellow/MAPSL/pull/3#issuecomment-7414290317).
- [Independent receipt](../reviews/pr-3-review-evidence.md) on evidence-only
  commit 497ec740c5ad003c00e6ec850e90b2f38b9ab3b0; shared GitHub identity
  disclosed; no authenticated GitHub approval or merge authority.
- [Final test/coverage](https://github.com/BigCatMellow/MAPSL/actions/runs/47360500117),
  [review gate](https://github.com/BigCatMellow/MAPSL/actions/runs/47360500156),
  [publication](https://github.com/BigCatMellow/MAPSL/actions/runs/47360863140)
  and [completion receipt](https://github.com/BigCatMellow/MAPSL/pull/3#issuecomment-7415323230).
  Published wiki HEAD 01e70792790f3c502895096c34505f77da031890; 18 content pages
  plus sidebar, 24 playbook routes, 80 capability routes, 23 documentation
  tests, 1,606 configured tests (5 skipped), coverage and disposable smoke.

VERIFIED: Git commits, recorded CI, independent receipt, publisher remote-HEAD
check, and the observed cross-session relay in the conversation.
REPORTED: reviewer findings and judgments (original 82/110 = 7.45/10;
first re-review 94/110 = 8.55/10; final PASS without a new numerical score).
The independent review was a document-comprehension exercise, not a
controlled fresh-model performance trial. The full original audit reports
were provided in chat; this note preserves their material process outcomes
and links durable repository evidence, not a purported verbatim archive.
ASSUMED: causal judgments below, where not directly reproduced.
UNKNOWN: exact token/time cost, total human intervention count, comparison
to an equally capable simpler workflow, production agent-runtime efficacy.
Do not equate tests passed with overall autonomy or independent review
identity cryptographically proven.

## Process performance (judgment, not benchmark)

| Dimension | Score / 10 |
| --- | ---: |
| Final outcome quality | 9 |
| Independent review | 9 |
| Verification and evidence | 9 |
| Authority management | 8 |
| Error recovery | 8 |
| Scope discipline | 8 |
| Adaptability | 8 |
| Execution efficiency | 6 |
| Agent coordination | 4 |
| Operator independence | 4 |
| Unweighted mean | 7.3 |

The largest gap is quality versus efficiency. These retrospective scores
are not the independent wiki-content scores and have no calibrated scale.

## Observed operating arc

1. Initial implementation, structural coverage checks and preview publication.
2. Independent audit dispatched; wiki connector/HTTP/DNS access unavailable.
   Reviewer stopped rather than inventing findings. Operator built a read-only
   GitHub Actions snapshot and supplied the exact wiki ZIP; owner relayed it.
3. Original audit: 18 findings (5 high), 7.45/10, PASS WITH CORRECTIONS.
   Semantic completeness and real enforcement differed from structural coverage.
4. Corrective source 54d80f9: 13 findings resolved, 5 partial, zero unresolved or
   regression, 8.55/10. Publication disabled; documentation tests restored and
   added to publishing workflow.
5. Narrow correction 3bd713d: duplicate prior report returned once, then
   exact revision reviewed; 17/18 resolved, only evidence requirement pending.
6. Reviewer mistakenly conflated authenticated GitHub approval with independent
   review evidence under a shared account. Operator reopened existing policy,
   verifier and template, and clarified authority. Actual reviewer committed
   receipt only; review-evidence and test/coverage checks passed.
7. Publisher enabled for exact reviewed source; remote wiki HEAD verified.
   All 18 findings closed within reviewed scope. Stop on parent completion.

Most friction occurred between stages rather than within stages. The human
was required to copy assignments, evidence, verdicts and clarifications between
separate conversations. Reports became de facto continuation checkpoints.
No direct dispatch/result-recovery transport was active.

## What worked

- **Independent challenge paid for itself:** 18 concrete findings, including
  five high-severity defects; review narrowed rather than endlessly expanded.
- **Recovery:** the evidence-access refusal was correct; a verified snapshot
  recovered the work without inventing content or broadening permissions.
- **Authority:** technical capability, substantive judgment, review evidence,
  publication, merge and cutover remained separate. No self-approval, bypass or
  runtime acceptance was inferred.
- **Convergence:** 0/18 resolved at first audit, 13/18 after first correction,
  17/18 after final corrective review, 18/18 after receipt. No new wiki pages
  were needed in either corrective pass. Work stopped on proof.

## What failed and why

| Failure | Root-cause assessment | Consequence |
| --- | --- | --- |
| Human relay | No active direct handoff/result delivery route | Owner became message bus |
| Reviewer blocked | Evidence accessibility not confirmed before dispatch | Entire first audit blocked |
| Early publication despite failing CI | Publisher checked narrower criteria than acceptance | Premature preview publication |
| Structural coverage as proxy | Completeness measured via links/pages/IDs rather than semantic usability | Important deficiencies escaped initial checks |
| Old report returned | Revision freshness not enforced at handoff receipt | Avoidable communication cycle |
| Shared identity misunderstood | Eligibility and exact evidence policy not delivered at the decision point | Avoidable escalation |
| Review needed extra follow-ups | Assessment, disposition and evidence recording split across assignments | Coordination overhead |
| Acceptance evolved | Initial DONE did not adequately express independent agent comprehension and proof | Additional implementation passes |

Some failures are execution mistakes by the operator, not inherent defects
in MAPSL. The framework should nevertheless help prevent predictable mistakes.
The original publication did not satisfy the later demonstrated content/CI
acceptance standard; it was a permitted preview, not an accepted runtime.
The reviewer identity safeguard was valid; the misunderstanding of it was
the failure. Do not weaken review or change identity controls to remove friction.

## Repair and learning disposition

Owner of the existing loop: [Repair and Learning](../../playbook/REPAIR_AND_LEARNING.md).
Capture entries in [Friction Log](../coordination/FRICTION_LOG.md); consume them
at [trajectory checks](../../playbook/ROADMAP_TRAJECTORY_CHECK.md). This is a
retrospective repair record: capture occurred late, after the fixes, rather than
before fix PR as required by the existing method. Record that as an execution
failure, not a new exception.

| Severity | Trigger / evidence | Repair or proposal | Verification / rollback / follow-up |
| --- | --- | --- | --- |
| Blocking | Wiki access prevented audit | Read-only export workflow, exact Git HEAD and complete archive | Snapshot run above passed; retain manual clone fallback; preflight on next dispatch; do not claim broader access repaired |
| Drift | Published preview had failing doc test | Restore useful verification text and run existing doc regression before projection | Old CI red, revised validation and publication green; preserve exact source pin, never revert to bypass checks |
| Drift | Stale report at 54d80f9 returned for 3bd713d | Operator rejected report using revision check | Exact-head review/receipt subsequently passed; proposed mechanical intake check remains unverified |
| Structural | Manual relay, task continuation and identity confusion | Investigate existing transport, scoped review evidence and result delivery before changing architecture | No runtime change; test future delivery and reviewer preflight; explicit authority needed for governance/transport changes |
| Drift | Structural metrics failed to represent actual usability | Independent semantic audit and scenario comprehension | Review found 18 issues and converged; real fresh-agent trial remains unknown |

Recurrence check: current friction log records 2026-11-24 connector limits,
2026-11-29 hcom request delivery to idle codex and review gate blocking
low-risk records, and 2026-11-30 missed assignments. These are related
failure families, not proof of identical roots: chat sessions lacked an active
transport here, whereas hcom failures involved unread/delayed delivery.
An additional instruction alone is insufficient for a repeated delivery failure.
The snapshot and publisher regression step are already mechanical local
countermeasures; broader delivery/receipt freshness mechanisms require
reproduction and evaluation in the applicable environment. Review the source
friction history before assigning recurrence counts. No fake frozen Run Record
or runtime regression case: actual portable Run Record unavailable here.

## Proposed improvements (not adopted; route to current owners)

| Priority | Proposal | Benefit | Existing owner / proof target |
| --- | --- | --- | --- |
| Critical | Automatic review dispatch and result recovery | Eliminate human relay | [Helpers](../../playbook/HELPERS_AND_COMMUNICATION.md) / [Control Plane](../../playbook/CONTROL_PLANE.md); demonstrate receipt of actual verdict without relay |
| High | Evidence-access preflight | Prevent blocked starts | [AGI](../../playbook/AGI_STANDARD.md) / [Execution Integrity](../../playbook/EXECUTION_INTEGRITY.md); test inaccessible artifact and alternative source |
| High | Revision-bound handoff intake | Reject stale reports | [handoffs](../handoffs/README.md) / Execution Integrity; wrong-SHA negative case |
| High | Unified publication acceptance checks | Prevent premature publication | [wiki maintenance](../../docs/wiki/Operator-and-Developer-Tools.md); existing publisher now runs doc tests; investigate exact review/CI admission for any future revision change |
| High | Reviewer eligibility preflight | Avoid identity confusion | [Checks and Balances](../../docs/CHECKS_AND_BALANCES.md) / [verifier](../../scripts/check_review_evidence.py); demonstrate genuine independence with shared account, reject coauthor |
| High | Outcome-oriented acceptance | Measure actual use, not proxies | [Project Bootstrap](../../playbook/PROJECT_BOOTSTRAP.md) / AGI; blinded task-comprehension cases |
| High | Parent-state reconciliation and continuation | Continue after a child completes without owner relay | [Program Steering](../../playbook/PROGRAM_STEERING.md) / [Task Lifecycle](../../playbook/TASK_LIFECYCLE.md); correct blocked/returned/complete states |
| Medium | Efficiency measurement | Establish orchestration value | [Evaluation](../../docs/wiki/Evaluation-and-Controlled-Improvement.md) / [Research](../../playbook/RESEARCH.md); controlled comparison |

First determine why existing mechanisms were not used. Use existing roadmap
and capability checklist to prioritize any authorized implementation, not this
table as a second backlog. Scope here is preservation, not adoption, runtime
build, merge policy change or new research spending.

## Improved review workflow (candidate sequence)

Prepare: pin artifact, check actual evidence access, define acceptance and
reviewer eligibility. Dispatch: independent context, exact revision, criteria,
bounded authorized outputs including receipt where eligible. Review: inspect,
challenge, reproduce and issue verdict. Reconcile: route blocking findings
to bounded correction or acceptance; no routine owner checkpoint. Record:
preserve truthful evidence as part of review assignment. Complete: verify
final gates, execute preauthorized action and stop.

Intended flow: human supplies objective/authority → accountable orchestration
operator → bounded implementer and independent reviewer → shared durable
state/evidence → operator reconciles and continues. The reviewer remains
independent; shared transport does not give merge authority.

## Measure the process, not just outcome

Candidate metrics: human coordination interventions, unnecessary approval
requests, failed or stale handoffs, blocked time, duplicate work, review-caught
substantive defects, defects escaping review, total time and token cost per
accepted outcome, and verified acceptance criteria satisfied. Reduce the first
five, escaped defects and cost while maintaining or improving verified
acceptance. Track review-caught defects; never game the count by weakening
review. No metric values invented for this arc.

Compare a simple capable-agent workflow with the existing MAPSL method and a
runtime-backed variant only where justified. Keep task, tools, model,
acceptance, budget and independent judgment comparable. Record real negative
cases, including stale report, inaccessible evidence and failed delivery.
The question is whether orchestration earns its cost while maintaining quality,
not whether it produces more records. This is proposed evaluation, not a
completed trial.

## Deeper lesson and stop condition

Intelligence chooses the action; reliability ensures a trustworthy result;
coordination moves work forward without unnecessary intervention. This arc
showed strong reliability, reasonable reasoning, and weak coordination.
Every safeguard has a cost that must be justified by the failure it prevents.
The next improvement to investigate is integration of existing methods with
less friction, not another reasoning method, review protocol or architectural
layer. Preserve learning under [Emergence](../../playbook/EMERGENCE.md) only
when a reusable lesson survives review and evidence; no automatic promotion.

The published wiki parent is complete. This separate retrospective is evidence
for future trajectory/learning work. No additional documentation pass is
required; further implementation requires existing approved scope or explicit
authorization, with risk-proportional review.
