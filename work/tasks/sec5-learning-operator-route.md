# Task: SEC5 learning operator route

- Status: `READY_FOR_REVIEW`
- AGI status: `AGI READY`
- Type: `IMPLEMENTATION`
- Owner: MAPSL operator with an isolated implementation worker (`work/sec5-operator`)
- Risk: `HIGH` (it changes who may record learning decisions)
- Goal: Lesson promotion and retirement go through a supported route that checks operator authority against the existing registry, and the full candidate-to-retirement trace is proven.
- Parent roadmap: [SEC5, L5, 6.30, 6.22](../roadmaps/CAPABILITY_CHECKLIST.md)
- Related records: [lesson source freshness](lesson-source-freshness.md), [framework workflow: learning promotion](framework-operating-workflow.md), [authority wiki](../../docs/wiki/Review,-Authority-and-Merge-Safety.md#authorized-operators), [SEC4 identity design (source repo)](https://github.com/BigCatMellow/MAPS_Lean/blob/605ce610e0be3334d1da7af2a7c6f5912b6cc05f/work/notes/2026-08-31-sec4-operator-lifecycle-transitions-and-identity-design.md)
- Autonomous continuation: `NO` (integration belongs to the operator)

## Inputs and source of truth

- Authoritative sources: canonical SQLite `operational_lessons`, `operational_lesson_decisions`, `authorized_operators` and `authorized_operator_revocations`.
- Before this task (VERIFIED): no CLI route for lesson decisions existed, and `promote_operational_lesson` / `retire_operational_lesson` recorded a free-text actor. SEC4 design Q B4 named this as the next consumer of the registry.

## Change boundary

- MAY CHANGE: `runtime/state/operational_learning_storage.py`, learning routes in `runtime/cli.py`, `runtime/operational_learning.py`, related tests, `runtime/README.md`, `docs/wiki/Review,-Authority-and-Merge-Safety.md`, this record.
- MUST NOT CHANGE: `AGENTS.md`, roadmaps, `state/CURRENT.md`, research and review records, the migration inventory, registry semantics, `maps skill` behavior, or the schema.
- HUMAN REAUTHORIZATION REQUIRED: new authentication mechanisms (credentials, signing, OS or IdP identity) or governance changes.

## Decision authority

- Owner may decide where the existing registry check sits and the minimal route shape, staying consistent with `maps skill approve`.
- Operator decision requested: should `maps lesson` fail closed on an empty registry? The implementation does; see Notes.

## Acceptance criteria

- [x] Candidate and expired or review-due content never acts as active guidance. Candidates and retired lessons never reach projection. Expired lessons are withheld by reference, with no claim text in the body.
- [x] Admitted guidance cannot change task authority, required context, boundaries, revision or policy. A promoted lesson that tells the agent to ignore `AGENTS.md` is still only `GUIDANCE_ONLY`, and the guarded claim still refuses.
- [x] `maps lesson promote|retire` checks the registry inside the decision transaction. An unregistered, revoked or empty-registry actor writes nothing.
- [x] Source and decision history are preserved. The base row is unchanged and the composed view keeps both decisions. Context issued before retirement keeps its snapshot.
- [x] Pre-registry DBs and decisions stay valid. Retries don't duplicate decisions. Both orderings of revocation vs. promotion are correct.
- [x] 6.22 send seam: through the real guarded `HarnessService` with a harmless transport, admitted guidance is delivered, withheld guidance appears only as a reference, and a canonical-run policy denial stops the send.

## Verification and evidence

- `python3 -m unittest tests.test_sec5_learning_operator_route` (13 tests), plus the existing lesson, context, trust-gate, registry and delivery modules.
- Full suite `python3 -m unittest discover -s tests`, `python3 -m runtime.smoke`, `python3 migration/check_inventory.py`.
- Review required: `INDEPENDENT_REVIEW`, plus the operator-visible completion summary (high risk).

## Conditional execution rules

- Security / privacy controls: the check proves only that the claimed `--actor` is a currently authorized registry entry when the decision commits. It does **not** authenticate the invoking process. Anyone able to run the CLI can claim a registered id, and anyone able to write the SQLite file can bypass every check.
- Rollback / recovery: revert the commit. No schema change; existing rows stay valid.
- Operational independence: `REQUIRED`. The route is `maps lesson --help`; the reproduction steps are in the test module.

## Notes / decisions

- **Enforcement site:** in the store, inside `BEGIN IMMEDIATE`, not CLI-only as in `maps skill`. This makes the check atomic with the write against a concurrent revocation, and once the registry is seeded it gates direct store callers too. SEC4 Q B3 called the site choice low-stakes for implementers.
- **Empty registry (authority question):** the new route refuses with `OPERATOR_REGISTRY_REQUIRED`. This differs from `maps skill`, which is documented as fail-open. Fail-open would let a free-text actor through the supported route, which fails SEC5. The store API with no flag stays fail-open on an empty registry for backward compatibility. Reversing this is one flag at the CLI call.
- **Not retroactive:** decisions recorded before genesis keep their free-text `decided_by` and stay effective. No field records which decisions were registry-checked; it can only be inferred by comparing timestamps with the genesis `added_at`.

## Completion / handoff

- Completed: route, in-transaction enforcement, trace and concurrency tests, 6.22 send-seam proof, docs.
- Not completed: authentication of the operator (SEC5 limit); a CLI route for recording candidates (only internal APIs create them); revalidating already-issued context at execution time (L5/6.30); a reachable production path into the memory-provenance deny branch (6.22 coverage limit; the test injects a mis-assembled payload).
- Triage capture: none appended (outside the write boundary). One wrong assumption is reported to the operator: candidate and retired lessons were expected in `withheld_guidance` but are absent from projection.
- Current blocker: none. Human action required: the empty-registry decision above.
