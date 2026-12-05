# Audit of the elementary-operations paper

Prepared by GPT-6 Astra Pro, 2 December 2026. A separate reasoning-effort setting is not exposed. This is original audit work, not a manuscript and not a blind re-proof: the writer read the supplied proofs before checking them. The independently written finite programs use different concrete encodings from the published tetrahedral calculation.

## Baseline and conclusion

The controlling public baseline is `OUR_PAPERS/public/2612.00006v2/grothendiecks_elementary_operations_profinite_automorphisms.tex`. Version 2 already contains the continuum-index deduction from Roman’kov and the corrected domains of the universal continuous maps. These must not be presented as discoveries of the present run. I found no mathematical failure in the current statements or their proofs. The finite computations were reproduced independently, including all generating pairs and all power operations on the three peripheral bases.

The principal remaining editorial duties are attribution and scope. Abstract properness and infinite index follow from the established pro-p automorphism theorem together with lifting. The explicit binary matrix witness and the complete faithful image on 96 tetrahedral generating pairs are separate, concrete contributions. The full elementary-group presentation and a classification of its finite orbits remain open here. There is no proved bridge making this result and the simultaneous-triangulation family one theorem.

## 1. Definitions and topology

Each pair among x, y, (xy)^(-1) is a free profinite basis. Hence independent powers with unit exponents define automorphisms, with reciprocal exponents giving the inverse. The signed S3 rule preserves the peripheral product relation; the odd permutations reverse and invert the peripheral entries. Its mod-two abelianized action is faithful.

The closure in the definition of E is material. For a finite target H, the action on epimorphisms factors through a finite characteristic quotient: intersect all open normal subgroups of index at most |H|. There are finitely many because the source is topologically finitely generated. Thus a finite-valued invariant preserved by the generators remains preserved by E. This step does not rely on an unproved assertion about abstractly generated and topologically generated groups coinciding.

## 2. Binary matrix witness

Let H be the upper-unitriangular binary 5-by-5 matrices whose first superdiagonal is (a,a,b,b). The first-superdiagonal coordinates add under multiplication, so the imposed equalities are stable. The eight remaining binary parameters give order 256. The four-dimensional subgroup supported at positions 24, 14, 25, 15 is elementary abelian and normal; call it D. Direct multiplication in the quotient gives H/D ≅ C4 × C4.

For any generating pair, the first-superdiagonal images generate F2². The 24-entry of the commutator is their determinant and hence equals 1. The commutator therefore has the form K(d,g,e), supported at 24, 14, 25, 15, with 24-entry 1. Conjugation by an element with parameters a,b sends

    (d,g,e) ↦ (d+a, g+b, e+ag+bd+ab).

It follows by expansion that e+dg is invariant. Conversely a,b can assign d and g arbitrarily, after which that invariant determines e. The eight possible commutators thus split into exactly two conjugacy classes, each of size four.

Writing M=I+N gives M⁴=I+ab E15. These fourth powers are central, and some are nonidentity, so the exponent is exactly eight. Every odd power of M differs from M or M⁻¹ by a central factor. Inverting one member of a pair changes its commutator by conjugacy and inversion. Replacing the pair by another peripheral basis has the same effect. Consequently the binary invariant survives independent unit powers in **each** of the three peripheral bases, as well as signed permutations. The argument does not assume that a power operation in the basis {y,(xy)⁻¹} acts coordinatewise on {x,y}.

For X=I+E12+E23 and Y_t=I+E34+E45+tE25, the commutator has (d,g,e)=(0,1,t). Conjugates and products of this commutator supply all four basis vectors of D. The two images generate C4², proving that both pairs generate H and that their invariants are 0 and 1. Simultaneous conjugation preserves the invariant, so the separation descends to inner-conjugacy classes.

The delivered program verifies this with actual binary matrices and a multiplication table. It tests generation by subgroup enumeration for every one of the 65,536 ordered pairs, then cross-checks the determinant criterion. Exactly 24,576 pairs generate. Their elementary orbits have sizes 12,288 and 12,288; the invariant takes exactly one value on each. All 1,179,648 choices of two odd exponents, peripheral basis and generating pair were checked. A deliberately coarser 24-entry invariant takes value 1 on both witnesses and fails to separate them, as expected.

## 3. Full automorphisms and the index

Lubotzky’s Proposition 7.3 applies to epimorphisms from a finite-rank free profinite group onto a fixed finitely generated **profinite** target. Its proof, not only its statement, was inspected. Applied to the two finite epimorphisms above, it puts them in one full-automorphism orbit. This yields the explicit properness witness and the outer properness witness.

Let Φ be the free pro-2 quotient of rank two. The same proposition, now applied to q and βq for β∈Aut(Φ), gives the surjection Aut(F̂2)→Aut(Φ). In this quotient every power operation depends only on its exponent in Z2*, which is topologically generated by −1 and 5. The image of E is therefore topologically finitely generated. The assertion is made for this one pro-2 image; the global profinite unit group is not asserted to be finitely generated.

Roman’kov’s Corollary 2 states that Aut(Φ) is not topologically finitely generated. The full English article was retrieved, and the statement page was also rendered to check that the rank condition is n≥2; the OCR misreads the inequality. A finitely generated closed subgroup of finite index would make the ambient profinite group finitely generated after adjoining finitely many coset representatives. Thus the elementary image has infinite index.

Inn(Φ) is a continuous image of the two-generated group Φ. If Out(Φ) were finitely generated, lifts of its generators together with generators of Inn(Φ) would generate Aut(Φ). This contradiction establishes the outer infinite-index argument. No centre-triviality assertion is needed.

The automorphism and outer-automorphism groups are countably based profinite groups, and the elementary images are closed. Their infinite coset spaces are compact metrizable spaces without isolated points: one isolated point would, by transitivity, make every point isolated and compactness would make the space finite. Nested binary splitting of nonempty clopen subsets gives at least continuum many points; second countability gives at most continuum. The precise indices follow. The proof does not identify a group structure on a nonnormal coset space.

The same fixed-prime reasoning applies to Roman’kov’s free metabelian pro-p theorem and to every free pro-p rank-two quotient. This is already stated in public version 2. The principal mathematical source is Roman’kov (1993, Corollary 2, p. 728; proof p. 732); the metabelian statement is the theorem on p. 728. These are known inputs, not freshly proved theorems of this audit.

## 4. Discrete and universal operations

Substitution in the three displayed elementary automorphisms recovers inversion, interchange, and a Nielsen transvection. Satoh’s Theorem 2.1 gives generation of Aut(F2). All coordinate powers act trivially on mod-two abelianization, whereas signed S3 maps isomorphically to GL2(F2). The normality of the power subgroup then proves both the discrete reduction-kernel assertion and E=N⋊S3 for the closed power subgroup N.

The nontrivial word in the universal free product is (ab)², where a and b are the two involutions specified in the published proposition. Direct substitution shows that their images commute. The word is reduced and nonidentity in the abstract free product. In the profinite product, reduction of selected unit coordinates modulo 3 maps a and b to two reflections of the dihedral group of order eight, where (ab)² is nonidentity. This correctly proves noninjectivity after completion.

The **power-only** free profinite product maps onto N. Its semidirect product with S3 maps onto E. Any version stating that the power-only product maps onto E must be corrected; public version 2 has already made this correction.

All six coordinate-inversion formulas were checked by solving the peripheral product relation after the chosen inversion. Conjugation by the signed transposition (01) gives the other coordinate inversion and commutes with the first. The analogous (02) assertion is false: the resulting images of x under the two compositions are different reduced words, and their abelianized exponent vectors already differ modulo three. This is a source-formula correction, not a computation-dependent claim.

For finite groups, powers factor through units modulo the exponent. Exponent dividing six therefore gives the same discrete and profinite elementary image. On C5², powering one basis vector by a unit congruent to 2 mod 5 gives determinant 2, outside the reductions of integral determinants ±1. The latter is a supporting example, not a new general theorem about Nielsen equivalence.

## 5. Tetrahedral computation

The supplied proof uses an affine model over F4. The independent program here constructs A4 as the even permutations of four letters. It enumerates all generating pairs, the inner and full-automorphism equivalence classes, the elementary action, and the complete closure of its generating permutations. No external group-theory package or stochastic group-order routine is used.

| Quantity | Reproduced value |
|---|---:|
| Ordered generating pairs | 96 |
| Each of the four ordered peripheral order types | 24 |
| Simultaneous inner-conjugacy classes | 8 |
| Simultaneous full-automorphism classes | 4 |
| Faithful elementary image on 96 pairs | 110,592 |
| Image on 8 classes | 48 |
| Image on 4 classes | 24 |
| Stabilizer-chain factors for the largest action | 96, 72, 4, 4 |

The quotient-module argument identifies the last two images with GL2(F3) and PGL2(F3), respectively. The 110,592-element group is not identified with either quotient action; the program includes that false identification as a negative control. An abstract structural identification of that larger group is not claimed.

## 6. Reproducibility and boundaries

Both delivered scripts were copied into new empty temporary directories and executed with no source files copied alongside. Their JSON outputs agreed with the stored outputs; exact script and stdout hashes are in `VOL_IV_B_COMBINATORIAL_papers_clean_rerun.json`. The operations run took about four seconds in the recorded environment. The programs use only Python’s standard library.

This audit checked all proofs of the controlling operations manuscript, but does not independently re-prove Roman’kov’s external theorem or the full body of map-operation literature. Jones’s commutator and tetrahedral-class discussions, Satoh’s Nielsen generator theorem, Lubotzky’s lifting argument, and Roman’kov’s statement and article were inspected at the locators in the external-source register. Jones (1985) and Jones–Streit–Wolfart (2010) were not freshly reopened in this pass; they remain background locators inherited from the supplied manuscript. No mathematical claim here relies on a search result snippet.

## References inspected as proof inputs

Jones, G. A. (2013). *Regular dessins with a given automorphism group*. arXiv:1309.5219v1. First Example 3.3, p. 4, and §7, p. 11. https://arxiv.org/abs/1309.5219

Lubotzky, A. (2011). Dynamics of Aut(F_n) actions on group presentations and representations. In B. Farb & D. Fisher (Eds.), *Geometry, Rigidity, and Group Actions* (pp. 609–643). University of Chicago Press. arXiv version 1109.0155v2, §7, pp. 25–27. https://arxiv.org/abs/1109.0155

Roman’kov, V. A. (1993). Infinite generation of automorphism groups of free pro-p groups. *Siberian Mathematical Journal, 34*(4), 727–732. https://doi.org/10.1007/BF00975176

Satoh, T. (2012). *First cohomology groups of the automorphism group of a free group with coefficients in the abelianization of the IA-automorphism group*. arXiv:0901.0589v3, §2.2, Theorem 2.1. https://arxiv.org/abs/0901.0589
