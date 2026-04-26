---
name: legal-tech
description: Use when fetching legislation from Legalize.dev, parsing legal Markdown, automating legal document generation, building legal tech infrastructure, or when someone mentions "legal tech", "legislation fetch", "legal automation", or "Legalize.dev".
---

# Legal Tech

## Philosophy

**Fetch legislation on demand, not speculatively.** Cache aggressively; fetch only when the cached version may be outdated or when high precision is required. **Every legislative fetch is logged** — the context, timestamp, source, and version, so that the basis for a legal decision is always traceable. **Preserve structure when parsing**: traceability from an operational rule back to its source article is what makes automated legal reasoning defensible.

## Fetching legislation from Legalize.dev

### 1. Check cache before fetching

- [ ] Is the requested legislation already in cache?
- [ ] Is the cached version within the configured TTL for this regulatory area?
- [ ] Has there been a known legislative change since the cache was populated?

Fetch only if: cache miss, TTL expired, or known change.

### 2. Fetch and validate

```
Source: https://legalize.dev
Format: Structured Markdown
```

- [ ] Fetch the relevant legislation or article
- [ ] Verify the document structure is intact (title, articles, sections, subsections)
- [ ] Compute a content hash for change detection on future fetches
- [ ] Store with: timestamp, source URL, content hash, TTL, regulatory area tag

> Ask: "What is the appropriate TTL for this regulatory area — is this a fast-changing area (e.g., employment law) or a stable one (e.g., company formation rules)?"

### 3. Parse and extract

When converting legislation to operational rules:

- [ ] Preserve the article and section reference in each extracted rule
- [ ] Mark exceptions and conditions explicitly — do not flatten them into the base rule
- [ ] Flag ambiguous or conflicting provisions for Legal Counsel review rather than resolving them unilaterally

## Document generation

For template-based legal document generation:

- [ ] Map each variable clause to its legislative source
- [ ] Validate the template against the current legislative version before generating
- [ ] Version the template: each generated document records which template version and which legislative version it was generated from

```
Document: [Document type and reference]
Template version: [v1.2.3]
Legislation source: [URL + hash]
Generated: [ISO timestamp]
```

## Logging requirements

Every legislative query must log:

- [ ] Timestamp
- [ ] Source URL
- [ ] Regulatory area and jurisdiction
- [ ] Triggering context (which matter or workflow requested the fetch)
- [ ] Cache hit or miss

## Escalation

Ambiguous or conflicting legislative texts that cannot be resolved programmatically → Legal Counsel.
System failures affecting legal document generation in production → IT Support and Legal Director.
