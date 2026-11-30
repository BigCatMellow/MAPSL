# MAPSL runtime

This is the provider-neutral runtime in the MAPSL migration candidate. The
[operating contract](../AGENTS.md) supports method-only work. Use the runtime
when a task needs durable ownership, routing, recovery or review.

## How the framework connects

| Component | Role in the supported workflow |
| --- | --- |
| State and policy | [TaskStore](state/store.py) owns scope, readiness, claims, leases, submissions and review. Its guarded transitions apply task policy. |
| Routing | [Routing CLI](routing/cli.py) uses canonical state and worker constraints to recommend a next action. The optional LangGraph checkpoint records routing history. Claims still go through TaskStore. |
| Startup and context | [Flow start](flow_start.py) checks eligibility, then prepares explicit context, eligible Skills and contracted environment evidence. It rechecks the task and commits the claim, immutable run manifest and evidence together before provider launch. Failed startup leaves the previous claim and attempt intact. |
| Environment and integrity | [Environment specs](environment/) record contracted run observations. [Integrity checks](integrity/) verify bound inputs and write scope. Explicit recovery can run quick-tier validation. [Boundary validation](#boundary-validation) checks edits at submit and review-start. |
| Handoff and inspection | [Flow handoff](flow_handoff.py) records continuity under existing lease and review rules. `show TASK --waits` reads canonical waits from one snapshot. |
| Submission, review and evidence | `submit --run-id` supplies an exact run to the canonical submission path. [Review flow](flow_review.py) checks eligibility and binds the submitted revision and artifact. [Run Record](run_record.py) exports available evidence and names its limits. |
| Recovery and providers | [Harness service](harness/service.py) normalizes supported adapter operations. [Recovery](recovery/production.py) applies to already-bound sessions. HCOM and one-shot helper providers are optional. |
| Learning and evaluation | [Operational learning](operational_learning.py) scopes guidance. Frozen cases and separately authorized comparisons support changes to the framework. |

The [disposable smoke](smoke.py) exercises the connected local lifecycle. The
[framework task](../work/tasks/framework-operating-workflow.md) records what
it proves and the integrations still open.

Implemented components:

- `runtime/state/` — SQLite task truth, structural AGI `READY` gate, claims,
  leases, submission evidence, review, policy, continuity, immutable run
  manifests, optional criterion-level evidence, append-only post-completion
  outcomes, secret-safer task events, and a read-only canonical task trace.
- `runtime/context_builder.py` — disposable explicit context plan from task
  relationships, root authority, exact file hashes, and dependency state; no
  repository scan or semantic retrieval. Its `authority`/`required`/`guidance`
  fields correspond to the authority/task-context/fact-knowledge classes in
  `playbook/INFORMATION_CLASSES.md`.
- `runtime/status.py` — compact read-only operator projection of canonical task
  counts, active claims, attention items, recent events, and outcome failures.
- `runtime/policy/` — explicit task policy metadata, operator approvals, worker
  capability envelopes, and durable dispatch halt state.
- `runtime/routing/` — deterministic route selection wrapped by LangGraph with
  a separate SQLite checkpoint database.
- `runtime/decision/` — optional provider-neutral semantic decision seam for
  ranking choices that have already passed deterministic authority/capability gates;
  defaults off, supports shadow evaluation, and does not create task authority.
- `runtime/communication/` — project-isolated hcom messaging/session adapter;
  transport state never grants MAPS authority.
- `runtime/recovery/` — deterministic RnS recovery for known already-active
  sessions with bounded retry/backoff and no WezTerm requirement.
- `runtime/helpers/` — bounded Ollama/Aider helper lanes that inherit parent
  task scope but never parent ownership/review authority.
- `runtime/integrity/` — immutable execution-time contract/context binding,
  staleness checks, writable/forbidden Git scope proof, run-budget checks,
  continuity-aware review support, and optional criterion evidence.
- `runtime/environment/` — EnvironmentSpec/EnvironmentFingerprint declaration
  and compatibility evaluation. Flow start records evidence for contracted
  tasks. An explicit recovery pass can run quick-tier validation before resume;
  `runtime/flow_validation.py` runs opt-in validation at submit and review-start.
- `runtime/operational_learning.py` — lesson record validation and
  guidance-only projection; `runtime/outcome_lesson_candidate.py` builds
  CANDIDATE snapshots from task outcomes. Promotion/retirement is
  operator-only (`runtime/state/operational_learning_storage.py`). The
  supported route is `maps lesson list|show|promote|retire`; decisions need a
  seeded authorized-operator registry and a currently authorized `--actor`,
  checked inside the decision transaction. That proves the claimed id is
  authorized, not who ran the command.
- `runtime/context_retrieval_eval.py` — frozen Stage 2 retrieval evaluator;
  `context_retrieval_semantic.py` is one evaluation-only candidate
  (fastembed-based), not a production path.
- `runtime/wait_projection.py` — read-only explainable-wait projection over
  task/review/dependency state.
- `runtime/skills/` — skill discovery (`discover_skills`: id/name/content-hash
  only), full loading (`load_skill`/`load_catalog_skill`, returns procedure
  body), a content-safety gate (`gate.py`), and a selection-evaluation harness.
- `runtime/benchmark_results.py`, `runtime/acquisition_evidence.py`,
  `runtime/evaluation/` — evidence-binding and benchmark-protocol support.

Active runtime does not import executable code from `legacy/` or `migration/`.
The final removal-readiness gate additionally scans active runtime/tests/scripts/
workflow/config surfaces for old execution dependencies.

## Boundary validation

Opt-in, default off. `maps submit ... --run-id RUN --validate-repo-root DIR`
(mutation) and `maps flow review-start ... --run-id RUN --validate-repo-root DIR`
(review) use the same run-bound EnvironmentSpec: the one recorded by
`flow start` in `run_environment_evidence`. No spec is loaded from disk.

| Boundary | Checks | Before |
| --- | --- | --- |
| Mutation (`submit`) | Affected `.py`/`.json` parse, then `quick` tier | submission transaction |
| Review (`flow review-start`) | Affected `.py`/`.json` parse, then `normal` tier (`--validation-tier full` for release-grade review) | review claim |

Affected artifacts are Git changes since the run's `base_revision` (default
`HEAD`) plus untracked files, relative to the validated root. Any
`--validate-artifact` paths are added to that set and must exist. A run bound
to a Git worktree must be validated in that worktree, otherwise the result is
`INCOMPLETE`. Review validation runs only after a read-only check that the
claim would accept this reviewer. Each boundary has one wall-clock budget
(quick 120 s, normal 30 min, full 60 min) that is also each command's
subprocess timeout.

Every result is appended to `run_validation_results` before the step proceeds
or is refused. A result records run, boundary, tier, spec hash, artifacts
with content hashes, checkout root and `HEAD`, commands run, redacted output
tail and `enforced`. Only `PASSED` is completed validation.
`FAILED` is a concrete check failure. `INCOMPLETE` means nothing conclusive
ran, for example no bound spec, a timeout or unknown artifacts. `PASSED` needs a
spec hash at the schema level.

The caller controls enforcement with `--enforce-validation`; task or database
content cannot. When enforcing, any non-`PASSED` result refuses the step with
exit 2 (`VALIDATION_BLOCKED_SUBMISSION` / `VALIDATION_BLOCKED_REVIEW`). The task
and claim stay unchanged, so fixing and rerunning is an ordinary retry. Without
it, the result is reported and recorded, and the step proceeds. `maps trace`
shows results per run.

## Responsibility boundaries

```text
SQLite      task truth / authority / evidence
LangGraph   route recommendation / checkpoint memory
hcom        communication / session process control
RnS         recovery of explicitly known active sessions
helpers     bounded delegated work
integrity   frozen run contract + proof; no new authority
outcomes    append-only later evidence; no task authority
context     disposable explicit read plan; no task authority
status      disposable operator read model; no task authority
trace       disposable read model over canonical task DB records
Markdown    durable human-readable record
WezTerm     optional presentation
```

A route, message, active session, recovery attempt, helper result, run manifest,
outcome observation, context plan, status view, or trace projection does not
itself change task authority.

## Mutable local state

```text
.maps/state/maps.db                    canonical MAPS task truth
.maps/state/langgraph-checkpoints.db   LangGraph routing/checkpoint memory
.maps/state/halt.json                  dispatch halt state
.maps/state/recovery.json              RnS incident/retry state
.maps/state/helper-runs.json           helper invocation evidence
.maps/state/escalations/               budget/escalation evidence
.hcom/                                 hcom message/session/process state
```

The task DB and LangGraph checkpoint DB remain separate.

## Lifecycle

```text
NEEDS_SHAPING
    │ AGI gate
    ▼
READY
    │ guarded claim
    ▼
ACTIVE
    │ optional run manifest for high-risk/resumable work
    │ implementation + evidence
    ▼
READY_FOR_REVIEW
    │ required review
    ├─ APPROVED ─────────► DONE
    ├─ CHANGES_REQUESTED ► CHANGES_REQUESTED ─► ACTIVE
    └─ BLOCKED ──────────► BLOCKED
```

There is no universal second `RELEASED` state in Lean. High-risk
`OPERATOR_VISIBLE_RELEASE_CHECK` work uses the final approved review/completion
summary as its durable operator-visible release summary. Actual destructive or
external actions still require explicit policy approval.

## AGI and run integrity

AGI asks whether the task is sufficiently specified.

For high-risk, resumable, or drift-sensitive execution, a run manifest freezes
what a specific worker actually received:

- stable task-definition hash;
- worker/session identity;
- readable/writable/forbidden scope;
- context-file hashes;
- runtime limits;
- optional Git base revision.

Run manifests/context refs are SQLite-immutable. Staleness, Git-scope, and budget
checks report or persist evidence; they do not auto-reset, restore, clean, widen
authority, or silently re-dispatch work.

See `runtime/integrity/README.md`.

## Review independence

Submission authorship is durable. Continuity links additionally record when a
replacement identity inherited the author's in-flight context/obligations.

When independent review is required, the author **and the whole connected
continuity lineage** are ineligible. This is enforced by route selection and
canonical review transitions, including a final re-check at approval time.

## Criterion evidence

Ordinary tasks retain the simple submission-evidence + review-summary path.

If a current submission records criterion claims, it opts into criterion mode:

```text
implementer claim: complete / partial / blocked + evidence refs
reviewer verdict: confirmed / rejected
```

Overall `APPROVED` then requires every current acceptance criterion to be
complete + confirmed. Claims/verdicts are SQLite-immutable audit records and
reviewer verdicts never rewrite implementer claims.

## Task trace and event safety

`python -m runtime.cli trace TASK-0042` produces a read-only projection from the
canonical task database. It includes current task state, policy, event timeline,
review metadata, run manifests/context hashes, criterion evidence, and recorded
post-completion outcomes.

Trace v1 intentionally omits raw submission evidence and explicitly reports
coverage gaps. It does **not** yet correlate hcom, recovery JSON, helper-run
evidence, or escalation artifacts into the timeline; the output says so rather
than presenting a partial history as complete replay.

Durable `task_events.summary` writes pass through a best-effort secret redaction
boundary for common bearer tokens, API/access credentials, passwords, known
token formats, and private-key blocks. Redaction leaves an explicit
`[REDACTED:...]` marker. Canonical evidence in its owning tables is not silently
rewritten; diagnostic trace output is redacted again on read so older event or
review text is safer to inspect.

This is a safety boundary, not a claim that arbitrary secrets can always be
recognized. Do not intentionally place secrets in task/review text.

## Outcome feedback

A task becoming `DONE` records that MAPS's required implementation/review process
completed. It does not prove the real-world result remained successful later.
Outcome observations preserve that later knowledge separately:

```bash
python -m runtime.cli outcome-record TASK-0042 FAILURE \
  --source "operator regression report" \
  --actor-class OPERATOR --actor-id operator-1 \
  --failure-class regression --escaped-defect --rework-count 1

python -m runtime.cli outcomes TASK-0042
```

Outcome records are SQLite append-only. They include explicit actor provenance
(or `UNKNOWN`), source, task revision, optional run binding, failure class,
escaped-defect/rework/operator-intervention metrics, and optional notes. A later
observation may explicitly supersede an earlier outcome ID; the older record is
never deleted or rewritten.

Outcome recording requires the task to already be `DONE` and does not reopen the
task, change review, change ownership, change policy, or grant routing authority.
Source/notes are best-effort redacted at write because they are diagnostic
metadata, not a place to store secrets or full evidence artifacts.

## Context Builder v1

`python -m runtime.cli context TASK-0042 --repo-root .` creates a disposable
read-only context plan. It does **not** copy file contents or create another
knowledge store.

The plan contains:

- root `AGENTS.md` as active repository authority when present;
- explicit task `inputs` and `sources`;
- exact repo-relative path, SHA-256, and byte size for referenced files;
- descriptive/external references without pretending they are files;
- explicit missing, outside-repo, or directory-not-expanded references;
- dependency task status;
- decision/output/non-goal/acceptance/verification/review/escalation boundaries;
- the stable task revision used to build the plan.

v1 explicitly reports:

```text
semantic_retrieval_used: false
repository_scan_used: false
file_contents_included: false
```

This is intentional. The legacy lexical claim-card retriever did not validate.
Semantic supplementation, query expansion, or other retrieval should be added
only after a frozen evaluation demonstrates benefit on paraphrase/vocabulary-
shift queries and hard negatives. Current v1 answers the narrower question:
**what exact context has the task already told us is authoritative or required?**

## Status surface v1

`python -m runtime.cli status` gives the operator a compact read-only view of the
canonical task database. It is a read model, not a Command Center authority.

It reports:

- counts for every task lifecycle status;
- active claimant, lease, heartbeat, and attempt information;
- attention items for `READY_FOR_REVIEW`, `BLOCKED`, expired/missing ACTIVE
  leases, and the latest post-completion `FAILURE` outcome for a task;
- recent event IDs/types/actors/timestamps without copying free-text summaries;
- explicit coverage gaps for hcom, recovery, and helper-run state.

A later successful outcome removes an older post-completion failure from the
current attention view because status uses the latest outcome observation while
preserving the older append-only record in history.

Inspect the reason a specific task is waiting:

```bash
python -m runtime.cli show TASK-0042 --waits
```

The command opens the existing database read-only and derives dependency,
approval and review reasons from one snapshot. Unknown causes remain unknown.
Plain `show TASK-0042` returns the existing task view.

v1 deliberately does not poll, retry, kill, reassign, approve, recover, or infer
state from communication. Those actions remain with their existing guarded
runtime mechanisms.

## Routing and policy

Routes:

```text
review
wait_for_agent
propose_helper
claim_or_assign
policy_gate
wait_or_reconcile
```

Worker profiles describe actual capability/availability/cost. Provider names do
not grant capability or authority. Blocked low-ID work does not prevent the
router from considering later independent routable work.

Explicit policy flags:

```text
requires_operator_approval
destructive_action
external_side_effect
security_sensitive
broad_architecture
paid_execution
```

Reshaping and policy changes are one transaction and invalidate prior operator
approval atomically.

## Harness configuration identity

`HarnessService(..., config_binder=store)` binds the effective configuration
(`harness_config_ref`: sorted adapter ids plus Hook metadata, no callbacks or
secrets; sha256 over canonical JSON) to the exact `run_id` before each guarded
`start`/`send`/`resume`/`stop` reaches the adapter, after guards pass. Storage is
immutable `run_harness_config_bindings` (one row per run, created
`IF NOT EXISTS`, so existing databases migrate on open). Same config is an
idempotent retry; a different config for the same run is refused
(`HARNESS_CONFIG_BINDING_REFUSED`, reason `HARNESS_CONFIG_CONFLICT`) before the
adapter acts. A caller-declared `ExecutionBinding.harness_config_hash` that
differs from the service is refused. `maps run-record` exports
`run.harness_config_hash` and `run.harness_config` when bound; unbound runs
(no binder, historical runs) report coverage `MISSING`. A snapshot whose digest
disagrees with the recorded hash reports `UNKNOWN`. Evidence only: no authority.
A run binds once, so resuming or sending under a changed config is refused
(fail-closed; an amend path is a follow-up). Binding records the config at the
first guarded attempt, even if the adapter then fails. Not wired into the CLI/provider launch path yet; binding happens only where a
caller passes a binder.

## Communication, recovery, and helpers

hcom is live transport/session control only. RnS may recover a session only when
an existing `ACTIVE` task, current claimant, and explicit worker/session binding
still agree; ambiguous one-worker/multiple-task bindings are not guessed.
Helpers require an `ACTIVE` parent task and stay inside its output scope. Bounded
Aider additionally requires a clean worktree so its changes are attributable.

None of those mechanisms can mark work `DONE`, approve review, or widen task
authority.

## Setup

Preview first:

```bash
bash scripts/install_maps.sh
```

Apply and smoke:

```bash
bash scripts/install_maps.sh --apply --run-smoke
```

See `docs/FRESH_INSTALL.md` and `docs/CONTROL_PLANE_SETUP.md`.

## Verification

```bash
python scripts/check_legacy_removal_readiness.py
python -m unittest discover -s tests -v
python -m runtime.smoke --with-langgraph
```

The runtime stack workflow verifies the legacy dependency gate, compile/Ruff/
Bandit/pip checks, the current full unit-test suite, disposable SQLite/LangGraph
smoke, and installer syntax/preview. Pull requests run this workflow automatically.
