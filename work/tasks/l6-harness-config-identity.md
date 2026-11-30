# Task: L6 harness configuration identity binding

- Status: `READY_FOR_REVIEW`
- AGI status: `AGI READY`
- Type: `IMPLEMENTATION`
- Owner: implementation worker (l6-config)
- Risk: `MEDIUM`
- Goal: effective harness configuration identity is bound to the exact run whose guarded harness operation used it and exported by `maps run-record`; unbound runs report missing evidence.
- Parent roadmap: [CAPABILITY_CHECKLIST row L6](../roadmaps/CAPABILITY_CHECKLIST.md)
- Related records: [framework task](framework-operating-workflow.md) (Context and service evidence), [runtime README](../../runtime/README.md#harness-configuration-identity)
- Autonomous continuation: `NO`

## Inputs and source of truth

- Inputs: `runtime/harness/config_ref.py`, `service.py`, `runtime/run_record.py`, `runtime/state/`.
- Authoritative sources: canonical SQLite state (`run_harness_config_bindings`); AGENTS.md.
- Evidence labels: VERIFIED by tests listed below.
- Dependencies / preconditions: none.

## Change boundary

- MAY CHANGE: harness service/config_ref, run_record, `runtime/state/harness_config.py`, schema, store composition, tests, runtime README, this record.
- MUST NOT CHANGE: roadmaps, state/CURRENT.md, research, reviews, inventory, recovery/*, environment/validation.py, framework-operating-workflow.md.
- MAY CHANGE IF NECESSARY: none.
- HUMAN REAUTHORIZATION REQUIRED: none.

## Decision authority

- Inherited roadmap authority: L6 FINISH.
- Owner may decide: table shape, bind timing, operation set.
- Resolve internally first: n/a.
- Human escalation only if: provider/CLI launch wiring or schema authority change needed.

## Acceptance criteria

- [x] Equivalent config yields stable identity; a real change yields a different one.
- [x] Service binds config to exact run_id; same-config retry idempotent; conflicting binding refused before adapter acts.
- [x] `maps run-record` source carries bound config; unbound runs report `MISSING`.
- [x] Pre-existing DBs migrate; read-only open of an old DB reports missing.
- [x] No secrets persisted (redaction refusal).

## Verification and evidence

- Verification: `tests/test_run_record.py::HarnessConfigBindingTests`, `tests/test_harness_config_ref.py`; full suite; `python3 -m runtime.smoke`.
- Evidence to preserve: commit on `work/l6-config`.
- Review required: `INDEPENDENT_REVIEW`

## Conditional execution rules

- Operational independence: `N/A — one-off implementation; behavior is codified in tests`
- Security / privacy controls: snapshot rejected if `redact_sensitive_text` alters it.
- External side effects: none.

## Notes / decisions

- Bind per guarded operation (start/send/resume/stop) after guards, before adapter; a run is bound once, so a service whose config changed mid-run cannot silently act.
- Not wired into `maps flow start`/CLI provider launch: no CLI constructs a configured `HarnessService` with a store binder yet. Follow-on for startup/service evidence.

## Completion / handoff

- Completed: see acceptance criteria.
- Not completed: CLI/provider-path wiring of `config_binder`; L7 comparison use.
- Triage capture: none — no §2 trigger fired
- Current blocker: none
- Next eligible roadmap task: L7 (after review)
- Human action required: none
