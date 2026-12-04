# Codex Revision Guardrails — HQC-AKE

Use this file as a hard editing policy for the manuscript.

## Frozen protocol facts

1. M1:
   `(suiteID, IPM_A, ID_B, e_B, N_A, ek_A^E, ct_AB^I)`
2. M2:
   `(ID_B, e_B, N_B, ct_BA^I, ct_BA^E, tau_B)`
3. M3:
   `(tau_A)`
4. K1/K2 are identity-bound MixEncaps contributions.
5. K3 is standard ephemeral HQC encapsulation.
6. A accepts after verifying tau_B and successfully sending M3.
7. B accepts only after receiving and verifying M3.
8. `AcceptA => AcceptB` is false and MUST NOT be introduced.
9. B must use A's identity HQC public key extracted from the validated `IPM_A` received in M1, not a global Alice object.

## Frozen security claims

- session-key indistinguishability
- bidirectional injective origin authentication
- directional KCI under AuthFresh
- secure-erasure PFS for historical FullMatch sessions under the stated erasure/exposure conditions
- no unrestricted FullStateReveal claim
- no general KGC-compromise resilience claim
- Stage 5 = post-session symbolic robustness only

## Proof-language rules

- classical ROM = primary computational proof
- QROM = proof requirements and open proof steps in Section 6.6 (D-028)
- Treat the HQC-KEM QROM IND-CCA2 requirement as open for the manuscript's interface until matching primary evidence has been verified
- Tamarin is symbolic verification, not computational proof
- `Fresh -> HH1 or HH2 or HH3` is an exposure-accounting statement; computational hiding comes from later lemmas

## Novelty rules

Until PQNoise and ePrint 2026/1992 are fully checked:

DO NOT write:
- first to mix a long-term secret with KEM randomness
- first randomness-hardening KEM AKE
- first three-message KEM-authenticated AKE
- KCI/PFS as novel security notions
- multi-source key schedule as a standalone novelty claim

Allowed provisional framing:
- HQC-specific sender-side identity-bound encapsulation
- complementary exposure dependencies of K1/K2/K3
- integration with KGC-assisted identity management
- unified exposure-aware proof and implementation evidence

## Editing rule

If a requested language change changes a theorem, assumption, freshness condition,
protocol ordering, exposure relation, acceptance event, or novelty claim, STOP and flag it
instead of silently editing.
