# Operator and Developer Tools

This page routes to useful current tooling. It is not a replacement for the
tool's `--help`, repository instructions, or the owning playbook.

Back to [Home](Home.md).

## First run and fresh clone

For repository work, begin with
[`docs/FIRST_RUN.md`](../../docs/FIRST_RUN.md):
read `AGENTS.md`, recover the approved roadmap/task, then select one relevant
method from the playbook index.

For a new runtime installation, use the preview-first route in
[`docs/FRESH_INSTALL.md`](../../docs/FRESH_INSTALL.md):

```bash
bash scripts/install_maps.sh
bash scripts/install_maps.sh --apply --run-smoke
```

The preview performs no writes. The installer creates project-local `.venv/`,
`.maps/state/`, and `.hcom/` state. hcom installation is optional and separate.
The smoke test uses a temporary directory and does not send messages or control
real provider sessions.

Windows currently uses the manual control-plane setup route rather than the
Bash installer.

## Portable use in another project

The [portable deployment guide](../../docs/FRESH_INSTALL.md#external-git-project-portable-markdown-convention-candidate)
explains the separate Markdown-only setup. The
[preflight](../../scripts/portable_target_preflight.py) inspects distinct
existing Git roots; [initializer](../../scripts/portable_target_init.py)
previews by default and creates only missing project-local files on explicit
apply. It does not install runtime state, hooks, CI or provider sessions and
does not transfer MAPSL authority. Apply currently requires Linux/macOS;
the runtime itself has a manual Windows setup route. Disposable target proof
is not an authorized external-project pilot.

Stack-specific onboarding packs, cross-project review/CI portability and
fleet management are conditional extensions (D4–D6). A sibling-clone design
(D2b) does not establish arbitrary cross-repository control. The
[portability checklist](../../work/roadmaps/CAPABILITY_CHECKLIST.md#usability-and-portability)
owns the trigger and finish proof for each.

## CLI discovery

The current top-level runtime CLI is:

```bash
python -m runtime.cli --help
```

Its important surface groups include task creation/shaping/claim/submission,
trace and status, context planning, runs and session binding, recovery, flow,
review, outcomes, operators, Skills, lessons, and frozen regression cases.

Use the subcommand's live `--help` before executing a state-changing or
enforcement path. The Wiki explains intent and boundaries; the CLI defines the
current accepted arguments.

## Local test runner

CI's authoritative test is still the normal full unit-test discovery. For
local work, use:

```bash
python scripts/run_tests_sharded.py
```

The sharded runner executes each top-level test module in its own subprocess,
streams progress and heartbeats, imposes a per-module timeout, and returns a
non-zero exit if any module fails, errors, or times out. This prevents long
silent foreground runs from being mistaken for a hung process.

Useful options include repeated `-k` module filters, `--timeout-per-module`,
`--heartbeat`, and opt-in `--jobs`. Parallel jobs are not the default because
some tests touch shared fixtures. The runner is a local aid; CI `test` remains
the gate.

## Coordination housekeeping

[`scripts/coordination_housekeeping.py`](../../scripts/coordination_housekeeping.py)
handles two narrow, mechanical GitHub backlog problems:

- promote a draft only when current-head handoff evidence exists and CI is
  green; and
- retarget a stacked PR whose base branch was squash-merged, but only when the
  prior branch history identifies one unambiguous new base.

It never merges, approves, closes, or edits PR content. Normal invocation is a
dry run; `--apply` performs only those bounded changes. The tool is in the candidate; do not assume a scheduled successor workflow
is active. Inspect live GitHub state.

## Stale-worktree reporting

The same script can inspect local worktrees:

```bash
python scripts/coordination_housekeeping.py --stale-worktrees
python scripts/coordination_housekeeping.py --stale-worktrees --stale-days 14
```

Report mode labels missing-directory registrations and live worktrees whose
last commit is older than the threshold. `--apply` runs `git worktree prune`
for missing-directory registrations only. It never removes a live worktree
directory or deletes a branch.

Writable dispatched work must still follow
[`playbook/WORKTREE_ISOLATION.md`](../../playbook/WORKTREE_ISOLATION.md).

## Spiderweb information-integrity checks

[Spiderweb and Information Architecture](Spiderweb-and-Information-Architecture.md)
explains the method and why meaningful connections matter. The scanner finds
structural risks; a semantic reconciliation pass determines whether any
evidence-backed correction is needed. It does not own task truth.

Run the current checker through
[`scripts/check_spiderweb.py`](../../scripts/check_spiderweb.py).
By default it excludes:

- `.git`, `.venv`, `.maps`, `.hcom`, caches, and `node_modules`;
- historical/archive and imported context roots; and
- `.claude/worktrees/`, because local worktree copies would create duplicate
  records and false broken-link findings.

Worktrees can be included deliberately with `--include-worktrees`. Spiderweb
findings remain advisory evidence until current sources confirm a real defect
and a separately authorized repair path handles it.

## Wiki maintenance

The canonical wiki source is [docs/wiki](../../docs/wiki). The
[projection tool](../../tools/project_wiki_links.py) validates relative
targets and pins repository links to the published revision. The
[publication workflow](../../.github/workflows/sync-wiki.yml) requires
successor main and MAPS_WIKI_PUBLISH=ON, which has been on since the
2026-12-15 cutover. Before cutover the owner separately authorized
[labeled development-preview publication](../../migration/PLAN.md#wiki-publication-before-cutover-owner-decision-2026-12-03)
before runtime cutover. No runtime merge or automation activation is necessary.

For a separately authorized development preview, use the
[dedicated publisher branch](https://github.com/BigCatMellow/MAPSL/tree/docs/wiki-publish).
Update its workflow's pinned documentation revision only after checking scope,
content and applicable review. The publisher validates navigation and links,
projects the pages, preserves unrelated wiki files and verifies remote Git
HEAD. It does not merge the source branch or activate the runtime. An
authenticated local Git projection remains a fallback; use the same source,
preserve existing pages and never force-push.

## Merge gate

Use the [repository contract](../../AGENTS.md) and the
[successor authorization record](../../work/coordination/standing-merge-authorization.md)
to determine whether a merge is authorized. See [Review, Authority and Merge Safety](Review,-Authority-and-Merge-Safety.md).

## Useful source routes

| Need | Source |
| --- | --- |
| Select a method | [`playbook/INDEX.md`](../../playbook/INDEX.md) |
| Runtime responsibility/setup | [`playbook/CONTROL_PLANE.md`](../../playbook/CONTROL_PLANE.md) |
| Find a durable work record | [`work/README.md`](../../work/README.md) |
| Capability/roadmap question | [`work/roadmaps/README.md`](../../work/roadmaps/README.md) |
| Live role-bound PR coordination | [`work/coordination/README.md`](../../work/coordination/README.md), then GitHub |
| Cross-session continuation | [`state/CURRENT.md`](../../state/CURRENT.md), linked handoff, then GitHub |

Do not browse large directories when one of these routes already names the
authoritative owner.
