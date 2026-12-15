# Task: Framework completion orchestration

- Status: `ACTIVE` — paused 2026-11-30 at a clean stopping point; see [Resume here](#resume-here)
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
- 2026-11-29 — Owner asked for a "done is better than perfect" rule. Extended
  AGENTS.md invariant 10 rather than adding a parallel rule (one concept, one
  owner). Independent review requested changes (broken contract-protection
  test, owner-controlled finding triage, "generalize" vs invariant 11); fixed
  by keeping the title, making blocking status reviewer-marked, and adding the
  operational independence gate to the never-waived list. Re-review APPROVED
  at `892efe1`.
- 2026-11-29 — lobo out of tokens until morning with E5 committed
  (`c454693`, READY_FOR_REVIEW, no hcom report). niro took over E5
  verification and independent review instead of waiting (invariant 9).
  lobo told on `mapsl-e5` not to change the branch before reading findings.
- 2026-11-30 — All four workers returned. E5 review CHANGES_REQUESTED: one
  blocking liveness defect (claim piggyback with no checkout re-parks
  contracted incidents and starves the operator tick) plus legacy-path and
  per-incident-error fixes. lobo returned and owns the fixes (author fixes,
  same reviewer reverifies).
- 2026-11-30 — SEC5 authority question A1: keep `maps lesson` fail-closed on
  an empty operator registry. Reason: it is a new route with no existing
  callers, the SEC5 finish test requires the supported path to prove
  authority, and the operating-workflow row forbids exposing promotion
  without it. Stricter than `maps skill`; registry semantics unchanged.
- 2026-11-30 — Full suites take ~50 min when run in parallel; reviewers run
  focused modules only and the operator runs one full suite per integrated
  head. Skips are 7, not 5: fastembed ×5 and LangGraph ×2 are not installed
  locally (environment, not regression).

- 2026-11-30 — Deferred non-blocking review items as dated follow-ups
  (invariant 10): H4/E4 kill the tier's process group on timeout and count
  Git/parse time in the budget; share one read-only review-eligibility helper
  between `flow review-start` and `claim_review`; E5 report deferred
  contracted incidents on the claim pass; L6 amend path for recovery under a
  changed config; extract a shared base for `HarnessConfigBindingTests`.
- 2026-11-30 — hcom asymmetry: niro is woken by subagent completions and hcom
  hooks; lobo (codex) sees messages only when its session takes a turn and
  stops when idle. Assignments to lobo can sit unread; check
  `hcom list` / `hcom list --stopped` before assuming lobo is working.

## Acceptance criteria

- [x] Each component's checklist finish test passes at its worker commit.
- [x] Independent review of each substantive commit, findings resolved.
- [ ] Integrated branch: full suite, runtime smoke and inventory check pass.
- [ ] Checklist (done), R&D status and operating-workflow records updated once.
- [ ] Remaining limitations mapped to existing roadmap owners.

## Checkpoints

- 2026-11-29 — Dispatched: worktrees created at the base; lobo acknowledged E5.
- 2026-11-29 — E5 implementation committed by lobo; review + full suite started by niro.
- 2026-11-29 — Contract amendment (invariant 10) approved at `892efe1`.
- 2026-11-30 — Pushed `892efe1` + review evidence (`e407462`) to PR #2.
  Worker commits: H4/E4 `cf5fed4`, L6 `5e6e7b9`, SEC5 `7d41931`, E5
  `c454693`. Independent reviews running on H4/E4, L6 and SEC5.
- 2026-11-30 — Integrated locally: E5 `e07e6cf`, SEC5 `7d41931`, L6
  `6f4f788`, E1–E3 proofs `52f1d3b`, H4/E4 `c8e7b25`, each independently
  approved at that exact SHA. Inventory 3515 rows, 0 errors. 14 checklist
  rows updated. Paused before the integrated full suite.

## Resume here

State at pause (2026-11-30):

- Local `migration/runtime-core` in `~/Projects/MAPSL` holds the integrated
  batch on top of PR #2 head `e407462`. It is backed up, unreviewed as a
  whole, on remote branch `work/framework-completion-integration`; PR #2 is
  unchanged.
- Worker worktrees under `~/Projects/MAPSL-wt/` are merged and can be removed,
  except `l6-wiring` (assigned to lobo on hcom thread `mapsl-l6w`, PARKED
  before start).
- Helper scripts: `~/Projects/MAPSL-tools/rehash_inventory.py` (refresh
  inventory rows the checker flags; run before commit, recheck after) and
  `set_rows.py` (replace checklist status/evidence/next cells by ID).

Next steps, in order:

1. Run the full suite on the integrated head (`python3 -m unittest discover -s
   tests`, about 50 minutes under load; expect 7 skips for missing fastembed
   and LangGraph), `python3 -m runtime.smoke`, and the review-evidence
   workflow scripts.
2. Independent review of the integrated head against the five approved
   component SHAs. Focus on merge resolutions in `runtime/cli.py`,
   `runtime/README.md`, `runtime/state/schema.sql` and the inventory.
3. Update the R&D status, operating-workflow remaining-integrations table and
   `state/CURRENT.md` next action. Write `work/reviews/pr-2-review-evidence.md`
   for the reviewed head, then push to PR #2 (fast-forward from `e407462`).
4. Next work: L6 production wiring (lobo brief at hcom thread `mapsl-l6w`;
   finish test in the L6 checklist row), then 6.2/H2 harness lifecycle,
   6.4/SEC3 call-site inventory, 6.11 context baseline.
5. Owner decisions open: the review-rule exemption for low-risk records
   (friction log 2026-11-29); `maps lesson` fail-closed on an empty registry
   (operator decision recorded above).
