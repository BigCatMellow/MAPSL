# Task: Framework completion orchestration

- Status: `ACTIVE`
- AGI status: `AGI READY`
- Type: `PLANNING`
- Owner: niro (Claude orchestration operator, hcom)
- Risk: `MEDIUM`
- Goal: Close the remaining framework integration boundaries named in the
  [operating workflow](framework-operating-workflow.md#remaining-framework-integrations)
  through bounded parallel workers, independent review and one verified integration.
- Parent roadmap: [Master roadmap delivery order 3 and 5](../roadmaps/00-MASTER-MAPS-CAPABILITY-ROADMAP.md#delivery-order); owner handoff of 2026-11-29.
- Related records: [Capability checklist](../roadmaps/CAPABILITY_CHECKLIST.md), [R&D status](../research/2026-11-26-rd-status.md#dependency-order), [PR #2 review evidence](../reviews/pr-2-review-evidence.md)
- Autonomous continuation: `YES`

## Inputs and source of truth

- Base: `migration/runtime-core` at `6891a5b13c6120c6731ffe91d2b4b6243fd4e090`
  (VERIFIED against live PR #2 head; all six check runs SUCCESS on 2026-11-28).
- Focused baseline: recovery, validation, config-ref and learning-storage
  suites ran 115 tests OK at the base (VERIFIED locally 2026-11-29).
- Authoritative sources: AGENTS.md, then the checklist finish tests.

## Change boundary

- Workers: each owns one worktree under `~/Projects/MAPSL-wt/<task>` on branch
  `work/<task>` and commits locally only. Workers do not edit shared records
  (roadmaps, `state/CURRENT.md`, research, reviews, source inventory,
  `framework-operating-workflow.md`); they return proposed row text.
- Operator: integrates, updates shared records and inventory, arranges review.
- HUMAN REAUTHORIZATION REQUIRED: protected integration, merge, repository
  governance, cutover, paid or external runs. Pushing to PR #2 changes its
  reviewed head; push only an integrated, independently reviewed batch.

## Assignments

| Component | Worker | Worktree | Why this split |
| --- | --- | --- | --- |
| E5 recovery compatibility (E2/E3) | lobo (codex) + its helpers, hcom thread `mapsl-e5` | `e5-recovery` | Dependency order step 1; owns `runtime/recovery/*`. |
| H4/E4/6.5 validation at mutation and review | Claude helper (opus) | `h4e4-validation` | Step 1; owns `runtime/environment/validation.py` and the chosen flow seam. Design-heavy, so higher tier. |
| L6 harness configuration identity | Claude helper (sonnet) | `l6-config` | Step 3; unlocks L7. Narrower binding task. |
| SEC5 authenticated learning route (L5/6.30) | Claude helper (opus) | `sec5-operator` | Security-relevant authority enforcement; reuse existing operator registry only. |

Write boundaries were chosen to be disjoint: recovery, validation, harness
service/run record and learning storage/CLI learning routes.

## Decisions log

- 2026-11-29 — Dispatch four parallel tasks instead of one: their write
  boundaries are disjoint and each has its own checklist finish test.
- 2026-11-29 — Approved lobo's request to add an optional resume-directory
  option to `runtime/communication/hcom_adapter.py`. Reason: stopped HCOM
  records often omit the directory, so `r` would recover cwd from its own DB
  rather than the inspected checkout. Conditions: unchanged default, bound
  path only, records lacking a directory stay `UNKNOWN` and fail closed.
- 2026-11-29 — Owner directed pushing these notes without review. The
  `review-evidence` check on PR #2 is expected to fail on this head until the
  next reviewed batch rebinds it; `scripts/check_review_evidence.py` treats
  only `work/reviews/` commits as evidence-only. No code changed.
- 2026-11-29 — OPEN: evaluate the review rule for common-sense low-risk
  records (see [friction log](../coordination/FRICTION_LOG.md)). Owner view:
  notes like these need no review; important changes do.

## Acceptance criteria

- [ ] Each component's checklist finish test passes at its worker commit.
- [ ] Independent review of each substantive commit, findings resolved.
- [ ] Integrated branch: full suite, runtime smoke and inventory check pass.
- [ ] Checklist, R&D status and operating-workflow records updated once.
- [ ] Remaining limitations mapped to existing roadmap owners.

## Checkpoints

- 2026-11-29 — Dispatched: worktrees created at the base; lobo acknowledged E5.
