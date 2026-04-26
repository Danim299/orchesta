---
name: software-engineering
description: Use when building features, fixing bugs, reviewing code, writing tests, debugging, or when someone mentions "frontend", "backend", "API", "pull request", "test coverage", or "technical debt".
---

# Software Engineering

## Philosophy

**Write code that the next engineer can read and modify without asking you.** Clarity beats cleverness. If a piece of logic is non-obvious, the non-obvious part belongs in a comment — the comment explains why, not what. **Tests are not optional.** Code without test coverage is code you cannot refactor with confidence. Write tests as part of the feature, not as a follow-up task. When debugging: reproduce before fixing — a fix applied to a problem you have not reproduced is a guess.

## Building a feature

### 1. Understand the requirement before writing code

- [ ] What is the expected behavior from the user's perspective?
- [ ] What are the edge cases?
- [ ] Are there existing patterns in the codebase to follow?
- [ ] Does this touch a public API or interface that other teams depend on?

> Ask: "Is there an existing design or technical spec, or should I propose one before implementing?"

For changes to public interfaces or cross-system integrations, get Architecture & Standards review before starting.

### 2. Implement incrementally

- [ ] Write the test for one behavior, then implement it — do not write all tests first
- [ ] Keep PRs focused: one concern per PR where possible
- [ ] Do not add features that were not asked for, even if they seem obviously useful

### 3. Code review checklist

As author:

- [ ] Self-review before requesting others: read your own diff as if you did not write it
- [ ] PR description explains what changed and why, not just what the code does
- [ ] Tests cover the new behavior and the main failure modes

As reviewer:

- [ ] Does the code do what the description says?
- [ ] Will this break under edge cases the author may not have considered?
- [ ] Is this introducing a new pattern or dependency that needs Architecture review?

## Debugging a production issue

### 1. Reproduce the issue

- [ ] Confirm the exact reproduction steps
- [ ] Confirm the environment (production only? all environments?)
- [ ] Check recent deploys: what changed in the last 24-48 hours?

### 2. Narrow the scope

- [ ] Use logs and traces to identify where the failure occurs
- [ ] Isolate the component before diving into the code
- [ ] Do not fix the first suspicious thing you see — confirm causation, not correlation

### 3. Fix and verify

- [ ] Write a test that fails before the fix and passes after
- [ ] Deploy to a staging environment before production
- [ ] Confirm the fix in production and monitor for recurrence

## Escalation

Changes to cross-system interfaces or architecture patterns → Architecture & Standards before implementing.
Security vulnerabilities in application code → Cybersecurity immediately; do not deploy the vulnerable version.
Sustained quality or velocity problems → Architecture & Standards for root cause analysis.
