# Projects — control folder

This folder holds the team rulebook and the project template. Everything in
`Projects\` follows the layout described here.

```text
Projects\
  _control\            ← you are here: how the team works and how projects are laid out
    TEAM.md            team charter, the first thing every hcom agent reads on load
    LAYOUT.md          the standard project layout: what goes where, what gets committed
    CONTINUITY.md      save points, resuming, and the plan for an agent running out of tokens
    ACCOUNTABILITY.md  responsibility map, staying in your lane, holding each other to it
    LEARNING.md        triage, emergence and insights: when, who, where they go
    agents\            role briefs (LEAD, WORKER, REVIEWER) and tool notes (claude, codex)
    project-template\  skeleton copied by `maps project new NAME`
  _worktrees\          isolated git worktrees for parallel writers (MAPSL Worktree Isolation)
  _archive\            finished or parked projects (move the whole folder here)
  MAPSL\               the MAPSL framework itself: method, runtime, templates
  MAPSL.wiki\          MAPSL wiki (reference)
  <your projects>\     one folder per project, each laid out like project-template
```

## Start a project

- Chat window: choose **New project**, or
- Terminal: `maps project new my-project`

That copies `project-template\`, fills in the name and date, runs `git init`,
and gives the project its own MAPSL board. Next, set a mission for it in the
chat window. The LEAD fills in the project's `AGENTS.md` and roadmap first.

## Adopt an existing folder

Run `maps init PATH` to give it a board. Then copy whichever template files it
lacks (at minimum `AGENTS.md`, `CLAUDE.md` and `.maps\`), and add `.maps/state/`
to its `.gitignore`. Existing files are never overwritten.

## Change the rules

- Team-wide behavior lives in `TEAM.md` and `agents\`.
- The method itself is MAPSL (`MAPSL\AGENTS.md` and `MAPSL\playbook\`). Change
  it in the MAPSL repo under that repo's own rules, not here.
- Project-specific rules belong in that project's `AGENTS.md`.

Keep one concept in one file and link to it rather than copying it.
