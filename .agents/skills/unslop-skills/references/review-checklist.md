# Skill review checklist

Use this checklist when reviewing an existing skill.

## Frontmatter

- [ ] `name` is present, lowercase, uses hyphens, no leading/trailing/consecutive hyphens.
- [ ] `description` is present and describes *when to trigger* the skill, not just what it does.
- [ ] Description includes trigger words or phrases.
- [ ] Description is concise (max 1024 chars, but shorter is better).

## Scope

- [ ] It does not try to solve multiple unrelated problems.
- [ ] There is a clear "when to use / when not to use" boundary.

## Context efficiency

- [ ] `SKILL.md` is under ~500 lines / ~5,000 tokens.
- [ ] Long reference material lives in `references/` and is loaded on demand.
- [ ] Obvious or general knowledge is omitted.
- [ ] Each instruction answers: "Would the agent get this wrong without this line?"

## Quality of instructions

- [ ] Specificity matches fragility: prescriptive for fragile sequences, flexible for exploratory work.
- [ ] Procedures are reusable, not answers to a single instance.
- [ ] Defaults are provided; alternatives are brief escape hatches, not equal menus.
- [ ] The agent is not railroaded with unnecessary step-by-step commands.
- [ ] Instructions are clear and unambiguous: imperative sentences, consistent terms, one idea per sentence, no vague words like *appropriate* or *properly*.

## Gotchas

- [ ] There is a Gotchas section (or equivalent).
- [ ] Each gotcha is concrete, project-specific, and corrects a real mistake.
- [ ] Gotchas are in `SKILL.md` where the agent reads them before encountering the issue.

## Structure and patterns

- [ ] The skill uses the folder, not just a single markdown file (`references/`, `assets/`, `scripts/` where appropriate).
- [ ] Output format templates are provided in `assets/` or inline.
- [ ] Multi-step workflows use checklists.
- [ ] Validation loops are included for work that can be verified.
- [ ] Destructive or batch operations use plan-validate-execute.

## Setup

- [ ] If the skill needs configuration, it explains how to detect missing config and ask the user.
- [ ] Setup state is stored in a stable location (e.g., `config.json` in the skill directory or a persistent data dir).

## Triggers and discoverability

- [ ] The description would cause the model to load this skill on the intended prompts.
- [ ] The skill name is intuitive and easy to invoke explicitly (`/skill:name`).

## Overall

- [ ] The skill would improve the agent's output on real tasks.
- [ ] Nothing in the skill would mislead the agent or cause wasted turns.
