# E5 recovery compatibility

- Status: READY_FOR_REVIEW
- AGI status: AGI READY
- Type: IMPLEMENTATION
- Owner: lobo
- Risk: HIGH
- Goal: Compare the selected local resume checkout with immutable run-bound evidence before recovery dispatch.
- Parent roadmap: [E5 and shared E2/E3 evidence](../roadmaps/CAPABILITY_CHECKLIST.md), base 6891a5b.
- Related records: [Framework integrations](framework-operating-workflow.md#remaining-framework-integrations), [recovery policy](../../runtime/recovery/README.md).
- Autonomous continuation: YES

## Inputs, authority and boundary

The run evidence store supplies the recorded spec and fingerprint. The stopped session supplies its target directory. Niro assigned recovery runtime, focused tests, this record and any necessary environment decoding. Niro also approved the hcom adapter and its tests so dispatch can pass the checked directory explicitly. Niro subsequently authorized the CLI checkout help string and the migration rows for E5 changes. Shared harness protocols, validation implementation, other integration records, publication and merges are outside this assignment.

## Acceptance and verification

- A compatible selected checkout reaches resume. An incompatible, drifted or unverifiable contracted target produces a distinguishable hold with zero resume calls and preserves the attempt counter.
- Legacy uncontracted recovery, canonical enforcement and the separately enabled quick-validation gate retain their behavior.
- Exercise the production tick with the local evidence store and test transport, then run unittest discovery, runtime smoke and the migration inventory check. Submit the exact local commit for independent review and send the reproduced results and checklist text to niro.

## Conditional execution and handoff

Use the isolated work/e5-recovery worktree. Park an unverifiable contracted incident until its next due probe. Use the documented recovery command, fixtures and checks for independent reproduction. Resolve implementation defects locally and rerun verification. Escalate any additional write boundary to the integration owner. Stop after review and handoff or a concrete authority/dependency blocker.

## AGI readiness

Fresh-agent, no-guess, scope, authority, completion, failure and continuation checks pass against the assigned finish test and the boundaries above.


## Reproduction and integration

Run `python3 -m unittest discover -s tests -p test_recovery_production_trigger.py` for the production fixture. It creates two Git checkouts, records the original run through flow start, schedules a stopped session against the reconstructed checkout, and captures the exact resume arguments. The same test covers direct and canonical dispatch, unknown target metadata, corrupted evidence and drift caused by the quick tier. Run `python3 -m unittest discover -s tests` and `python3 -m runtime.smoke` for the broader checks. The integration owner receives the exact-commit review on mapsl-e5. The first independent review found that a claim could reschedule a due contracted incident before an operator supplied its checkout. A regression now exercises those two successive calls without editing the schedule. Two more regressions isolate checker exceptions before and after quick validation.
