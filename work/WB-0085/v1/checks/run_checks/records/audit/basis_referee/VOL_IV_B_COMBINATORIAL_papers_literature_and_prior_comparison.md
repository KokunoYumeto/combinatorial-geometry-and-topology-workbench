# Basis-triangle paper: literature and prior-work gate

Date: 2 December 2026. Reviewer: GPT-6 Astra (OpenAI), ChatGPT Pro mode; reasoning effort not separately exposed. No human check.

## Assessment

The paper has a clear mathematical contribution suitable for a separate short research article: an exact calculation of the abelian presentation on actual primitive columns, followed by exhaustion of all symmetries commuting with the given scalar-unit action. This assessment is based on the primary sources and comparisons below. It is not a proof of absence from all literature.

The component and GE₂ facts, the general ability to vary transformations on disconnected components, and the associated wreath-product mechanism are established background. The paper now credits them explicitly. The exact actual-vector presentation was not located in the examined sources. The continuous-function component calculation is best presented as a direct, unrestricted compact-space application of the presentation, with classical cohomotopy context, rather than as an unqualified new connection between unimodular rows and topology.

## Closest published constructions, with exact locators

| Primary source personally opened | Exact part checked | Comparison and disposition |
|---|---|---|
| Blunck and Havlicek (2001) | Theorem 3.2 and proof; §4 and Theorem 4.1 | The projective distant graph has transitive component action and GE₂ stabilizer. Section 4 explicitly gives the wreath-product mechanism for generalized chain geometries and piecewise transformations not induced by a single semilinear map. These are credited background. The source does not identify the paper's actual-vector basis-addition quotient or exhaust its unit-equivariant triangle symmetries. |
| Hutchinson (2022) | §3, Theorem 3.3, Remark 3.4, Corollary 3.5; §4 definitions of C(A), U(A); §7 definitions of the clique chain complex | Vertices are unimodular rows modulo units. Its U(A) is the kernel of a group presentation mapping to E₂(A), not the abelian additive envelope here. Its chain groups have ordered projective clique generators and alternating deletion boundary. The paper's distinction is accurate. |
| Mirzaii and Torres Pérez (2025), arXiv v2 | §4, definitions and Lemmas 4.1–4.2 with complete proofs | Primitive columns are taken modulo unit scaling. The induced-complex decomposition by PGL₂/PGE₂ components concerns the projective tuple complex, not basis-addition relations on actual columns. The manuscript explicitly gives the preprint version for its numbering; journal metadata was separately checked at EMS Press. |
| van der Kallen (1989) | §3.2, p. 293; Theorem 4.1, p. 297, visually checked; §7.6–7.7, p. 311 | The weak Mennicke symbol includes invariance under elementary row operations. Theorem 4.1 identifies its abelian group with elementary orbits for n≥3 and stable dimension at most 2n−4. Theorem 7.7 gives the real-function cohomotopy comparison in that range. The actual-vector symbol in the present paper cannot satisfy elementary invariance, since q([e₁]) and q([e₁+e₂]) differ. This is the closest additional universal-presentation comparison found in fresh searching. |
| Lerbet (2024) | Introduction, historical and topological comparison paragraphs; §5, Theorem 5.1 and setup | The comparison with van der Kallen's stable-range group law is correctly scoped. The motivic theorem treats smooth affine schemes and the stable dimension inequality. The present paper makes no stable-range group-law claim for rank-two cohomotopy; its direct graph argument covers arbitrary compact Hausdorff X over both R and C. |
| Torres Pérez (2026), current primary TeX | Introduction and §2, specifically the X_k definitions, deletion boundary, and H₀/H₁ statements | Its generators are tuples of projective primitive vectors and its boundary deletes entries alternately. Refined scissors congruence and Bloch–Wigner results concern that complex. Nothing in the examined portion identifies the current actual-vector additive quotient. The downloaded primary file is SL2_3-v3.tex; the initial arXiv identifier is from August 2026, while the current revision is later. |
| Mirzaii and Torres Pérez (2026), arXiv 2407.17632v3 | Introduction; §2 through Theorem 2.5 and its proof, printed pp. 4–6; §3 orbit stabilizers | A fresh citation chase from Torres Pérez led to this published 2026 article. Its L/Y complexes use projective tuples and deletion; H₀ is a component coset module and H₁ an induced unstable-K group. The line stabilizers in §3 make the projective convention explicit. This is additional context, not an antecedent of the exact quotient under review. Journal metadata was checked against the authors' publication record and institutional record; the body read was the primary arXiv v3 dated 1 November 2025, not a purportedly checked journal PDF. |
| Hatcher (2002) | Corollary 4.25 and proof, p. 361; Theorem 4.57 and unbased discussion, pp. 393–394 | Degree and the unbased K(Z,1) representing property support exactly the S¹/S³ and real finite-CW consequences claimed. No general cohomological description of [X,S³] is inferred. |

The full proofs of every result in these external works were not re-refereed. The table records the actual scope opened. The complete proof review concerns the basis-triangle manuscript and its cited arithmetic companion theorem. In particular, Vaserstein (1988), whose full text was inaccessible in the earlier preparation, is not used as verified support in this referee report.

## Twelve old formal claims: item-by-item disposition

The complete earlier source was read: source/first_run/papers/ring_reconstruction/VOL_IV_B_COMBINATORIAL_ring_reconstruction.tex. Its twelve mathematical items remain valid. They are retained, strengthened, or subsumed as follows.

| Old item and source label | Earlier scope | Current disposition |
|---|---|---|
| Lemma: completion; lem-ring-completion | A primitive column has a complement | Lemma 3.1 retains the fact and proves component separation of every relation. |
| Theorem A; thm-ring-symmetries | Arbitrary winding-sign symmetries over C(S¹,R), nonlinear unless the signs are constant | Proposition 6.1 reproves the example; Theorems B–C classify all symmetries, not just this subgroup. |
| Theorem B; thm-ring-kernel | Countably many independent kernel elements η_k | Theorems A and C compute the entire kernel. Proposition 6.1 locates the old elements in its explicit summands. |
| Lemma: primitive vectors/common winding; lem-ring-winding | Circle primitive columns, two-unit decompositions, winding constant on bases and triangles | Lemmas 5.1–5.2 and Theorem C replace this with a complete component calculation for arbitrary nonempty compact Hausdorff X over R and C. |
| Proposition: elementary-generation obstruction; prop-ring-non-elementary | A circle rotation matrix lies outside E₂ | Example 6.2 proves the stronger statement that it lies outside GE₂. |
| Lemma: winding grading; lem-ring-grading | A well-defined map from the presentation into a winding-graded sum | Theorem A proves that the corresponding component map is an isomorphism; the old map alone did not establish this. |
| Proposition: repair; prop-ring-repair | Unit generation plus E₂-transitivity suffices for global rigidity | Theorem B gives the full componentwise classification and an exact GE₂ criterion; Corollary 4.4 retains the sufficient condition. |
| Example: unit generation; ex-ring-unit-generation | The semilocal ring F₂×F₂ is not additively generated by units | Example 6.3 retains the algebraic fact and supplies an actual counterexample to componentwise matrix classification. |
| Proposition: fields; prop-ring-field | Exact presentation over fields | Corollary 6.6 derives this from A and graph connectedness. |
| Proposition: integers; prop-ring-integers | Exact presentation over Z | Corollary 6.6 credits the companion Theorem 7.1, whose full coprime-induction proof was checked. |
| Proposition: finite residues; prop-ring-residue | Exact presentation over Z/n | Corollary 6.6 credits the companion result; its CRT primitive lift and torsion argument were checked, including n=2. |
| Example: F₄ additive map; ex-ring-f4 | An additive automorphism can send a basis to dependent vectors | Example 6.4 retains the explicit example. Example 6.5 adds a different Frobenius control, preserving triangles but failing scalar-unit equivariance. |

The prepared paper is therefore mathematically superseded by this one, while remaining a useful dated record of the earlier partial results. The old paper should not be represented as already having proved the full kernel or the complete symmetry classification. The current text expressly credits its Theorems A–B.

## Grothendieck notes: exact review scope

The entire K79-06 mathematical note was read, together with the complete transcriptions of scans 81–84. This reviewer does not claim to have personally reread all 52 K79/K85 note files. Another worker's wider reading manifest is a separate record.

| Notes item or scan group | Relation to current paper |
|---|---|
| K79-06 U1/P1/Q1; scans 81–82 | The elementary-generation step is marked for verification. The rotation example disproves the inference from additive unit generation alone. Theorem B supplies the exact component criterion and all symmetries. |
| U2/P2; scan 83, (23)–(24) | The proposed additive presentation is exactly the object calculated in Theorem A under the stated ring hypothesis. |
| Q2; scan 83 higher-rank margin | Still open here; the paper explicitly confines itself to rank two. |
| Scan 84 unrestricted additive-automorphism assertion | Refuted by the F₄ additive shear. The absolute coefficient-ring cases Z and Z/n are correctly retained. |
| U3/P3/P4; scans 85–87 | Antipodal quotients, types, and orientations form a separate portion of the notes; A–C are not presented as resolving all of it. |
| U4/Q3; scans 88–89 | Star connectedness involving the prime subring is not silently equated with the basis graph's component criterion. |
| U5/P5; scans 89–90 | The absolute-ring frame discussion is compatible with the arithmetic corollary; broader reconstruction claims are not inferred. |
| U6/Q4; scans 91–92 | Higher projective and scheme-level reconstruction remains outside scope. |
| U7/U8/P6/Q5; scans 93–96 | Commutant, normalizer, and quotient-sign calculations, including the Z/4 exception, concern other structures and are not identified with the full actual-vector triangle symmetry group. |

The source transcriptions preserve local reading uncertainties in notation. Those uncertainties do not supply a missing proof of A–C and do not affect the explicitly quoted rank-two questions. Access to the original archive images is recorded separately in the final report; transcriptions and note audits must not be called a fresh visual inspection of the handwriting.

## Fresh search scope

Searches were performed on 2 December 2026 under: basis triangles; unimodular and primitive vectors; partial addition; additive functions; universal abelian presentations; weak Mennicke symbols; elementary orbits; distant graphs; cohomotopy; unstable K-theory; refined scissors congruence; and the named contemporary papers. Both available search engines were used, with the stronger engine for current 2026 and authoritative-source checks.

Representative queries included “unimodular vectors” “abelian” “relations”; “basis triangles” ring additive universal; “primitive vectors” “partial addition”; “unimodular” “universal” “abelian” “symbols”; “unimodular rows” “universal” “additive” presentation; and the exact titles of the 2026 Torres Pérez and Mirzaii–Torres Pérez papers. The new van der Kallen route was found under universal-symbol terminology. Results were followed to primary papers or official author/publisher records; secondary search hits were not used as mathematical authority.

The resulting novelty conclusion is deliberately bounded: the examined closest constructions have different generators or relations, and no exact antecedent was found in the covered material. This is adequate to present the exact calculation and classification as the paper's contribution while giving the component/cohomotopy background its proper credit.

## Verified APA references

Blunck, A., & Havlicek, H. (2001). The connected components of the projective line over a ring. *Advances in Geometry, 1*(2), 107–117. https://doi.org/10.1515/advg.2001.008

Hatcher, A. (2002). *Algebraic topology*. Cambridge University Press. https://pi.math.cornell.edu/~hatcher/AT/AT.pdf

Hutchinson, K. (2022). GE₂-rings and a graph of unimodular rows. *Journal of Pure and Applied Algebra, 226*(10), Article 107074. https://doi.org/10.1016/j.jpaa.2022.107074

Lerbet, S. (2024). Motivic stable cohomotopy and unimodular rows. *Advances in Mathematics, 436*, Article 109415. https://doi.org/10.1016/j.aim.2023.109415

Mirzaii, B., & Torres Pérez, E. (2025). The low-dimensional homology of projective linear group of degree two. *Documenta Mathematica, 30*(5), 1157–1199. https://doi.org/10.4171/DM/1014. Definition and lemma numbering checked in arXiv:2405.08950v2, §4.

Mirzaii, B., & Torres Pérez, E. (2026). The low dimensional homology groups of the elementary group of degree two. *Journal of Homotopy and Related Structures, 21*, 509–535. https://doi.org/10.1007/s40062-026-00401-3. Body checked in arXiv:2407.17632v3, dated 1 November 2025; journal metadata separately verified.

Torres Pérez, E. (2026). *Remarks on the refined scissors congruence group and the third homology of SL₂* [Preprint]. arXiv. https://arxiv.org/abs/2608.08890

van der Kallen, W. (1989). A module structure on certain orbit sets of unimodular rows. *Journal of Pure and Applied Algebra, 57*(3), 281–316. https://doi.org/10.1016/0022-4049(89)90035-2. Author-hosted original: https://webspace.science.uu.nl/~kalle101/modulestructure.pdf

The archive item and the two unpublished project papers are cited as archival/unpublished records, not as externally peer-reviewed publications. The English description of the Grothendieck notebook item is editorial, not an asserted original English title.
