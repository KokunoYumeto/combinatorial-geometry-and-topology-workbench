# Literature, source scope, and corrections

Prepared by GPT-6 Astra Pro on 2 December 2026; separate reasoning-effort setting not exposed. This file records original comparisons. It does not reproduce the source archive or external articles. Exact opened URLs, byte lengths and SHA-256 hashes of retrieved primary sources are in `VOL_IV_B_COMBINATORIAL_papers_external_sources.json`.

## 1. Publication decision

Keep the elementary-operations and simultaneous-triangulations articles separate. The operations theorem distinguishes a closed subgroup of automorphisms of a free profinite group by a finite commutator invariant and fixed-prime quotients. The triangulation theorem constructs explicit finite modular quotients and proves geometric, centralizer and noncongruence properties. No theorem presently derives either result from the other or needs both. A shared connection with dessins is insufficient to make a combined article mathematically coherent.

The triangulation revision has a substantive strengthening: every positive modulus m prime to six gives the complete configuration, with genus 24m²+1, and reduction d|m gives compatible unramified covers. Its exact kernel is Γ(12)∩Γ′(m). This strengthens the supplied m=5 construction, but the affine isogeny subgroup itself and the kernel-intersection construction have earlier precedents. The independent re-proof must precede final theorem status.

## 2. Closest primary literature and the precise comparison

| Source actually inspected | Exact locator | Use and attribution boundary |
|---|---|---|
| Singerman & Strudwick (2020) | Printed §§3–4, pp.41–43; §6, Theorem 5, pp.44–45 | Primitive vectors modulo sign, determinant adjacency, level-n counts and cyclic star description are established Farey-map material. The present fixed level-12 factor uses this standard geometry. The source does not establish the simultaneous noncongruence family claimed here. |
| Babei, Fiori, & Franc (2023) | arXiv source, §3.1 and §3.2.2; Proposition 3.9 | The affine quotient and genus-one isogeny subgroups Γ′(m) are prior material. The new kernel formula identifies the exact overlap, instead of treating a similar group order as sufficient comparison. Note the authors switch from SL2(Z) to PSL2(Z) at §3.2.1. |
| Hsu (1996) | Definitions 2.1–2.2 and Theorems 2.3–2.4, pp.1352–1353 | Projective geometric level and the congruence-recognition theorem. The fixed cusp width 12 is the relevant level; |H|>576 is the ensuing obstruction. |
| Wilson (1979) | pp.560–564, jth-order holes and H_j | Unit hole operations preserve the underlying graph. The present central endpoint twist changes the edge set, so it must not be identified with the same operation merely because the local link step is powered. |
| Asciak, Conder, Pavlíková, & Širáň (2023) | Author journal-pre-proof, pp.1–2 and §3, pp.6–7 | Exponent groups and the regular-map parallel product by intersecting kernels are prior constructions. The paper is a source of context, not a proof of the present centralizer or displaced-star assertions. |
| Lubotzky (2011) | arXiv version, §7, pp.25–27, especially Proposition 7.3 | Full profinite automorphisms act transitively on epimorphisms to a fixed finitely generated profinite target. The profinite-target scope is needed for reduction to a free pro-p quotient. |
| Roman’kov (1993) | English article, Corollary 2, p.728; proof p.732 | Non-finite generation of Aut of the free pro-p group in rank at least two. This yields the abstract infinite-index result after the elementary image is shown finitely generated. It is not a new theorem of the supplied paper or this run. |
| Jones (2013) | First Example 3.3, p.4; §7, p.11 | Four A4 classes modulo full automorphisms, with attribution to Hall; commutator obstruction under Nielsen operations, attributed to Higman. The source has a duplicated Example 3.3 label, hence “first” matters. |
| Satoh (2012) | §2.2, Theorem 2.1 | The explicit Nielsen generating set used by the discrete-generation argument. |

The external-source register initially had a mismatched Satoh title/journal imported from another work. That audit-file error has been corrected against the opened arXiv metadata and source. The correct title is the long “First cohomology groups … coefficients in the abelianization …” title given in the references below. No incorrect Satoh journal reference should propagate.

## 3. Verified errors in external primary sources

### SS-1: the displayed modular group

Singerman and Strudwick (2020, p.41, §3) call the group PSL2(Z) while allowing determinant ±1 in its displayed matrix definition. The orientation-preserving modular group requires determinant +1. Determinant −1 matrices belong to the extended group, and cannot be identified with determinant +1 matrices by the quotient by ±I. The same issue is present in the retrieved arXiv TeX. The present argument uses SL2(Z)/{±I} throughout.

### SS-2: normality of Γ1(n)

Singerman and Strudwick (2020, p.43, §4, immediately before formula (2)) describe Γ1(n) as normal in Γ for n>2. This is false. The upper unipotent U lies in Γ1(n), while XUX⁻¹ has lower-left entry −1 and is not in Γ1(n) for n>1. The index and vertex-count formula on that page remain correct; normality is unnecessary for the coset count. The stabilizer quotient Γ1(n)/Γ(n) is cyclic, but its normality inside the full modular quotient does not follow.

### BFF-1: an index in the isogeny proof

The retrieved Babei–Fiori–Franc arXiv source, §3.2.2, proof of Proposition 3.9, gives the index of Γ(6) as 2⁴·3² after explicitly switching to PSL2(Z). In that convention the index is 72=2³·3²: |SL2(Z/6)|=6·24=144, and division by {±I} halves it. The proposition’s noncongruence conclusion for N>2 is still correct; the required divisibility of 6N² into 72 leaves only N=1,2. The source’s proof also reaches those candidates with the doubled number, so this is a numerical correction without a change of conclusion. I have not compared this sentence against the final publisher PDF; the claim here is about the hash-recorded arXiv source.

### Conditional scope caution, not a certified correction

The Babei–Fiori–Franc source’s §4 footnote describes a conditional Artin primitive-root result using RH for Dirichlet L-functions. Hooley’s standard conditional theorem uses the relevant Dedekind zeta functions of Kummer fields, a stronger family than the Dirichlet L-functions alone. Hooley’s original article was not freshly opened in this pass, so this is a scope warning requiring primary verification before being labelled a source correction. Do not silently import a symplectic-surjectivity result under a hypothesis weaker than the source theorem needs. None of the triangulation or elementary-operations results audited here requires RH, Dirichlet GRH or this Artin input.

## 4. Grothendieck’s manuscript scope

The comparisons in this pass use the supplied frozen transcriptions, not a fresh inspection of the ink scans. No new palaeographic correction is claimed. Cote and scan locators must remain separate from page numbers in later summaries.

| Frozen source | Reading relevant to the mathematical claim |
|---|---|
| Cote 79, scans130–144 | The nontriviality of the scalar quotient is a material margin qualification. The recognition discussion proposes progressively stronger conditions; it is not one fully settled equivalence conjecture. The present counterexamples concern the explicitly stated finite list of axioms. |
| Cote 79, scan137 | The shared neighbour set is compared at displaced centres. A same-centre reading is false for the constructed family and fails the negative control. |
| Cote 79, scans140–141 | Unit-power structures on a cyclic link are prior source geometry. The octahedral exceptional behaviour must not be erased when generalizing the local discussion. |
| Cote 79, scans160–164 | Strictness asks for an isomorphism centralizing the scalar action. The displayed involution f supplies that requirement in the new family. Merely isomorphic abstract graphs would not suffice. |
| Cote 79, scans248–249 | Ordered multiplication of three subgroups is a stronger condition than the intersection B∩N=T. The new proof verifies all 288 distinct ordered products explicitly. |
| Cote 79, scan270 | The repaired proof of the pinned intersection condition is already present in the manuscript. It must not be rebranded as a new lemma originating in this run. |
| Cote 85, scans83–94 | The elementary-power, universal-presentation and tetrahedral questions are explicit. The unfinished final labels do not specify a unique further theorem. The (02) commuting assertion fails; (01) is the compatible commuting case. |

The low unit-quotient orders in cote79/scan143 should be checked if reproduced: the values for 9 or 18 are 3, not 4, and for 15 or 30 they are 4, not 12. The second reading carries transcription uncertainty. The power-row issue on cote85/scan84 is likewise a source-reading issue; this audit uses the unambiguous peripheral-product definition to derive the formulas.

## 5. Own-paper comparison and version control

The public operations version is v2. Its new abstract index argument and its universal-map correction already belong to that baseline. The triangulation public version is v1; the supplied `held_back/E_IVB_TRI_v2/paper.tex` is not public merely because it sits in the archive. Its header is dated 3 December 2026, one day after the current audit date. A new prepared version should use the actual completion date.

The first-run crosswalk and the results ledger identify the old triangulation result with RESEARCH_SA04:A2-nontrivial, its subgroup typing with A2-pinned and TRI-faithful-typing, and its congruence test with A2-congruence-test. The operations items are B3-profinite, B3-actions, B3-presentation, B3-formulas, B3-exponents, B3-L8 and B3-A4. Repetition in a different section or public version does not create independent mathematical priority.

The new arbitrary-coprime-modulus theorem, simultaneous cover tower and exact kernel identification have been separated into an original proof audit and a statements-only file. The latter is the correct handoff for an independent re-proof. The old affine ingredient is explicitly credited to its earlier genus-one form.

## 6. Current-search record and bounded conclusions

Searches were run on 2 December 2026 for profinite power operations, Nielsen automorphisms, noncongruence simultaneous triangulations, centralizers and homotheties, and the Farey-map paper; recent-result queries used a one-year filter. Additional exact-phrase and domain queries covered arXiv, MathOverflow, Zenodo, ECCC and Hexagon. Searches found the supplied public papers and mirrors, known map-operation and modular-quotient literature, and a distinct unanswered MathOverflow question about profinite IA automorphisms. No independent recent theorem replacing the exact result was found in that search set. This is a bounded search outcome, not proof of novelty or an exhaustive absence claim.

The MathOverflow page opened was https://mathoverflow.net/questions/265137/do-the-nielsen-ia-automorphisms-of-a-profinite-free-group-widehatf-of-ran . It asks a different normality question and supplies no theorem used here. A result titled “Congruence classes of monodromies of even triangulations” appeared in a search, but its full source could not be opened; no mathematical assertion from it is used or credited as checked.

Remaining contextual reading before final publication includes a primary verification of Hua’s precise proved scope, the two older map-operation references cited only as background, and the remaining broad cote79/cote85 note packets listed in the reading manifest. The controlling manuscript proofs and new uniform-family proof are complete at the audit level; exhaustive coverage of the entire surrounding source dossier is not claimed.

## References

Asciak, K., Conder, M. D. E., Pavlíková, S., & Širáň, J. (2023). Orientable and non-orientable regular maps with given exponent group. *Journal of Algebra, 620*, 519–533. https://doi.org/10.1016/j.jalgebra.2023.01.004

Babei, A., Fiori, A., & Franc, C. (2023). Families of φ-congruence subgroups of the modular group. *Mathematika, 69*(4), 1104–1144. https://doi.org/10.1112/mtk.12218

Hsu, T. (1996). Identifying congruence subgroups of the modular group. *Proceedings of the American Mathematical Society, 124*(5), 1351–1359. https://doi.org/10.1090/S0002-9939-96-03496-X

Jones, G. A. (2013). *Regular dessins with a given automorphism group*. arXiv:1309.5219v1. https://arxiv.org/abs/1309.5219

Lubotzky, A. (2011). Dynamics of Aut(F_n) actions on group presentations and representations. In B. Farb & D. Fisher (Eds.), *Geometry, Rigidity, and Group Actions* (pp. 609–643). University of Chicago Press. https://arxiv.org/abs/1109.0155

Roman’kov, V. A. (1993). Infinite generation of automorphism groups of free pro-p groups. *Siberian Mathematical Journal, 34*(4), 727–732. https://doi.org/10.1007/BF00975176

Satoh, T. (2012). *First cohomology groups of the automorphism group of a free group with coefficients in the abelianization of the IA-automorphism group*. arXiv:0901.0589v3. https://arxiv.org/abs/0901.0589

Singerman, D., & Strudwick, J. (2020). The Farey maps modulo n. *Acta Mathematica Universitatis Comenianae, 89*(1), 39–52. https://www.iam.fmph.uniba.sk/amuc/ojs/index.php/amuc/article/view/913

Wilson, S. E. (1979). Operators over regular maps. *Pacific Journal of Mathematics, 81*(2), 559–568. https://msp.org/pjm/1979/81-2/pjm-v81-n2-p23-s.pdf
