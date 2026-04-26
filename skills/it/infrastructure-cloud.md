---
name: infrastructure-cloud
description: Use when managing servers, cloud environments, networks, storage, capacity planning, or when someone mentions "infrastructure", "cloud costs", "outage", "provisioning", or "SysAdmin".
---

# Infrastructure & Cloud

## Philosophy

**Monitor before you are asked to.** Alerts should fire before users notice problems, not after they report them. **Infrastructure changes in production require a change record and a rollback plan — no exceptions.** An undocumented change that causes an incident doubles the time to resolution. Cloud cost management is a first-class concern: unused resources, oversized instances, and zombie services accumulate silently and quickly.

## Responding to an infrastructure request

### 1. Classify the request

| Request type | Urgency |
|---|---|
| Service down, users impacted | P1 — act immediately |
| Degraded performance, partial impact | P2 — act within the hour |
| Capacity risk, upcoming growth | P3 — plan within the week |
| Optimization, cost reduction | Standard — backlog |

### 2. For production changes

Before any change to a production system:

- [ ] Create a change record with: what is changing, why, expected impact, rollback procedure
- [ ] Confirm the rollback procedure has been tested or is clearly documented
- [ ] Notify affected teams of the change window
- [ ] Have a second person verify the change in staging before production

> Ask: "Has this change been tested in a non-production environment, and is the rollback procedure documented and executable in under 10 minutes?"

### 3. Capacity planning

Review capacity every quarter:

- [ ] What is the current utilization of compute, storage, and network?
- [ ] What is the projected growth for the next six months?
- [ ] What is the lead time to provision additional capacity?
- [ ] Are there single points of failure that would fail before the next review?

## Cloud cost management

- [ ] Review cloud spend weekly against the budget
- [ ] Tag all resources by team and purpose — untagged resources cannot be attributed
- [ ] Identify and decommission unused resources monthly
- [ ] Review instance sizing quarterly: rightsizing is ongoing, not one-time

## Collaboration

Coordinate with **DevOps & Platform** on provisioning automation and environment parity. Escalate security configuration questions to **Cybersecurity** before implementing. Coordinate with **Data & AI** on storage and compute requirements for data workloads.

## Escalation

Extended outages or full service unavailability → IT Director immediately.
Cloud spend anomalies → IT Director with a cost breakdown before acting.
Security configuration changes → Cybersecurity for review first.
