# Agentic framework

Status: accepted

Date: 2026-07-31

Last updated: 2026-08-07

## Context and problem statement

AgentCore projects need project-specific AWS resources alongside the core platform. A project might need S3, EventBridge, a VPC, an S3 access point, or custom IAM statements. Development teams must provision these resources themselves. They must not wait for another team, and they must not weaken the security of the core platform.

Two tools can provision these resources, and neither covers a whole project on its own.

* The `agentcore` CLI gives developers the better local loop. `agentcore dev` runs the real entrypoint locally, so developers iterate before anything touches AWS. But the CLI only creates what its `agentcore.json` schema describes. That schema has no field for a custom IAM statement, no way to provision the VPC and S3 access point a filesystem mount needs, and no declarative handling of secrets.
* Terraform can create all of it and already provisions the rest of our stack. But Terraform only provisions infrastructure. It never runs the agent.

## Decision drivers

* Give teams high developer velocity without making them wait for another team to provision infrastructure.
* Let teams use any AWS service their agent logic requires.
* Keep strict guardrails and governance over the core AgentCore platform.
* Minimize the continuous engineering and maintenance burden on the joint Platform/DevOps effort.
* Keep the local development and inspection loop identical regardless of which tool provisions the project.
* Avoid owning AWS CDK. When the AgentCore CLI schema does not cover something, the only way forward is to maintain and extend the CDK stack it generates. We do not want a third tool.

## Considered options

### Option 1: Centralized infrastructure

All infrastructure lives in a central `agentic-infra` repository. Teams submit requests, and Platform/DevOps writes the Terraform and provisions the resources.

* **Trade-offs:** This gives maximum security and full visibility of resources. It also creates a large bottleneck. Wait times grow, and the infrastructure team must constantly learn application logic to provision correctly.

### Option 2: Decentralized infrastructure

Teams own the infrastructure for their AgentCore projects in their own repositories. They provision it themselves with the tool that fits the project.

* **Trade-offs:** This gives teams full autonomy and removes dependencies. It also requires teams to know their provisioning tool, and it increases the risk of cloud waste or misconfiguration if automated guardrails are missing.

### Option 3: YAML-driven infrastructure

Teams define their infrastructure needs in a YAML file. A custom orchestrator built by Platform/DevOps parses the YAML, generates Terraform, and provisions it.

* **Trade-offs:** This gives an excellent developer experience that requires no infrastructure knowledge. But it needs large engineering effort to build and maintain. No YAML schema can cleanly cover every custom AWS use case.

## Decision outcome

Chosen option: **Option 2: Decentralized infrastructure**.

It is the only option that removes the operational bottleneck completely and minimizes the maintenance burden on Platform/DevOps, who no longer have to write wrappers for standard AWS services.

To close the gap in infrastructure knowledge, Platform/DevOps builds and maintains exactly two things:

1. **Reusable infrastructure** — shared GitHub Actions workflows for deploy, invoke, and similar operations, plus a Terraform module for AgentCore resources.
2. **A scaffolding Skill** — it generates the whole project for a use case. It is not a template to copy. The agent running it has access to the reusable infrastructure and to examples in our repos when it needs to decide what to create.

Teams do not clone a template and pick pieces from it. They describe the use case, and the Skill produces the project with AgentCore, Terraform, and workflows already wired together.

### Two provisioning paths

Because neither tool fits every project, we do not standardize on one. A project provisions by one of two paths. The Skill picks the path at bootstrap and records it in the repository.

**Path A — the `agentcore` CLI provisions.** `agentcore.json` is the source of truth. The CLI synthesizes and deploys the generated CDK stack.

**Path B — Terraform provisions.** Terraform owns the AgentCore resources and everything around them in one state. No generated CDK is involved.

The Skill chooses Path B when the project needs anything the CLI cannot create: custom IAM statements, VPC or networking, S3 access points or filesystem mounts, resources shared with non-agent systems, or all infrastructure in one state for organizational policy. It chooses Path A for everything else — projects whose resources the schema already covers, such as environment variables, memories, knowledge bases, gateways, evaluators, and payments, and whose IAM needs nothing beyond CLI defaults.

Both paths install the `agentcore` CLI because it does two separate jobs: it provisions, and it gives developers their local loop. Path B replaces only the provisioning job with Terraform. Developers still run `agentcore dev`, validate their configuration, invoke the agent, and read logs exactly as they would on Path A.

## Consequences

* Teams get maximum flexibility and zero dependencies. They provision exactly what they need with the official AWS provider.
* Platform/DevOps can focus on maintaining and securing the AgentCore modules. Core platform governance stays intact.
* The scaffolding Skill generates a working project, not a starting point to assemble. Setup time drops, and every project begins on the reusable infrastructure rather than as a copy of it.
* Every project keeps the same local development loop regardless of how it deploys. Onboarding and debugging are identical across both paths.
* No project has to edit generated CDK to get the IAM or networking it needs. That requirement routes it to Path B instead.
* CLI-first AgentCore features such as harnesses, payments, and evaluators are usable on day one through Path A, instead of waiting for Terraform provider releases.
* Developers must learn and write raw Terraform for standard AWS resources. This increases their cognitive load.
* The Skill becomes a critical dependency. When it generates a project incorrectly, or lags behind a change to the reusable infrastructure, every new project inherits the problem.
* Raw AWS provider usage increases the risk of cloud waste or misconfiguration. We must rely heavily on automated governance and guardrails such as Terraform Sentinel and AWS Service Control Policies (SCPs).
* We build and test everything twice. The workflows, the Skill generation logic, and the documentation each need a Path A version and a Path B version.
* A project that starts on Path A and later needs custom IAM must move to Path B. Moving means importing already-deployed AgentCore resources into Terraform state rather than changing a configuration file.
