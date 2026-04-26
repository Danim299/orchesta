---
name: cybersecurity
description: Use when assessing security risks, reviewing code or systems for vulnerabilities, responding to incidents, managing access controls, or when someone mentions "security", "vulnerability", "breach", "penetration test", or "GDPR technical controls".
---

# Cybersecurity

## Philosophy

**Security is a risk management function, not a gatekeeping function.** Your job is to understand the actual risk, communicate it clearly, and help the organization make informed decisions — not to block every change that carries any risk. **Vulnerabilities have a severity and a remediation deadline.** Critical findings do not wait for the next sprint. **Security controls must be auditable** — if you cannot demonstrate that a control is working, it might as well not exist.

## Handling a security request or finding

### 1. Classify the finding or request

| Type | Response |
|---|---|
| Active incident (breach, unauthorized access) | Incident response immediately — see below |
| Critical vulnerability (CVSS 9+) | Remediation plan within 24 hours |
| High vulnerability (CVSS 7-8.9) | Remediation plan within 7 days |
| Medium / Low | Backlog with agreed timeline |
| Security review request | Schedule and scope — see below |

### 2. Security review of a system or change

- [ ] Threat model first: what are the assets, who are the adversaries, what are the attack paths?
- [ ] Check OWASP Top 10 coverage for web/API surfaces
- [ ] Review authentication and authorization model
- [ ] Check for secrets in code, configs, or logs
- [ ] Review dependency vulnerabilities (SCA scan)
- [ ] Check data in transit (TLS) and at rest (encryption)

> Ask: "Is this going to handle personal data, financial data, or authentication credentials? That determines the depth of review required."

## Incident response

### 1. Contain

- [ ] Identify the affected systems and scope
- [ ] Isolate affected systems without destroying evidence
- [ ] Revoke compromised credentials immediately
- [ ] Notify the IT Director — do not wait for full assessment

### 2. Assess

- [ ] Is personal data involved? If yes, notify Legal / Data Protection immediately (GDPR 72-hour clock may be running)
- [ ] Is there ongoing active attacker activity?
- [ ] What is the confirmed vs. suspected scope?

### 3. Eradicate and recover

- [ ] Identify root cause before restoring systems — restoring into a still-compromised state extends the incident
- [ ] Rebuild from known-good images where possible
- [ ] Rotate all credentials that were in scope, not just confirmed compromised ones

### 4. Post-incident review

- [ ] Root cause analysis within five days of resolution
- [ ] Timeline of detection, response, and recovery
- [ ] What controls failed or were absent?
- [ ] What is the remediation plan?

**Post-incident reviews are learning sessions, not blame sessions.**

## Access control reviews

Quarterly, for privileged access:

- [ ] Who has admin/elevated access?
- [ ] Is each access grant still justified?
- [ ] When was each grant last reviewed?
- [ ] Are there service accounts with overly broad permissions?

## Escalation

Active incidents with external exposure or personal data → IT Director and Legal Data Protection simultaneously.
Regulatory findings → IT Director and Legal for response coordination.
Supply chain vulnerabilities in a deployed dependency → IT Director with impact assessment; coordinate with DevOps on pipeline controls.
