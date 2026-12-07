---
owner: maintainers
last_reviewed: 2026-12-07
applicable_version: 0.26.0
tier: 2
title: Bilateral Commitment Model Assessment
permalink: /bilateral-commitment-assessment.html
parent: Documentation
---

# Bilateral commitment model assessment

Informative assessment of TSMM at `746b7c7bdc2dd54bef03095289c057481f26c61b`, against the synthetic procurement commitment examined in DTFC's bilateral worked composition. No canonical concept, invariant or identifier is changed.

## Model representation and counterexamples

Represent buyer and supplier as separate Actor/principal pairs, with separate Authority/Delegation chains, Policy and VerificationProcess instances, and separate Trust Decisions. Each candidate decision refers to an exact Effect candidate. The intended bilateral commitment requires agreement to the same material effect, including offer version, amount, currency, counterparties and task/transaction identifiers. Agreement equality is an application composition predicate, not an inferred property of two permit decisions.

| Required distinction | Existing representation | Counterexample and disposition |
|---|---|---|
| Independent principal/agent chains | Two Actor/Authority/Delegation compositions, TSMM-AAC-01/04 | Buyer permit with absent supplier mandate cannot establish supplier authority; adequate |
| Common offer version and material action | Effect candidate and exact immutable digest, AAC-02/05 | Individually valid approvals over different offer revisions cannot compose into agreed commitment; adequate through exact-effect binding and an explicit application predicate |
| Negotiation, approval, commitment, execution and reconstruction | Distinct verification/effect events, evaluated_at and separate historical reconstruction time, AAC-03/08 | Valid negotiation-time check does not establish admission-time authority; adequate conceptual distinction, not a defined transport choreography |
| Current revocation and attenuation | Lifecycle state plus bounded delegation, AAC-03/04 | Supplier revocation blocks the new supplier exercise despite buyer permit; adequate |
| Unsupported or unenforced condition | Material Unresolved Condition, DR-03; AAC-06 | Workflow progress or peer agreement cannot resolve missing authority; adequate |
| Decision versus observed effect | Trust Decision and Effect with evidence, AAC-07/08 | Authentic successful decision with absent effect cannot establish execution; adequate distinction, effect observation remains implementation-owned |
| Changed basis | DR-02 categories | Fresh evidence changes a result without constituting a new grant; adequate |
| Non-transitive recognition | AAC-04A and DR-01 | Recognition/endorsement of one actor does not authorize the peer; adequate non-amplification boundary |

The positive control uses two complete, current, competent chains and identical material effect digests. Vary only one party's version/digest: both local decisions can remain individually valid while the composed commitment is invalid. The model can retain that state without inventing another Authority primitive. A local refusal may be correct execution; assessing every refusal as ceremony failure would be a false negative. A missing observation remains unresolved rather than being treated as evidence of either success or harm.

## Adequacy determination

The examined scenario demonstrates no need for a new metamodel concept. Existing concepts can represent the required distinctions, and existing invariants prohibit the examined authority amplification and wrong-effect inferences. This is a source-based conceptual adequacy result, not execution of a bilateral protocol or independent semantic acceptance. The existing YAML fixtures remain single-exercise fixtures and do not establish the application-level equality predicate. No automatic TIS schema or downstream release follows.

## TIS projection boundary

At TIS `86ebef5045aa20c272805769530c1ab52a30b788`, `governance/authority-at-commitment.schema.json` and `docs/authority-at-commitment.md` describe principal/actor, mandate and exact-action digests, evaluated time, policy, constraint results, approval and evidence. `decision/decision-resolution-evidence.schema.json` separately carries changed bases and unresolved conditions. These are informative alignment edges; they are not ARPA record aliases or proof-suite contracts.

No ARPA-to-TIS adapter or round-trip is introduced or verified here. In particular, a TIS decision cannot be relabelled an ARPA signed receipt: proof, issuer competence, status provenance, byte contract and execution evidence are additional obligations. TIS prose permits approval validity ending at evaluation time (`later than or equal`), whereas the ARPA sandbox rejects its proof/record expiry boundary. This is an identified temporal non-mapping, not a demonstrated defect in either independently owned contract. Any future adapter must preserve or explicitly reject the difference rather than claim lossless equivalence. No schema amendment is justified solely for symmetry.

## Evidence and authority

Sources examined: `docs/authority-at-commitment.md`, `docs/decision-resolution-semantics.md`, `examples/authority-at-commitment.yaml`, and the pinned TIS documentation and contracts named above. The DTFC baseline is `bf2d640f311f4108e003d4be1eacac4ff102edd3`; its DTF-013 through DTF-019 provide the existing authority failure propositions. ARPA PR #136's unilateral effect exercise does not establish bilateral operation or portable schema conformance.

Disposition: informative clarification and no model/schema change. Domain policy owns agreement, timing, settlement and redress. Maintainers retain acceptance authority. AI assistance was used; this assessment is not independent review or standard endorsement.
