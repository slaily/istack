# AGENTS.md

## When you work in this repo

1. Read `.agents/skills/unslop-skills/references/anti-patterns.md` before editing any skill.
2. Update `README.md` when you change setup steps, skill names, or how the repo is used.
3. Update `skills-lock.json` when you add, remove, or rename a skill.

## Skill structure

To audit, refactor, or write a skill, load `unslop-skills` and follow its checklist and anti-patterns. It covers frontmatter, gotchas, workflow checklists, context efficiency, and writing style.

## Validate a skill change

- Re-read `SKILL.md` from the skill directory.
- Confirm relative paths to `references/`, `assets/`, and `scripts/` resolve.
- Confirm the `description` would trigger on the intended user prompts.
- Confirm gotchas are concrete and not generic advice.
- Run `npx skills install` to verify the skill still installs from `skills-lock.json`.

## Commits

Use conventional commits. Prefix skill changes with the skill name:

```
refactor(code-review): switch to single-agent workflow
docs(readme): add npx setup section
```
