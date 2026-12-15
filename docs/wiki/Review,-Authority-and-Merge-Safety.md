# Review, Authority and Merge Safety

MAPS_L keeps three questions separate:

1. Is the work correct and sufficiently evidenced?
2. Is the reviewer independent of the implementer?
3. Who is authorized to merge or cross an external/destructive boundary?

A passing review does not create permission, and permission does not remove the
need for verification.

Back to [Home](Home.md).

## Proportional review

| Risk | Minimum evidence |
| --- | --- |
| Low | accountable owner verifies the observable result |
| Medium | relevant tests/reproduction plus independent review |
| High | explicit criteria, reproduced evidence, independent review, and an operator-visible completion/release summary |

Review verdicts are `APPROVED`, `CHANGES_REQUESTED`, or `BLOCKED`. They return to
the orchestration operator for reconciliation and continuation. Review is a
quality gate, not a routine request for new human permission.

## Independence

The submission author cannot approve the same work. A replacement identity that
inherited the author's work through a continuity link is also ineligible. The
runtime checks the connected continuity component when review is claimed and
again at approval.

Separate session names alone do not prove independence. A reviewer should
receive the task contract, exact output/revision, acceptance criteria, evidence,
and only the necessary reference material—not the author's entire reasoning
history.

## Tenth Seat Review

Ordinary independent review checks correctness. The
[Tenth Seat method](../../playbook/TENTH_SEAT_REVIEW.md) additionally asks a
separate agent to articulate the strongest credible opposing case when either
of two narrow triggers applies: a zero-finding review that flips a durable
status claim to settled, or a substantively clean trajectory check after two
passes that each found a real issue. Record the minority report whether or not
it changes the decision. It is not a veto, a requirement to disagree, or a
routine review stage.

The source protocol is a modern constructed method inspired by historical
ideas, not a verified industry standard or authentic historical procedure.

For ordinary consequential uncertainty, a bounded independent challenger may
suffice; formal Tenth Seat applies only at its two triggers. Its report states
the weakest assumption, strongest alternative, evidence for/against, cost if
wrong and reopening indicators. GREEN: tested alternative does not change
conclusion; YELLOW: proceed with uncertainty/reopening indicators; ORANGE:
defer or narrow status flip pending proof; RED: reopen the claim. The report
is evidence, not veto or permission. Example: zero-finding review claims
production DONE but perhaps only a fixture calls the guard; inspect actual
call paths. Exclude material coauthors (including helpers), and preserve
independent access to context/evidence.

## Preserve claims and verdicts separately

For higher-risk work, retain the original implementer claim when independent
verification disagrees. Record REJECTED or CHANGES_REQUESTED and its evidence
separately; attach the correction and subsequent review to the appropriate
revision. Never rewrite the original claim to manufacture agreement. See
[Execution Integrity §6](../../playbook/EXECUTION_INTEGRITY.md#6-claim-versus-verification).
A low-risk task may use one whole-task verdict when sufficient.

## Revision-bound evidence and revalidation

Review evidence is bound to the code state the reviewer inspected. If a PR is
rebased or merged onto newer `main`, the evidence normally must be refreshed.

The verifier resolves the reviewed code commit by skipping trailing
review-evidence-only commits. A prior review can carry across a mechanical
rebase when its recorded full commit ID identifies the same complete tree.
This also covers rebases that changed parentage. Any substantive change
needs fresh review. The intended standing merge gate separately requires authenticated
GitHub approval on the live PR head. Main protection was installed and
refusal-tested at the 2026-12-15 bootstrap; see
[checks and balances](../../docs/CHECKS_AND_BALANCES.md#successor-merge-controls).

See [the verifier](../../scripts/check_review_evidence.py) and
[the review method](../../playbook/MODEL_CAPABILITY_ROUTING.md).

## Authorized operators

MAPS_L has an append-only authorized-operator registry in the canonical task
database.

- `maps init --operator ID --operator-decision-ref REF` creates the genesis
  operator using the special `GENESIS` authorizer.
- `maps operator add ID --by AUTHORIZED_ID --decision-ref REF` appends another
  operator.
- `maps operator revoke ID --by AUTHORIZED_ID --decision-ref REF` appends a
  revocation.
- `maps operator list` shows the composed current state and history fields.

After genesis, new additions and revocations must be made by a currently
authorized operator. The last authorized operator cannot be revoked. A revoked
identifier cannot be re-added in the current slice; rotation and external
identity/signing are not implemented.

### Important current limitation

An empty registry leaves the Skill lifecycle actor gate disabled. This is an
opt-in-by-data compatibility design: before genesis, `maps skill` transitions
retain the earlier behavior. Once seeded, all Skill transition verbs—approve,
activate, retire, and supersede—require an authorized `--actor`.

Operational-lesson decisions use the same registry differently:
`maps lesson promote|retire` refuses with `OPERATOR_REGISTRY_REQUIRED` until
genesis, then requires an authorized `--actor`. The check runs inside the
decision transaction, so a concurrent revocation either commits first and
refuses the decision or waits for it. Once seeded, direct store callers are
gated too. Decisions recorded before genesis stay effective; they are not
revalidated.

The registry checks the supplied operator ID against local state. It does not
authenticate the OS user, provider session, cryptographic identity, or external
identity provider: anyone able to run the CLI can claim a registered ID, and
anyone able to write the SQLite file can bypass it. It also does not
automatically gate every other operator-shaped action in the runtime.

## Repository merge authority

The [repository contract](../../AGENTS.md)
owns the merge route. Check the [successor authorization record](../../work/coordination/standing-merge-authorization.md)
and [current review guidance](../../docs/CHECKS_AND_BALANCES.md) before considering a merge.
A source-repository authorization or hcom message cannot authorize successor cutover.
The owner decides cutover separately.

## Branch protection and review evidence

Repository `main` is intended to use pull requests, current CI, and committed
review evidence. The connected GitHub identity may be shared by several agents,
so GitHub account identity alone cannot prove reviewer independence. The
committed evidence binds a named independent reviewer and exact reviewed head;
the operating process must still ensure the reviewer is genuinely separate.

### Risk-specific review lenses

Use the risks of the actual change to choose functional, security,
data-loss, privacy, release or visual verification questions. A single
independent reviewer may cover several lenses; another reviewer must earn
its cost. Review the actual user-visible acquisition/install/run path when
release artifacts can differ from the source. Historical evidence for these
principles is routed in [Design History and Recovered Ideas](Design-History-and-Recovered-Ideas.md).

## Risk and change control

The [Risk and Change](../../playbook/RISK_AND_CHANGE.md) method identifies
risk class, severity, owner, mitigation, evidence and rollback before
consequential work. The [risk register](../../templates/risk-register.md)
records material risks; release-path evidence and independent review scale
with risk. Readiness or review does not substitute for the operator's actual
permission to perform destructive, external or paid work.

Credential brokering (SEC6 / 6.25) is an evidence-gated experiment, not a
current credential service. A concrete exposure or scoping problem would
justify a separately approved trial of narrow lifetime, revocation and
sanitized evidence. See the [safety checklist](../../work/roadmaps/CAPABILITY_CHECKLIST.md#safety-and-evidence).

## Agentic security

The [threat model](../../work/security/AGENTIC_THREAT_MODEL.md) identifies
instruction hijacking, identity confusion, excessive privilege, stale
authority, poisoned context/Skills and unsafe automation. Canonical task
policy and operator approval outrank text from any tool, file or agent.
The [runtime controls guide](Runtime-Architecture-and-Controls.md) distinguishes
enforced boundaries from planned or opt-in controls; this is not a security
certification.

## HOLD, STOP, and operator acknowledgement

These mechanisms solve different problems:

- The GitHub merge workflow requires the repository hold variable to be explicitly OFF. The operating contract describes emergency cancellation of running jobs.
- A release-check `BLOCKED` composite blocks an `APPROVED` review unless the
  latest check records a non-empty `operator_ack_ref`.
- The mechanical gate checks reference presence, not authenticated identity
  or the validity of a referenced decision. Reopen the actual authorized
  scoped acknowledgement. A string alone is not permission or a general
  `--force` escape hatch.

Sources:
[`AGENTS.md`](../../AGENTS.md),
[`docs/CHECKS_AND_BALANCES.md`](../../docs/CHECKS_AND_BALANCES.md),
and
[`playbook/EXECUTION_INTEGRITY.md`](../../playbook/EXECUTION_INTEGRITY.md).
