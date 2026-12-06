# {{NAME}} — agent contract

Created {{DATE}} from `Projects\_control\project-template`. The LEAD fills in
the `<…>` placeholders at bootstrap. bigboss approves the envelope.

This file governs work in this project. Team-wide conventions:
`{{HOME}}\Projects\_control\TEAM.md`. Method: MAPSL
(`{{HOME}}\Projects\MAPSL\AGENTS.md`).

## Purpose
<one paragraph: what this project makes and for whom>

## Permission envelope
- Agents may, without asking: edit files in this folder, run local builds
  and tests, create branches and worktrees, commit locally.
- Needs bigboss: pushing or publishing, spending money, new credentials or
  accounts, deleting outside `src\`/`tests\`/`docs\`, changing this envelope.
- Never: <project-specific hard limits>

## Commands
- Setup: `<e.g. python -m venv .venv && .venv\Scripts\pip install -r requirements.txt>`
- Run: `<…>`
- Test (the proof): `<…>`

## Conventions
- Code in `src\`, tests in `tests\`, docs in `docs\`.
- Records in `.maps\` (see `Projects\_control\LAYOUT.md`). Task state only through `maps`.
- <style, language and naming conventions>

## Start here
Run `maps resume` first. It shows `.maps\CURRENT.md`, your work and the latest save
points. Then read `.maps\MISSION.md` and `.maps\roadmap.md`.

Save points: run `maps save "did" --next "next"` at every milestone and at least every 20 min.
You can be cut off without warning. See `{{HOME}}\Projects\_control\CONTINUITY.md`.
