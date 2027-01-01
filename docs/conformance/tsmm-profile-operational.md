---
owner: maintainers
last_reviewed: 2027-01-01
applicable_version: 0.24.0
tier: 1
title: TSMM Operational Profile
permalink: /conformance/tsmm-profile-operational.html
parent: Conformance
grand_parent: Documentation
---

# TSMM Operational Profile

## 1. Purpose

The Operational Profile defines a TSMM implementation that can support routine trust-relevant decision flows in a live system.

## 2. Required elements

| ID | Requirement | Applicability | Assessment |
|---|---|---|---|
| O-1 | All Minimal Profile items are satisfied | Required | Manual evidence review |
| O-2 | A governance context is defined and linked to at least one policy | Required | Manual evidence review |
| O-3 | At least one profile with associated requirements is defined | Required | Manual evidence review |
| O-4 | Lifecycle events are defined for at least suspension, revocation, or expiry for applicable entities or artifacts | Required | Manual evidence review |
| O-5 | At least one verification process is defined with a method and result | Required | Manual evidence review |
| O-6 | At least one threat or failure mode relevant to the system is documented | Required | Manual evidence review |
| O-7 | Trust decisions reference the policies that produced them | Required | Manual evidence review |
| O-8 | Effects are differentiated (i.e., the system distinguishes allow, deny, downgrade, or route as appropriate to the use case) | Required | Manual evidence review |
| O-9 | A discoverable publication pattern exists for trust-relevant system state, profile references, or evaluation outputs | Required | Manual evidence review |

The requirement IDs above are stable within this profile revision. The
self-assessment checklist mirrors these obligations. A mandatory item cannot
be marked N/A; a conditional item is N/A only when evidence establishes its
condition is false. A missing or unverified item cannot establish conformance.
Manual review evaluates the implementation evidence; schema validation alone
does not establish tier conformance.

## 3. Suitable use cases

- trust registry operations
- credential verification systems
- delegated action controls
- consumer trust-signal handling
- publication-oriented agent and service profiles that need downstream assurance review

## 4. Operational expectations

An implementation claiming the Operational Profile should be able to show, in machine-readable or replayable form, at least the following:

- which operator or publisher is accountable for the described system surface
- which policy or profile bundle governs the published trust posture
- where evidence and assessment references live
- how revocation, expiry, or suspension state is surfaced to downstream consumers

The required publication surface need not be publicly accessible on the
Internet; it must be discoverable by the intended authorized downstream
consumers. Record its access boundary, publisher and relevant state, profile
or evaluation output references. Absence of such a surface blocks the
Operational claim; privacy or access restrictions do not remove the obligation.

## 5. Outcome

An Operational Profile implementation can do real work without pretending runtime legitimacy is solved by vibes and a dashboard.
