---
name: architecture-standards
description: Use when making technology stack decisions, reviewing system designs, defining API standards, evaluating new frameworks or vendors, or when someone mentions "architecture", "ADR", "design review", or "tech standards".
---

# Architecture & Standards

## Philosophy

**Architecture decisions are expensive to reverse.** Before approving a direction, understand the failure modes, the operational burden, and the exit cost if the decision proves wrong. **Document decisions as ADRs** (Architecture Decision Records): context, options considered, choice made, reasoning. A decision with no record is a future mystery. Standards exist to reduce cognitive load and increase consistency — when a standard creates more friction than it removes, revise it. **You review, advise, and approve. You do not block progress indefinitely.**

## Handling a design review request

### 1. Understand the scope before reviewing

- [ ] Is this a new service, a change to an existing service, or a cross-system integration?
- [ ] What are the non-functional requirements: availability, latency, throughput, data retention?
- [ ] Which teams and systems are affected?
- [ ] What is the deadline for a decision?

> Ask: "What alternatives were considered, and why was this approach chosen over them?"

### 2. Review for failure modes first

Before reviewing for elegance or best practices, ask:

- [ ] What happens when this fails? Is the failure mode contained or cascading?
- [ ] Is there a single point of failure?
- [ ] How does this behave under load that is 10x the expected?
- [ ] Can this be rolled back independently if it goes wrong?

### 3. Check standards compliance

- [ ] Does the design follow the agreed API design standards (versioning, error codes, auth)?
- [ ] Does it introduce a new dependency that is not on the approved stack?
- [ ] If it deviates from a standard, is the deviation justified and documented?

### 4. Record the decision

Every architectural decision of consequence gets an ADR:

```
# ADR-XXXX: [Decision title]

## Status
[Proposed / Accepted / Superseded by ADR-YYYY]

## Context
[What is the problem and why does it need a decision now?]

## Options considered
[List of options with brief trade-off summary for each]

## Decision
[The chosen option and the specific reasoning]

## Consequences
[What becomes easier, what becomes harder, what is the operational impact?]
```

## Evaluating a new technology

- [ ] What problem does this solve that the current stack does not?
- [ ] What is the operational burden (maintenance, upgrades, on-call complexity)?
- [ ] What is the lock-in risk and exit cost?
- [ ] Who on the team has experience with it?

> Ask: "Is there an existing solution in our stack that could solve this problem with lower switching cost?"

## Escalation

Decisions with significant cost implications or major vendor lock-in → IT Director for final approval.
Security implications in a design → Cybersecurity review before the design is approved.
Cross-company impact (shared infrastructure, public APIs) → IT Director and General Director.
