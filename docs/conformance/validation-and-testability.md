---
owner: maintainers
last_reviewed: 2027-01-01
applicable_version: 0.24.0
tier: 1
title: Validation and Testability
permalink: /conformance/validation-and-testability.html
parent: Conformance
grand_parent: Documentation
---

# Validation and Testability

## Catalog completeness

Binding and graph validation discover published artifacts from the repository catalog rather than relying on a hand-maintained target list. A new binding under `bindings/*/tsmm-*-binding.json`, or a graph-shaped JSON artifact under `examples/`, therefore enters the validation boundary automatically. Every binding must declare its contract, maturity, constraint set, and referenced supporting artifacts.

TSMM should be testable as a model, not only readable as documentation. The current validation layer is intentionally lightweight, but it is designed to catch structural drift before it turns into interpretive drift.

## Validation entry points and evidence

Run `python -m pip install -r requirements-dev.txt` before validation.

| Command | Scope | Evidence |
|---|---|---|
| `make validate` | Full repository checks in `scripts/validate_all.py` | `artifacts/validation/latest.json` |
| `make candidate-check` | Full repository checks, Mermaid validation, Candidate evidence writer | `artifacts/validation/latest.json` and `artifacts/candidate/candidate-readiness.json` |
| TSMS release qualification | Exact pinned components and release-specific evidence | Release receipt and qualification artifacts |

The ordered `checks` list in `scripts/validate_all.py` is the authoritative
inventory for the repository runner. It stops at the first failing check.
The report records executed checks only; a failed or incomplete run is not
Candidate readiness. Do not use the smaller structural profile to infer
that all checks ran.

The current runner includes examples, bindings, test vectors, YAML models,
graphs, registry, documentation, schema coverage, governance, portfolio
relationships, semantic projections, external conformance profile integrity
and its regression tests, tier-conformance document parity, TSMS baseline, drift and lineage, end-to-end and
renewal transactions, composite-authority lifecycle, temporal composition,
decision resolution, historical and successor qualification, and version
consistency. Consult the runner for the precise check IDs and commands.

`validation/conformance/tsmm-validation-profile.json` records the lightweight
structural subset only. It is not the Candidate gate or a tier-conformance
coverage map. Neither repository validation nor pinned stack qualification
independently evaluates an external adopter's conformance claim.

## Design intent

This layer does not claim external certification. It does something more immediate and more useful for an evolving reference model: it verifies that the catalog, examples, bindings, and documentation still fit together coherently after each increment on the main branch.
