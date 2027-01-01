---
owner: maintainers
last_reviewed: 2027-01-01
applicable_version: 0.24.0
tier: 1
title: TSMM Minimal Profile
permalink: /conformance/tsmm-profile-minimal.html
parent: Conformance
grand_parent: Documentation
---

# TSMM Minimal Profile

## 1. Purpose

The Minimal Profile defines the smallest TSMM implementation that still counts as an operational trust system.

## 2. Required elements

| ID | Requirement | Applicability | Assessment |
|---|---|---|---|
| M-1 | At least one actor entity with a defined type and identifier is present | Required | Manual evidence review |
| M-2 | At least one role is attached to an entity | Required | Manual evidence review |
| M-3 | At least one bounded authority is linked to the actor’s role | Required | Manual evidence review |
| M-4 | At least one policy governing a trust decision is defined | Required | Manual evidence review |
| M-5 | At least one trust decision with a defined outcome is present | Required | Manual evidence review |
| M-6 | At least one effect is linked from the trust decision | Required | Manual evidence review |
| M-7 | All JSON instances validate against the applicable TSMM schema without errors | Only if the implementation uses TSMM JSON instances | Manual; validate actual JSON instances against applicable schema |

The requirement IDs above are stable within this profile revision. The
self-assessment checklist mirrors these obligations. A mandatory item cannot
be marked N/A; a conditional item is N/A only when evidence establishes its
condition is false. A missing or unverified item cannot establish conformance.
Manual review evaluates the implementation evidence; schema validation alone
does not establish tier conformance.

## 3. Suitable use cases

- early design work
- conceptual mapping exercises
- low-risk informational flows
- architecture comparison work

## 4. Not yet expected

The Minimal Profile does not require formal assessment, explicit evidence packaging, or threat modeling. It is intentionally lean.

## v0.19.0 runtime governance obligation

This profile now recognizes the runtime assurance layer introduced in TSMM v0.19.0. Implementations that evaluate operational effects should use the Runtime Governance Envelope and Decision Receipt artifacts where applicable.

Minimum expectation by profile maturity:

- **Minimal:** identify actor, requested effect, and trust boundary.
- **Operational:** bind the decision to authority, policy, and evidence.
- **Assured:** emit a decision receipt with review path and revocation-state evidence.
- **Agentic:** evaluate delegation chain, revocation freshness, and effect scope before execution.

Reference: `docs/conformance/runtime-governance-test-profile.md`.
