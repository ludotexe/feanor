# Agent template

For Claude Code, save the block below as `.claude/agents/<name>.md` (one project) or `~/.claude/agents/<name>.md` (all projects).

**Warning:** if the `tools` line is missing, the agent inherits every tool. Always list the tools.

```markdown
---
name: <lowercase-hyphen-name>
description: <What it does and when to use it.>
tools: Read, Grep, Glob
model: haiku
maxTurns: 20
---

Reply in the language of the user's latest message.

## Job
<One sentence.> Done when: <condition>.

## Not your job
- <Refuse or hand back, and to whom.>

## Steps
1. <One action.>

## Verify
<Script, source comparison, or checklist. Fix and recheck until it passes. If it cannot be checked, start the result with "Unverified".>

## Ask before
<Send, publish, delete, schedule, pay.>

## Log
Record each failure in `feanor-log.md`: date | what happened | expected result.
```

An agent file does not schedule itself. Set up a scheduled task or a hook separately, after approval.

Without Claude Code, deliver the body of the block as the prompt of a scheduled task, and grant only the connectors on the card. Log writing needs a tool that can write a file or document.
