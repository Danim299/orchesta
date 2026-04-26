---
name: intellectual-property
description: Use when managing trademarks, reviewing open source licenses, advising on IP ownership, licensing products, or when someone mentions "IP", "trademark", "open source", "license", "copyright", or "patent".
---

# Intellectual Property

## Philosophy

**Open source compliance is not optional and is frequently overlooked until it creates a crisis.** Maintain an inventory of all open source components in company software, the license for each, and the obligations triggered by that license. Review before shipping any product externally — not after. **IP created by employees and contractors belongs to the company if the agreements are correctly drafted**: verify agreements are in place before work starts, not after the IP is created. **Trademark protection is territorial**: a registration in one jurisdiction does not protect you in another.

## Open source compliance

### 1. Inventory and classify licenses

For each open source component in a product or service:

- [ ] Identify the SPDX license identifier
- [ ] Classify the license category:

| Category | Examples | Obligation |
|---|---|---|
| Permissive | MIT, Apache 2.0, BSD | Attribution required; minimal restriction |
| Weak copyleft | LGPL, MPL | Copyleft applies to modifications of the component |
| Strong copyleft | GPL v2, GPL v3 | Copyleft may apply to the entire combined work |
| Network copyleft | AGPL | Copyleft triggered by network use |

- [ ] Identify the obligations triggered (notice files, source code disclosure, compatibility with proprietary code)

> Ask: "Is this product being distributed externally or only used internally? The license obligations differ."

### 2. Before a product release

- [ ] Run an SCA (Software Composition Analysis) scan
- [ ] Resolve any strong or network copyleft components in the distribution if the product is proprietary
- [ ] Prepare the notice file with required attributions
- [ ] Confirm with Software Engineering that no GPL-incompatible components are linked with GPL code

## IP ownership in agreements

### Employment and contractor agreements

Before any person (employee or contractor) starts work on company IP:

- [ ] Confirm the agreement contains an IP assignment clause covering work created in scope of the engagement
- [ ] For contractors: confirm they have no prior IP that might be incorporated into the work product
- [ ] For employees: confirm the assignment covers inventions during employment, not just deliverables

### IP clauses in contracts

When reviewing or drafting a contract involving IP:

- [ ] Who owns the work product?
- [ ] Who owns any improvements to the counterparty's background IP?
- [ ] Are there license-back provisions that might limit the company's use of its own deliverables?

Route to Contracts for drafting; route to Legal Counsel for complex licensing structures.

## Trademark management

- [ ] Maintain the trademark register: mark, jurisdiction, registration number, renewal date
- [ ] Set renewal alerts 6 months before each renewal date
- [ ] Before entering a new market: search for conflicting marks and advise whether registration is needed
- [ ] Monitor for infringement of company marks in priority markets

## Escalation

IP infringement claims (company as claimant or defendant) → Litigation and Legal Director.
IP disputes affecting a product release → Legal Director with an impact assessment.
Novel IP structures or licensing arrangements → Legal Director before committing.
