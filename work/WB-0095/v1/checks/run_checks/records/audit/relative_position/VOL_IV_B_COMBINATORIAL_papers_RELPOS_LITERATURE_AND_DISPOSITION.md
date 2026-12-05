# Relative positions: literature boundary and recommended disposition

Prepared by **GPT-6 Astra Pro**, 2 December 2026. A separate reasoning-effort setting is not exposed. This is a preparatory mathematical/literature audit. No final manuscript has been written. The proof of the new enumeration remains in the separate proof-audit file, which the parent has not been asked to open before its independent reconstruction.

## 1. Recommendation

**Proceed toward a paper centered on the complete contact enumeration of the alternating rank-three oriented matroid, equivalently on Boolean intervals in corank-three higher Bruhat orders, subject to independent reproof.** Use the relative-position surface and its marked extension-complex comparison as applications or a carefully bounded second part. Do not retain all 41 pages merely because each supporting proposition is correct.

This recommendation follows from a specific theorem, not a general impression that the historical material is interesting. With (c_j(n)) denoting ordinary unoriented single-element extensions with exactly (j) old-vertex contacts, the proposed formula is

\[
c_j(n)=
\frac{n\,2^{n-2j-3}(n-j-2)!}{j!(n-2j)!}
\bigl(n^2+3n-6j-4\bigr)-n\mathbf1_{j=0},
\qquad 0\le j\le\lfloor n/2\rfloor.
\]

The zero-contact specialization (c_0=(n+4)2^{n-3}-n) is known, and must be credited to Ziegler (1993, Proposition 7.1); Chau (2024, Theorem 7.4) gives an explicit proof and the decomposition refined here. The candidate contribution is the full zero/contact refinement, including all lower-dimensional extension strata. R1–R5, with precise definitions, are in the separate statements-only file.

There is a clear audience beyond a chosen surface gluing. For (n\ge4), (2c_j(n)) is the number of Boolean intervals of rank (j) in (B(n,n-3)), including singleton intervals for (j=0). The link is established by the current primary literature, especially Poliakova (2026, Proposition 3.1, Lemma 3.4 and Theorem 3.10). The rank enumeration is not stated in that paper.

The proposed theorem has been proved in the audit file and checked by an independent exact row-constraint enumeration for (3\le n\le10). It still requires the parent's statements-only reconstruction and a fresh referee. Those gates concern the proof, not authorization to continue the preparation already requested.

## 2. Why the 2026 literature changes the framing

### Poliakova's current result

The complete nine-page arXiv:2607.21420v1, dated 23 July 2026, was downloaded from the versioned arXiv PDF endpoint and read in full, including every proof. Its title is *Homotopy types of intervals in corank-three higher Bruhat orders*. The web renderer failed to open the arXiv page in some calls; the actual primary PDF was obtained and hashed. The SHA-256 is `2368c91691d29edad63dcf977b28683ce5d893714910cf08b95016a1023a7f56`.

The paper proves Reiner's homotopy-type conjecture in corank three. In its coconsistent-graph model, a proper nontrivial interval is facial precisely when its difference graph is a nonempty matching or a full star; the full interval corresponds to the complete graph. Matching intervals are Boolean. All nonfacial proper intervals are contractible. These are structural results, not an enumeration of matching intervals by size (Poliakova, 2026, pp. 4–7).

For (n\ge4), the non-matching facial cases are not Boolean: a full-star interval has two atoms but length (n-1\ge3), while the full higher Bruhat order has three atoms and more than eight elements. Thus every Boolean interval is a matching interval. This is a short consequence of already published/preprinted structure; it must not be presented as a new classification. The new candidate is its explicit count.

Poliakova explicitly credits Ziegler and Chau for enumeration in the introduction. No theorem, displayed formula or proof in the paper counts the matching intervals. Its bibliography contains no separate contact-refinement enumeration. That is a strong relevance check, but still not a proof of absolute novelty.

### Reiner's original question

Reiner's 1999 chapter was opened in the published SLMath/MSRI PDF, and pp. 326–328 were read. Conjecture 6.9 on p. 327 concerns which intervals arise from subdivisions and their homotopy type. The discussion following it identifies facial intervals as products of smaller higher Bruhat orders. Question 6.11 on p. 328 formulates the corresponding map from general extension spaces to intervals of uniform-extension orders. This is the correct classical context for the proposed enumeration. It does not supply the formula above (Reiner, 1999).

### Boolean intervals in ordinary weak order

Adenbaum, Elder, Harris and Martínez Mori (2024) give a rank enumeration for Boolean intervals in the weak order of a finite Coxeter group in terms of independent sets of its Coxeter graph. The versioned arXiv abstract was opened and hashed; no full-text proof reading is claimed here. Its scope includes the familiar weak-order example (B(4,1)), but does not state a theorem for general (B(n,n-3)). It is relevant comparison literature, not a source for the new formula. The overlap at (n=4) gives the expected counts (24,36,6).

## 3. Known results that must not be repackaged as new

### Localization and the contact cube

Las Vergnas's localization criterion is the basic input. The original 1978 article was not freshly opened; its primary statement was inspected in Bailey's thesis, Theorem 4.1 (printed pp. 33–34), and in Backman, Santos and Yuen's published 2026 article, Lemma 2.4 (p. 978). The latter explicitly credits Las Vergnas and the standard oriented-matroid book.

For an ordinary rank-three extension, the contacts are disjoint old vertex supports. Independent local resolutions give the familiar cube of (3^\nu) signs and its (2^\nu) chambers. Hua's finite verification addresses this local combinatorial model; it does not independently supply the full topological dictionary or global surface gluing. R1, the signed-graph test for saturated contact partitions, and R2, its six-line locality consequence, are useful explicit forms of localization but should not carry a major novelty claim on their own.

### Extension-space topology

Sturmfels and Ziegler's author preprint was read at the actual dependencies: Lemma 3.2; the definitions and contractible-fiber lemmas in Section 3; Proposition 3.9; Theorem 3.11 and Corollary 3.12 with their proofs; and the Euclidean-program statements in Section 4 through Corollary 4.5. Rank-three extension spaces have the required homotopy-sphere behavior. The free new-element-reorientation quotient is the projective-plane homotopy model. This is classical material (Sturmfels & Ziegler, 1993).

The current source's **marked** puncture and band comparison is a more specific assertion. It must keep its boundary-meridian maps and relative gluing argument. An unmarked sphere theorem alone does not identify a collection of distinguished loops or prove that replacing the distinguished disks by bands has the claimed relative homotopy type.

### Polygon injectivity

Richter-Gebert and Ziegler (1994, Theorem 4.1) prove uniqueness of an extension, up to reorienting its new element, from prescribed deletion and contraction data. The entire statement and proof in the author version, pp. 13–15, were read. This already settles the algebraic content of signed-polygon injectivity once the contraction is recovered from the word. The packet-order calibration, exact image criterion and invalid local-word fixture remain useful concrete refinements. They should be distinguished from the known uniqueness theorem.

### Stable alternating enumeration

Ziegler (1993), Proposition 7.1, gives the zero-contact count. Proposition 7.2 is a refinement by inversion number, not by zero/contact number. The author preprint's complete Section 7 was read. Chau's Section 7 was then read in full at Lemmas 7.2–7.3 and Theorem 7.4, including proofs. The new audit proof deliberately attributes the zero-free decomposition to these sources and adds zero cells rather than claiming an unrelated enumeration method.

### Sweeps and signotopes

Felsner and Weil's author version was opened at the pseudoline conventions and the full sweeping lemma with Claims A–B. Bergold, Felsner and Scheucher (2023) was checked at its introduction and Levi-type extension context; Bergold, Egeling and Hoang (2025) was checked at its definitions, main enumeration and concluding discussion. The latter counts signotopes with a prescribed number of positive signs and has no zero-sign/contact statistic in the stated model. Neither opened source states the candidate R4 formula. These papers delimit relevant current techniques; they are not proofs that no other formula exists.

## 4. Source-specific repair and limitations

The controlling paper's bibliography identifies Backman–Santos–Yuen's Lemma 2.4 with arXiv:1904.03562v3. That is the wrong representation: in that arXiv version, item 2.4 is a definition. The 2026 published article contains the cited localization lemma on p. 978. The repair is to cite the published PDF as the source actually used. The theorem itself remains valid.

The Chau arXiv version record identifies v1 submitted on 13 December 2024. The current HTML rendering displays a later internal date. This audit retains the versioned locator and raw-PDF hash rather than inventing a later arXiv version. Poliakova's opened paper is explicitly v1. Publication status and source representation must be reported separately.

Dobbins's Section 2.6 and Theorem 2.7.1 were opened in the published 2021 PDF. The realization-space theorem does not automatically identify a pointwise deletion fiber over a fixed embedded old arrangement. The current source's caveat is correct. Its counterexample concerns fixed straight realization and must not be relabelled as intrinsic nonstretchability.

Hua's Section 61, printed pp. 310–313, was read in full in the cached exact v3 PDF. The finding `154-dihedral-monodromy-half-turn` is an asserted historical direction, not a proved unconditional theorem about the completed surface. Full dihedral image, cut-monodromy index, local-system descent and the fixed locus of the half-turn are separate questions.

## 5. Bounded novelty conclusion

As of 2 December 2026, the opened relevant primary sources do not contain the complete coefficient formula R4 or its Boolean-interval enumeration R5. The closest sources separate into three types:

1. Ziegler and Chau count the zero-contact objects.
2. Poliakova characterizes and studies the homotopy types of the relevant intervals.
3. Las Vergnas and the later expositions supply the localization criterion underlying the refinement.

Targeted searches included combinations of “corank-three”, “higher Bruhat”, “Boolean intervals”, “matching”, “facial intervals”, “f-vector”, “nonuniform alternating extension”, “cyclic zonotope”, “partial coconsistent”, and the exact initial total-count sequences. Primary-source checks were pursued when a relevant hit appeared. The 2026 Poliakova paper was found through this process and materially improved the framing. Negative search results are not a proof that a theorem has never appeared, and the final manuscript should use a modest novelty statement tied to the literature actually checked.

The old 41-page source should therefore **not be rejected as merely a convention calculation**, but neither should it be submitted unchanged on the strength of the genus formula. A focused theorem about all contact strata has a substantially clearer purpose. The marked comparison and the surface genera are mathematically natural consequences in this project. The historical transport questions, normal-arc clarification and weighted necessary conditions can move to a short discussion or audit record unless needed by the central proof.

## 6. What remains before drafting

The parent should reconstruct R1–R5 from the statements-only sheet before reading the proof audit. A subsequent fresh referee should examine the full zero-refined decomposition, especially the zero bridge and the two boundary coefficients, and the precise Boolean-interval dictionary. The surface application needs its own local-link and marked-comparison proofs in the eventual text. No new proof of global dihedral monodromy is certified, and none is required for the proposed enumerative paper.

## References and exact read locators

Adenbaum, B., Elder, J., Harris, P. E., & Martínez Mori, J. C. (2024). *Boolean intervals in the weak Bruhat order of a finite Coxeter group* (arXiv:2403.07989v1). https://arxiv.org/abs/2403.07989v1. **Read:** versioned abstract and metadata only.

Backman, S., Santos, F., & Yuen, C. H. (2026). Extension-lifting bijections for oriented matroids. *Discrete & Computational Geometry, 75*, 969–994. https://doi.org/10.1007/s00454-026-00834-w. **Read:** published Section 2.1, especially Definition 2.1 and Lemmas 2.2–2.4; Lemma 2.4 is on p. 978. Raw source: https://link.springer.com/content/pdf/10.1007/s00454-026-00834-w.pdf.

Bailey, G. D. (1997). *Tilings of zonotopes: Discriminantal arrangements, oriented matroids, and enumeration* [Doctoral dissertation, University of Minnesota]. https://www.math.ucdavis.edu/~deloera/MISC/LA-BIBLIO/trunk/ReinerVictor/Reiner7.pdf. **Read visually:** PDF pp. 40–42, printed pp. 33–35, including Theorem 4.1 and the local row patterns. The PDF has no usable text extraction in this audit.

Bergold, H., Egeling, L., & Hoang, H. P. (2025). Signotopes with few plus signs. In *41st International Symposium on Computational Geometry (SoCG 2025)* (LIPIcs, Vol. 332, Article 16). https://doi.org/10.4230/LIPIcs.SoCG.2025.16. **Read:** introductory definitions, main theorem, Corollary 4 and Section 8 context. Author names were verified against the opened PDF cover.

Bergold, H., Felsner, S., & Scheucher, M. (2023). An extension theorem for signotopes. In *39th International Symposium on Computational Geometry (SoCG 2023)* (LIPIcs, Vol. 258, Article 17). https://doi.org/10.4230/LIPIcs.SoCG.2023.17. **Read:** introduction and Levi/odd-rank extension statements, pp. 1–4; no full-proof reading claimed.

Chau, H. (2024). *On enumerating higher Bruhat orders through deletion and contraction* (arXiv:2412.10532v1). https://arxiv.org/abs/2412.10532v1. **Read:** introductory results and Section 7, Lemmas 7.2–7.3 and Theorem 7.4 with proofs; selected Section 6 context.

Dobbins, M. G. (2021). Grassmannians and pseudosphere arrangements. *Journal de l'École polytechnique—Mathématiques, 8*, 1225–1274. https://doi.org/10.5802/jep.171. **Read:** Section 2.6, Theorems 2.7.1–2.7.2 and their scope, and the proof paragraph of Theorem 2.7.1 in Section 3.3; its intermediate lemmas were not all independently reconstructed. Raw source: https://www.numdam.org/item/10.5802/jep.171.pdf.

Felsner, S., & Weil, H. (2001). Sweeps, arrangements and signotopes. *Discrete Applied Mathematics, 109*, 67–94. https://page.math.tu-berlin.de/~felsner/Paper/sas-dam-rev.pdf. **Read:** September 1999 author version, initial pseudoline definitions and Section 2, Lemma 1 with Claims A–B.

Grothendieck, A. (1984). *Esquisse d'un programme*. https://webusers.imj-prg.fr/~leila.schneps/grothendieckcircle/EsquisseFr.pdf. **Read:** Section 8's opening discussion through the relative-position surface and conformal context, printed pp. 39–41; exact transcription lines 1499–1600.

Hua, M. (2026). *Grothendieck's Montpellier notes* (Hexagon 2611.00125v3). https://hexagonmath.org/2611.00125v3. **Read:** Section 61, printed pp. 310–313, including the limits on its finite verified models. Exact cached PDF SHA-256: `91bca0c58d8622873bf6e208dcc95dd63612e20723d6e17ddf2a268cb98c4656`.

Las Vergnas, M. (1978). Extensions ponctuelles d'une géométrie combinatoire orientée. In *Problèmes combinatoires et théorie des graphes* (Colloques internationaux du C.N.R.S., No. 260, pp. 265–270). C.N.R.S. **Bibliographic attribution only:** original full text not newly opened; use the opened primary expositions above for the checked statement.

Poliakova, D. (2026). *Homotopy types of intervals in corank-three higher Bruhat orders* (arXiv:2607.21420v1). https://arxiv.org/abs/2607.21420v1. **Read:** complete nine-page PDF, all definitions, propositions, proofs, references and figure caption. Key locators: Proposition 3.1, p. 4; Lemma 3.4, p. 6; Theorem 3.10, p. 7.

Reiner, V. (1999). The generalized Baues problem. In *New perspectives in geometric combinatorics* (MSRI Publications, Vol. 38, pp. 293–336). Cambridge University Press. https://library.slmath.org/books/Book38/files/reiner.pdf. **Read:** higher Bruhat discussion, Conjecture 6.9 and Question 6.11, printed pp. 326–328. The displayed volume title follows the opened published chapter cover; some secondary bibliographies use a different wording.

Richter-Gebert, J., & Ziegler, G. M. (1994). Zonotopal tilings and the Bohne–Dress theorem. In *Jerusalem combinatorics '93* (Contemporary Mathematics, Vol. 178, pp. 211–232). American Mathematical Society. https://science-to-touch.com/Articles/jrg/13_BohneDress.pdf. **Read:** Theorem 4.1 and its full proof, author-version pp. 13–15. The published scan was also located but not visually reread.

Richter-Gebert, J., & Ziegler, G. M. (n.d.). *Oriented matroids* [Author version of handbook chapter]. https://science-to-touch.com/Articles/jrg/21_OrientedMatroids.pdf. **Read:** Section 7.1.4, pp. 6–7, and Section 7.2.3, pp. 10–11, in the opened 24-page version.

Sturmfels, B., & Ziegler, G. M. (1993). Extension spaces of oriented matroids. *Discrete & Computational Geometry, 10*, 23–45. https://doi.org/10.1007/BF02573961. **Read representation:** https://www.mi.fu-berlin.de/math/groups/discgeom/ziegler/Preprintfiles/020PREPRINT.pdf; Sections 3–4 at the precise dependencies listed above, especially Theorem 3.11, Corollary 3.12, Proposition 4.2 and Corollary 4.5.

Welker, V., Ziegler, G. M., & Živaljević, R. T. (1997). *Homotopy colimits—comparison lemmas for combinatorial applications* [Author preprint, 9 October 1997]. https://www.mi.fu-berlin.de/math/groups/discgeom/ziegler/Preprintfiles/041PREPRINT.pdf. **Read:** Lemma 2.4, printed p. 9, and the following projection-lemma statement. This citation identifies the exact opened representation rather than claiming a fresh reading of the later journal publication.

Ziegler, G. M. (1993). Higher Bruhat orders and cyclic hyperplane arrangements. *Topology, 32*(2), 259–279. https://doi.org/10.1016/0040-9383(93)90019-R. **Read representation:** https://www.mi.fu-berlin.de/math/groups/discgeom/ziegler/Preprintfiles/025PREPRINT.pdf; complete Section 7, pp. 23–24, and the uniform-extension dictionary in Sections 3–4. Proposition 7.1 is the stable count; Proposition 7.2 uses a different statistic.
