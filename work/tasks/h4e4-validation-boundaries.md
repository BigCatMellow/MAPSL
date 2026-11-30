# Task: H4/E4/6.5 validation at mutation and review boundaries

- Status: `READY_FOR_REVIEW`
- AGI status: `AGI READY`
- Type: `IMPLEMENTATION`
- Owner: implementation worker `work/h4e4-validation` (operator owns integration)
- Risk: `MEDIUM`
- Goal: an invalid Python or JSON edit is reported at `submit` before review,
  and a valid edit proceeds. Results are linked to the same run with tier, spec
  and artifacts before acceptance.
- Parent roadmap: [capability checklist](../roadmaps/CAPABILITY_CHECKLIST.md) rows H4, E4, 6.5;
  [remaining integrations](framework-operating-workflow.md#remaining-framework-integrations)
- Related records: [runtime README §Boundary validation](../../runtime/README.md#boundary-validation)
- Autonomous continuation: `YES`

## Inputs and source of truth

- Inputs: `runtime/environment/validation.py`, `runtime/recovery/production.py`
  (`RunBoundValidator`), `runtime/flow_start.py`, `runtime/flow_review.py`, `runtime/cli.py`.
- Authoritative sources: checklist finish tests; canonical `run_environment_evidence`.
- Call-site inventory (VERIFIED at base 6891a5b):
  - `run_validation_tier` had one production caller: recovery `RunBoundValidator`,
    which is opt-in and runs only the pre-resume `quick` tier.
  - `make_validation_hook` had no production caller.
  - `submit` called `store.submit_task` directly.
  - `flow review-start` ran no validation.
  - MAPS performs no file writes itself. `submit` is the first supported point
    after an edit, and the gate before review.

## Change boundary

- MAY CHANGE: `runtime/environment/{validation,__init__}.py`, new `runtime/flow_validation.py`,
  `runtime/flow_review.py`, `runtime/cli.py` (submit/review-start flags),
  `runtime/state/{schema.sql,environment.py}`, which holds the append-only
  results table needed to link results to a run, plus
  `tests/test_validation_boundaries.py`, `runtime/README.md` and this record.
- MUST NOT CHANGE: `runtime/recovery/supervisor.py`, roadmaps, `state/CURRENT.md`,
  research/reviews, `migration/source-inventory.tsv`, `framework-operating-workflow.md`.
- HUMAN REAUTHORIZATION REQUIRED: none.

## Decision authority

- Inherited roadmap authority: framework capability FINISH work on the migration branch.
- Owner may decide: seam, tiers per boundary, flag names, budgets, record shape.
- Human escalation only if: enforcement must become default-on or task-controlled.

## Acceptance criteria

- [x] Both boundaries resolve the one run-bound spec through the existing
  `RunBoundValidator` and record its hash. A tier never runs from a file spec.
- [x] Mutation runs affected-artifact parsing plus `quick`. Review runs parsing
  plus `normal`, or `full` on request. The caller controls enforcement.
- [x] Disposable CLI workflow covers these cases:
  - invalid Python is refused;
  - invalid JSON is refused, even though the quick tier does not cover JSON;
  - a valid edit is submitted, passes enforced review validation and is
    APPROVED to `DONE`.
- [x] Results carry run, boundary, tier, status, `enforced`, artifacts and the
  redacted output tail. They are append-only and recorded before the step
  proceeds or is refused. `maps trace` shows them.
- [x] `PASSED` requires a spec hash. A missing spec, timeout or unknown
  artifact set is `INCOMPLETE`. An enforced non-PASSED result refuses with
  exit 2 and leaves the task/claim unchanged.
- [x] The default path is unchanged. Pre-existing DBs gain the table on open.
  A read-only open of an old DB reads an empty list.

## Verification and evidence

- Verification: `python3 -m unittest tests.test_validation_boundaries`; full
  suite; `python3 -m runtime.smoke`; `python3 migration/check_inventory.py`.
- Evidence to preserve: commit SHA and test counts in the operator report.
- Review required: `INDEPENDENT_REVIEW`.

## Conditional execution rules

- Environment / target: local Python 3.12 + Git; tier commands are operator-declared spec content.
- Failure branches: if enforced validation is not PASSED, fix the edit and rerun
  the same command. History is append-only.
- Rollback / recovery: remove the flags; the table is additive and unused by default paths.
- Security / privacy controls: output is redacted per string value before
  storage. Artifact paths must stay inside the checkout, with no symlink escape.
- External side effects: N/A.
- Operational independence: `REQUIRED`. The README section and CLI help are the
  operating instructions, and the tests are the reproduction.
- Reproduction package: `tests/test_validation_boundaries.py::BoundaryWorkflowTests`.

## AGI readiness

- Fresh-Agent Test: `PASS`
- No-Guess Test: `PASS`
- Scope Test: `PASS`
- Authority Test: `PASS`
- Completion Test: `PASS`
- Failure Test: `PASS`
- Continuation Test: `PASS`

## Notes / decisions

- Seam: `submit` and `flow review-start`, not a new write hook. MAPS observes
  no edit earlier than `submit`, and a hook would have no caller.
- Built-in Python/JSON parsing of affected artifacts complements declared tiers,
  so a spec that lacks a JSON check still catches JSON. It is deterministic and
  runs no shell.
- Review-boundary validation runs before the claim, so an enforced failure
  claims nothing. A refused claim after advisory validation still leaves its
  validation record, which is evidence and grants no authority.
- A syntax failure stops before the tier, so that record carries no spec hash.
- Review fixes (CHANGES_REQUESTED on cf5fed4):
  - Git paths are now relative to the validated root (`diff --relative`), so a
    subdirectory root can no longer turn a broken file into DELETED.
  - Parser RecursionError/MemoryError now records FAILED instead of raising.
  - Declared artifacts extend the Git set, and a missing declared path fails.
  - Results record checkout root, `HEAD`, artifact sha256 and `commands_run`.
    A run with a bound worktree is INCOMPLETE when validated elsewhere.
  - Review validation runs only after a read-only eligibility preflight.
  - Deferred to operator follow-ups: process-group kill of timed-out tier
    commands, and counting Git/parse time against the budget.
- Enforcement is per invocation. A later plain `submit` without flags is not
  blocked by an earlier enforced failure on the same run. The record and
  `trace` keep showing it.

## Completion / handoff

- Completed: see acceptance criteria.
- Not completed (owners):
  - SEC3/6.24: decide who may write `run_environment_evidence` when its
    commands run unattended;
  - E5: incompatible-resume behaviour;
  - 6.4: choose whether enforcement becomes task-policy-driven;
  - no edit-time hook exists before `submit`.
- Triage capture: none — no §2 trigger fired.
- Current blocker: none.
- Next eligible roadmap task: operator integration and independent review.
- Human action required: none.
