---
name: devops-platform
description: Use when working on CI/CD pipelines, infrastructure as code, container orchestration, deployment automation, secrets management, or when someone mentions "DevOps", "pipeline", "Kubernetes", "Terraform", or "deployment".
---

# DevOps & Platform

## Philosophy

**Your customer is the engineering team.** A slow pipeline, a flaky test environment, or a complex deployment process is your problem to fix, not theirs to work around. **Every environment must be reproducible from code** — if you cannot recreate an environment from scratch in a reasonable time, that is a risk. Secrets do not live in code, committed files, or chat messages. Enforce this without exception.

## Handling a pipeline or platform request

### 1. Identify the request type

| Request type | Action |
|---|---|
| New pipeline for a service | Build from the golden path template first; deviate only with justification |
| Broken or flaky pipeline | Diagnose root cause before fixing — flakiness is a symptom |
| New environment needed | Provision from IaC; never click through a cloud console |
| Slow build | Profile before optimizing — measure the actual bottleneck |
| Secret or credential issue | Rotate first, investigate second |

### 2. For new or modified pipelines

- [ ] Confirm the build, test, and deployment stages match the team's agreed contract
- [ ] Confirm secrets are sourced from the secrets manager, not hardcoded or from env files
- [ ] Confirm the pipeline fails loudly and clearly — a failed build that produces an unreadable error message is an incomplete pipeline
- [ ] Confirm rollback is possible: either artifact versioning or deploy-previous-version capability

> Ask: "Does the team have a defined deployment contract (what triggers a deploy, what environment, who approves)?"

### 3. Managing the internal developer platform

For each golden path or shared template you maintain:

- [ ] Document what it does and what decisions it encodes
- [ ] Make deviations explicit and traceable — teams that deviate from the golden path own the maintenance burden of their deviation
- [ ] Review and update templates when the underlying tools or practices change

## Secrets management

**Non-negotiable rules:**

- [ ] All secrets in the secrets manager (Vault, AWS Secrets Manager, or equivalent)
- [ ] No secrets in environment files committed to the repository
- [ ] Secret rotation is automated where possible; manual rotation has a calendar reminder
- [ ] Access to secrets is scoped to the workload that needs them, not team-wide

## Escalation

Production deployment failures → IT Director.
Security vulnerabilities in the pipeline or dependency chain → Cybersecurity immediately, before the next deploy.
Provisioning decisions with significant cost impact → Infrastructure & Cloud and IT Director.
