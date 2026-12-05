# Regular affine figures over rings: preparation handoff

Prepared 2 December 2026 by GPT-6 Astra Pro. The separate reasoning setting is not exposed. This is a preparatory audit, not a final manuscript or a claim that every possible relevant archive leaf has been independently rechecked.

## Principal outcome

The strongest coherent paper theme is the arithmetic distinction between a regular abstract incidence structure and its realization by affine supports. The exact polygon-period schemes supply the rank-two parameter space; the integral examples show that incidence can survive every nonzero base change; the weak-axiom counterexamples isolate residue connectivity; the signed-adjoint family now gives an all-odd-level classification of precisely how cells can coalesce into common supports.

The new all-odd-level theorem and full elementary proof are separate files. The statement-only file was sent to the parent before the proof was written, for a genuinely separate reconstruction. All odd levels 3 through 35 and the three-prime level 105 pass direct matrix-group and affine-support enumeration. The new assertion is the support stabilizer calculation and resulting classification. The underlying central-quotient regular maps are classical and must not be presented as new.

## Proposed manuscript spine

1. Define ordinary abstract regular polyhedra, selected affine configurations, full flags, and residue connectivity; distinguish the weak hypotheses from stronger reflection realization hypotheses.
2. Establish the pinned reflection normal form and its finite-order equations, crediting Grothendieck and Hua. State the exact faithful polygon functor and its semicyclotomic parameter schemes.
3. Give the invariant quadratic form and its discriminant/half-discriminant formulas in arbitrary rank. These are useful structural mathematics omitted by the shorter first_run papers. Present recovered source material and known facts as such.
4. Prove the nine universal integral models, with corrected star-polyhedron names and full unit-ideal certificate argument. Explain the characteristic-two and nonreduced characteristic-five fibres.
5. Give the two weak-incidence counterexamples and explain exactly which residue condition repairs the deficient axiom system.
6. Prove the strengthened signed-adjoint theorem at every odd modulus, including point/line/plane stabilizers, partitions of support vertices into abstract edges/triangles, and exact injective levels.
7. Include the finite-étale polygon obstruction as a separate proposition, with its precise functor and hypotheses. It is not interchangeable with the pinned period scheme.

The global Stiefel–Whitney computation is substantial but lies in a different cohomological direction. It should receive an explicit disposition in the inventory; it should not be silently lost. Inclusion as an appendix requires its own independent proof and primary-source comparison, which this preparation has not completed.

## Corrections that must enter the revised paper

### Star-polyhedron labels

First_run regular_polyhedra Table 1 reverses the final two parameter pairs. In the displayed generators, the face rotation \(s_0s_1\) on \(z=0\) has linear trace \(a\). With \(t=2\cos(2\pi/5)\) and \(t'=-1-t=2\cos(4\pi/5)\):

- small stellated dodecahedron \(\{5/2,5\}\): \((a,b)=(t',t)\);
- great dodecahedron \(\{5,5/2\}\): \((a,b)=(t,t')\).

The historical a1_golden.py code uses these correct assignments. The two rows have identical cardinalities, so count-only comparisons cannot detect the table error. The new program checks the face-rotation trace.

### Printed Farey covering-degree error

Stanier (2022), *Regular coverings and parallel products of Farey maps*, Lemma 2.1, printed p. 6, asserts a general degree \(d^3\) for \(n=dm\), with degree 4 whenever \(d=2\). The general assertion is false. For \(m,n>2\), the actual degree is
\[
 [\Gamma(m):\Gamma(n)]
 =\left(\frac nm\right)^3
  \prod_{\substack{p\mid n\\p\nmid m}}(1-p^{-2}).
\]
Thus the reduction from level 15 to level 3 has degree 120, not 125; that from level 8 to level 4 has degree 8, not 4. Direct determinant-one matrix enumeration verifies these two controls. The proof's displayed matrices have determinant \(1-m^2(k^2+rs)\), so arbitrary \(k,r,s\) do not always give determinant one. At level 15, \(m=3,k=1,r=s=0\) already gives determinant 7.

The special prime-power step with a previously present odd prime does have degree \(p^3\); the step \(4\to2\) is exceptional because \(-I=I\) modulo 2. The coprime central double-cover result in Theorem 1.2(ii), printed p. 7, is independent of the faulty general degree and was checked directly by scalar signs. The revised support theorem does not depend on Lemma 2.1.

### Current finite-field classification announcements

A blanket assertion that the finite-field classification is still open is unsafe as of 2 December 2026. Caleb Ji's UNSW seminar of 30 June 2026, Melbourne talk of 8 July 2026, and Michigan seminar of 23 September 2026 announce classification results with John Voight using triangular modular curves. The Michigan announcement explicitly identifies the joint work. I found no written Ji–Voight theorem/preprint in the inspected author lists. Cite the announcements as announcements, without attributing an uninspected precise theorem or claiming they imply the present literal affine-support formulas.

## Primary-source comparison and credit

| Source | Inspected locator | What is already there / consequence |
|---|---|---|
| Grothendieck, Montpellier cote 70 | Source transcriptions and inherited mathematical audit; universal models and weak-axiom questions | Historical source of the coordinate framework; preserve scan-level references, not only the shelfmark. |
| Hua, *Énoncés des notes de travail de Grothendieck démontrés en Lean 4, et questions ouvertes*, v3 | Current PDF §42, pp. 209–212; §66, pp. 335–342; §68, pp. 346–349 | The all-ring closure criterion, integral icosahedral point/face faithfulness, group order 120, universal reflection formulas, pinned normal forms, and invariant-subspace classification are known. No Lean execution was performed in this run. |
| Hua, same | Theorem 42.1, pp. 209–210; Counterexample 42.2, p. 210 | Gives the exact closure equivalence with \(F_n=0\) and corrects the Bézout coefficient. The faithful geometric-order localization and full positive-characteristic semicyclotomic fibre classification remain distinct work. |
| Hua, same | Unnumbered “Pages 93 et 94, fidélité en toute caractéristique,” p. 336, proof p. 337; unnumbered group-order statement pp. 338–339 | Credit these exact statements for the universal icosahedron. They are not Theorem 66.1, which treats the characteristic-five conic. |
| Hua, same | Theorems 66.3–66.4, pp. 340–342; 68.4–68.7, pp. 348–349 | General normal form and several order criteria are already explicit. A broader global family formulation must clearly identify its genuinely additional hypotheses/conclusion. |
| Ji (2023), arXiv:2304.03345 | Primary TeX, §2 and §3.1, Proposition 3.1 | Uses centered reflection coordinates and finite-field reductions of the Platonic groups; does not itself establish arbitrary-algebra literal incidence preservation. |
| McMullen, Monson, and Ivić Weiss (1993) | DOI 10.1006/eujc.1993.1057; exact earlier reflection triple verified in Monson's 1991 MFO report, p. 11 | Central quotients of the determinant-\(\pm1\) matrix group yield regular maps of type \(\{3,N\}\). The original 1993 full article could not be retrieved from the publisher in this run. Do not claim full-article exclusion. |
| Stanier (2022), PhD thesis | §3.7, pp. 49–55, especially Lemma 3.7.1, Example 3.7.4, Theorem 3.7.7 | Defines the generalized Farey map for scalar-root subgroups and proves the central cover. Example 3.7.4 explicitly gives the 48-vertex, 360-edge, 240-face level-15 map. This is a closer antecedent than the inherited bibliography acknowledged. |
| Stanier (2022), journal paper | Theorem 1.2(ii), p. 7 | Coprime Farey maps and their central double cover. Our affine plane stabilizer is a further norm-one computation, not a new scalar-cover construction. |
| Monson and Schulte (2009), arXiv:0805.1479 | Primary TeX §2 and §5, Proposition 5.1 | Modular reduction of abstract regular polytopes; group and abstract-polytope results require comparison with our stronger literal-support assertion. |
| Tangsupphathawat and Laohakosol (2018) | Primary journal TeX downloaded | Trace/cyclotomic polynomial identities are established background; do not claim their discovery. |

Primary URLs inspected:

- https://hexagonmath.org/pdf/2611.00125v3
- https://arxiv.org/abs/2304.03345
- https://arxiv.org/abs/0805.1479
- https://arxiv.org/abs/2104.03905
- https://www.iam.fmph.uniba.sk/amuc/ojs/index.php/amuc/article/download/1723/916/
- https://oro.open.ac.uk/85206/1/Thesisfinal.pdf
- https://doi.org/10.21954/ou.ro.00014cd6
- https://doi.org/10.1006/eujc.1993.1057
- https://oda.mfo.de/bitstream/handle/mfo/599/full-text.pdf?isAllowed=y&sequence=1
- https://events.umich.edu/event/149714
- https://algemel.github.io/
- https://www.unsw.edu.au/science/our-schools/maths/engage-with-us/seminars/2026/Regular-polyhedra-over-finite-fields-and-triangular-modular-curves
- https://cs.uwaterloo.ca/journals/JIS/VOL21/Laohakosol/lao8.tex

The current Hua PDF downloaded successfully (3,610,273 bytes, SHA256 91bca0c58d8622873bf6e208dcc95dd63612e20723d6e17ddf2a268cb98c4656). Its source-archive URL returned 403; no effort was made to bypass access controls. Third-party source files remain outside the deliverable folder.

## Disposition of longer-draft material and ledger entries

All entries in this table have prefix E:RESEARCH_SA04: unless a different prefix is printed. The locations are inside source/returns/RESEARCH_SA04/. They are historical assertions, not claims that the current preparation has independently completed every proof.

| Entry | Source location | Proposed disposition / current audit |
|---|---|---|
| A1-pinned | sections/A1.tex, theorem and proof at 47–119 | Include as framework, with Hua §§66,68 credit and exact comparison of normalization hypotheses. |
| A1-notfinite | A1.tex, 121–165 | Include precise non-finite-type infinite-polygon obstruction as a short proposition; distinguish groupoid automorphisms from genuine failure of finite-type representability. |
| A1-faithfullocus | A1.tex, 167–207 | Include the finite list of forbidden minors for a fixed finite abstract polytope; standard open-locus argument, not independent novelty. |
| A1-notfinite-unpinned | A1.tex, 235–265 | Include with the preceding obstruction if the actual functor is retained. The algebraic closure of a finite field gives finite generated matrix images. |
| A1-quadric | A1.tex, 282–334 | Include full arbitrary-rank formula and polynomial-invariance proof; useful material omitted from first_run. Recheck all-ring uniqueness carefully. |
| A1-loci | A1.tex, 341–391 | Include smoothness, center, and half-discriminant distinctions; characteristic two matters. |
| A1-faces | A1.tex, 409–496 | Retain the 25-point characteristic-five weak-axiom counterexample. Proof read; no new definition-based program for this example completed in this preparation. |
| A1-residues | A1.tex, 498–516 | Retain as classical residue criterion, with Vince credit. |
| A1-golden | A1.tex, 541–625 | Retain universal models with correct Hua credit; fresh universal unit-ideal tests pass. |
| A1-f4 | A1.tex, 634–669 | Useful characteristic-two matrix model; include if it serves the structure rather than duplicating the table. Proof read, not independently recomputed here beyond direct model incidence over O/2. |
| A1-f5 | A1.tex, 671–728 | Credit Hua for the conic partition; identify any actual additional Veronese/dual-icosahedron assertions separately. |
| A1-tests | A1.tex, 741–815 | Fresh exact program confirms all nine models and all 9,907 unit-ideal comparisons. |
| A1-polygon-primes | A1.tex, 817–846 | Classical cyclotomic norm formula; include briefly if useful for singular fibres. |
| A1-highdim-incidence | sections/A1_review.tex, 1–100 | Retain the 78-point folded construction. Proof and matrix data read; a fresh complete fold enumerator is still to be written/run. |
| A1-subspaces | sections/A1e.tex, 3–51 | Known in Hua Theorems 68.2–68.3; cite/reprove as background only. |
| A1-sw3 | A1e.tex, 86–171 | Candidate appendix, not necessary to the main incidence argument. Primary cohomology comparison still needed. |
| A1-swgeneric | A1e.tex, 173–240 | Candidate appendix; determinant diagonalization and Stiefel–Whitney manipulations may be routine consequences of standard theory. |
| A1-SW-global | sections/A1_SWglobal.tex, 37–206 | Explicitly deferred for an independent cohomology audit. Do not silently label novel or discard. |
| A1-SW-higher-global | A1_SWglobal.tex, 208–237 | Follows the preceding computation; same disposition. |
| A3-obstruction | sections/A234.tex, 347–391 | Include finite-étale polygon obstruction with full inertia/dihedral-action proof and exact moduli functor. |
| A3-examples | A234.tex, 399–435 | Retain triangle, square, and hexagon examples next to the obstruction. |
| A3-finite-flat | A234.tex, 437–462 | Explain why the finite-flat \(\mu_n\) construction has a different special-fibre meaning from distinct étale vertices. |
| E:DOSSIER_COMBINATORIAL_1:D17-1149 | Current first_run adjoint-chart lemma; historical cote72 scans73–77 | Historical coordinate framework; original signed-adjoint producer/model not exposed. Current run does not invent provenance. |
| E:DOSSIER_COMBINATORIAL_1:D17-1150 | Current first_run adjoint-support theorem | Two historical examples replaced by the all-odd theorem; known quotient-map antecedents above must be credited. |
| E:VOL_IV_B_COMBINATORIAL:thm-period-scheme and supporting polygon entries | first_run/papers/polygon_period/ | Exact faithful-period scheme remains a main contribution after known closure and trace identities are credited. |

The first_run CROSSWALK rows beginning regular_polyhedra record POLY-001 through POLY-025 and their historical check IDs. Source/RESULTS_LEDGER_20261201/tables/ENTRIES.tsv is the canonical table used for the above identifiers; there is no need to invent a differently named RESULTS.tsv. The public/new_results copy 2612.00011v1 is the same inherited paper family and is not independent external evidence.

## Fresh tests and their limits

- **Adjoint supports:** direct generation of three-dimensional matrices and stabilization of actual affine bases; all odd N=3,...,35 plus N=105. Tests the point orbit, all three support stabilizers, pairwise intersections, norm counts, support fibres, and actual partitions of support vertices. Negative controls at 9,11,15 and the printed Farey-degree counterexamples.
- **Nine integral models:** fresh source-informed implementation. Generates the affine matrix groups and support orbits, checks the entire literal incidence relation and connected flag/residue graphs, and verifies all 9,907 universal unit ideals. Also tests all six golden models over O/2 and the full nonreduced O/5. Rejects the swapped star labels by face-rotation trace; distinguishes O/5 from its reduced residue field.
- **Polygon functor:** 29,870 comparisons against the definition, for n=3,...,60 over Z/m (2≤m≤30), F4, F9, and dual-number rings over F2,F3,F5. Compares actual affine powers, orbit-point periods, residue-field orders, the localized closure equation, and the proposed semicyclotomic classification. Includes the nilpotent triangle false-positive control and a genuinely retained nilpotent pentagon parameter.

All three programs use only the Python standard library and no archive imports. Their output is evidence for specific finite checks. The universal mathematical proofs remain in the paper/audit, with no attempt to infer them from samples.

## Remaining work before final manuscript acceptance

1. Parent's blind proof and comparison of the strengthened theorem.
2. Fresh complete geometric enumeration of the F5 weak-axiom model and the PSL2(F13) fold, plus any proof repairs it reveals.
3. Independent reproof of the arbitrary-rank quadratic-form uniqueness/locus statements and finite-étale obstruction if included.
4. Resolve the 1993 full-paper access limitation or qualify the novelty comparison honestly.
5. Read the remaining nearby original leaves and route every relevant ledger item explicitly. The present memo does not certify exhaustive coverage of the entire archive.
6. Final mathematical copyedit, theorem-label crosswalk, complete primary-source bibliography, compilation, and page-by-page visual review.

No RH or GRH dependence was used or found in the results audited here.
