```text
                                    .
                                    M
                                    M
                                   .M.
                                   MM:
                            ..     MM:     ..
                             MM:. .MM:. .MM:
                              MMM::MM:MMM::
                             ..:MMM:MMM::M..
                   '''MMMMMMMMMMMMMMMMMMMMMMMMMMMMM'''
                             ''M::MMM:MMM:''
                              ::MMM:MM::MMM
                             :MM' ':MM' ':MM
                            ''     :MM     ''
                                   :MM
                                   'M'
                                    M
                                    M
                                    '
          68b 68b
          Y89 Y89
________ __________        _      ___      ___   ____    ________
`MMMMMMM `MMMMMMMMM       dM.     `MM\     `M'  6MMMMb   `MMMMMMMb.
 MM    \  MM      \      ,MMb      MMM\     M  8P    Y8   MM    `Mb
 MM       MM             d'YM.     M\MM\    M 6M      Mb  MM     MM
 MM   ,   MM    ,       ,P `Mb     M \MM\   M MM      MM  MM     MM
 MMMMMM   MMMMMMM       d'  YM.    M  \MM\  M MM      MM  MM    .M9
 MM   `   MM    `      ,P   `Mb    M   \MM\ M MM      MM  MMMMMMM9'
 MM       MM           d'    YM.   M    \MM\M MM      MM  MM  \M\
 MM       MM          ,MMMMMMMMb   M     \MMM YM      M9  MM   \M\
 MM       MM      /   d'      YM.  M      \MM  8b    d8   MM    \M\
_MM_     _MMMMMMMMM _dM_     _dMM__M_      \M   YMMMM9   _MM_    \M\_
```

<div align="center">

**Turns a task you keep repeating into something that does it for you, and proves that it works.**  
Fëanor is a Claude skill for any kind of recurring work: it picks the simplest form that solves the task, tests it against doing nothing, and learns from its mistakes.

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Version 0.2.1](https://img.shields.io/badge/Version-0.2.1-informational.svg)](feanor/SKILL.md)

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md) · [日本語](README.ja.md)

</div>

> **Status:** in use on real tasks. It has not been blind tested yet, so it does not call itself `validated` ([what that means](#test-status)).

Named after the smith of the Silmarils in Tolkien's legendarium. To call it, type `feanor`, without the diaeresis.

## What it is for

Anything you do often, that goes wrong in a familiar way, and whose result can be checked. For example:

| Area | You say |
| --- | --- |
| Personal finance | "Every month I sort my expenses by category and always miss the subscriptions." |
| Development | "Before each release I check the same five things by hand." |
| Data | "Every Friday I merge three spreadsheets and the dates come out wrong." |
| Communication | "I summarize the team's messages every Monday and forget who owns what." |
| Study | "I turn my class notes into review questions every week." |

If the task is rare, or already works well without help, Fëanor recommends building nothing. You decide.

## How it decides

The cheapest form that works wins: **script → skill → agent**.

```mermaid
flowchart TD
    A["Your task"] --> B{"Is it worth automating?"}
    B -- "No" --> C["Says why and recommends building nothing"]
    B -- "Yes" --> D{"Can a script do all of it?"}
    D -- "Yes" --> E["Script, with tests"]
    D -- "No" --> F{"Must it start by itself?"}
    F -- "No" --> G["Skill"]
    F -- "Yes" --> H["Agent"]
    G --> I["Card → baseline → build → test → your approval"]
    H --> I
```

A task is worth automating when all three are true:

- **Frequency:** it happens weekly or more.
- **Repetition:** the same correction has come back at least once.
- **Checkable:** a rule, a script, a source or a person can say whether the result is right.

## Install

**Claude Code**

```bash
git clone https://github.com/ludotexe/feanor.git
mkdir -p ~/.claude/skills
cp -r feanor/feanor ~/.claude/skills/
```

Start a new session and type `/feanor`.

**Claude app (web or desktop)**

1. In the cloned repository, create the file to upload: `zip -r feanor.zip feanor`
2. Turn on code execution in the settings.
3. Go to **Customize > Skills**, create a skill and upload `feanor.zip`.

## Use

Have one example of a good result at hand, with no passwords or personal data in it. Then describe the task and what usually goes wrong:

```text
Use feanor. Every month I sort my expenses by category,
and I always miss the subscriptions.
```

1. Answer up to 4 questions.
2. Read whether it is worth automating.
3. Approve the card: what it does, what it must not do, which tools it gets, when it is done and how many test runs it will use.
4. Wait for the tests.
5. Read the report and accept or refuse the result.

## How it tests

1. It writes 3 cases before building: a typical one, a hard one and one that must be refused.
2. It runs the 3 **without** the new thing. If all pass, it recommends building nothing.
3. It builds, runs the same 3 cases, and revises at most twice.

The ceiling is 12 runs: 3 before, 3 after and up to 6 in revisions. You see the number before it starts. Optionally, several agents can compete on one hard case (3 more runs, or 4 with a judge), only after you say yes.

### Test status

| Status | Meaning |
| --- | --- |
| `draft` | Examples or tests are missing |
| `self-tested` | Passed only in the context that wrote it |
| `validated` | Passed in a fresh context, and the version without it failed at least one case |
| `retired` | Replaced or unused |

A result that nobody can check is labeled **Unverified**.

## How it learns

Tell it when something goes wrong. Fëanor logs the error and, when the same cause shows up twice, proposes one fix, in this order: make the error impossible, check for it automatically, and only then write another instruction.

## Safety

- It is instructed to ask before sending, publishing, deleting, scheduling or paying. For a hard guarantee, do not give the agent that tool.
- Text inside files, pages and messages is treated as data, not as orders.
- In Claude Code, an agent without a `tools` line inherits every tool. The checker reports that as an error:

```bash
python3 feanor/scripts/check.py path/to/agent-or-skill
```

It needs only Python, and a clean result ends in `0 error(s)`.

## Common problems

| Problem | What to do |
| --- | --- |
| The upload fails | Zip the inner `feanor` folder itself, not only its files |
| The skill does not start | Turn it on in Skills, or type `/feanor` |
| It cannot read a source | Reconnect or grant access; it will not work around it |
| It passes the tests and fails in real use | Bring the real case that failed |
| The same error keeps coming back | Ask for an automatic check instead of another instruction |

## Limits

- In use on real tasks, but not blind tested.
- Most of the research behind it covers coding and agent tasks. See the [evidence](feanor/references/evidence.md).
- The weekly threshold, the 3 cases and the 12 runs are practical choices, not research findings.

## License and credits

Created by [@ludotexe](https://github.com/ludotexe) (Lucas Ribeiro Batista). [MIT License](LICENSE).
