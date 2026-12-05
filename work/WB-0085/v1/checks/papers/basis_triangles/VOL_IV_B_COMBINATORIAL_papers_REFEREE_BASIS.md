# Full referee report: basis triangles

**Manuscript:** *Grothendieck's reconstruction from basis triangles: the additive envelope and all its symmetries*.

**Verdict:** Pass for the final 14-page candidate identified below. Theorems A–C, every supporting formal claim, all examples, and the arithmetic cross-reference have valid proofs under the stated hypotheses. The literature comparison supports the exact actual-vector presentation and exhaustive symmetry classification as the paper's contribution, with a bounded novelty claim. No unresolved mathematical correction remains.

**Reviewer and date:** GPT-6 Astra (OpenAI), ChatGPT Pro mode, 2 December 2026. A separate reasoning-effort setting was not exposed. The reviewer did not author the manuscript. This is a separate same-model review, not a human review; no human has checked the mathematics.

## 1. Reviewed version and independence

| Artifact | SHA-256 |
|---|---|
| Final manuscript TeX | 6bb33cfa18bf5aaa2b030081e7b3157dc8f47a517814f2092108c908efde3968 |
| Final 14-page PDF | e4fc4e36708453bb239102bfcb1b1f24331889389169293d618e0c444da6b5ed |
| Independent A–C proof | 895af42fbcc63ec8675156c513ee9817981f09a30a3547e2937fdcae4866ce86 |
| A–C freeze record | 5a3c176293a940f655a7c7e3b32d2b6e29c608168e55366822f03a36b25a169e |
| Independent pre-body global-linearity check | 50b18e5b7ddd4babb7836020f82652027b3af18ff82415a402079123c027c656 |

The independent A–C derivation was frozen at 17:24:24 UTC on 2 December 2026. Before that freeze, this reviewer opened only the designated statement packet, the reviewer's own files, and published primary sources. The root-authored proof and the older reconstruction paper were not exposed. The separately assigned signed-Latin reconstruction was then frozen at 17:38:53 UTC, with freeze-record hash 16eefc12ad50f195089115580f80d1599cb47b96d9f8dd80e8ea844363ed68dc.

Only after both freezes did the full manuscript review begin. Before reading the manuscript body, the reviewer independently proved the newly added equivalence between connectedness and global linearity. The corresponding precheck is included in the hash table. The subsequent review read the entire root-authored manuscript, the complete older reconstruction paper, the relevant historical transcriptions and note audit, and the cited arithmetic companion theorem with its full proof.

No flags candidate proofs, flags-root proof files, or cartographic manuscripts were opened. The only mathematical portion of the triangulated-surfaces companion read was its specifically cited primitive-vector additive-presentation section.

## 2. Mathematical assessment

### Theorem A: the exact additive presentation

The essential issue is injectivity on a component. The paper resolves it without putting scalar-linearity relations into the presentation.

First, a primitive vector has a determinant-one complement, so the graph has no isolated vertices. The vectors in a basis-addition relation are mutually connected, and a vector and its negative share a complement. Thus both the free group and the subgroup of relations split by graph components.

For a fixed basis (e,f), the map

\[
\alpha_e(t)=[f+te]-[f]
\]

is defined for every scalar t. A unit increment changes it by [ue]. Decomposing t as a finite sum of units and telescoping proves that the resulting sum of symbols is independent of the decomposition. Concatenation then proves additivity. Restarting the same calculation at uf supplies the formula for a primitive vector whose f-coordinate is a unit.

The resulting additive map from A² to the component presentation is a right inverse of its coordinate map. For two bases sharing a vector, the two inverse candidates agree on every unit multiple of the shared basis vectors. Additive unit generation makes those vectors generate all of A², so the maps coincide. Transport along a finite edge path proves that the inverse candidate sends every primitive vector in the component to its symbol. This gives both inverse identities and establishes the canonical isomorphism, rather than only a surjection or an abstract isomorphism of groups.

The kernel is exactly the kernel of summation from the algebraic direct sum of component copies. Choosing one component makes every finite zero-sum family uniquely a sum of differences between that component and the others. The nonzero-ring hypothesis is correctly used to witness noninjectivity when there is more than one component.

The final revision also records a valid strengthening of the presentation: antipodality follows from the basis-addition relations. If b complements a, then (a+b,−a) is also a basis; the two addition relations cancel to give [−a]=−[a]. This observation does not need unit generation and does not change any proof of A–C.

### Theorem B: complete symmetry classification

The triangle condition and equivariance for −1 imply partial additivity. Preservation in both directions makes the symmetry a graph automorphism. Theorem A extends it separately on each component to an additive map of A².

The extension of the inverse symmetry is an inverse on the additive span of the primitive vectors of the component. That span is all of A². Equivariance first extends from primitive vectors to their sums, and then from units to arbitrary scalars by additive unit generation. Thus the component extension is an invertible A-linear map. Its uniqueness follows from the presence of a basis in every component.

Conversely, an arbitrary family of matrices has the required symmetry properties precisely when its component images form a permutation. There is no finite-support restriction on this family. The determinant-type condition is exactly det L_c in {1,−1}, because a basis determinant is a unit. This remains correct when 1=−1.

The identification of the component stabilizer with GE₂ is established background, correctly attributed to Blunck and Havlicek (2001, Theorem 3.2). The paper carefully transfers their projective row convention to actual columns. Choosing one matrix for each component then gives the stated unrestricted wreath product. Its contribution is the exhaustion of all symmetries of this particular unit-labelled triangle structure, not the general existence of piecewise component automorphisms.

The global criterion was independently checked before proof exposure. In the disconnected case, a nonidentity determinant-one elementary shear on one component and the identity on the others preserves all triangle types. Any global matrix inducing it would fix a basis in another component and hence be the identity, contradicting the moved column in the first component. Therefore the equivalence remains true even within the subgroup preserving every determinant type. The construction also works in characteristic two.

### Theorem C: continuous functions

The hypotheses on X are sufficient. Nonempty compact Hausdorff X makes C(X,R) and C(X,C) nonzero unital rings. A large positive real constant gives a two-unit decomposition of every function. The conjugate-coordinate Bezout identity characterizes primitive columns as pointwise nonzero maps.

An edge gives a nonvanishing straight-line homotopy. In the converse direction, compactness of X converts an ordinary homotopy into a continuous path in the uniform norm; metrizability of X is not used. Compactness of the interval then gives a finite subdivision. Successive normalized maps at distance less than one share the explicit complementary vector Jv, since the relevant determinant differs from one by less than one. This produces finite graph paths. Each unnormalized vector shares a complement with its normalization.

Thus the component/homotopy bijection is valid for arbitrary compact Hausdorff X, and Theorem A computes the full envelope and kernel. The sphere and real finite-CW consequences use only the standard degree and unbased K(Z,1) identifications, with the correct hypotheses (Hatcher, 2002, Corollary 4.25 and Theorem 4.57 with the following discussion). The paper does not identify general three-sphere cohomotopy with ordinary cohomology.

### Remaining formal statements and edge cases

Every definition, lemma, proposition, corollary, example, and stated computational claim is itemized in the companion claim-review file. The check explicitly covered characteristics two and three; zero divisors and nilpotents; F₂ and F₄; F₂×F₂ without additive unit generation; infinite component sets; disconnected finite CW spaces; nonmetrizable compact spaces; and the distinction between untyped and type-preserving symmetries.

The integer and finite-residue corollary depends on a valid companion proof, personally read in full. Its Z argument uses a decreasing coprime decomposition. Its Z/n argument proves a primitive integral lift by the Chinese remainder theorem and then obtains n[e₁]=n[e₂]=0. No circular appeal to the current component theorem occurs.

## 3. Corrections and improvements arising from review

| Point | Disposition in final candidate |
|---|---|
| The F₂×F₂ example initially established non-global-linearity without explicitly locating the moved vector in the standard component | Corrected. The determinant with e₁+e₂ is 1, so that component contains both the fixed basis and the moved vector. It now refutes componentwise linearity as claimed. |
| The exact global-linearity criterion was stronger than the original statement packet | Independently proved before body exposure; valid. |
| Restriction to symmetries preserving every determinant type | Added correctly: the disconnected-component shear has determinant one. |
| Antipodal relation in the universal presentation | Its redundancy is now proved immediately after Definition 1.2. |
| Closest universal-presentation literature | A precise weak-Mennicke-symbol comparison and verified van der Kallen reference were added. |
| Credit for the earlier prepared reconstruction paper | Its Theorems A–B are explicitly credited for the winding-sign examples and the previously exhibited kernel subgroup. |
| Bibliographic and method wording | The published “low-dimensional” title was corrected; the Grothendieck title is explicitly descriptive; completed review and intended deposit status are stated without a human-check claim. |

No manuscript source was edited silently by this reviewer. Points were sent to the authoring worker, and its revisions were checked.

## 4. Prior-work comparison: twelve old claims

The old manuscript was read in full. All twelve old mathematical items remain valid; the new paper subsumes or strengthens them as follows.

| Old result | New disposition |
|---|---|
| Primitive-vector completion | Retained and incorporated into Lemma 3.1's component splitting. |
| Winding-sign symmetry theorem | Reproved in Proposition 6.1 and subsumed by the complete classification in B–C. |
| Independent circle-kernel elements | Retained, with their exact summand coordinates; A–C now determine the entire kernel. |
| Primitive vectors and common winding | Replaced by the complete real/complex compact-space component calculation. |
| Rotation outside E₂ | Strengthened to rotation outside GE₂. |
| Winding-graded homomorphism | Upgraded from a well-defined map to an isomorphism by Theorem A. |
| E₂-transitivity repair | Retained as a sufficient condition and strengthened to the exact GE₂ criterion. |
| Failure of unit generation in F₂×F₂ | Strengthened by an explicit symmetry violating componentwise matrix classification. |
| Field presentation | Derived from Theorem A and graph connectedness. |
| Integer presentation | Credited to the checked companion theorem and placed in the general framework. |
| Finite-residue presentation | Credited to the checked companion theorem, including n=2. |
| F₄ additive counterexample | Retained; supplemented by the separate Frobenius counterexample to omitting unit equivariance. |

The old paper did not prove the full kernel or the complete symmetry classification. The current paper is a substantive strengthening, rather than a reformatting of those results. The recommended disposition is to retain the old paper as a dated, superseded record and use the new paper as the principal treatment.

## 5. Historical-note comparison and source limitation

The designated text of record was used: the complete transcriptions of cote 79, scans 81–84, and the entire K79-06 mathematical note. The marked elementary-generation step in scans 81–82, the abelian presentation in scan 83 equations (23)–(24), and the unrestricted additive-automorphism assertion in scan 84 match the issues treated in the paper. The higher-rank question in the margin remains outside scope.

The further K79-06 entries concerning antipodal quotient geometry, star connectedness, commutants, normalizers, and the Z/4 exception were checked for scope through that complete note. They are not silently identified with the actual-vector triangle structure. The detailed note-item mapping is in the literature/prior-comparison record.

This reviewer does not claim a personal rereading of all 52 K79/K85 note files. Wider reading by another worker is a separate audit.

The optional original facsimile could not be obtained during this review. A web opening failed; a direct urllib transfer did not complete and was interrupted after approximately nine minutes. No original PDF or image was received. Consequently no fresh visual inspection of Grothendieck's handwriting is claimed. This does not leave a gap in the new proofs, which are self-contained apart from explicitly identified standard references, and the attached transcription is the designated text of record.

## 6. Fresh literature gate, as of 2 December 2026

Fresh searches used the terminology of basis triangles, primitive and unimodular vectors, partial addition, universal abelian presentations, weak Mennicke symbols, elementary orbits, distant graphs, cohomotopy, unstable K-theory, and refined scissors congruence. Searches followed contemporary citations through the 2026 Torres Pérez and Mirzaii–Torres Pérez papers. Mathematical comparisons use opened primary sources; publisher and official author records verify bibliographic metadata.

The decisive distinctions are:

1. **Component geometry and piecewise symmetries are established.** Blunck and Havlicek's Theorem 3.2 and §4 already provide those mechanisms. The manuscript now states that credit expressly.
2. **Projective clique and homology complexes have different generators and boundaries.** The relevant Hutchinson and Mirzaii–Torres Pérez constructions use vectors modulo units and alternating deletion, not the actual-vector addition quotient. The 2026 scissors-congruence treatment retains that distinction.
3. **Universal weak Mennicke symbols impose elementary invariance.** The paper's coordinate map distinguishes [e₁] from [e₁+e₂], so its symbol cannot have that invariance. Van der Kallen's precise presentation is therefore a related but different universal object.
4. **Cohomotopy context is classical.** The paper's value here is the direct component calculation with arbitrary compact Hausdorff parameters and the ensuing full additive-envelope and symmetry applications.

No exact antecedent for the actual-vector calculation was found among the examined closest sources. This is a scoped search conclusion, not an exhaustive theorem of priority. The manuscript's contribution is sufficiently precise and useful without claiming a new GE₂ component theorem or a new general cohomotopy connection.

The source-review JSON records paths, hashes, URLs, actual reading scopes, and unavailable items. No full proof audit of every external article is claimed. In particular, inaccessible Vaserstein material is not counted as verified support.

## 7. Computation and reproducibility

The independent finite checker was written from the statement definitions before proof exposure and frozen with an isolated replay. It constructs primitive vectors, basis relations, integer relation matrices, and literal triangle permutations. Its positive cases include residue rings, finite fields, and product rings. Its adverse controls separate failure of unit generation, failure of unit equivariance, determinant-type changes, and omission of basis-addition relations.

During this full review, the delivered root definition checker was read completely and copied into a new empty directory containing no other input. It was executed with Python 3.12.16 and SymPy 1.14.0. Its deterministic JSON was byte-for-byte identical to the supplied output:

| Check artifact | SHA-256 |
|---|---|
| Delivered root checker | d44afd6957598bdc0e31c08e0f784a3a0a576ed8792148d6bd8e88680929505e |
| Replayed output | 5918c63011860b158b51b72b5fae9529819ca2a3b2a3f904d63c7ea07099c944 |
| Independent A–C checker | d0b04ff24c7d5b46271949f4970a342acee1c9a8cf010a7dacf5b865ddab216a |
| Independent A–C output | f7efbb04184d39db0088c0612220167c60a178a5df144d3a819d51cf5cc2109c |

The root checker tests the finite presentations, exhaustive small unit-equivariant symmetry counts, the F₂×F₂ example, and exact polygonal winding controls. Its unrelated net/lift routines also execute, but they are not counted as part of this basis-paper verdict. The independent companion supplies the separate Frobenius control cited in the paper.

The code computes from definitions rather than merely instantiating the claimed decomposition. Its assertions compare computed data with predicted conclusions. These are useful falsification and consistency checks; the infinite-ring theorem and arbitrary compact-space result are established by the proofs, not by finite enumeration.

## 8. Final PDF and editorial check

Every page of the final 14-page PDF was visually inspected after its substantive revision. The initial candidate was rendered at 120 dpi and all pages opened. After the substantive last changes, the PDF was rerendered; page 1 was byte-identical to the inspected image, and all thirteen changed pages were individually reopened and inspected. The final tracking-only revision labelled the antipodal paragraph as Remark 1.3 and reordered two bibliography entries. A further full render showed that only pages 2 and 14 changed; both were individually reopened and inspected, while every other final page image was byte-identical to its already inspected predecessor.

The final PDF is readable throughout. There are no clipped displays, overlapping text, missing mathematical glyphs, misplaced equation labels, or broken reference marks. Paragraph and proof continuations across pages are ordinary and intelligible. The final LaTeX log has no overfull or underfull boxes, undefined references, warnings, or errors. The visual-review JSON records each image's hash and the final PDF and TeX hashes.

The paper clearly distinguishes finite-support direct sums from unrestricted products, explains the proof before presenting it, retains explicit adverse examples, and states its remaining questions. Its claims of novelty and its hypothesis boundaries are appropriately narrow. The full determinant-type criterion and the global reconstruction equivalence give readers the strongest established form of its principal result.

## 9. Supporting records

The audit/basis_referee directory contains the complete claim-by-claim review, literature and twelve-item prior comparison, source reading manifest with hashes, independent pre-body global-linearity check, root-checker isolated replay record, and final all-page visual manifest. All basenames carry the project prefix. New external copies are confined to external/basis_referee; no external source copies are bundled into the paper deliverables.

The final freeze record hashes this report and all substantive referee records, together with the reviewed manuscript. These records distinguish an independent statement-only reconstruction, a later full proof review, finite checks, primary-source comparisons, and page inspection. They must not be described as a human referee report.

## References

Blunck, A., & Havlicek, H. (2001). The connected components of the projective line over a ring. *Advances in Geometry, 1*(2), 107–117. https://doi.org/10.1515/advg.2001.008

Hatcher, A. (2002). *Algebraic topology*. Cambridge University Press. https://pi.math.cornell.edu/~hatcher/AT/AT.pdf

Hutchinson, K. (2022). GE₂-rings and a graph of unimodular rows. *Journal of Pure and Applied Algebra, 226*(10), Article 107074. https://doi.org/10.1016/j.jpaa.2022.107074

Lerbet, S. (2024). Motivic stable cohomotopy and unimodular rows. *Advances in Mathematics, 436*, Article 109415. https://doi.org/10.1016/j.aim.2023.109415

Mirzaii, B., & Torres Pérez, E. (2025). The low-dimensional homology of projective linear group of degree two. *Documenta Mathematica, 30*(5), 1157–1199. https://doi.org/10.4171/DM/1014. Exact comparison: arXiv:2405.08950v2, §4, Lemmas 4.1–4.2.

Mirzaii, B., & Torres Pérez, E. (2026). The low dimensional homology groups of the elementary group of degree two. *Journal of Homotopy and Related Structures, 21*, 509–535. https://doi.org/10.1007/s40062-026-00401-3. Body checked: arXiv:2407.17632v3, introduction, §2, and the §3 stabilizer definitions.

Torres Pérez, E. (2026). *Remarks on the refined scissors congruence group and the third homology of SL₂* [Preprint]. arXiv. https://arxiv.org/abs/2608.08890. Exact comparison: §2 of the current primary TeX.

van der Kallen, W. (1989). A module structure on certain orbit sets of unimodular rows. *Journal of Pure and Applied Algebra, 57*(3), 281–316. https://doi.org/10.1016/0022-4049(89)90035-2. Exact comparison: §3.2, p. 293; Theorem 4.1, p. 297; Theorem 7.7, p. 311.


## Continuation response and final page reading — 3 December 2026

The complete unchanged mathematical body and all pages were read again. The continuation adjusts title/abstract attribution and date only; the strict A–C reconstruction and answered fresh referee report keep their original 2 December dates.

The current PDF has 14 pages. All 14 were visually inspected in this continuation, with no layout correction required; the final build reports no overfull box or unresolved reference. Current source and PDF hashes, the exact reading scope, and the page evidence are recorded in `VOL_IV_B_COMBINATORIAL_papers_CONTINUATION_REVIEW.json`. The historical report and proof freezes above retain their original dates and exposure status. No human has checked the paper.
