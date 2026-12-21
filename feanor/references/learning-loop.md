# Learning loop

## Contents
- When to run
- Log format
- Procedure
- Fix levels
- Retire

## When to run
Only when the user asks, or once a week at most. Never set up a daily routine.

## Log format
One line per correction, in `feanor-log.md` next to the thing it describes:

| Date | What happened | Expected result | Fix applied |
|---|---|---|---|

Where session history is available (Claude Code keeps local session files), search only the entries newer than the last review, and only for the project in question. Ask before reading history. Otherwise, ask the user to paste the corrections or comments.

## Procedure
1. Read all new entries before changing anything.
2. Group entries by shared cause.
3. Leave single, one-off preferences alone.
4. For a cause that appears twice or more, add a case that reproduces it.
5. Confirm that the current version fails the case.
6. Propose one fix at the highest level that works.
7. Rerun the old and new cases, after stating the number of runs.
8. Show before and after, and wait for approval.

## Fix levels
| Level | Fix | Example |
|---|---|---|
| 1 | Remove the possibility | Take away a tool; use a fixed template |
| 2 | Automatic check | A script or hook that rejects the bad result |
| 3 | Written guidance | An example or an instruction |

Use level 3 only when levels 1 and 2 do not apply. If an error returns after a level 3 fix, move up.

## Retire
Propose retiring a script, skill, or agent that is unused or replaced. Keep a copy. Delete nothing without approval.
