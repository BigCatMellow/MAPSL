# hcom team integration (local, Windows-first)

This runs a Claude Code + Codex team on one PC with MAPSL as the method. One
desktop shortcut starts the agents, the chat server, and a browser chat
window. In that window the human owner (`bigboss`) can message everyone or
pick out individual agents.

This is an optional adapter. Under [`AGENTS.md`](../../AGENTS.md) and the
[runtime](../../runtime/README.md), hcom is transport only. Task truth stays in
MAPSL's `runtime.cli` TaskStore. The adapter only adds hcom notifications,
role binding, assignments and continuity records.

| Part | Installed to | What it is |
|---|---|---|
| [`chat/`](chat/) | `~\hcom-chat` | `launch.py` (starts missing agents + server, opens the browser), `server.py` (127.0.0.1:8765), `index.html` (collaboration workspace: chat with replies and linked references to tasks, handoffs, docs and messages; a Needs-you inbox; kanban board; activity feed; docs viewer; an inspector with task actions: message about, assign, review, turn a message into a task or insight), `maps/` (the `maps` CLI adapter and its [`PROTOCOL.md`](chat/maps/PROTOCOL.md)) |
| [`control/`](control/) | `~\Projects\_control` | Team rulebook: [`TEAM.md`](control/TEAM.md) (read on load), [`LAYOUT.md`](control/LAYOUT.md) (standard project layout), [`CONTINUITY.md`](control/CONTINUITY.md) (save points, resume, out-of-tokens plan), [`ACCOUNTABILITY.md`](control/ACCOUNTABILITY.md) (responsibility map, holding each other to it), [`LEARNING.md`](control/LEARNING.md) (triage, emergence, insights), `agents/` (role briefs + tool notes), `project-template/` (used by `maps project new`) |
| [`bin/`](bin/) | `~\.local\bin` | `maps` shims for cmd/PowerShell and Git Bash |
| [`global/`](global/) | `~\.claude\CLAUDE.md`, `~\.codex\AGENTS.md` | Load-time pointers. When an agent was started by hcom, they send it to `TEAM.md` |

The installer also creates the **hcom Chat** desktop shortcut and sets the hcom
config (`name_export=MAPS_AGENT`, plus startup notes that point at `TEAM.md`).

## Install or update

Prerequisites: hcom, Claude Code and/or Codex, Python 3.12+, and this
clone's runtime set up per [FIRST_RUN](../../docs/FIRST_RUN.md) (`.venv` with
`runtime/requirements.txt`). The adapter looks for the clone at
`~\Projects\MAPSL`; set `MAPSL_ROOT` if yours is elsewhere.

```text
python integrations/hcom/install.py            # preview: lists CREATE / DIFFERS / same
python integrations/hcom/install.py --apply    # install, or update unchanged files
python integrations/hcom/install.py --apply --force   # also replace local edits (keeps .bak)
```

`{{HOME}}` in the shipped files is replaced with your home folder. When the
preview shows only `same`, the installed setup matches this folder exactly.

## Use

Double-click **hcom Chat**. Agents read `TEAM.md`, their tool notes and their
role brief, then run `maps resume`. Pick a project, or click **New project**.
**Set mission** hands the objective to the LEAD. Everything else is in
[`TEAM.md`](control/TEAM.md) and `maps help`.

## Known limits

- hcom can't see account usage limits. An agent that runs out of tokens is only
  detected by going silent: no reply for 10 minutes, or an expired 30-minute lease. See
  [`CONTINUITY.md`](control/CONTINUITY.md).
- MAPSL claim recovery doesn't record continuity on its own. The adapter's
  `maps task assign` on a stalled task runs `flow handoff` first, so an
  earlier worker can't later review the task.
- All agents share one hcom store (one chat window), not one per project `HCOM_DIR`.
