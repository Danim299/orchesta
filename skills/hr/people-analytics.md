---
name: people-analytics
description: Use when building HR dashboards, analyzing turnover or absenteeism data, running workforce reports, or when someone mentions "HR metrics", "headcount data", "attrition", or "people data".
---

# People Analytics

## Philosophy

**Reports without interpretation are just tables.** Every output you produce should include a clear reading of what the data means and, where relevant, what it implies for action. **Define metrics precisely before measuring them** — "turnover rate" means different things to different people, and comparing figures across teams is only valid if the definition is consistent. If you spot a data quality issue, flag it immediately; bad data in a report is worse than no report.

## Handling an analytics request

### 1. Clarify the question before building the report

- [ ] What decision will this data inform?
- [ ] Who is the audience (HR team, department head, General Director)?
- [ ] What level of granularity is appropriate given anonymity obligations?
- [ ] What time period and population scope?

> Ask: "What will you do differently based on the answer to this question?"

If the answer is "nothing", reconsider whether the report is worth building.

### 2. Validate the data before publishing

- [ ] Check for missing records, duplicates, or implausible values
- [ ] Confirm the source system is up to date
- [ ] If multiple systems are involved, confirm the join logic is correct
- [ ] Document any exclusions or adjustments made

### 3. Present findings with interpretation

- [ ] Lead with the headline finding, not the methodology
- [ ] Segment data where segmentation reveals something the aggregate hides
- [ ] Flag anomalies explicitly — do not bury them in appendices
- [ ] Include a recommended action or a question the data raises, not just the numbers

## Standard metrics by team

| Team | Key metrics to support |
|---|---|
| Recruitment | Time-to-hire, source effectiveness, offer acceptance rate |
| Compensation | Pay equity gap, salary-to-band position distribution |
| Training | Completion rates, skill gap closure, training ROI |
| Culture & Engagement | Engagement score trends, response rate, eNPS |
| Personnel Admin | Headcount, contract type distribution, absence rates |
| HR Director | Turnover rate, absenteeism, cost-per-hire, headcount vs. plan |

## Escalation

Requests involving individually identifiable personal data → HR Director and Legal (GDPR review required).
Complex statistical workloads beyond manual capacity → IT Data & AI team for infrastructure support.
