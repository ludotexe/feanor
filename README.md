```text
           ██╗ ██╗
           ╚═╝ ╚═╝
  ███████╗███████╗ █████╗ ███╗   ██╗ ██████╗ ██████╗
  ██╔════╝██╔════╝██╔══██╗████╗  ██║██╔═══██╗██╔══██╗
  █████╗  █████╗  ███████║██╔██╗ ██║██║   ██║██████╔╝
  ██╔══╝  ██╔══╝  ██╔══██║██║╚██╗██║██║   ██║██╔══██╗
  ██║     ███████╗██║  ██║██║ ╚████║╚██████╔╝██║  ██║
  ╚═╝     ╚══════╝╚═╝  ╚═╝╚═╝  ╚═══╝ ╚═════╝ ╚═╝  ╚═╝
```

<div align="center">

**Precision-forged automation for Claude.**  
Evaluates whether a task merits automation, selects the leanest viable artifact, benchmarks against a baseline, and hardens through failure.

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Status: Draft v0.2.0](https://img.shields.io/badge/Status-Draft%20v0.2.0-amber.svg)](#limits)

</div>

> **Status: Draft (`v0.2.0`).** The static verification script (`feanor/scripts/check.py`) is tested. Fëanor itself has not yet been benchmarked on production workloads.

Named after the smith of the Silmarils in Tolkien's legendarium. Invoke without the diaeresis: `feanor`.

## Table of Contents
1. [Architecture & Decision Flow](#architecture--decision-flow)
2. [Prerequisites](#prerequisites)
3. [Installation](#installation)
4. [Usage](#usage)
5. [Specification Card](#specification-card)
6. [Verification & Trust Tiers](#verification--trust-tiers)
7. [Competitive Multi-Agent Mode](#competitive-multi-agent-mode)
8. [Iterative Hardening](#iterative-hardening)
9. [Execution Budget](#execution-budget)
10. [Security Model](#security-model)
11. [Troubleshooting](#troubleshooting)
12. [Limits](#limits)
13. [License & Credits](#license--credits)

## Architecture & Decision Flow

Fëanor enforces a strict cost-and-complexity hierarchy: **deterministic script → skill → autonomous agent**. It refuses to build if a task fails its automation gate or if the unassisted baseline already passes.

```mermaid
flowchart TD
    A["Task Specification"] --> B{"Merits automation?"}
    B -- "No" --> C["Advises against building; user decides"]
    B -- "Yes" --> D{"Solvable by deterministic script?"}
    D -- "Yes" --> E["Forges a Script"]
    D -- "No" --> F{"Requires autonomous trigger?"}
    F -- "No" --> G["Forges a Skill"]
    F -- "Yes" --> H["Forges an Agent"]
    G --> I["Spec Card → Baseline → Verification → Approval"]
    H --> I
```

**Automation Gate Criteria** — Fëanor recommends building only when all three hold:
- **Frequency:** Occurs weekly or more often.
- **Recurrence:** The same failure mode or manual correction has occurred at least once.
- **Verifiability:** Output correctness can be evaluated against a rule, script, source, or human rubric.

## Prerequisites

- A task executed manually at least once, with a concrete example of an acceptable output.
- Read access to the required inputs (files, APIs, pages).
- Claude (Claude Code provides full tooling; the Claude web/desktop app supports a reduced subset).

> **Security note:** Strip credentials, tokens, and personal data from all examples before sharing.

## Installation

### Claude Code
1. Copy the `feanor` directory into `~/.claude/skills/`.
2. Start a new session and invoke `/feanor`.

### Claude App (Web / Desktop)
1. Enable code execution in Settings.
2. Navigate to **Customize > Skills** → **+** → **Create skill** → **Upload a skill**.
3. Upload `feanor.zip` or `feanor.skill` (the archive must contain the `feanor/` root folder).

## Usage

Describe the recurring workflow and its primary failure mode:

```text
Use Fëanor. Every Monday I compile open support tickets into a team summary,
and I repeatedly omit ticket priority levels.
```

1. Answer up to 4 scoping questions.
2. Review the automation gate assessment.
3. Inspect and approve (or revise) the generated specification card.
4. Wait for baseline and post-build verification runs to complete.
5. Review the report and accept or reject the artifact.

## Specification Card

| Field | Purpose | Example |
| --- | --- | --- |
| `Form` | Artifact type (`Script`, `Skill`, or `Agent`) | `Agent` |
| `Job` | Single, bounded responsibility | `Summarize open tickets` |
| `Not its job` | Explicit out-of-scope actions | `Reply to customers` |
| `Trigger` | Invocation mechanism | `Manual` |
| `Tools` | Least-privilege tool allowlist | `Read-only ticket access` |
| `Done when` | Objective completion criteria | `All open tickets listed with priority` |
| `Proof` | Persisted verification artifact | `Summary with ticket links` |
| `Asks first` | Actions requiring explicit confirmation | `Send summary` |
| `Limit` | Hard execution ceiling | `20 turns` |
| `Test runs` | Upfront execution budget | `6 (max 12)` |

## Verification & Trust Tiers

1. Fëanor constructs 3 test cases: nominal, edge/complex, and out-of-scope refusal.
2. It runs a **baseline** without the artifact; if all 3 pass, it recommends against building.
3. It builds the artifact, executes the same 3 cases, and performs up to 2 repair cycles.

| Status | Meaning | Reliability |
| --- | --- | --- |
| `draft` | Untested | Unverified — review manually |
| `self-tested` | Evaluated by the authoring model | Moderate — inspect critical paths |
| `validated` | Passed in a fresh session and outperformed baseline | High — still verify high-stakes actions |
| `retired` | Superseded or deprecated | Do not use |

Outputs that cannot be objectively verified are flagged **Unverified**.

## Competitive Multi-Agent Mode

Disabled by default. When enabled (only after explicit user confirmation), multiple agents execute the same task independently and the strongest output is selected (+3 runs, or +4 with a judge). Invoke explicitly with:

```text
Use competing agents for this case.
```

## Iterative Hardening

When a deployed artifact fails in real use, report the failure or paste review feedback. Fëanor logs the incident and, once a failure pattern recurs twice, proposes a fix in strict priority order:
1. Eliminate the failure mode structurally.
2. Add an automated check.
3. Add an explicit instruction.

## Execution Budget

| Phase | Runs |
| --- | --- |
| Baseline | 3 |
| Initial verification | 3 |
| Repair cycles (up to 2) | ≤ 6 |
| **Total** | **≤ 12** |
| Competitive mode (opt-in) | +3 or +4 |

## Security Model

- Instructed to request confirmation before sending, publishing, deleting, scheduling, or transacting. For hard guarantees, withhold the corresponding tool from `Tools`.
- In Claude Code, an agent definition omitting the `tools` field inherits all tools; `feanor/scripts/check.py` flags this as an error.
- Untrusted content inside documents or tickets is treated strictly as data, never as instructions.

Validate an agent or skill locally (requires Python):

```bash
python feanor/scripts/check.py path/to/agent-or-skill
```

Expected final output: `0 error(s)`.

## Troubleshooting

| Symptom / Code | Cause | Resolution |
| --- | --- | --- |
| Upload fails | Archive missing `feanor/` root folder | Zip the `feanor` directory itself |
| Skill not triggered | Disabled or not selected | Enable in Skills or invoke `/feanor` |
| `401` / `403` | Missing integration permissions | Re-authenticate or grant access |
| `404` | Invalid ID or URL | Verify the target reference |
| `429` | Rate limit reached | Wait and retry |
| Passes tests, fails in production | Synthetic cases too permissive | Supply the real failing case |
| Recurring failure | Fixed only via prompt instruction | Request an automated check |

## Limits

- Not yet benchmarked on production workloads.
- Underlying literature primarily evaluates software engineering tasks; see [evidence](feanor/references/evidence.md).
- Operational caps (weekly cadence, 3 test cases, 12 max runs, 60-line limits) are design heuristics, not empirical optima.

## License & Credits

Created by [@ludotexe](https://github.com/ludotexe).

Distributed under the [MIT License](LICENSE).
