# Continuity: picking up where we left off

Any agent can stop at any moment: a usage limit, a crash, a closed window or
the end of a day. Nobody gets advance warning (hcom can't see account usage
limits). So the team works as if each agent might be cut off at its next step.

**Rule: the files always say where things stand.** If it isn't written down,
the next agent can't use it.

## 1. Save points (everyone)

`maps save "what I did" --next "the very next step" [--blocker "..."]`

- **When:**
  - After claiming a task, once you have a plan.
  - At every milestone.
  - Before any long command or big edit.
  - At least every 20 minutes while working.
  - Before you hand off or stop.
  - Whenever `maps-watch` sends you **MAPS SAVE NOW**.
- **What:** facts the next agent can act on. Say what is done (files, commands,
  results), what is half-done, the exact next step, and any traps you hit.
  "Fixed it" is not enough; name the file and the check.
- **Where it goes:**
  - `.maps\SESSION_LOG.md` (the team journal).
  - If you hold a task, also that task's log, `.maps\tasks\TASK-n.md`. Every claim, submit,
    review and handoff is logged there automatically.
- **Side effect:** a save point renews your 30-minute lease. An agent that keeps
  saving never looks stalled.

## 2. The restart pointer (LEAD)

`.maps\CURRENT.md` is a few lines: where we are, what's blocking, and the ONE
next action. The LEAD rewrites it after every wave, after every checkpoint,
and before stopping. It's the first thing anyone reads when they return.

## 3. Coming back: `maps resume`

Run `maps resume` whenever you start, after a usage-limit reset, after a
context compaction, or when you're unsure what's happening. It shows:
- The mission and `CURRENT.md`.
- Your tasks, with the latest lines from each task log.
- Handoffs addressed to you.
- Tasks that were yours but have since been given to someone else. **Hands off
  those**: tell the LEAD anything not already in the log.
- The latest save points.

## 4. When an agent runs out of tokens

**Detection.** The chat server runs `maps watch` every minute and sends each
alert once:

| Alert | Meaning | Goes to |
|---|---|---|
| **MAPS NO REPLY** | An idle agent hasn't answered a request for 10 minutes. It has probably hit its usage limit. | bigboss + LEAD |
| **MAPS AGENT GONE** | The agent holding a task has disappeared from hcom. | LEAD + bigboss |
| **MAPS STALL** | A task's lease expired with no fresh save point. | LEAD + bigboss |
| **MAPS LEAD DOWN** | The LEAD is gone or not answering. Its backup takes over in 15 min unless it returns. | bigboss + the backup |
| **MAPS SUCCESSION** | The backup has taken over as LEAD. | bigboss, new LEAD, old LEAD |
| **MAPS NO LEAD** | The LEAD is down and nobody can take over. | bigboss |
| **MAPS SAVE NOW** | An agent's context is 80% full. | that agent |

**Recovery: a WORKER is out.**
1. The LEAD pings the worker once.
2. Once the lease has expired, the LEAD runs `maps task assign TASK-n OTHER`.
   That records MAPSL continuity, so the agent who ran out can't later review
   this task.
3. The new agent reads `.maps\tasks\TASK-n.md` and continues from the last
   save point rather than starting over.
4. If the worker said it was stopping, it should have run `maps task release`
   or a handoff. Then there's no wait.

**Recovery: the LEAD is out. This is automatic after 15 minutes**
(standing authorization from bigboss, 2026-12-06).
1. The LEAD counts as **down** when it's gone from hcom, or when it has been
   idle with a request unanswered for 10 minutes (usually a usage limit).
   The watcher then sends **MAPS LEAD DOWN** to bigboss and the backup,
   naming who will take over.
2. If the LEAD is still down **15 minutes** after that first alert, the
   backup becomes LEAD automatically. The backup is the stand-in named in
   `.maps\RESPONSIBILITY.md` if it's running and responsive. Otherwise it's a
   live teammate, preferring one on the other tool (Claude and Codex have
   separate usage limits), then a WORKER over a REVIEWER.
   - The old LEAD is set to WORKER, and the change is recorded in the session
     log and the board's events.
   - bigboss, the new LEAD and the old LEAD each get a **MAPS SUCCESSION** message.
3. The new LEAD runs `maps resume`, reads `CURRENT.md` and `MISSION.md`,
   checks stalled tasks, and carries on.
4. When the old LEAD returns, it stays WORKER (it's told so) until bigboss
   changes roles. bigboss can override at any time from the chat window.
5. If the LEAD comes back before the 15 minutes are up, nothing changes.
   If nobody can take over, bigboss gets **MAPS NO LEAD**.

Change the delay with the `MAPS_SUCCESSION_MIN` environment variable on the chat server.

**Recovery: the only reviewer is out.** Work waits in READY_FOR_REVIEW. Either
bigboss reviews (`--as bigboss` in a terminal), or a fresh agent is launched.
Never review your own work to get unstuck.

**When everyone is out.** Nothing is lost: the board, task logs, session log
and CURRENT.md are all on disk. On return, the LEAD runs `maps resume`
and re-dispatches. Expired claims are recovered as described above.

## 5. Stopping on purpose

If you know you're about to stop (end of session, a usage warning on screen,
or bigboss asks):
1. `maps save "…" --next "…"`
2. Either hand the task off (`maps handoff new --to X --task TASK-n "…"`, fill
   it in, then `send`), or run `maps task release TASK-n` so it can be picked up now.
3. LEAD: update `CURRENT.md`.
4. Tell the team via hcom, in one line.

## What does NOT carry over

Anything only in your terminal, your head or a chat message: half-written
plans, findings you didn't save, commands you ran but didn't record. Chat is
for coordination. The files are the memory.
