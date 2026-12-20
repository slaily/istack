# istack

Iliyan Slavov's opinionated AI stack.

## Available skills

| Skill | Use when… |
|---|---|
| `agent-trace-analyzer` | You want to learn from past Claude Code or Codex sessions: what you keep correcting, unverified success claims, and candidate `CLAUDE.md` / `AGENTS.md` lines or skill fixes, each backed by quoted transcript evidence. |
| `code-review` | You need a diff or PR reviewed. Emits structured findings, a score, and an `APPROVE` / `COMMENT` / `REQUEST_CHANGES` verdict. |
| `swe` | You want code written, tested, or refactored to a clean-code standard; tests are unit by default, integration, or simulation, with stubs and fakes, never mocks. |
| `architect` | You need to design a system, module, or component from scratch across distributed systems, agentic workloads, or cloud infrastructure. |
| `security` | You want code or a design checked for exploitable vulnerabilities, including LLM, agent, MCP, supply-chain, and CI risks. Maps the attack surface, then reports each finding with a traced path and proof. |
| `personal-brand` | You want your LinkedIn brand as the software factory voice planned and checked, not drafted: plan, check, profile, engage, proof, or review. Pair with `writer` for drafting. |
| `openwiki-setup` | You want to onboard a repo to OpenWiki. |
| `entrepreneur` | You want startup coaching, one decision and one mode at a time: checkup, bootstrap, idea, speed, moat, gtm, raise, operate, or investor-lens. Keeps a `startup/profile.md` between sessions. |
| `pmf` | You are a B2B founder working toward product-market fit through founder-led sales with the PULL framework: PULL statements, call prep and review, 5-call sprints, the B2B Standard scorecard, retention, outbound, and building to demand. Based on Rob Snyder's PULL framework. |
| `multipliers` | Your company has paying customers and growth stalled, or you want more from the current team and budget: diagnose the stalled lever, define the ideal customer, choose a price strategy and raise prices, rework positioning, compute the churn ceiling, or read an A/B test. Adapted from Jason Cohen's [asb-skills](https://github.com/asmartbear/asb-skills) (CC BY 4.0). |
| `feynman` | You want to learn or master a concept with the Feynman technique: predict, explain simply, teach back, and a short quiz, with visual diagrams. |
| `framing` | You have a raw feature request or complaint and need to define the problem, outcome, and appetite. |
| `run-evals` | You want to run an eval suite and grade the results. |
| `shaping` | You have a framed problem and need to compare solutions and slice them for build. |
| `swarm` | You want to fan out parallel workers and return one consolidated report. Use for `/swarm`, 'swarm this', or parallel coverage, races, gauntlets, and exploration. |
| `tla` | You want a design or existing code modeled in TLA+ and model-checked with TLC in one pass, with counterexamples explained and vacuity checks. Needs Java and `tla2tools.jar`. |
| `technical-writer` | You are writing or reviewing docs, ADRs, RFCs, or READMEs. |
| `unslop-skills` | You want to audit and refactor an existing skill. |
| `writer` | You want to write a blog post or essay one mode at a time: research, ideate, draft, or review. |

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
