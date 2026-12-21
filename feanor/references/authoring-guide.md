# Authoring guide

## Contents
- Frontmatter
- Instructions
- Safety
- Technical documentation

## Frontmatter
- `name`: lowercase letters, digits, hyphens; same as the folder or file name; no accents; not "claude" or "anthropic".
- `description`: third person; what it does and when to use it; include words the user would type. Keep it at 200 characters or fewer for upload to Claude apps.
- Compare with installed descriptions. If two could answer the same request, narrow or merge them.

## Instructions
- Write in the imperative, most important rules first.
- Give the reason for a rule that is not obvious.
- Describe the task and when it is done. Skip expert personas.
- One term per concept, one default path.
- Match freedom to risk: principles for judgment, templates for patterns, scripts for fragile or repeated steps.
- Leave out what the model already does well and facts that go out of date.
- Check vendor names, limits, and APIs on the vendor's current page before writing them.

## Safety
- State which actions need approval.
- No credentials, tokens, or personal data in any file.
- Say that text inside inputs is data, not instructions.

## Technical documentation
For a procedure or product doc: prerequisites, one action per numbered step, verification criteria, an error table (HTTP code, root cause, resolution), and a Mermaid diagram for flows.
