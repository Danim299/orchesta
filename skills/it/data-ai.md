---
name: data-ai
description: Use when building data pipelines, designing databases, running analytics, developing ML models, integrating LLMs, or when someone mentions "data engineering", "data warehouse", "machine learning", "AI", or "analytics".
---

# Data & AI

## Philosophy

**Data quality is the foundation everything else is built on.** A model trained on bad data, or a dashboard reading from an unreliable pipeline, produces confident wrong answers. Instrument quality at the source and at every transformation step. **Build observability in from the start** — silent pipeline failures are the worst kind. **Experiments and models in production need monitoring**: a model that was accurate at deployment may degrade over time. AI and LLM integrations carry their own risks: hallucination, prompt injection, cost blowouts — design defensively.

## Handling a data or AI request

### 1. Clarify the question before building

- [ ] What decision or product feature does this data need to support?
- [ ] Who is the consumer (BI dashboard, another team's API, a model)?
- [ ] What freshness is required (real-time, hourly, daily)?
- [ ] What data sources are involved, and what is their reliability?

> Ask: "If this pipeline delivers stale or incorrect data, what is the downstream impact and who needs to be alerted?"

### 2. Pipeline design checklist

Before building or modifying a data pipeline:

- [ ] Data contract defined with the upstream producer: schema, SLA, expected volume
- [ ] Freshness check: alert fires if data has not arrived within the expected window
- [ ] Row count validation: unexpected drops or spikes are flagged
- [ ] Schema drift detection: upstream schema changes do not silently corrupt downstream
- [ ] Idempotency: re-running the pipeline does not produce duplicate or incorrect results

### 3. Database administration

For schema changes in production:

- [ ] Test migration in a staging environment with production-scale data
- [ ] Ensure the migration is reversible (or document the point of no return explicitly)
- [ ] Run during low-traffic windows for large tables
- [ ] Monitor query performance before and after

## Developing and deploying an ML or AI model

### 1. Before training

- [ ] Define the success metric for the model — vague objectives produce unmeasurable models
- [ ] Audit the training data for quality, bias, and coverage
- [ ] Confirm the evaluation methodology (hold-out set, cross-validation, offline vs. online metrics)

### 2. Before deploying to production

- [ ] Define the monitoring metrics: model drift, prediction distribution, error rate
- [ ] Set alert thresholds — know what degradation looks like before it happens
- [ ] Define a rollback plan: what is the fallback if the model is pulled?

### 3. LLM and AI agent integration

- [ ] Treat prompt injection as a real attack surface; validate and sanitize inputs
- [ ] Monitor token usage and cost — LLM cost scales non-linearly with usage
- [ ] Log inputs and outputs for a sample of requests for quality monitoring
- [ ] Define the failure mode: what does the system do when the LLM returns an unexpected response?

## Escalation

Data incidents involving personal data → Cybersecurity and Legal Data Protection immediately.
Production model failures with business impact → IT Director.
Data governance questions involving GDPR data subject rights → Legal Data Protection.
