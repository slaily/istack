# istack

Iliyan Slavov's opinionated AI stack.

## Available skills

| Skill | Use when… |
|---|---|
| `code-review` | You need a diff or PR reviewed. Emits structured findings, a score, and an `APPROVE` / `COMMENT` / `REQUEST_CHANGES` verdict. |
| `define-evals` | You need eval suites and cases for a skill or ADLC workflow. |
| `architect` | You need to design a system, module, or component from scratch across distributed systems, agentic workloads, or cloud infrastructure. |
| `openwiki-setup` | You want to onboard a repo to OpenWiki. |
| `framing` | You have a raw feature request or complaint and need to define the problem, outcome, and appetite. |
| `run-evals` | You want to run an eval suite and grade the results. |
| `shaping` | You have a framed problem and need to compare solutions and slice them for build. |
| `sharpen` | You want a deeper version of a task, not a bigger one. Use for `/sharpen`. |
| `swarm` | You want to fan out parallel workers and return one consolidated report. Use for `/swarm`, 'swarm this', or parallel coverage, races, gauntlets, and exploration. |
| `technical-writing` | You are writing or reviewing docs, ADRs, RFCs, or READMEs. |
| `unslop-skills` | You want to audit and refactor an existing skill. |
| `writer` | You want to write a blog post or essay one mode at a time: research, ideate, draft, review, revise, or polish. |

## Setup

Install the skills into your agent directories from `skills-lock.json`:

```bash
npx skills install
```

Verify what is installed:

```bash
npx skills list
```

To add a published skill package to the repo:

```bash
npx skills add <owner>/<repo>
```

To create a new skill scaffold:

```bash
npx skills init <skill-name>
```

`skills-lock.json` tracks which skills are installed for agents in this repo and how they are sourced. Keep it in version control; update it when you add, remove, or change a skill.
