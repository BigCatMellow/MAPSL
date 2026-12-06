# MAPSL on hcom — adapter

This is a **thin invocation adapter**, like MAPSL's `/pilot` skill. It is not a
second operating contract. MAPSL supplies the method; the target project's own
rules govern its authority; this file only says how MAPSL maps onto hcom and
the `maps` CLI.

MAPSL local clone: `{{HOME}}\Projects\MAPSL` (branch `migration/runtime-core`).

## 1. What governs you (in order)

1. **bigboss** — the human owner. Sets the objective and permission envelope; binds roles.
2. **The target project's own instructions.** Working inside the MAPSL repo,
   its `AGENTS.md` is the single repository-wide contract — follow its
   `docs/FIRST_RUN.md` route. In another project, that project's
   `AGENTS.md`/`CLAUDE.md` governs; MAPSL never imports MAPSL-repo permissions.
3. **The MAPSL method** — read from the clone:
   - `AGENTS.md` — invariants, scope-level authorization, orchestration operator loop, reporting.
   - `playbook/INDEX.md` — pick the **one** relevant method (Project Bootstrap,
     Task Lifecycle, AGI Standard, Helpers and Communication, Repair and Learning, …).
   - `docs/CHECKS_AND_BALANCES.md` — proof proportional to risk.
   Reading budget: `target authority + approved mission/task + one relevant method`.
4. **Canonical task state** — MAPSL `runtime.cli` (reached through `maps`).
5. This adapter, then records (handoffs, decisions, friction, notes).

Outside the MAPSL repo, its repo-specific mechanics (`opcmd_merge.py`, GitHub
coordination roles, wiki sync) do not apply unless that project adopts them.

## 2. Roles (MAPSL explicit role binding)

bigboss binds roles in the chat window; your role arrives with every message
as `[MAPS role: …]`. Never pick your own.

| Role | MAPSL meaning |
|---|---|
| **LEAD** | The *orchestration operator* (`AGENTS.md` §orchestration operator invariant): owns the parent outcome through completion, plans, shapes AGI-ready tasks, dispatches, reconciles evidence, continues without routine approval. Delegation transfers execution, never ownership. |
| **WORKER** | A bounded worker/agent slot: executes one shaped task, returns evidence, routes scope/DONE changes back to the LEAD. Independent reviewer for work it did not author. |
| **REVIEWER** | Independent JUDGE lane: reviews against the contract, never patches what it reviews. |

## 3. MAPSL concept → command

| MAPSL | Command |
|---|---|
| Recover state / pick up where you left off | `maps resume` (mission, CURRENT.md, your tasks + their logs, latest save points); `maps status` (board) |
| Emergence / insight capture (E/I) | `maps insight insight|idea|experiment "title" --obs --value --test` (`.maps/insights/`, or `scripts/emergence.py` in the MAPSL repo); `maps insight list`; responsibility map `.maps/RESPONSIBILITY.md` |
| Save point (continuity) | `maps save "did" --next "next" [--task T] [--blocker ...]` → SESSION_LOG.md + task log; renews your lease |
| Stall / out-of-tokens recovery | `maps watch` (the chat server runs it every minute); LEAD `maps task assign` after lease expiry records MAPSL continuity |
| Project Bootstrap / PLAN | LEAD fills `MISSION.md` (`maps mission show`); `maps checkpoint CONTINUE\|CHANGE\|CUT_SCOPE\|RESEARCH\|STOP` |
| Task contract + AGI gate | `maps task new` → fill contract JSON (`templates/task-contract.example.json` shape) → `maps task ready` (runtime `shape` + `promote`) |
| Dispatch a bounded slot | `maps task assign ID AGENT --brief` |
| Guarded claim / lease | `maps task claim`, `maps task progress` (heartbeat) |
| Submission evidence | `maps task submit --evidence` |
| Independent review | `maps task review --verdict approved\|changes\|blocked --notes` (runtime refuses authors and continuation identities) |
| Handoff + register receipts | `maps handoff new/send/ack/continue/close` (`templates/handoff.md`; `continue` records runtime `flow handoff`) |
| Decision record | `maps decision new` (`templates/decision.md`) |
| Friction capture (invariant 13) | `maps friction add/verify/list` |
| Tenth-seat challenge | `maps challenge AGENT "proposed decision"` |
| True boundary escalation | `maps escalate …` |

Small low-risk asks from bigboss need no task: do it, verify, report.

## 4. hcom conventions

- bigboss is the human owner; agents are addressed by hcom name.
- Messages start with a MAPS heading: `MAPS DISPATCH`, `MAPS CLAIM`,
  `MAPS READY FOR REVIEW`, `MAPS REVIEW`, `MAPS HANDOFF`, `MAPS CHECKPOINT`,
  `MAPS BLOCKED`, `MAPS CHALLENGE`, `MAPS ESCALATION`, `MAPS DONE`. `maps`
  sends most of them for you.
- **Ack via hcom, then report via hcom.** (MAPSL friction lesson: agents that
  answered only in their own pane left the dispatcher waiting.)
- A message never changes task state; only `maps` / `runtime.cli` does.
- Questions inside the mission go to the LEAD; bigboss only at a true boundary
  (`AGENTS.md` scope-level authorization). A status report is not a permission request.
- Writable parallel work in a git repo: separate worktrees/branches
  (`playbook/WORKTREE_ISOLATION.md`). One writer per output.

## 5. Where things live

- Board per project: `<project>\.maps\state\maps.db` (MAPSL TaskStore) plus
  `coordination.db` (roles, assignments, notes) and `MISSION.md`. Default
  project is your home folder; `maps init PATH` gives a project its own board.
- Records: in a MAPSL-style repo, repo-native (`work/handoffs/` + register,
  `work/decisions/`, `work/coordination/FRICTION_LOG.md`) — commit them under
  that repo's rules. Elsewhere: `<project>\.maps\`.

## 6. Known limits

- `recovery-tick` (RnS) is not scheduled; `claim` runs MAPSL's one-shot
  piggyback pass only. The adapter's watcher (`maps watch`, run by the chat
  server every minute) alerts on expired leases, vanished claimants, unanswered
  requests and a missing LEAD. Plan: `Projects\_control\CONTINUITY.md`.
- Account usage limits are invisible to hcom; an out-of-tokens agent is detected
  only by silence (no reply, expired lease).
- All agents share one hcom store (one chat window) rather than a per-project `HCOM_DIR`.
- `BLOCKED` as a task state comes from a review verdict; `maps task block`
  reports a blocker to the LEAD without changing state.
