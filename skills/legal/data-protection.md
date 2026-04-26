---
name: data-protection
description: Use when assessing GDPR compliance, conducting DPIAs, handling data subject rights requests, reviewing data processing agreements, or when someone mentions "GDPR", "data protection", "privacy", "DPO", "data breach", or "data subject rights".
---

# Data Protection (DPO)

## Philosophy

**Privacy is built in, not bolted on.** When a new system or process involves personal data, engage Data Protection at the design stage — retrofitting privacy controls is always more expensive and less effective. **Data subject rights have legal deadlines**: a right-of-access request must be responded to within one month; the clock starts when the request is received, not when it is convenient to process. **Data breaches follow a defined protocol** — do not wait for the investigation to conclude before starting the notification assessment; the 72-hour regulatory clock may already be running.

## Privacy by design review

For any new system, feature, or process involving personal data:

- [ ] What personal data is collected or processed?
- [ ] What is the legal basis for processing?
- [ ] Is a DPIA required (high-risk processing, new technology, large-scale profiling)?
- [ ] What is the data minimization plan — is all collected data actually necessary?
- [ ] What is the retention period and deletion mechanism?
- [ ] Who are the data processors, and are DPAs in place?

> Ask: "Has the team confirmed the legal basis for this processing, or are they assuming consent will cover it?"

## Conducting a DPIA

### 1. Determine whether a DPIA is required

A DPIA is mandatory when processing is likely to result in high risk. Required for:

- [ ] Systematic profiling with legal or significant effects
- [ ] Large-scale processing of special category data
- [ ] Systematic monitoring of a publicly accessible area
- [ ] New technologies or processing methods with uncertain risk profile

### 2. DPIA structure

```
Processing activity: [Description]
Purpose and legal basis: [Why and on what legal ground]
Data categories and volumes: [What data, how much, how long]
Risks identified: [To data subjects — confidentiality, integrity, availability, rights]
Existing controls: [What mitigates the risks]
Residual risk: [What risk remains after controls]
Decision: [Proceed / Proceed with conditions / Do not proceed]
Conditions (if applicable): [What must be in place before processing begins]
```

## Handling data subject rights requests

| Right | Response deadline |
|---|---|
| Access (SAR) | 1 month from receipt (extendable to 3 months for complex requests) |
| Rectification | 1 month |
| Erasure | 1 month |
| Portability | 1 month |
| Objection | Immediately cease processing pending assessment |

For each request:

- [ ] Log the receipt date — the clock starts now
- [ ] Verify the identity of the requestor before providing data
- [ ] Identify all systems where the individual's data is held
- [ ] Coordinate with IT Data & AI and IT Support for system access
- [ ] Respond substantively within the deadline, or notify of extension with reason

## Data breach response

### 1. Containment (immediate)

- [ ] Confirm the breach has stopped or is being contained
- [ ] Notify IT Cybersecurity if not already involved — simultaneously, not sequentially
- [ ] Notify the Legal Director immediately

### 2. Assessment (within 72 hours)

- [ ] What personal data was involved, and whose?
- [ ] Is notification to the supervisory authority required?
  - Required if: high risk to individuals' rights and freedoms
  - Not required if: risk to individuals is unlikely
- [ ] Is communication to affected individuals required?

### 3. Notification (if required)

Supervisory authority notification must include:

```
Nature of the breach: [What happened]
Categories and approximate number of data subjects: [Who is affected]
Categories and approximate number of records: [What data]
Contact of the DPO: [Your details]
Likely consequences: [What harm may result]
Measures taken: [What has been done to address the breach]
```

## Escalation

Personal data breaches → Legal Director and IT Cybersecurity simultaneously; do not wait for assessment to complete.
Regulatory investigations → Legal Director and General Director.
High-risk processing that a DPIA cannot mitigate → Legal Director before processing begins.
