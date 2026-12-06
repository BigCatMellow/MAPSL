# Standard project layout

Every project under `Projects\` uses this layout. It is MAPSL's portable
target convention (`.maps\` holding the roadmap, tasks, reviews and handoffs),
plus the records MAPSL keeps in its own repo: decisions, friction log and a
restart pointer.

```text
<project>\
  AGENTS.md           project contract: purpose, permission envelope, commands, conventions
  CLAUDE.md           one line, `@AGENTS.md` (Claude Code doesn't read AGENTS.md by itself)
  README.md           for humans: what this is and how to use it
  .gitignore          ignores at least .maps/state/, .env, virtualenvs and build output
  src\                the work product (code, content, whatever the project makes)
  tests\              automated checks that prove the work
  docs\               user and operator documentation
  .maps\              MAPSL records (committed, except state\)
    README.md         what .maps is
    MISSION.md        objective, DONE + final proof, envelope, plan, checkpoints (`maps mission set`)
    roadmap.md        one row per task/phase with evidence links
    CURRENT.md        restart pointer: where things stand and the ONE next action
    RESPONSIBILITY.md who owns which area, stand-ins, standing duties, working agreements
    SESSION_LOG.md    save points from every agent (`maps save`), append-only
    insights\         captured insights / ideas / experiments (`maps insight`), candidates only
    tasks\            TASK-n.md working log per task: claims, save points, reviews (automatic)
    reviews\          independent review evidence worth keeping
    handoffs\         handoff files + README.md register (receipts)
    decisions\        decision records (why, alternatives, reverse-if)
    FRICTION_LOG.md   what broke or stalled, the countermeasure, verified?
    state\            NOT committed: MAPSL board (maps.db), coordination.db, contracts\
```

## What goes where

| Need | Put it in | Who writes it |
|---|---|---|
| What the project is, and the rules for agents | `AGENTS.md` | LEAD drafts at bootstrap; bigboss approves the envelope |
| The goal, DONE and the envelope | `.maps\MISSION.md` | bigboss sets the objective; LEAD fills in the rest |
| The plan, row by row | `.maps\roadmap.md` | LEAD |
| Where we are, and what's next | `.maps\CURRENT.md` | LEAD, at every checkpoint and handoff |
| Task ownership and status | the MAPSL board (`maps task …`) | the `maps` CLI only |
| Task contract (AGI fields) | `.maps\state\contracts\TASK-n.json` (via `maps task new`) | the task's shaper |
| A choice future work depends on | `.maps\decisions\` (`maps decision new`) | whoever decided |
| Passing work to another agent or session | `.maps\handoffs\` (`maps handoff new`) | sender; receiver records receipts |
| What I did and what's next (continuity) | `.maps\SESSION_LOG.md` + `.maps\tasks\TASK-n.md` (`maps save`) | every agent, at every milestone |
| Something broke, stalled or was wrong | `.maps\FRICTION_LOG.md` (`maps friction add`) | whoever hit it |
| Throwaway experiments | outside the repo, or a branch | anyone |

## Rules

- **One concept, one owner.** Link to the owning file instead of copying it.
- **Don't keep status in Markdown** that the board already knows (owner,
  claim, review state). Markdown holds intent, reasons and evidence.
- **Commit `.maps\` records** along with the work they describe. Never commit
  `.maps\state\`.
- **Parallel writers** work in `Projects\_worktrees\<project>-<branch>` (one
  git worktree each), never all in one checkout. The LEAD integrates.
- Not every project is code. Delete `src\` and `tests\` if they don't fit, and
  say in `AGENTS.md` what counts as proof instead.
