# EXPERIMENT-742a471f: Bake-off: rival versions, then fresh judges

- Kind: `experiment`
- Date: `2026-12-26`
- ID: `EXPERIMENT-742a471f`

## Observation

In the Risk game project, four fresh agents each reworked their own copy of the game from a different starting idea. Two new agents then judged all four without seeing the notes. All four designers dropped the same steps, and both judges ranked the same version first. The feedback loop with the owner had not produced that version. The bake-off took 85 minutes; most owner-feedback fixes took 2 to 8. No single-agent comparison was run.

Owner response so far: after playing the winner (Crowns), he said it "goes by so quick but it's still fun" and asked for longer games. The default score [went from 12 to 20](https://github.com/BigCatMellow/risk/commit/accd011626f4bd3690abdb708c04ca091231470e). He has not approved merging it or compared it with the other versions.

Second run: later the same day he asked for the same process on the game's Strategy mode. It was unfinished when this was written. It is the same project, so it does not count as the test below.

## Source / context

[Retrospective](https://github.com/BigCatMellow/risk/blob/eb0a48574e207d60e895da274e7b945cceebb6aa/retrospective/README.md) and [decision](https://github.com/BigCatMellow/risk/blob/eb0a48574e207d60e895da274e7b945cceebb6aa/retrospective/MAPSL-DECISION.md), 2026-12-26. Both predate the owner's response above, which comes from the project conversation. The owner approved recording this as a trial the same day.

Related owners: [THINK](../../playbook/DECISIONS_AND_SAFETY.md#think--reasoning-and-judgment) asks for distinct candidate directions compared against the objective and evidence, but gives no procedure for building and using them. It also keeps shallow multi-branch search out of the default path. [Helpers and Communication](../../playbook/HELPERS_AND_COMMUNICATION.md#parallel-and-broadcast-work) bars workers racing to own one assignment, so each version needs its own idea and one operator keeps ownership.

Counter-evidence: in the [THINK experiments](https://github.com/BigCatMellow/Pilot_Projects/blob/main/autonomous-programs/project-evaluation/findings/PE-THINK-V1-full-retrospective.md), shallow search cost 5.2 times the tokens for +0.03 quality. Those were written answers, not usable products.

## Potential value

A concrete way to choose a direction when the result must be used to be judged. Candidate only when all hold: the question is about experience or direction with several plausible answers; a version is cheap to build and discard; and quick owner feedback has not settled it, or the owner asked for it. Not for bug fixes, clear requests or questions with one right answer.

## Smallest next test

Run it once on a different project, beside one agent given the same total agent time (designers and judges added together).

- Fix the goal, the owner's earlier choices, time limit and shared tests first. Two to four versions, each from a different idea and in its own worktree.
- Fresh judges use every version plus the untouched one, in different orders and without the notes. Keep their raw scores and every version's source.
- The owner tries the judges' top bake-off version and the single-agent version, without knowing which is which, and says which they would keep. Judges are not told either.
- **Promote** if the owner prefers the bake-off result and also likes the Risk winner (Crowns): open a task to add a short section to THINK and the exception to Helpers and Communication, with no new playbook file.
- **Kill** if the owner prefers the single-agent version or sees no difference, or the owner picks against the judges both times.
- Otherwise keep incubating and say why. Two uses support an optional method at most, never a default.
- Revisit: the operator of the next suitable project, and the next roadmap trajectory check. The Emergence sweep does not cover `work/experiments/`, so that check must open this record by name.

## Promotion

Not promoted. Promotion is a deliberate decision made by a human or task-lifecycle process (see `playbook/TASK_LIFECYCLE.md`), not an automated step of this script.
