# Spiderweb and Information Architecture

**A project should remember not only what happened, but how its important
parts relate.** MAPSL preserves meaningful relationships between durable
records so a fresh agent can recover the surrounding meaning without having
the original conversation.

Back to [Home](Home.md) · [Methods and Protocols](Methods-and-Protocols.md)

This is an explanation of the candidate's existing methods, not a new
operating contract or a claim of completed successor runtime acceptance.

## The problem

Over many sessions, an idea can become a task, a task can produce a change,
a review can expose a defect, and a later decision can supersede an old
assumption. If these records exist but are disconnected, an agent may repeat
research, reopen settled work, miss a dependency or treat obsolete guidance
as current. Storing everything is not the same as retaining usable knowledge.

## The Spiderweb principle

```text
Approved objective
  └─ Roadmap / capability
       └─ Task ── implements ── Decision
            ├─ supported by ── Research / experiment
            ├─ produces ── Implementation / PR
            ├─ evaluated by ── Review / evidence
            └─ leads to ── Handoff / next action
                       └─ Repair / regression case (when needed)
```

This is an illustrative relationship map, not a mandatory graph shape.
Useful relationships have a reason, supported by evidence. A direct relative
Markdown link is usually enough. Reverse links can be derived mechanically.
The canonical records remain where they belong; no second graph database,
duplicate backlog or extra authority layer is needed.

## How Spiderweb works

The [Spiderweb Audit](../../playbook/SPIDERWEB_AUDIT.md) combines two passes.

1. **Deterministic scan:** inspect Markdown links, stable IDs and structured
   status cues for objective defects and relationship candidates.
2. **Semantic reconciliation:** a fresh agent checks actual evidence and
   classifies findings before proposing the smallest useful correction.

| Scanner finding | What it suggests |
| --- | --- |
| BROKEN_LINK / DUPLICATE_STABLE_ID | Objective structural defect |
| ORPHAN_CANDIDATE / THIN_CONNECTION | No or weak active linkage |
| HISTORICAL_ONLY | Links point only toward historical material |
| UNRECONCILED_CAPTURE | An idea lacks a later disposition |
| SUPERSEDED_WITHOUT_LINK | Replacement or context is missing |
| OVERDUE_PENDING_EXPERIMENT | Pending experiment exceeds its recorded date |

Advisory findings are questions, not conclusions. The semantic pass may
classify a finding as CONNECTED, MISSING_LINK, STALE_DISPOSITION, SUPERSEDED,
INTENTIONALLY_STANDALONE or UNKNOWN. Confirm current code, decisions and
review evidence before editing. An orphan can be deliberate; a dense graph
can still be misleading.

## Example: preventing a lost idea

Suppose an experiment shows that a recovery strategy fails. A later task
replaces that strategy and passes a regression test, but the experiment note
still says the issue is open. Spiderweb can surface the disconnected or
unreconciled record. A reconciliation pass verifies the implementation and
review, links the experiment to its replacement and records the current
disposition. The original negative result is preserved.

A future agent can now recover both why the old idea failed and what solved
it, rather than repeating the experiment or reopening the completed task.
The example is illustrative; it is not a reported project incident.

## Three complementary mechanisms

| Mechanism | Question it answers | Canonical owner |
| --- | --- | --- |
| Spiderweb | Can a fresh agent recover surrounding meaning and relationships? | [Spiderweb Audit](../../playbook/SPIDERWEB_AUDIT.md) |
| Information Lifecycle | Is this record active, superseded or archived, and what should still be retained? | [Information Lifecycle](../../playbook/INFORMATION_LIFECYCLE.md) |
| Digital Fungus | How expensive and reliable are the routes through the information corpus? | [Routing maintenance](../../playbook/INFORMATION_LIFECYCLE.md#information-routing-maintenance-pass) and [analyzer](../../tools/digital_fungus.py) |

Digital Fungus is a read-only route-cost analyzer. It reports graph and
navigation signals and estimates reading cost using a rough token proxy.
It does not establish relevance or authority. Use the information-routing
maintenance pass when real navigation friction warrants it, not as a routine
cleanup ritual.

Information Classes is a separate concern: [Information Classes](../../playbook/INFORMATION_CLASSES.md)
distinguishes authority, task context, factual knowledge, guidance, tools and
other information types. Connection does not make a source trustworthy.

## When to use it

Use a bounded Spiderweb pass at a meaningful trajectory check, before a major
handoff, after migration/reconciliation, or when an important decision or
finding appears to have disappeared. It is not a continuously running daemon.

From the repository root:

```bash
python scripts/check_spiderweb.py
```

```bash
python scripts/check_spiderweb.py --json
```

```bash
python3 tools/digital_fungus.py --root .
```

The Spiderweb scanner is advisory by default. Its optional fail-on-broken
mode covers objective structural findings, not every advisory candidate.
See [tool details](Operator-and-Developer-Tools.md#spiderweb-information-integrity-checks)
and the [scanner source](../../scripts/check_spiderweb.py).

## How it connects to other methods

- AGI Standard checks whether a fresh agent can use an artifact safely.
- Spiderweb checks whether that agent can recover surrounding meaning.
- Review checks whether the implementation or claim is correct.
- Tenth Seat Review challenges consequential consensus with a credible
  countercase when its trigger is met.
- Trajectory Check asks whether work is still pointing toward the parent DONE.
- Emergence proposes new insights; Repair and Learning handles failure and
  recurrence. Neither automatically promotes a finding to authority.

See [Methods and Protocols](Methods-and-Protocols.md) for the owning routes.

## What success looks like

Give a fresh agent an artifact without chat history. Can it explain what
caused the artifact, what it affects, its current disposition, supporting
evidence, what happened next and when it should be revisited? Repeat from
another artifact type. Compare missed items, unnecessary searches, ghost
gaps, historical files opened and unsupported relationships invented.

The purpose is **recoverable meaning**, not link count. Do not connect
everything to everything, fabricate links, or reopen work for graph density.

## Beyond link integrity: system adherence

The historical bounded system-adherence audit asked whether a mechanism
was complete, connected and actually used. That is distinct from Spiderweb's
relationship check. Retain the audit shape when a large integration or
migration makes the difference material; do not install a permanent
process-policing role. Findings route to existing owners and verification.
See [Design History and Recovered Ideas](Design-History-and-Recovered-Ideas.md).
