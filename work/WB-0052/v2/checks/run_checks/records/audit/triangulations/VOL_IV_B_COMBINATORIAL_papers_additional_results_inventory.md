# Additional-result inventory for the two separate topics

Prepared 2 December 2026 by GPT-6 Astra Pro; separate reasoning-effort setting not exposed. The statuses below distinguish a proof read, an independent numerical check, and an item merely located. This is not a claim that every nearby manuscript question is solved.

## New strengthening prepared in this run

| Item | Mathematical content | Status and recommended use |
|---|---|---|
| T1–T2 | The complete simultaneous triangulation and subgroup-typing configuration for every m≥1 with gcd(m,6)=1; genus 24m²+1; congruence exactly at m=1 | Original proof audit complete; full finite checks at 1,5,7,25 and expected failures at 2,3. Root’s independent statements-only re-proof is outstanding. Central result of the triangulation revision if that check succeeds. |
| T3 | Simultaneous regular unramified reduction covers for d|m, degree (m/d)², compatible with θ, λ and f | Direct proof complete; not separately certified by a covering-enumeration program. Natural corollary explaining the geometry of the family. |
| T4 | ker ρ_m = Γ(12)∩Γ′(m) | Direct integral affine proof complete. Identifies the genus-one factor with Babei–Fiori–Franc’s known isogeny subgroup. Credit this as a source-comparison identification; do not claim the affine family itself as new. |

## Earlier triangulation-side material

| Earlier identifier / source | Content recovered | Assessment |
|---|---|---|
| RESEARCH_SA04:A2-noncongruence; sections/A234.tex | Triangular torus family with m² vertices, local valence 6, oriented group order 6m², full group order 12m², trivial centralizer; m≥4 is noncongruence by the fixed-level bound | Proof read. This is a useful diagnostic showing why a nontrivial scalar quotient matters, but it does not meet the later marginal restriction. The genus-one affine input has older literature and should not be sold as a standalone new construction. |
| RESEARCH_SA04:A2-pinned; notes/A2_margin.md | The pinned group assumptions imply B∩N=T | Proof read. Grothendieck’s cote79/scan270 already contains the repaired argument. Use a credited lemma if needed, not a new headline theorem. |
| RESEARCH_SA04:A2-congruence-test; sections/A234.tex | For a normal triangular modular quotient of type {3,n}, congruence is equivalent to factoring through the principal level-n quotient; finite relator test | Proof read. This is the Hsu/Wohlfahrt criterion in the present notation. Cite known results and explain the specialization. |
| RESEARCH_SA04:A2-envelope; sections/A234.tex | The primitive-vector additive envelope for Z or Z/n, using sign and determinant-one pair relations, is the ordinary rank-two module | The Euclidean reduction and integral-lift proof were read and appear sound. Restrict to the stated rings. No current novelty claim established; an independent re-proof and literature comparison would be required before adding it. Not needed for the noncongruence family. |
| RESEARCH_SA04:A2-distance-conditional; sections/A234.tex | Under the stated regularity, complete-three-clique and centralizer hypotheses, a twisted triangle/edge-in-a-star criterion is equivalent to distance at most three; distance-two classification isolates the octahedron | Proof read and no immediate defect found. Keep the hypotheses explicit and obtain a fresh independent re-proof before promotion. It clarifies the source’s local geometry, but adding it would broaden the revised paper. |
| RESEARCH_SA04:A2-distance-counterexample; sections/A234.tex and code/a234_verify.py | A PSL2(F13) coset map with 156 vertices, 546 edges, 364 faces, valence7 and genus14; a centralizer-related twist has distance7 and no triangles | Exact matrices and claimed counts located; the source calculation was not independently rerun in this audit. Treat as a candidate, not a certified result of this run. A separate exact coset/graph implementation is required if included. |
| TRI-faithful-typing; volume ledger | Faithful simultaneous geometry and subgroup-typing bookkeeping | Metadata traced to the current construction. No independently stronger theorem identified beyond the m=5 result and the new arbitrary-m strengthening. |
| Cote79/scans160–189 and K79-11/K79-12 notes | General extension data, commutant-normalizer correspondence, strictness and local-star conditions | These give definitions and proof obligations, including the distinction between an abstract central group and its faithful permutation image. Full reconstruction/classification is not established by this finite family. |

For the PSL2(F13) candidate, the recorded matrices are x=((0,1),(12,0)), y=((1,4),(9,11)), z=(xy)⁻¹=((4,11),(12,4)), and a=((1,2),(12,12)); U=⟨z⟩ and λ(gU)=gaU. These data are included only to make the pending verification precisely recoverable, not to certify the old numerical assertions.

## Earlier operations-side material

| Earlier identifier | Content | Assessment |
|---|---|---|
| B3-profinite | The 256-element witness and preservation of its binary commutator invariant | Rechecked analytically and exhaustively by independent matrix enumeration in this run. Public v2 also contains the already-known-source continuum-index deduction. |
| B3-actions | Distinguishes generating systems, simultaneous inner-conjugacy classes and full-automorphism classes | Conceptually essential. Do not identify these three actions; their sizes for A4 are 96,8,4. The present proof of the outer index does not need the free profinite group’s trivial centre. |
| B3-presentation | Universal free-product relation and the S3 semidirect product | Rechecked. The power-only completed product surjects to N, and only the semidirect product surjects to E. The full kernel is still not described. |
| B3-formulas | Six coordinate inversions and correction of the transposition in a proposed commuting relation | Rechecked directly. The (02) relation is false; the (01) relation holds. |
| B3-exponents / B3-L8 | Finite exponent reduction; C5² detects a profinite-power operation absent from the discrete image | Rechecked mathematically. The old numerical counts 480 generating pairs and discrete orbit240 were located but not independently enumerated in this run, since the determinant argument already proves the required distinction. |
| B3-A4 | Exact faithful images on the three tetrahedral sets | Independently reproduced: 110592,48,24. The 96-,8-,4-element source counts themselves are earlier material. Abstract identification of the largest image is not presently proved. |
| DOSSIER_COMBINATORIAL_2 D18-136 through D18-142 | Crosswalk entries for presentation, exponents, profinite obstruction, A4 and inversion formulas | These are ledger aliases/supporting dossier records, not automatically distinct results or independent checks. |

## Deliberate exclusions and remaining reading

No RH or Dirichlet-GRH hypothesis is needed. No bridge theorem links the two topics. No minimality, classification of all homothety groups, complete universal kernel, or generation result for a Grothendieck–Teichmüller subgroup is claimed.

The controlling public operations manuscript and held-back triangulation manuscript were read in full. Directly relevant frozen source ranges were read, but the full 52-file collection of cote79/cote85 reading notes was not. K79-09, K79-11, K79-12, K85-06 and K85-07 mathematical notes were read fully; other note packets were header-inventoried or only partially read. The separate reading manifest records this boundary. Hua’s primary modernized volume and additional general reconstruction questions require further source work before any corresponding novelty or completeness claim.
