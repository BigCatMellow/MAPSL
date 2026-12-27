# Friction log

Append-only. Capture qualifying friction and verify actual countermeasures.
The [source friction log](https://github.com/BigCatMellow/MAPS_Lean/blob/605ce610e0be3334d1da7af2a7c6f5912b6cc05f/work/coordination/FRICTION_LOG.md) remains
historical evidence; unresolved source items are in [migration reconciliation](../../migration/reconciliation.md).
Use the existing repair/learning method and `tools/triage_status.py`.

Entry format:

- opened: YYYY-MM-DD
- class: operator-request | recurring-stall | tool-gap | drift | process-gap
- signal: concrete problem
- countermeasure: actual mechanism or none yet
- verified: evidence or UNVERIFIED
- follow-up: next action

## 2026-11-24 — migration connector limits
- opened: 2026-11-24
- class: tool-gap
- signal: local GitHub DNS unavailable; connector batch exceeded call cap and one remote disconnect occurred.
- countermeasure: use pinned source tree, bounded 8–12-file batches, inspect exact blob/mode, verify final tree and atomic non-force ref.
- verified: source-exact runtime/test/tool transfer and migration coverage CI succeeded at ec719f7.
- follow-up: retain local state/independent review limitations; no unsupported completion.

## 2026-11-24 — oversized entry and missing source routes
- opened: 2026-11-24
- class: drift
- signal: original suite found 12 navigation/authority workflow failures at ec719f7; runtime smoke and static checks passed.
- countermeasure: separate migration plan from brief root router; restore purposeful owner routes and gated candidate workflows, preserve original tests.
- verified: UNVERIFIED until next integrated CI.
- follow-up: inspect exact new CI; no merge until review and governance ready.

## 2026-11-25 — incomplete historical routes and evidence

- opened: 2026-11-25
- class: tool-gap
- signal: Source #331 recorded indexed-search false negatives and truncated large-file replacements. Disconnected workers interrupted a grouped migration audit. The initial candidate also described inherited branch protection and installation routes as active.
- countermeasure: recover from isolated on-disk clones, use direct owner files and pinned Git trees, verify complete ledger changes atomically. Check terminal adapted hashes, modes and exact original pointers in CI. Restore source review and direct-push checks. Inspect live successor settings and run the installer in a clean Linux clone.
- verified: grouped source records and witnesses are linked from migration/reconciliation.md. Disposable install, continuation and denial evidence is in migration/operation-evidence.md. Source #331 remains under its original owner.
- follow-up: corroborate any missing local originals or obtain explicit exclusion. Verify default-branch governance before activation.

The integrated review caught conflicting wiki prose about zero-diff rebases. Route the wiki explanation to the tested verifier and canonical review method. The original review-evidence regression covers a rebase with identical content and different ancestry.

## 2026-11-25 — capability progress did not show a path to completion

- opened: 2026-11-25
- class: drift
- signal: Historical status and blanket successor PENDING entries gave the operator no way to distinguish working components, missing integration proof and optional work.
- countermeasure: Record candidate evidence and a finish test or trigger for each ID in the [existing checklist](../roadmaps/CAPABILITY_CHECKLIST.md). Use the [master delivery order](../roadmaps/00-MASTER-MAPS-CAPABILITY-ROADMAP.md#delivery-order) for sequencing.
- verified: The [coverage test](../../tests/test_migration_coverage.py) checks original ID retention, unique ownership and the required evidence and next-step fields.
- follow-up: Update the row when proof, a blocker or an activation trigger changes. Use the normal trajectory check to reconcile drift.

## 2026-11-26 — framework components lacked a connected operating check

- opened: 2026-11-26
- class: drift
- signal: Wait reasons and exact submission lineage lacked CLI routes. A bad declared context spent a claim, and aggregate imports masked a learning dependency cycle.
- countermeasure: Connect the canonical waits and submission paths, preflight declared context before claim, and run a connected disposable smoke and a fresh-process learning import.
- verified: See [framework operating evidence](../tasks/framework-operating-workflow.md#operating-evidence).
- follow-up: Complete the [remaining integration boundaries](../tasks/framework-operating-workflow.md#remaining-framework-integrations) at their normal entry points.

## 2026-11-26 — later setup failures retained a claim

- opened: 2026-11-26
- class: drift
- signal: A missing contracted environment spec left a task active with a consumed attempt and an orphaned startup manifest.
- countermeasure: Claim, run binding and contracted evidence now commit together. SQLite fault injection and competing-start regressions exercise the same path used by the operator CLI.
- verified: [Atomic startup evidence](../tasks/atomic-flow-start.md#verification).
- follow-up: Verify incompatible-resume refusal and validation at actual execution and review boundaries.

## 2026-11-26 — corrected outcome could still enter learning guidance

- opened: 2026-11-26
- class: drift
- signal: A project-scoped lesson candidate stayed promotable after the supporting outcome was explicitly superseded. Context Builder projected it as guidance until retirement.
- countermeasure: Reproduced the sequence with normal calls against disposable SQLite and tied the promotion and admission experiment to L5 and 6.30.
- verified: [Comparative research and learning evidence](../research/2026-11-26-work-system-research.md#learn--turn-outcomes-into-scoped-reviewable-guidance).
- follow-up: The [frozen LEARN replay](../research/2026-11-26-work-system-research.md#local-comparison-result) caught both correction timings and retained every valid control. Reusing the full builder repeats reads and leaves a race between check and write. L5 / 6.30 own the transactional check and a bounded history-cost test.

## 2026-11-27 — production lesson evidence freshness

- opened: 2026-11-27
- class: drift
- signal: The research check left a gap between source validation and promotion, repeated source reads, and exposed a test setup crossing a clock second.
- countermeasure: Validate under the promotion transaction and context read snapshot, batch source lookup with a supersession index, and set fixture promotion time after candidate creation.
- verified: [Production regressions and frozen replay](../tasks/lesson-source-freshness.md) cover both writer orderings, invalid historical records and 101 distinct-source lessons.
- follow-up: Complete the SEC5 operator route and retain the existing snapshot semantics for already-issued context.

Independent review caught the replay runner scoring its research wrapper after production admission moved to the snapshot method. The runner now tests production directly. A guard-disabled regression proves false admissions cause a failing exit status.

## 2026-11-29 — hcom request delivery to idle codex worker
- opened: 2026-11-29
- class: tool-gap
- signal: a request sent to an idle codex agent was delivered on its next turn, but the agent reported receipt only in its own chat and went idle without an hcom reply.
- countermeasure: assignment messages state "ack via hcom, then report via hcom"; reqwatch notification surfaced the missing reply.
- verified: lobo acked E5 assignment via hcom (#56192).
- follow-up: none unless recurs.

## 2026-11-29 — review gate blocks low-risk records
- opened: 2026-11-29
- class: process-gap
- signal: `scripts/check_review_evidence.py` exempts only `work/reviews/` commits from the reviewed-head walk-back, so an orchestration-notes or friction-log commit fails PR review evidence or forces a fresh independent review. Owner: "something like these notes and things like it dont need a review, important things do." This contradicts the risk-tiered proof rule in AGENTS.md (Low: owner verifies).
- countermeasure: none yet. Owner directed pushing the notes commit unreviewed; the red check is expected until the next reviewed batch.
- verified: UNVERIFIED
- follow-up: evaluate a narrow, mechanical low-risk path (e.g. an explicit allowlist of record-only paths such as work/tasks notes and FRICTION_LOG.md that cannot touch code, tests, workflows, AGENTS.md or review evidence). Changing the gate is a governance change: needs owner authority, preserve the walk-back safety property described in the script docstring, and independent review.

## 2026-11-30 — idle codex worker misses assignments
- opened: 2026-11-30
- class: tool-gap
- signal: lobo stopped about 10 minutes after finishing E1–E3; the next assignment (L6 wiring) sat unread. The orchestrator is woken by hooks, but the codex worker only reads hcom on its own turn.
- countermeasure: none yet. Check `hcom list --stopped` before assuming a worker is active; record parked assignments in the orchestration record.
- verified: UNVERIFIED
- follow-up: if it recurs, add a mechanical check (e.g. the orchestrator lists stopped assignees with unread requests at each checkpoint).

## 2026-11-30 — helper wait-loops never terminate
- opened: 2026-11-30
- class: tool-gap
- signal: two helpers left background shells looping on `while pgrep -f "unittest discover"; do sleep; done`. `pgrep -f` matches the loop's own command line, so the loops ran for hours after the tests finished and kept the helpers "waiting on N shells".
- countermeasure: killed the four loops at the pause. Helper briefs should wait on the test command itself (foreground with timeout, or a background job whose exit notifies), never `pgrep -f` on a pattern that appears in the waiting command.
- verified: UNVERIFIED
- follow-up: add the rule to the next helper brief template; mechanical check if it recurs.

## 2026-12-04 — wiki evidence access blocked independent audit
- opened: 2026-12-04
- class: tool-gap
- signal: Wiki endpoint and DNS unavailable to independent reviewer; initial assignment blocked before primary evidence access.
- countermeasure: Read-only snapshot workflow verified actual wiki HEAD and exported 19 tracked files.
- verified: [Snapshot run](https://github.com/BigCatMellow/MAPSL/actions/runs/47343117094) succeeded; reviewer used supplied ZIP.
- follow-up: Test actual artifact accessibility before next assignment; related to Nov 24 connector limits, not necessarily identical root. See [process retrospective](../notes/2026-12-04-wiki-publication-process-retrospective.md).


## 2026-12-04 — wiki preview published despite failing documentation CI
- opened: 2026-12-04
- class: drift
- signal: Original publisher checked structural coverage, not existing documentation regression; audit found failed test and semantic deficiencies.
- countermeasure: Restored substantive capability procedure and added existing documentation regression suite before projection; held corrected publication until review/CI passed.
- verified: [Original red](https://github.com/BigCatMellow/MAPSL/actions/runs/47193313882); [final green publisher](https://github.com/BigCatMellow/MAPSL/actions/runs/47360863140).
- follow-up: Future candidate revision must independently meet content/review/CI conditions; test acceptance beyond links and IDs. See [process retrospective](../notes/2026-12-04-wiki-publication-process-retrospective.md).


## 2026-12-04 — manual cross-session relay and stale review
- opened: 2026-12-04
- class: process-gap
- signal: Owner relayed assignments and verdicts between chats; old 54d80f9 report returned for 3bd713d; no direct result recovery route active.
- countermeasure: Exact-SHA check rejected stale report; existing PR handoff and review-evidence gate bound final receipt.
- verified: UNVERIFIED
- follow-up: Investigate mechanical revision-bound intake and delivery/receipt using current helpers and steering owners; compare Nov 29/30 idle-worker entries; verify next real assignment without manual relay. See [process retrospective](../notes/2026-12-04-wiki-publication-process-retrospective.md).


## 2026-12-04 — review eligibility misunderstood
- opened: 2026-12-04
- class: process-gap
- signal: Reviewer conflated shared GitHub login with disqualifying coauthorship; legitimate independent receipt delayed.
- countermeasure: Reopened existing verifier/template/Wiki; clarified independent attestation versus authenticated merge approval; reviewer committed receipt only.
- verified: [Exact-head review gate passed](https://github.com/BigCatMellow/MAPSL/actions/runs/47360500156).
- follow-up: Preflight reviewer eligibility and authorized receipt output; observe next independent review; do not weaken governance. See [process retrospective](../notes/2026-12-04-wiki-publication-process-retrospective.md).


## 2026-12-04 — operator asks whether process got in its own way
- opened: 2026-12-04
- class: operator-request
- signal: Human coordination overhead and evolving DONE criteria; retrospective requested after successful publication; initial qualifying friction was captured late.
- countermeasure: Preserve process case and proposals linked to existing owners; no new adopted rules.
- verified: UNVERIFIED
- follow-up: At next trajectory evaluate human interventions, unnecessary handoffs and comparative cost; route proposals under existing scope and independent review. Record late capture as a process failure. See [process retrospective](../notes/2026-12-04-wiki-publication-process-retrospective.md).

### 2026-12-04 follow-up — dispatch and review intake

- opened: 2026-12-04
- class: drift
- signal: Existing dispatch-freshness checker searches plain roadmap row IDs; successor rows use linked IDs. Missing rows returned success; stale review reports were also accepted for relay until manual reconciliation.
- countermeasure: Repair existing checker for linked IDs, distinct successor/source statuses and unknown evidence; add exact full-subject intake mode and regression tests using the actual stale/replacement revisions. Integrate its use and evidence-access/receipt preflight into existing helper, task, review and handoff surfaces, not a new runtime or authority gate.
- verified: UNVERIFIED — run candidate tests and migration coverage; actual independent delivery still requires a representative environment.
- follow-up: [Retrospective](../notes/2026-12-04-wiki-publication-process-retrospective.md). Earlier instruction-only fixes did not enforce receipt/freshness at intake. Test next real cross-session assignment; native reviewer independence and review-evidence CI remain unchanged. Related prior low-risk-record gate friction: PR #5 passed test/coverage but review-evidence refused missing receipt; governance remedy requires separate authority.

## 2026-12-15 — impossible dates accepted as dispatch evidence

- opened: 2026-12-15
- class: drift
- signal: [PR #11 F01](https://github.com/BigCatMellow/MAPSL/pull/11#issuecomment-7744920967) reproduced the unresolved PR #6 finding: regex-shaped dates were compared as strings, so impossible calendar dates returned success. Earlier review identified the defect but the corrective change had not been integrated.
- countermeasure: Validate detected dates against strict ISO shape and the calendar before comparison; reject invalid evidence, clarify bare-row retrieval, and add negative regression tests including mixed valid/invalid evidence and leap-year controls.
- verified: Local disposable CLI reproduction on original blob 4268eaf44eeac343e7264093c253b36601a24eb9 returned 0 for both invalid fixtures; corrected script blob dcfb653608a6c2bcb86a670c6ed44f9a49278b4e passed 15/15 local fixture checks. Integrated CI and independent re-review pending.
- follow-up: [Consolidation repair record](../tasks/2026-12-15-successor-consolidation.md#f01-corrective-review). Do not claim acceptance until exact-head review and CI complete.

### 2026-12-15 follow-up — evidence access

- opened: 2026-12-15
- class: tool-gap
- signal: Reviewer could not clone GitHub due to DNS failure; implementation session also confirmed raw.githubusercontent.com DNS failure. Same evidence-access family as the December 4 audit; exact root across environments unknown.
- countermeasure: Use connector-retrieved source and Git blob identity as a mechanical preflight for disposable local reproduction; rely on GitHub CI for full candidate tests. No DNS repair claimed.
- verified: Original and corrected script blobs verified against local Git hashes; local CLI fixtures reproduced. Full local clone still unavailable.
- follow-up: Reviewer should use a full disposable checkout if accessible; otherwise disclose CI-only coverage and sample limits. See the existing December 4 access-friction entry.

## 2026-12-26 — first-run scope drift and repeated tool-discovery detour

- opened: 2026-12-26
- class: drift
- signal: Fresh coding agents went through completed migration scope and large capability/roadmap records to find Digital Fungus. C corrected migration scope but 13 versus 14 reads missed the preregistered screen; repeated checklist detour warranted a direct owner route.
- countermeasure: Isolated candidate E adds the existing maintenance method link and source path to FIRST_RUN, plus scoped migration-history correction; no global contract or runtime changes. Not integrated.
- verified: [Exploratory navigation evidence](../evals/2026-12-26-icm-navigation-feasibility.md): 5 coding fetches versus 14 incumbent, correct outputs/scope, report unchanged at 5; independent scoped source challenge. General acceptance UNVERIFIED.
- follow-up: Larger paired/held-out confirmation and independent exact-head review under [master-owned arc](../roadmaps/icm-improvement-arc.md); retain incumbent until proven.

## 2026-12-26 — valid source link reported as unresolved

- opened: 2026-12-26
- class: tool-gap
- signal: Candidate D added a valid analyzer .py hyperlink; source reviewer found Digital Fungus considers only Markdown note nodes/directories, reproduced +1 unresolved listing in disposable sample despite exact file existing.
- countermeasure: E replaces just the .py hyperlink with exact repository-relative code path, retaining valid method anchor; deterministic fixture rechecks broken-record set across C/D/E. No analyzer change, do not treat graph classification as file truth.
- verified: [Scoped fixture and sample results](../evals/2026-12-26-icm-navigation-feasibility.md#diagnostic-regression-and-correction-e): C/E 84, D 85; C/E identical unresolved sets; incomplete graph, not full-tree proof.
- follow-up: Keep E isolated pending applicable checks; if non-Markdown false reports recur in actual use, shape a separate bounded analyzer regression rather than more prose warning.

### 2026-12-26 follow-up — evidence access

- opened: 2026-12-26
- class: tool-gap
- signal: Full local GitHub clone preflight failed certificate validation (prior evidence-access family; cause differs from earlier DNS reports). Conventional analyzer test path 404 and large checklist tool display truncated.
- countermeasure: Use exact connector ref/blobs; run actual analyzer on disposable induced source graph, separate truncated whole-source estimate from actual context; do not bypass TLS or assume absent test suite.
- verified: [Partial route and function reproduction](../evals/2026-12-26-icm-navigation-feasibility.md#deterministic-partial-check); full corpus/run CI UNKNOWN.
- follow-up: Resume full checks only with authorized functioning verified checkout or CI; preserve exact evidence limitations; no unsupported completion.
