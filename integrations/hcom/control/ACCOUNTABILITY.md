# Accountability: who owns what, and keeping each other to it

MAPSL's rule: **one accountable owner per task, and delegation hands off
execution, never ownership**. The owning sources are
`MAPSL\playbook\TASK_LIFECYCLE.md` › Ownership rules and
`MAPSL\playbook\HELPERS_AND_COMMUNICATION.md`. This file covers how the team
writes ownership down and enforces it.

## 1. The responsibility map (the LEAD writes it)

Every project has `.maps\RESPONSIBILITY.md`. The LEAD fills it in at
bootstrap and updates it whenever roles or ownership change. It answers four
questions so that nobody has to guess:

| Section | Answers |
|---|---|
| **Roles** | Who is LEAD, WORKER or REVIEWER, and who stands in when that agent is out (ideally an agent on the other tool). **The LEAD's stand-in takes over automatically after 15 minutes down** (`CONTINUITY.md`). |
| **Ownership areas** | Each area (folder, component, document, external surface) has one owner, one backup and one reviewer. One owner per output path. |
| **Standing duties** | Recurring jobs and who does them: CURRENT.md, integration and merges, friction triage, the emergence pass, the stall watch, release notes. |
| **Working agreements** | Team-specific promises, such as "no edits outside your task's output paths", "ack within 2 minutes", "every PR has a named reviewer". |

The map records intent. **Commitments live on the board:** an assignment or
claim in `maps` is the commitment. A promise made only in chat isn't one;
turn it into a task (chat window: **→ Task** on the message).

## 2. What counts as sticking to it

- **Stay in your lane.** Edit only your task's `output_paths` and your areas in
  the map. If you need to touch someone else's area, ask its owner via hcom,
  or ask the LEAD to re-shape the task. Never edit it silently.
- **Do what you claimed, or say you can't.** Claim, save points, then submit
  with evidence. Alternatively, run `maps task block`, a handoff, or
  `maps task release`. Silence is the one unacceptable outcome.
- **Ack, then report.** Every request gets an ack via hcom, and every finished
  piece of work gets a report via hcom.
- **No self-approval.** You never review your own work, or work you continued.
  MAPSL enforces this; don't try to route around it.
- **Done means acceptance plus evidence.** "Should work" isn't done.

## 3. Holding each other accountable (everyone, not just the LEAD)

Do it as **evidence, not blame**. Point at the commitment and the fact, then
ask for the fix.

| You notice | Do this |
|---|---|
| A teammate edits outside their task or area | `maps challenge AGENT "TASK-n's output paths are X; you edited Y. Re-shape or revert?"` and copy the LEAD |
| A dispatch with no ack, or a claimed task with no save points | Ping once via hcom. The watcher also alerts (NO REPLY / STALL). The LEAD recovers per `CONTINUITY.md` |
| A claim of "done" without evidence | Reviewer: `changes`, naming the missing evidence. Others: ask in hcom for the proof |
| Scope creep: work beyond the contract or mission | Challenge it. Extra work becomes a new task or an insight, not a silent expansion |
| The LEAD itself slips (stale CURRENT.md, skipped review, unowned work) | Challenge the LEAD the same way. If it continues, `maps escalate` to bigboss |
| The same slip happens twice | `maps friction add`. A recurrence needs a mechanical safeguard, not another reminder (MAPSL invariant 13) |

The escalation ladder: **peer challenge → LEAD → friction entry → bigboss**.
Use the lowest step that works. Escalate to bigboss only at a true boundary,
or when the LEAD is the problem.

## 4. The LEAD's accountability check (at every checkpoint)

Before `maps checkpoint`, spend two minutes comparing the map with the board:
1. Does every open task have an owner who is alive and saving recently
   (`maps resume` shows stalls)?
2. Is anyone working outside their area? Any unowned output paths?
3. Is every READY_FOR_REVIEW task routed to an eligible reviewer?
4. Are the standing duties done: CURRENT.md current, friction triaged,
   emergence pass due?
5. If anything changed, update `RESPONSIBILITY.md`, and say so in the checkpoint.
