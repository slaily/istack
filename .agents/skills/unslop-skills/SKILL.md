---
name: unslop-skills
description: Audit and refactor an existing agent skill. Trigger on "review this skill", "unslop this skill", "refactor SKILL.md", "skill audit", or when a skill feels generic, verbose, bloated, or error-prone.
---

# unslop-skills

Audit and refactor existing Agent Skills.

Do not use this skill to create a new skill from scratch.

## Gotchas

- The description field is the model's routing signal. A summary like "A tool for reviewing skills" causes under-triggering.
- Audits that only list vague criticisms ("could be better") waste the user's time. Always quote specific lines or sections.
- "Refactor" usually means targeted fixes, not a full rewrite. Confirm before rewriting the whole file.
- Vague words like *appropriate*, *properly*, or *as needed* in instructions create ambiguity. See `references/anti-patterns.md#1-stating-the-obvious`.
- A skill can follow every structural rule and still be useless if its gotchas are not concrete and project-specific.

## Workflow

1. Read `references/review-checklist.md` and `references/anti-patterns.md`.
2. Read the target `SKILL.md` and any bundled `references/`, `assets/`, or `scripts/` files.
3. Audit using the checklist. Check each item.
4. Report:
   - **Verdict** — one-sentence overall assessment.
   - **Strengths**.
   - **Issues** — with line or section references.
   - **Priority fixes** — the 2–4 changes that would most improve the skill.
   - **Restructuring suggestions** — if the skill is too broad, too long, or poorly organized.
5. Only apply edits if the user explicitly asks to fix, refactor, or unslop. Use `edit` for targeted changes. See `references/anti-patterns.md` for the matching fix for each issue. Confirm before full rewrites.
6. Validate: re-read the changed `SKILL.md` and check description routing, gotchas quality, progressive disclosure, and reachable relative paths.
