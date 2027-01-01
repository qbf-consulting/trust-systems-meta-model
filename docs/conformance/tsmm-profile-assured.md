---
owner: maintainers
last_reviewed: 2027-01-01
applicable_version: 0.24.0
tier: 1
title: TSMM Assured Profile
permalink: /conformance/tsmm-profile-assured.html
parent: Conformance
grand_parent: Documentation
---

# TSMM Assured Profile

## 1. Purpose

The Assured Profile defines a TSMM implementation with explicit evidence, assessment, and stronger governance traceability.

## 2. Required elements

| ID | Requirement | Applicability | Assessment |
|---|---|---|---|
| A-1 | All Operational Profile items are satisfied | Required | Manual evidence review |
| A-2 | An evidence package is present and linked to at least one requirement, control, or claim | Required | Manual evidence review |
| A-3 | At least one structured assessment is defined with a method and a result | Required | Manual evidence review |
| A-4 | Verification inputs and outcomes are traceable to specific trust decisions | Required | Manual evidence review |
| A-5 | Controls are explicitly mapped to threat classes or failure modes | Required | Manual evidence review |
| A-6 | A human review, remediation, or exception escalation path is defined | Required | Manual evidence review |
| A-7 | Evidence is sufficient to reproduce or audit the assessment result without relying solely on declarative claims | Required | Manual evidence review |

The requirement IDs above are stable within this profile revision. The
self-assessment checklist mirrors these obligations. A mandatory item cannot
be marked N/A; a conditional item is N/A only when evidence establishes its
condition is false. A missing or unverified item cannot establish conformance.
Manual review evaluates the implementation evidence; schema validation alone
does not establish tier conformance.

## 3. Suitable use cases

- high-assurance trust registries
- agent governance in rights-affecting contexts
- conformance and assurance hubs
- regulated trust ecosystems

A-7 requires an assessment result that can be independently audited or
reproduced by an authorized reviewer using inspectable evidence. It does not
require every evidence artifact to be public or every method to be automated.
An unsupported assertion or inaccessible evidence without a permitted
review path does not satisfy the requirement.

## 4. Outcome

An Assured Profile implementation is designed for ecosystems that need evidence-backed confidence rather than decorative certainty.
