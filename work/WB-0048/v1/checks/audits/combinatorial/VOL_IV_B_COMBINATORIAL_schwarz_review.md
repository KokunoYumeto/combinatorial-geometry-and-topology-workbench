# Schwarz operations: proof and reader review

Date: 2026-11-30. Writer/checker: GPT-6 Astra (OpenAI; reasoning effort not exposed by runtime). This is an original current-run audit, not a copy of a source report.

## Exact mathematical review

Theorem A was checked against the entire printed proof. Matrix multiplication preserves the two equalities on the first upper diagonal. The subgroup D is elementary abelian of order 16, its displayed conjugation law is correct, and the quotient has the two cyclic order-four coordinates claimed. For a generating pair, the (2,4) commutator entry is the nonzero determinant of the first-diagonal images. The invariant e+dg is both invariant and complete on the resulting eight commutators. The two displayed pairs generate D by conjugation and generate the quotient, so the proof establishes generation without enumeration.

The fourth-power calculation uses the unique length-four path through a strictly upper triangular 5 by 5 matrix: M^4 = 1 + ab E15. This is central, so an odd power differs from the element or its inverse by a central factor. The commutator comparisons were checked for every peripheral basis. The finite action is continuous through a characteristic finite quotient, which justifies taking closure. Gaschütz–Lubotzky transitivity has exactly the required finite two-generated target hypotheses. Simultaneous-conjugacy invariance proves the outer assertion without any assumption that all inner automorphisms lie in the elementary group.

An early draft in this run had the wrong conjugator in the identity for [b,(ab)^-1]. This was corrected before the final build: with [a,b] = aba^-1b^-1, the correct expression is (ab)^-1 [a,b] (ab). The separate free-word program confirms it and all the other displayed identities. This was an error in our draft, not an attributed error in the research source or manuscript.

The discrete Nielsen words RPR and CRP were reduced explicitly. The mod-two action distinguishes the signed S3 from the power subgroup, establishing the split and exact kernel. The universal relation abab is a nonempty reduced word in two free-product factors; a finite dihedral quotient detects it in the profinite free product as well. The quotient used to detect this word only needs to be a quotient of the free-product factor; no unstated extension of that map over the full semidirect product is assumed.

The six inversions follow by solving the product-one relation. The two disputed compositions have distinct exponent vectors already modulo three. This resolves the literal transposition (02) on scan 094, while preserving the valid independent-coordinate assertion involving (01). The compact-to-discrete retraction issue on scan 088 is background: the continuous target is the profinite free product, not the infinite discrete free product.

For the tetrahedral systems, the generating-pair criterion in the affine group over F4, the four commuting lifts per nonzero multiplier vector, and the free inner action give 96 and eight. The centralizer argument gives 24 distinct automorphisms, and the generating-pair bound gives no more than 24. The odd Frobenius permutation acts by inversion on the C3 quotient, yielding four lines. The quotient operation images are GL(2,3) and PGL(2,3), with orders 48 and 24. The complete printed breadth-first enumeration proves the 96-point image order; its closure argument does not depend on a heuristic or random algorithm. The base indices 0, 1, 2, 18 and their printed affine pairs were matched to the actual lexicographic list. The stabilizer indices are 96, 72, 4, 4 and their product is 110592.

The exponent statement in the paper is elementary. The larger source item also contains the characteristic exponent quotient and the A4, S4, A5, S5 exponent/unit table. These were checked directly here: the closed power relation is invariant under automorphisms by continuity, the exponents are 6, 12, 30, 60, and the corresponding unit groups are C2, C2^2, C2 times C4 and C2^2 times C4 by the Chinese remainder theorem. Those known computations do not require a separate paper.

## Independent checks

The inventory worker received only the statement and witnesses before proving the main theorem. Its completed proof is `audits/inventory/independent_B3/VOL_IV_B_COMBINATORIAL_independent_B3_proof.md`. It proves the matrix invariant, witness generation, closure and outer assertions independently. It uses P^-1Q^-1PQ, whereas our paper uses PQP^-1Q^-1. The corresponding commutators are conjugate, and each proof is internally consistent. We incorporated its simpler central-fourth-powers argument after the blind check had finished.

The independent matrix enumeration and independent tetrahedral enumeration are separately recorded under that audit. Only the main theorem is claimed to have an independent theoretical re-proof. The independent tetrahedral check is an exact computation from the statement, including construction and verification of all target automorphisms; it is not described as another full theoretical proof or a proof-assistant check.

## Expert reading

Every theorem, lemma and proposition in the printed paper was read against its proof. All hypotheses used in the arguments are stated. The principal result is genuinely a statement about the full profinite automorphism group and its closed elementary subgroup; it does not replace this group by a pro-p or Grothendieck–Teichmüller group. The universal kernel question is explicitly retained rather than declared solved by one kernel word. The old tetrahedral counts are attributed separately from the image calculation. External facts carry exact locators.

## Newcomer reading

The first page explains the three product-one generators, the two types of allowed change, and the discrete/profinite distinction. The main theorem gives concrete matrices and interprets them as systems and epimorphisms. The proof overview states why central fourth powers make arbitrary profinite unit powers manageable. The matrix calculation is broken into three lemmas before invoking lifting. The computational section specifies the field encoding, the order of the pair list and why the enumeration gives the exact order. The final section says precisely what the proof does not determine. No run ID, private source pathname or ledger key is needed to follow the paper.

## PDF review

The final nine-page PDF was rendered at 110 dpi and pages 1 through 9 were opened as images. Every page is legible, with no clipped display, missing glyph, collision, or broken reference. The code listing fits on page 8. Page 9 contains the methodology and bibliography. A prior overfull conjugacy display was split, and a bibliography underfull line was removed with ragged-right bibliography layout. The final log contains no overfull, underfull, undefined-reference/citation or warning entry. This audit applies to the exact source and PDF hashes recorded in the build manifest.

## Novelty boundary

The known Nielsen, hypermap, commutator and lifting results are cited as known. The bounded search has not located an exact prior source for the elementary unit-power obstruction or the 110592 image order. This is not a claim of priority or an exhaustive proof of novelty. The current Hua volume was checked for overlap in its stated scope. The statement's relation to Stacks is `none`: this paper is finite/profinite group theory and does not purport to add an algebraic-geometry result or a Stacks unit.
