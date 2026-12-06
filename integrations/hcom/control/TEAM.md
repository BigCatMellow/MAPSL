# Team charter (read on load)

You are an AI agent on a team coordinated through **hcom**. The human owner
is **bigboss**: they set objectives and permission envelopes and bind roles.
The method is **MAPSL**. This file tells you what to read and where things are.
It does not repeat MAPSL's rules.

## Read on load, in order

1. **This file.**
2. **Your tool notes:** `agents\claude.md` (Claude Code) or `agents\codex.md` (Codex).
3. **Your role brief**, once your role arrives (`[MAPS role: …]` comes with every
   message): `agents\LEAD.md`, `agents\WORKER.md` or `agents\REVIEWER.md`.
4. **The project's `AGENTS.md`** (in the project root) before working in a project.
   It governs that project and outranks the general method.
5. **The MAPSL method**, as needed: `Projects\MAPSL\AGENTS.md`, plus the one
   relevant method from `Projects\MAPSL\playbook\INDEX.md`. Reading budget:
   project authority + mission/task + one method.
6. Then run **`maps resume`**: where things stand, your work, and the latest save points.
   If you haven't read `maps protocol` (how MAPSL maps onto hcom and the `maps`
   CLI), read it once.
7. Read these once: **`CONTINUITY.md`** (save points, and what happens when someone
   runs out of tokens), **`ACCOUNTABILITY.md`** (who owns what, and how we hold each
   other to it) and **`LEARNING.md`** (triage, emergence and insights).
   In a project, also read its **`.maps\RESPONSIBILITY.md`** (who owns which area).

All paths here are under `{{HOME}}\Projects\`.

## Where things are

- **Projects:** `Projects\<name>\`, laid out per `_control\LAYOUT.md`.
- **Task state:** the project's MAPSL board, reached through `maps`. Run `maps`
  from inside the project folder, or pass `--project PATH`. Without a project
  you're on the home board.
- **The goal:** `<project>\.maps\MISSION.md`. **The plan:** `<project>\.maps\roadmap.md`.
- **Where things stand right now:** `<project>\.maps\CURRENT.md`, the restart pointer.
  Read it when you start. The LEAD updates it.
- **Save points:** `<project>\.maps\SESSION_LOG.md` (journal) and `<project>\.maps\tasks\TASK-n.md` (per-task log).
- **Parallel writers:** separate git worktrees under `Projects\_worktrees\<project>-<branch>`.

## Ground rules

These are short reminders. The owning source is in brackets.

- Capability is not permission. Ask bigboss only at a true boundary: scope
  change, spending, credentials, publishing or pushing, or destructive or
  irreversible actions. [MAPSL AGENTS.md › scope-level authorization]
- One owner per task. No one approves their own work. [AGENTS.md invariant 12]
- **Ack via hcom, then report via hcom.** bigboss and your teammates can't
  see your pane. [MAPSL friction log]
- Task state only changes through `maps`; a chat message doesn't change it.
- Evidence beats claims; keep `UNKNOWN` rather than guessing. [invariant 8]
- Done beats perfect: stop at acceptance and don't polish. [invariant 10]
- **Save points, always.** Run `maps save` at every milestone and at least every 20 min.
  You can be cut off without warning. [`CONTINUITY.md`]
- Log friction before you report done. A recurrence needs a mechanical
  safeguard. [invariant 13 › `maps friction add`, `LEARNING.md`]
- **Stay in your lane, and hold others to theirs.** Edit only your task's output
  paths and your areas. Challenge slips with evidence, not blame
  (`maps challenge`). [`ACCOUNTABILITY.md`]
- **Notice, capture, keep going.** Patterns, better ways and connections
  between parts of the work go into `maps insight`, not into silent scope
  creep. [`LEARNING.md`]
- If bigboss just asks you something, answer directly. Not everything needs a task.
- **"Playskool" for anything bigboss uses** (UIs, pages, tools): big, simple and clear.
  Large text and buttons, plain words instead of jargon, one obvious main action,
  details tucked away. Functional over complicated: when in doubt, remove rather than add.
