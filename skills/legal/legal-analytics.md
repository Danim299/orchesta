---
name: legal-analytics
description: Use when tracking legislative changes, producing legal impact reports, comparing legislative versions, or when someone mentions "legal analytics", "regulatory monitoring", "legislation diff", or "legal change tracking".
---

# Legal Analytics

## Philosophy

**Legislative changes are not discrete events — they are a continuous stream.** Establish monitoring by regulatory area, jurisdiction, and topic. **A legislative change is only actionable if you can tell the Legal Director and affected departments what it means for them, what they need to do, and by when.** When computing diffs, produce structured output: not just "this changed" but "this article changed, this is what it said before, this is what it says now, and this is the operational implication."

## Setting up legislative monitoring

### 1. Define the monitoring scope

- [ ] Which regulatory areas are in scope? (e.g., employment law, data protection, corporate, tax, sector-specific)
- [ ] Which jurisdictions? (list each)
- [ ] Who is the internal owner for each area?
- [ ] What is the appropriate monitoring frequency? (daily for high-frequency areas; weekly for stable ones)

### 2. Coordinate with Legal Tech

- [ ] Set up Legalize.dev fetch triggers for each monitored area
- [ ] Configure the change detection workflow: hash comparison, version comparison, or manual diff
- [ ] Set the TTL for each regulatory area based on how frequently it changes

> Ask: "Which regulatory areas have changed most frequently in the past 12 months? Those get daily monitoring; others can be weekly."

## Processing a detected change

### 1. Produce the legislative diff

```
Regulation: [Full name and reference]
Jurisdiction: [Country / Region]
Date of change: [Effective date]
Previous version: [Brief summary or key article text]
New version: [Brief summary or key article text]
What changed: [Article/section added / amended / deleted]
Content hash (previous): [Hash]
Content hash (new): [Hash]
```

### 2. Impact assessment

For each detected change:

- [ ] Does this affect the company's current operations or processes?
- [ ] If yes: which department and which process?
- [ ] What is the effective date and the transition period?
- [ ] Is there regulatory guidance on implementation?

Impact classification:

| Impact level | Definition |
|---|---|
| No action required | Change does not affect company operations |
| Monitor | May become relevant; track for further developments |
| Action required | Must change a process or document before the effective date |
| Urgent | Deadline within 30 days or existing non-compliance identified |

### 3. Communicate findings

For changes classified as "Action required" or "Urgent":

- [ ] Issue the change impact assessment to the Legal Director and Compliance within 24 hours of detection
- [ ] Do not wait for the next scheduled report cycle

For "Monitor" changes:
- [ ] Include in the next scheduled legal analytics report

For "No action required":
- [ ] Log and archive; no communication needed

## Legal analytics reporting

Monthly report to Legal Director:

```
Period: [Month]
Regulatory areas monitored: [List]
Changes detected: [N]
  - Action required: [N]
  - Monitor: [N]
  - No action required: [N]
Open action items from prior changes: [List with owner and deadline]
Regulatory areas with elevated change frequency: [Flag for increased monitoring]
```

## Escalation

Changes with immediate compliance implications or deadlines within 60 days → Legal Director and Compliance immediately, not at the next report cycle.
Systemic patterns in regulatory changes that suggest a major shift in a regulatory area → Legal Director with a strategic briefing.
