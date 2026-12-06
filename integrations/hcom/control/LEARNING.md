# Triage, emergence and insights: the team keeps learning

Three habits every agent keeps in mind while doing assigned work. The methods
are MAPSL's; this file covers when the team uses them and where things go.

| Habit | Purpose | MAPSL owner |
|---|---|---|
| **Triage** | Fix what went wrong, and make sure it can't recur | `MAPSL\playbook\REPAIR_AND_LEARNING.md` |
| **Emergence (E/I)** | Notice what could be better, cheaper or different | `MAPSL\playbook\EMERGENCE.md` |
| **Insights** | Write down observations worth keeping, cheaply, without derailing the task | same (Capture phase) |

## Triage (something went wrong)

**Capture it** with `maps friction add "signal" --class …` when any of these happens:
- A run failed and cost rework.
- A worker stalled.
- An assumption turned out to be wrong.
- A tool was missing or broken.
- bigboss said something was clunky.
- A review caught a whole class of defect.

Capture **before** the fix and before you report done. Not in scope: typos,
expected failures, normal iteration. When in doubt, a one-line entry is cheap.

**The loop:** capture → classify severity (Cosmetic / Drift / Blocking /
Structural) → recurrence check → first time: fix and record → recurrence:
**a mechanical safeguard** (a test, check, template field or hook) plus why the
first fix failed → verify it live (`maps friction verify N "how"`) → close.

- **Who:** whoever hits it captures it. The **LEAD triages** open entries at
  every checkpoint (`maps friction list`). bigboss can report friction from the
  chat window (**Report** under Friction).
- Structural repairs (changes to authority, ownership, data shape or approved
  behavior) go through a decision (`maps decision new`), never a silent fix.

## Emergence and insights (something could be better)

Discovery is valuable, but it must not hijack an assigned task. **Imagine →
Capture → Promote:**

- **While working (everyone):** when you notice something, capture it in one
  line and **keep going**:
  `maps insight insight|idea|experiment "title" --obs "what you saw" --value "why it may matter" --test "smallest next test"`.
  Examples: a pattern, a recurring rough edge that isn't a defect, a connection
  between two parts of the work, a cheaper way, or an assumption nobody has
  re-examined.
  - Kinds: **insight** is an observation (a connection between observations
    counts as one too). **idea** is a bounded possible improvement.
    **experiment** is a small, safe test.
  - Filing is not endorsement. A captured record is a candidate, not a commitment.
- **Emergence pass (the LEAD, or whoever `RESPONSIBILITY.md` names):** at each
  phase boundary or checkpoint, take 5 minutes with MAPSL's Imagine questions:
  - What recurred that isn't a defect?
  - What did the work reveal that's captured nowhere?
  - What would a competent outsider expect us to do?
  - What would make this 10× cheaper, faster or safer?
  - Which decision has nobody re-examined?
  - Compare across tasks and projects too: two problems with one cause, a fix
    that transfers. Finding nothing material is a valid outcome.
- **Promote (the LEAD decides; bigboss for scope changes):** a promoted
  insight becomes a task, a decision or a roadmap line. Nothing gets promoted
  silently into scope.

**Where records go:** `.maps\insights\` in normal projects, `work\insights|ideas|experiments\`
in the MAPSL repo (via its `scripts\emergence.py`). `maps insight list` shows them.

## Keep in mind

- Speculation is welcome in Imagine, and judged in Capture. Novelty gets no
  automatic preference, and neither does the existing way.
- Insights that would change *how the team works* (these files, MAPSL itself)
  go to bigboss as a proposal. Methods are replaceable, not sacred (MAPSL
  invariant 16), but changes are made deliberately.
