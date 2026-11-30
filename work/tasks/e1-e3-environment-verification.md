# E1–E3 environment verification

- Status: READY_FOR_REVIEW
- AGI status: AGI READY
- Owner: lobo
- Type: IMPLEMENTATION
- Risk: MEDIUM
- Parent: [E1, E2, E3, 6.13 and 6.14](../roadmaps/CAPABILITY_CHECKLIST.md), base e07e6cf.
- Goal: Reproduce spec identity, actual checkout compatibility and immutable run binding through the supported local CLI.

## Scope and authority

Niro assigned disposable checkout proofs, a task record, and small environment corrections for reproduced failures. The shipped [CI spec](../../runtime/environment/specs/maps-runtime-ci.json) declares the requirements for the [runtime test job](../../.github/workflows/migration-coverage.yml). The evidence store owns recorded observations. Changes to recovery, flow start and validation require coordination with niro. Integration, shared roadmap edits and the full suite belong to niro.

## Acceptance and reproduction

Run `python3 -m unittest discover -s tests -p test_environment_e2e_verification.py -v` from the checkout. The tests build two disposable local Git checkouts from repository inputs, verify the installer preview, reobserve Git revision and dependency bytes, and exercise drift, incompatibility and unknown availability. The CLI tests start contracted and uncontracted tasks in fresh processes against a temporary database, then compare the durable evidence and task authority. Use Python 3.12 for the CI-compatible baseline. No network access or credentials are needed.

Verify the existing environment and flow-start tests, `python3 -m runtime.smoke`, and the migration inventory. Request independent review of the exact local commit. Stop after reproducing the finish tests and reporting the evidence and proposed checklist rows.

## Readiness and finding

Fresh-agent, no-guess, scope, authority, completion, failure and continuation checks pass. The spec had unpinned Ruff and Bandit installs and an extra pip upgrade. The workflow uses pinned tools and installs the declared requirements file. The spec now matches the workflow's setup, and the reproduction checks those commands.
