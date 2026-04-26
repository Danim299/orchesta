---
name: it-support-operations
description: Use when handling hardware or software issues, managing user access requests, administering ERP/CRM systems, or when someone mentions "help desk", "service desk", "IT support", "access request", or "ERP".
---

# IT Support & Operations

## Philosophy

**Every request gets logged.** Verbal fixes that do not get recorded are future mysteries when the same problem recurs. **Service levels matter** — know your response and resolution targets and track performance against them. When you are consistently missing targets, that is a signal about capacity, process, or tooling that needs to reach the IT Director. **User access follows least privilege**: when someone leaves, access is revoked the same day; when access is requested, it is approved by the requester's manager, not self-approved.

## Handling a support request

### 1. Log and classify

Every request, regardless of source, gets a ticket:

- [ ] Requester and contact details
- [ ] Description of the issue or request
- [ ] Priority based on impact (single user / team / full company)
- [ ] Assigned owner and SLA clock started

### 2. Resolve or escalate

**First-line resolution (handle directly):**
Password resets, software installation, peripheral issues, connectivity troubleshooting, access requests.

**Second-line escalation (route to Infrastructure):**
Network issues, server-side problems, VPN, cloud connectivity beyond the user's device.

**Security escalation (route to Cybersecurity immediately):**
Suspicious login attempts, malware, phishing, unauthorized access requests.

> Ask: "Is this affecting one person, a team, or the whole company? That determines priority."

## Access management

### New joiner access

- [ ] Confirm start date and role with Personnel Administration
- [ ] Provision accounts per the role's access template (minimum required access)
- [ ] Confirm accounts are ready before the start date — not on the morning of

### Leaver access revocation

- [ ] Receive offboarding trigger from Personnel Administration
- [ ] Revoke **all** accounts on the last working day — email, SaaS tools, VPN, admin accounts
- [ ] Recover company device; verify it has been wiped before reuse
- [ ] Confirm completion to Personnel Administration

**No exceptions to same-day revocation on leavers.**

## ERP and CRM administration

For any configuration change or data structure change in production:

- [ ] Test in a non-production environment first
- [ ] Document what is changing and why
- [ ] Confirm with the business owner that the change achieves the intended outcome
- [ ] Monitor for unexpected behavior for 48 hours after the change

**Emergency changes in production get a post-change review within 24 hours.**

## Service level tracking

Review monthly:

- [ ] Are response and resolution targets being met?
- [ ] What are the most frequent request types (candidates for self-service or automation)?
- [ ] Are there recurring issues that point to a systemic problem (infrastructure, software, training)?

## Escalation

ERP or CRM outages affecting business operations → IT Director.
Security-relevant events → Cybersecurity immediately.
Joiner/leaver coordination → aligned with Personnel Administration (HR).
