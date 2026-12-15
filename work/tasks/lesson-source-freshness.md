# Task — production lesson source freshness

- Status: READY_FOR_REVIEW
- AGI status: AGI READY
- Owner: MAPSL operator with isolated implementation worker
- Source of truth: canonical SQLite outcome, lesson and decision records
- Authority: The user's latest instruction authorizes the production work identified by the local LEARN comparison, including concurrent correction and read-cost verification.
- Parent: [L5 / 6.30](../roadmaps/CAPABILITY_CHECKLIST.md#learning-and-evaluation)

## Scope and acceptance

Recheck canonical outcome provenance and corrections inside promotion's write transaction and context admission's read snapshot. Preserve valid lessons, legacy non-outcome guidance, explicit promotion and retirement decisions, and task authority. Missing or invalid outcome evidence fails closed. Bound source lookup and decision read counts across lesson and outcome history. Exercise concurrent corrections through separate SQLite connections. Provider calls, operator authentication changes and cutover are outside this implementation task.

## Verification and review

Run targeted lifecycle and context tests, deterministic concurrency and backlog regressions, and the frozen fixture cases. Independent review is required before draft integration. Stop on an unresolved authority change or canonical consistency failure.

## Implementation evidence

Promotion checks exact canonical evidence under its existing BEGIN IMMEDIATE transaction. Context admission reads active lesson decisions and source facts in one SQLite snapshot. The lifecycle listing continues to expose promoted records even when corrected source evidence withholds their guidance. The source adapter reuses the existing candidate builder's task, revision, timestamp, optional run and correction validation.

Ten regression tests cover both writer orderings, a correction between context decision reads and source reads, missing or mismatched references, historical active records, nullable run links, retained operator observations and old-database index installation. The context projection uses three SELECT statements for both one lesson and 101 lessons with distinct outcomes. Supersession lookup uses the new index. The test measures round trips and index selection. Row volume and elapsed time still scale with eligible lessons.

The frozen development and held-out fixtures pass 8/8 and 16/16 through the production path. The production-only fixture runner scores the actual entry points and exits unsuccessfully when a decision differs from the frozen label. A regression disables the canonical source guard and proves that the runner reports the resulting failures. Historical comparisons remain tied to their frozen code revision.

A combined test run exposed setup crossing a clock second before promotion. The fixture now takes its promotion timestamp after candidate creation. Concurrent transaction tests use synchronization events to fix operation order.

A context snapshot can precede a concurrent correction. That snapshot stays internally consistent, and a subsequent projection sees the committed correction. Revalidating already-issued context at later execution is a separate runtime boundary. Operator identity authentication remains under SEC5.

Owner verification ran 1,531 tests with five skips and zero failures after the replay safeguard, plus the LangGraph disposable smoke. Independent review and exact-head CI are required before draft completion.
