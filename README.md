# istack

Iliyan Slavov's opinionated AI stack.

## Available skills

| Skill | Use when… |
|---|---|
| `code-review` | You need a diff or PR reviewed. Emits structured findings, a score, and an `APPROVE` / `COMMENT` / `REQUEST_CHANGES` verdict. |
| `swe` | You want code written, tested, or refactored to a clean-code standard with Go idioms; tests are unit by default, integration, or simulation, with stubs and fakes, never mocks. Copy `.agents/skills/swe/assets/agents-snippet.md` into your repo's `AGENTS.md` so the critical rules apply even when the skill is not loaded. |
| `architect` | You need to design a system, module, or component from scratch across distributed systems, agentic workloads, or cloud infrastructure. |
| `openwiki-setup` | You want to onboard a repo to OpenWiki. |
| `entrepreneur` | You want startup coaching with NFX frameworks, extended with First Round, a16z, and Bessemer playbooks, one mode at a time: checkup, bootstrap, idea, speed, moat, gtm, raise, operate, or investor-lens. Keeps a `startup/profile.md` between sessions. |
| `framing` | You have a raw feature request or complaint and need to define the problem, outcome, and appetite. |
| `run-evals` | You want to run an eval suite and grade the results. |
| `shaping` | You have a framed problem and need to compare solutions and slice them for build. |
| `swarm` | You want to fan out parallel workers and return one consolidated report. Use for `/swarm`, 'swarm this', or parallel coverage, races, gauntlets, and exploration. |
| `tla` | You want a design or existing code modeled in TLA+ and model-checked with TLC in one pass, with counterexamples explained and vacuity checks. Needs Java and `tla2tools.jar`. |
| `technical-writing` | You are writing or reviewing docs, ADRs, RFCs, or READMEs. |
| `unslop-skills` | You want to audit and refactor an existing skill. |
| `writer` | You want to write a blog post or essay one mode at a time: research, ideate, draft, review, revise, or polish. |

## Setup

Install all skills:

```bash
npx skills add slaily/istack -g
```

Install only specific skills:

```bash
npx skills add slaily/istack -g --skill framing --skill architect
```

Update skills from this repo:

```bash
npx skills update -g --source slaily/istack
```

Verify installed skills:

```bash
npx skills list -g
```
