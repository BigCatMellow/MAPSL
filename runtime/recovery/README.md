# RnS Recovery

Rise & Shine (RnS) recovers **known sessions for already-active work**.

It does not allocate work.

```text
ACTIVE MAPS task + existing claim
        │
        ├─ explicit worker → hcom session binding
        │
        ▼
known session stops / scheduled resume becomes due
        │
        ▼
RnS verifies task is still ACTIVE and claim still matches
        │
        ├─ mismatch / terminal session → suppress
        ├─ session already live → resolve
        └─ stopped + due → hcom resume (headless) → bounded backoff
```

## Durable state

Default:

```text
.maps/state/recovery.json
```

It records incidents, retry timing, prior liveness observations, and terminal
session suppression. It is recovery state, not task authority.

## Silent-stop rule

RnS does not treat every missing/stopped hcom row as something to resurrect.
A silent-stop incident opens only when:

1. the MAPS task is currently `ACTIVE`;
2. the task has an existing claimant;
3. an explicit worker→session binding exists;
4. that session was previously observed live; and
5. it is now observed not-live.

First observation of an already-dead session does not create an incident.

## Liveness

Live hcom statuses are `active`, `listening`, `waiting`, and `blocked`.
When hcom supplies `process_bound`, it wins: a stale displayed status with no
process is not live. Otherwise RnS falls back to a bounded status-age heuristic.

## Retry

Default retry delays:

```text
5m → 15m → 30m → 60m → 120m → fail
```

This prevents resume spam. A successful resume command moves the incident to
`probing`; a later live observation resolves it.

## Environment compatibility before resume

For a task with an environment contract, invoke `maps recovery-tick
--repo-root PATH` with the local checkout selected for recovery. The stopped
session must have an explicit current hcom link to the run and report that
same directory. An events-only stopped record may lack the directory.
A tick without a checkout, including the pass triggered by `maps claim`, returns
`resume_deferred_no_checkout` for a due contracted incident. It leaves the
incident and its due time intact so an explicit tick can resume it immediately.

Recovery verifies the run owner, recorded spec and fingerprint identities.
It probes the selected checkout with the recorded spec and compares the result
to the recorded fingerprint, including the exact Git revision and declared
dependency hashes. A different checkout can pass if it reproduces the run.
The quick tier runs only after a passing comparison. Recovery checks again
after validation before dispatch because a command can change the checkout.

| Comparison | Recovery action |
| --- | --- |
| `COMPATIBLE`, `COMPATIBLE_WITH_WARNINGS` | Continue through the existing validation and canonical gates. Both direct and harness dispatch pass the inspected directory to hcom. |
| `INCOMPATIBLE`, `DRIFTED`, `UNKNOWN` | Return `resume_blocked_environment`, persist the comparison and reasons on the incident, and park it in `blocked_environment` until the next probe interval. Environment holds have no consecutive-block limit and preserve the transient attempt count. |

Unknown includes missing contracted evidence, conflicting reference fingerprints,
unavailable target facts and a mismatched or absent session directory. Repair
the reported condition and run the tick after the incident becomes due again.
The returned action and the incident's `recovery_compatibility` field carry the
decision. Uncontracted tasks use the existing resume path without consulting run
environment evidence or emitting a compatibility report. Recovery never writes
a replacement environment observation into the run's evidence store.

## Terminal sessions

These are explicitly suppressible:

```text
session_superseded
disposable_session_ended
```

RnS never resurrects them.

## Authority boundary

RnS may read task state. It must not call task mutations such as:

```text
claim_task
promote_ready
update_contract
submit_task
record_review
```

If the task is gone, no longer ACTIVE, or its claimant changed, recovery is
suppressed. RnS does not repair that by stealing or rewriting the claim.

## WezTerm

No terminal multiplexer is required. The active path resumes through the hcom
adapter with headless mode; presentation can be added separately by an operator.
