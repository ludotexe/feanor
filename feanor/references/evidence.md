# Research basis

## Contents
- How to read this
- Findings and rules
- Credits
- Limits

## How to read this
"Preprint" means not confirmed as peer reviewed here. "Vendor guidance" is practice advice, not a controlled study. Reviewed December 2026.

## Findings and rules

| Finding | Source | Type | Rule in Fëanor |
|---|---|---|---|
| Curated skills raised average pass rate from 33.9% to 50.5% on 87 tasks; focused skills with at most 3 modules beat exhaustive ones | SkillsBench, arXiv:2602.12670 | Preprint | Small, focused skills |
| Self-generated skills gave no average benefit; in that setting the model wrote them before attempting the task | SkillsBench, as reported in arXiv:2604.23853 and arXiv:2605.24117 | Preprint | Build from real examples |
| 16 of 84 tasks got worse with curated skills | arXiv:2604.23853, on SkillsBench | Preprint | Compare with a baseline |
| Raw trajectory reuse often outperformed distilled skills | SkillEvolBench, arXiv:2605.24117 | Preprint | Keep real examples |
| Overlapping descriptions cause the wrong skill to be chosen | Skill shadowing, arXiv:2605.24050 | Preprint | Overlap check and audit |
| Even the best models reached 68% accuracy at 500 simultaneous instructions, with a bias toward earlier ones | IFScale, arXiv:2507.11538 | Listed at NeurIPS 2025 | Few instructions, priority first |
| Model-written repository context files tended to lower success and raised cost by over 20% | Gloaguen et al., arXiv:2602.11988 (context files, not skills) | Listed at ICLR 2026 | Minimal requirements |
| Self-correction is not shown to work from the model's own prompted feedback in general tasks; reliable external feedback helps | Kamoi et al., arXiv:2406.01297 | Survey | External verification |
| Reflecting on execution feedback improved prompts efficiently | GEPA, arXiv:2507.19457 (automated optimizer; Fëanor borrows the principle) | ICLR 2026 | Improve from observed failures |
| Consolidating many trajectories together beat sequential editing | Trace2Skill, arXiv:2603.25158 | Preprint | Revise once per batch of failures |
| Personas in system prompts did not improve accuracy on factual questions | Zheng et al., arXiv:2311.10054; Basil et al., arXiv:2512.05858 | Studies | No expert persona |
| Write tests first, use 3 or more scenarios, keep `SKILL.md` under 500 lines, test across models | platform.claude.com, Skill authoring best practices | Vendor guidance | Procedure and lint |

## Credits
- Author: ludotexe (Lucas Ribeiro Batista), github.com/ludotexe.

## Limits
- Most benchmarks cover coding and agent tasks, not every task type. Applying them elsewhere is an inference.
- None of these studies measured Fëanor. Only the tests of each thing it creates show whether it works.
- Lint thresholds for overlap and instruction count are heuristics, not research results.
