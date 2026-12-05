# Full referee report: finite cartographic sets

**Manuscript:** *Grothendieck’s finite cartographic sets: normalized cells, recognition, and isotopy*.

**Referee:** GPT-6 Astra (OpenAI), ChatGPT Pro mode. Reasoning effort was not separately exposed. Date: 2 December 2026. No human check is claimed.

## 1. Decision and scope

**Mathematical decision: pass after the recorded clarifications and attribution corrections.** Theorems A–E hold in the finite normalized-ball category actually defined in the manuscript. The strongest main conclusion is Theorem E: arbitrary admissible maps, including maps between underlying spaces that are not manifolds, are classified up to admissible isotopy by orbitwise bijective incidence-cascade maps. For two maps with the same cascade, the flag-fixing factorization (f=g\circ h) has a **unique** such homeomorphism (h), and (h) is isotopic to the identity. Theorem C is its full-flag specialization after the codimension-one folding obstruction has been excluded.

The recognition theorem combines established combinatorial and topological structures in a precisely delimited filtration category. Its compatibility condition (R) is **exactly the orthogonality axiom of Cardoze, Miller, and Phillips (2006, Definition 3, p. 255)**. The new labelled Remark `rem-flags-orthogonality` proves that equivalence and shows that adjacent quotient levels suffice. The chamber construction, regular-cell object reconstruction, manifold criterion, two-dart warning example, and algorithmic inputs all have explicit prior credit. Theorems A–B already occurred in the project’s prepared manuscript dated 30 November 2026; this is now acknowledged in the abstract, introduction, methods statement, and bibliography.

No claim of priority over every publication is justified by the searches. The supported contribution is the exact synthesis for Grothendieck’s stated category and the complete map/isotopy statements and obstructions proved here. The searched and read precedents do not state that whole map classification for this same category. This is a bounded comparison, not a universal novelty certificate.

The final source, reference input, PDF, build, page inspection, report, and audit hashes are bound together by `audit/flags_referee/VOL_IV_B_COMBINATORIAL_papers_FLAGS_REFEREE_FREEZE.json`. The source and PDF hashes in that manifest identify the version to which this decision applies.

## 2. Independent reconstruction and exposure boundary

Before reading any candidate proof, older cartographic manuscript, root derivation, or related proof audit, I read only these two project inputs:

| Statement-only input | SHA256 |
|---|---|
| `audit/flags_root/VOL_IV_B_COMBINATORIAL_papers_FLAGS_STATEMENTS_ONLY.md` | `73ae7c4f925cfcf3a7bab2cabfdcfb04263b266742d2a19f418e085f683751db` |
| `audit/flags_root/VOL_IV_B_COMBINATORIAL_papers_FLAGS_D3_STATEMENT_ADDENDUM.md` | `2528a1e0c5b7f325cafdb4a02d011899d665bafb3e4643a212c6567e5f122f40` |

I reconstructed A–E, including all three parts of D, in `audit/flags_referee/VOL_IV_B_COMBINATORIAL_papers_FLAGS_INDEPENDENT_DERIVATION.md`. Its SHA256 is `09c3dc5cfac6466e314dcb5e0e97b5a004178029d14032f62fbc4913afbf6f4d`. The independent freeze was written at **2026-12-02T18:52:16.539549+00:00**; the freeze JSON has SHA256 `7e51bdbc349f4f64455c11322d5f10f0b818c4752664d6c805d7e87f3730c35f`.

**No independent reconstruction gap was deferred until proof exposure.** The reconstruction explicitly treated the classical manifold characterization, surface classification, Poincaré theorem, three-sphere recognition, and Novikov family as cited external inputs. It did not claim new proofs of those classical results. Its negative algorithmic reduction used a two-cone filtration directly; the candidate instead uses the full flags of a simplicial suspension. Both reductions are valid, and the candidate’s necessary normal-residue verification was checked separately.

Only after reporting that freeze did I read the complete candidate TeX and reference input, the designated archival transcription, relevant notes and doubts, earlier project versions, and the author’s checker. I did not author the initial candidate. During this subsequent review, the parent expressly authorized my edits to the boundary-isotopy paragraph, uniqueness of (h), earlier-version credit, Hua metadata, and the newly found orthogonality comparison. These edits are **post-exposure referee amendments**, not retrospectively claimed parts of the statement-only reconstruction. The new orthogonality remark was discovered and proved during the literature review.

## 3. The proof attacks that matter

### 3.1 Normalized sheets and the parameter issue

An open-cell covering sheet is a homeomorphism because its connected base is an open ball. This fact alone does not give a homeomorphism of the normalized closures. The finite-sheet lemma supplies the missing step: nested connected interior neighborhoods have compact connected image-cluster sets, and those cluster sets lie in a finite characteristic fibre. They are singletons. Compactness and the closed graph then give a continuous extension. Applying the same argument to the inverse, using finiteness of the other characteristic map, gives a homeomorphism.

I checked both finiteness hypotheses, the zero-dimensional case, Hausdorffness, the density argument, and the use of ball rather than arbitrary compactification neighborhoods. A disk-interior homeomorphism whose angular boundary limit collapses a nontrivial boundary arc shows why finiteness cannot simply be dropped. That attack is recorded explicitly in the frozen derivation.

The interval-parameter lemma does not assume continuity of the family of inverses on the noncompact interiors. Connected product neighborhoods, including at the endpoints of the parameter interval, give a jointly continuous extension; the individual slices are already homeomorphisms by the finite-sheet lemma. Compactness then makes the extended product map a homeomorphism. Thus incidence flags really are constant along the paper’s jointly continuous isotopies. A uniform bound on the slice fibre cardinalities is not needed.

### 3.2 Reconstruction and lower quotient identities

The colored chamber quotient retains simplex coordinates. At a point with a specified positive-coordinate set, only omitted-color generators identify the label. This establishes the actual face identities and the cone-attachment description. Several faces may have the same vertex set. Taking a simplicial complex of vertex sets too early loses information; the barycentric subdivision must use the actual face poset.

For necessity, compatible normalized-cell coordinates are constructed before asserting the quotient formula for flags. Normal-link connectivity then shows that two completions of a fixed lower flag are related by higher flag changes. This is the point at which the manifold hypothesis rules out a reconstruction that merely normalizes a singular space. I checked the argument against the suspension example and against the known two-dart generalized map. The latter has a spherical chamber realization but fails the normalized interval condition; it is not a counterexample to A.

For sufficiency, (R) identifies each normalized boundary cell with its target normalized cell, not merely its underlying open stratum. The proof establishes the recursive admissibility of the boundary filtration and then its finite attaching map. Conditions (S) and (M) do different jobs: the former makes each proposed normalization a ball; the latter makes the final realization a manifold. Neither can be silently replaced by the other.

### 3.3 Exact gluing and isotopy in E

For maps with identical cascades, the normalized formula (h_e=\bar g_e^{-1}\bar f_e) is sound because the target normalized cell is the same. On a shared incidence, both maps specify the same target sheet. Cancellation is performed inside that sheet, or inside its injectively mapped open lower cell; global cancellation through a many-to-one attaching map would be invalid. Induction makes these normalized maps and their inverses glue. Uniqueness follows pointwise because the sought (h) preserves every open source cell and (g) is injective on that cell.

The isotopy proof needs a sheetwise boundary lift rather than a covering-homotopy theorem across the whole stratified boundary. The revised text now spells out the lift. If (a_b:D_b\to D_c) is a normalized incidence-sheet homeomorphism and (J_{c,t}) is the lower normalized isotopy, the required lift is (a_b^{-1}J_{c,t}a_b). Fixed incidence flags identify the correct sheets on intersections. The resulting boundary family (k_t), with (k_0=a|_{\partial D}), extends with the exact prescribed initial value by

\[
 C(k_t)\,C(k_0)^{-1}a.
\]

After lower skeleta have been made stationary, the Alexander formula contracts each remaining ball homeomorphism relative to its boundary. Finitely many cells and levels give a jointly continuous filtered isotopy. This resolves the initial-value and gluing questions without an assumption of local flatness.

Existence is also exact. Compatible chamber coordinates on all normalized cells are chosen inductively using unique sheet extensions. The orbit bijections give boundary homeomorphisms, and the cascade identities make their radial extensions commute with attaching maps. The independent derivation also gives a dimension-by-dimension adjustment argument, using the lower-dimensional factorization theorem to make the boundary square commute before extension. Thus the proof does not merely assert that separately chosen cell maps can be glued.

### 3.4 Full flags and the three distinct obstructions

Top equivariance exactly excludes folding across a codimension-one stratum: the two source half-ball incidences must land on opposite target sides. The proof uses local collars in normalized balls and the finite quotient structure, not an unproved ambient local-flatness assumption. The top-residue bijection propagates to all lower normalized residues through the already established quotient identities and (R). The uniqueness isotopy in E remains restricted after precomposition, so it proves faithfulness in C’s restricted isotopy category.

The six-edge circle walk (0,1,2,0,2,1,0) is admissible on strata and folds at vertices; it fails the top involution. The double-(p)-gon reduction to the double-(q)-gon for a proper divisor (q\mid p) is fully equivariant but has a nonbijective normalized face residue. Its boundary degree cannot be the restriction of a normalized disk homeomorphism. These examples attack different implications.

For D(3), a nonidentity orientation-preserving homeomorphism supported inside a face fixes all darts and is an actual morphism in Jones and Singerman’s convention. Their indicated actual-map functor therefore has a kernel and cannot be faithful. This does not refute their object classification, their explicit dart-fixing kernel in Corollary 3.2, or a quotient interpretation. Their allowance of branching within a face is separately distinguished from the present admissibility condition.

### 3.5 Manifold and algorithmic limits

The link test uses integral reduced homology of every nonempty simplex link, including torsion, and simple connectivity of vertex links in dimensions at least three. It does not require global sphere homology. The four-dimensional completion is valid: local homology makes edge links two-spheres, hence vertex links closed three-manifolds; their simple connectivity gives three-spheres by Poincaré. Necessity of vertex-link simple connectivity follows by putting a punctured Euclidean coordinate ball between nested punctured cones.

The low-dimensional algorithm checks the three-manifold promise before invoking Thompson’s three-sphere algorithm. The negative range uses Novikov’s fixed-dimensional effective family of closed PL homology spheres, with the alternatives PL sphere and nontrivial fundamental group. The source’s §10, pp. 169–171, really provides this promise. Its unrelated earlier claims about a three-sphere algorithm are not used. A single suspension raises the hard dimension by one and retains connected normal residues. Its nonsimply connected apex link obstructs a manifold chart. This proves precisely (n\ge6). Nothing here decides dimension five or proves equivalence with four-sphere recognition.

## 4. Every formal item checked

The current source has 26 labelled formal items. The following table records the mathematical check, including definitions. A machine-readable companion also records exact source locators and hashes.

| Label | Verdict and decisive check |
|---|---|
| `def-flags-filtration` | Coherent recursive finite-ball definition; finite characteristic fibres, inverse-image boundary filtration, and empty sheet collections are explicit. |
| `def-flags-chambers` | Quotients and operator descent use the correct separated indices; no unsupported descent of the top operator on a lower quotient. |
| `def-flags-linktest` | Integral local homology, vertex fundamental groups, purity and empty-sphere convention have the required scope. |
| `thm-flags-recognition` | A holds in both directions; recursive boundaries, finite attachment, normal residues and connected/transitive equivalence checked. |
| `rem-flags-orthogonality` | Complete equivalence with the prior axiom; adjacent instances imply the whole family by successively shrinking the higher orbit. Added after the blind freeze. |
| `thm-flags-algorithms` | B has correct input promises and exact ranges; no result asserted in dimension five. |
| `thm-flags-maps` | C is a category equivalence after both restrictions; morphism composition and restricted uniqueness isotopies checked. |
| `thm-flags-obstructions` | D’s three failures are separate and valid, including the literal classical functor qualification. |
| `thm-flags-cascade-maps` | E holds for arbitrary finite admissible spaces; existence, exact gluing, unique factorization and isotopy proved. |
| `lem-flags-coordinate` | Coordinate quotient gives embedded closed simplices with actual face identities; cone interiors are not collapsed. |
| `lem-flags-sheet` | Connected finite cluster sets and inverse extension prove the homeomorphism. Both finite maps are used. |
| `lem-flags-parameter` | Joint extension works at boundary and parameter endpoints; no unjustified inverse-family continuity assumption. |
| `lem-flags-residues` | Homology links supply normal pseudomanifold connectivity needed for higher flag moves. |
| `prop-flags-cascade` | Compatible normalized coordinates constructed before quotient identification; lower flag sets really are (F_i). |
| `lem-flags-manifold` | Classical criterion correctly completed in dimension four; low-dimensional cases checked directly. |
| `prop-flags-two-darts` | Known generalized-map sphere fails both the necessary interval residue and its incidence injection; primary example explicitly credited. |
| `prop-flags-lowtests` | Arbitrary input complexes are filtered to the required manifold promise before sphere recognition. |
| `lem-flags-suspension` | All relevant normal residues remain connected; chamber realization recovers the actual suspension, not a normalization. |
| `lem-flags-general-coordinates` | Finite sheet uniqueness makes boundary coordinate pullbacks compatible in arbitrary admissible spaces. |
| `lem-flags-map-lifts` | Open-cell covering, normalized lift, lower transition compatibility, and isotopy constancy checked. |
| `lem-flags-flag-isotopy` | Sheetwise lift, exact initial-value extension and relative-boundary Alexander formula now explicit. |
| `lem-flags-top-propagation` | Top-orbit bijection propagates down via quotient diagrams and (R), including (j=0). |
| `lem-flags-two-sides` | Two-half-ball local test proves the exact relation between top equivariance and the restricted condition. |
| `prop-flags-fold` | Six-to-three circle example has finite fibres and stratum coverings but fails top equivariance. |
| `prop-flags-polygon-map` | Divisibility reduction is equivariant; a proper residue collapse obstructs extension over normalized disks. |
| `prop-flags-js` | Actual-map kernel follows from a face-supported homeomorphism; claims about the cited source are carefully delimited. |

Additional edge cases checked: dimension zero, empty flag set if the empty manifold is admitted, disconnected spaces, nonsurjective maps with empty sheet collections, multiple incidences with equal target vertices, characteristic maps identifying different boundary points, arbitrary finite filtration lengths in E, the identity cascade, and a source with several open cells mapping to the same target cell. No test depends on treating a finite-fibre map as a covering on the entire space.

## 5. Archive and earlier-version comparison

### 5.1 Designated archival text

All eight designated transcription files `source/his_text/76/76_scan036.tex` through `76_scan043.tex` were read fully after the independent freeze. The relevant `K76-03_notes.md` and `K76-03_mathnotes.md` were read fully. In `K76-03_audit.md` the scan-36–43 sections were read fully; in `K76-03_doubts.md` all rows for those scans were read, including uncertain notation, retained slips and witness comparisons. This is a text-of-record review. An optional transfer of the original `https://grothendieck.umontpellier.fr/76.pdf` was stopped by the bounded 30-second attempt and produced no usable PDF. I therefore do **not** claim a fresh handwriting or facsimile verification.

| Archive locus and issue | Current disposition |
|---|---|
| Scan 36: normalized closed balls and finite boundary maps | Retained explicitly in Definition `def-flags-filtration`. |
| Scans 36–37: recursive pullback boundary filtration and coverings over strata | Retained, with normalized sheets proved to extend homeomorphically. |
| Scan 37: finite morphisms with exact inverse-image filtrations | Retained as admissible maps; E classifies this whole category. |
| Scans 37–38: flag changes and two incidences | Proved using normalized boundaries and manifold local homology. |
| Scan 38: distant commutation and index slip | Correct range includes σ₀; the retained transcription’s range is not silently treated as a valid theorem. |
| Scan 39: generator-wise freedom | Correctly means each involution has no fixed point, not free action of the infinite group. |
| Scan 39, Theorem 1: full flags and full faithfulness up to isotopy | Requires C’s source restriction and target residue bijectivity; D(1)–D(2) show the missing hypotheses. |
| Scans 39–40, Theorem 2: cascade full faithfulness | E supplies the precise orbitwise-bijective target morphisms. The polygon reduction is already a cascade map, so unrestricted fullness fails here too. |
| Scan 40, Theorem 3: higher-operator orbit quotients | Proved, with the normal-residue issue made explicit. |
| Scan 41: inverse construction by cones | Made explicit by the coordinate quotient and A’s sufficiency proof. |
| Scan 41: suggested adjoints | Remains unproved; no adjunction with all finite cartographic sets is claimed. |
| Scan 42: barycentric constructions | Actual incidence faces retained; ordinary subdivision formed only afterward. |
| Scan 43: essential image and sphere/Poincaré difficulty | A gives the precise category; B states the proved algorithmic boundary and leaves dimension five undecided. |
| Scan 43: further duality, products and fibrations | Outside the proved claims; no solution inferred from the present results. |

The recorded doubts about boundary dimension and a missing initial involution index are resolved by explicit definitions and proofs, not by claiming that the handwriting said something different. The archive’s question marks and “verify” annotations remain part of the source interpretation.

### 5.2 All older formal claims

The prepared and held-back files are byte-identical: SHA256 `448fad6acef9e27120bda0346fdeb58cd310ca16d595095924f2008a1503d4ba`. The first-run file has SHA256 `d589e7cfd3900fead2cfdc812fb165b880091dbd6d38bff6d496642ae21df8f9`. All older nonmatching text blocks were read in full; remaining blocks were verified byte-for-byte against the fully read current text. This method covers the complete source, without counting a truncated display as a read.

All three older versions contain the same 13 labelled formal items: the three definitions and the ten results listed below. The previous drafts already credited the chamber construction and the two-dart example. Their former checking claims are source claims; they are not certified by the present referee.

| Earlier result | Current handling |
|---|---|
| A, `thm-flags-recognition` | Retained; explicitly credited to the earlier prepared version. |
| B, `thm-flags-algorithms` | Retained; exact classical input promises freshly verified. |
| `lem-flags-coordinate` | Retained and checked, including actual face identities. |
| `lem-flags-sheet` | Retained; supplies the map extension argument as well. |
| `lem-flags-residues` | Retained; needed both for A and the negative reduction. |
| `prop-flags-cascade` | Retained; checked against normalized attachments. |
| `lem-flags-manifold` | Retained with precise Edwards/Freedman/Morgan–Tian source comparison. |
| `prop-flags-two-darts` | Retained; exact Alayrangues et al. figure freshly inspected. |
| `prop-flags-lowtests` | Retained; manifold promises before Thompson explicitly checked. |
| `lem-flags-suspension` | Retained; no normalization loss in the reduction. |

The three definitions retain their category and conventions. The old versions left the morphism classification open; C, D and E supply the present completion. The broader adjunction remains open in this paper. The added orthogonality remark is a newly explicit comparison with prior literature, not a newly invented compatibility axiom.

## 6. Literature gate and precise primary locators

Searches were conducted afresh through 2 December 2026 under **cartographic groups, generalized maps, n-G-maps, cell-tuples, cell-chains, cell-maps, colored chamber graphs, maniplexes, normalized cells, isotopy, manifold recognition and sphere recognition**. The recorded queries include arXiv, journals and author pages, ECCC, MathOverflow, Zenodo and Hexagon. Ambiguous “generalized maps” hits about harmonic maps or Lie groupoids were excluded by subject. MathOverflow supplied leads to classical manifold recognition; it was not used in place of the primary theorem. No matching ECCC result or exact Zenodo classification was located in the scoped queries. Those nonhits are search evidence only, not proof of priority or exhaustive database coverage.

The following records distinguish direct reading from discovery-only metadata. Download hashes, exact URLs and scopes are also in the audit’s source manifest. No externally authored source copies have been placed in the deliverable tree.

| Source | Actual scope read and comparison |
|---|---|
| Voevodsky (1990) | All four pages of the author-archive text. §§2.0–2.5 give cartographic semisimplicial objects and coverings away from the chamber codimension-two skeleton; §§3.1, 3.5–3.6 distinguish manifolds, possible normalization and recovery of a triangulated manifold. The allowed maps are not silently identified with the present open-cell covering condition. |
| Brisson (1993) | §3, pp. 393–395, and Theorem 2, pp. 409–410, with introductory scope. Closed cells are embedded balls; finite regular CW subdivisions are explicitly identified. The theorem is object reconstruction up to cell-preserving homeomorphism, not E’s classification of arbitrary admissible maps modulo isotopy. |
| Cardoze et al. (2006) | Introduction and §§2–3, pp. 249–255; §§5–6, pp. 260–262; relevant later discussion. Definition 3 is exactly (R), as now proved. Free closures and multiple incidences are explicit. Their model intentionally permits spaces failing the topological ball or manifold tests. |
| Alayrangues et al. (2008) | Definition 5, §2.4 pp. 8–9, Theorems 21–24 and surrounding statements/proofs; Figure14 on printed p. 16 visually inspected. Their two-dart sphere is exactly the warning example; their equivalence concerns closed generalized maps without multi-incidence and recursively defined n-surfaces. |
| Edwards (1980) | Entire cited §8 passage, printed pp. 118–119. The printed polyhedral characterization excludes dimension four. The referee also read the corresponding theorem in the electronic edition of *Suspensions of homology spheres*, Prologue §1.2, pp. 4–6. |
| Freedman (1982) | Corollary 1.3 and 1.3′ with proof context, printed p. 367. The latter is the end characterization used to explain the historical four-dimensional completion; the current proof instead gives its direct modern reduction to Poincaré. |
| Morgan and Tian (2007) | Official Clay PDF, opening footnote printed ix and Corollary 0.2(a) printed x. The footnote explains passage between topological and smooth three-manifolds. The claimed Poincaré input has the right category. |
| Thompson (1994) | Theorem 1 and opening recognition discussion, printed p. 613. Used after verifying a closed three-manifold input, not asserted for arbitrary complexes without preprocessing. |
| Volodin et al. (1974), §10 | All three original scanned pages169–171 visually read. Novikov’s theorem and Lemmas1–2 provide the required effective fixed-dimensional homology-sphere family with sphere/nontrivial-π₁ alternatives. No reliance on the paper’s separate earlier three-sphere proposal. |
| Hatcher (2002) | Theorem 1.38, printed p. 67, covering classification. Only its simply connected open-ball consequence is required. |
| Putman (n.d.) | Theorem 4.12, printed p. 13, and proof opening p. 17. Used for closed connected surfaces with sphere integral homology. |
| Jones and Singerman (1978) | Original article text: §2 pp. 279–280; Proposition 3.1/Corollary 3.2 pp. 281–282; Propositions5.3/5.5 pp. 292–293. Actual maps and the dart kernel were checked, not inferred from an abstract. The available article-text copy was used; a publisher PDF retrieval was unavailable. |
| Hua (2026), v3 | Actual PDF title page and all §57, printed pp. 286–288. Theorem 57.2 addresses partial-flag gluing from scans 27–28, not the topological problem of scans 36–43. No Lean execution or complete formalization audit is claimed. |
| Tancer and Tonkonog (2012) | arXiv:1205.6082v2, Theorem 3.1 and immediate explanation on PDF p. 8, as a separate check on the Novikov promise. The source they cite for that classical theorem was not thereby counted as opened. |
| Pascual et al. (2022) | Publisher/author metadata and abstract, and Definition 10 in the author PDF. Graph-transformation schemes preserve combinatorial map constraints; this is a different morphism and consistency problem. No full-paper proof review claimed. |
| Wilson (2012) | Publisher text, abstract and the maniplex construction/definitions in §5. Relevant neighboring flag-graph language; no conclusion about E is attributed to it. |
| Recent arXiv/Zenodo/Hexagon hits | Abstract/metadata screening included 2026 maniplex symmetry work, 2025 inverse-limit generalized cell maps, the MANTRA triangulation dataset, and the series’ 2026 regular-polyhedron paper. These were screened for scope, not claimed fully read or used as proof inputs. |

### Hua version evidence

The freshly downloaded `https://hexagonmath.org/pdf/2611.00125v3` has **466 pages**, **3,610,273 bytes**, and SHA256 **`91bca0c58d8622873bf6e208dcc95dd63612e20723d6e17ddf2a268cb98c4656`**. The title page carries the French title given in the APA reference below, Michel Hua’s name, and the month November 2026. The PDF creation and modification timestamps are 24 November 2026, 10:43:30 UTC. The landing page has a different descriptive title; its version history marks v3 current on 24 November, while the author comments give 23 November for the revision of Part 2. The project’s rings and relative-position PDF copies are byte-identical. The correction is bibliographic, not evidence of differing downloaded versions.

### APA references for the additional or corrected comparisons

Brisson, E. (1993). Representing geometric structures in (d) dimensions: Topology and order. *Discrete & Computational Geometry, 9*, 387–426. https://doi.org/10.1007/BF02189330

Cardoze, D. E., Miller, G. L., & Phillips, T. (2006). Representing topological structures using cell-chains. In M.-S. Kim & K. Shimada (Eds.), *Geometric modeling and processing—GMP 2006* (Lecture Notes in Computer Science, Vol. 4077, pp. 248–266). Springer. https://doi.org/10.1007/11802914_18

Hua, M. (2026). *Énoncés des notes de travail de Grothendieck démontrés en Lean 4, et questions ouvertes* (Version 3, 24 November) [Contributed archival treatment]. Hexagon. https://hexagonmath.org/2611.00125v3

Pascual, R., Le Gall, P., Arnould, A., & Belhaouari, H. (2022). Topological consistency preservation with graph transformation schemes. *Science of Computer Programming, 214*, Article 102728. https://doi.org/10.1016/j.scico.2021.102728

*Recognizing the finite flag sets of Grothendieck’s filtered manifolds*. (2026, November 30). [Unpublished prepared manuscript, TheoremsA–B; *Shapes and stratifications, II*]. The two preserved prepared/held-back copies have the hash recorded above.

Tancer, M., & Tonkonog, D. (2012). *Nerves of good covers are algorithmically unrecognizable* (arXiv:1205.6082v2). https://arxiv.org/abs/1205.6082v2

Wilson, S. (2012). Maniplexes: Part 1: Maps, polytopes, symmetry and operators. *Symmetry, 4*(2), 265–275. https://doi.org/10.3390/sym4020265

All other manuscript bibliography entries were checked at the primary loci specified above. The report does not imply reading the complete Hatcher, Morgan–Tian or Freedman books/articles, or every external reference cited by a source.

## 7. Definition-based computation and isolated replay

The referee’s checker was written from explicit cell incidences before candidate/checker exposure. It enumerates circle walks, derives the two flag changes from those incidences, and propagates polygon flag maps by a breadth-first search from a chosen flag image. It does not assume the claimed modular reduction formula as a test oracle. It also constructs the two-interval chamber example with distinct actual edges sharing the same vertex sets.

The delivered run examined **1,736** closed circle walks, of which **38** were top-equivariant. Deliberately false controls rejected the claims that every stratum-covering circle map is top-equivariant, that every equivariant double-polygon map is bijective on its face residue, and that replacing actual faces by vertex sets preserves the chamber complex. True identity and genuine covering controls passed. The script and delivered JSON input were copied into an empty directory and replayed with isolated Python; the output was byte-identical, SHA256 `d9d5f73f067bf754b3f0c94e055ddf2a1eb6bd0299392e12ec16532da07817f0`.

After the proof freeze, the root checker was read in full and independently replayed in an empty directory with `python -I -S`. It examined **2,254** closed circle walks, **1,186** surjective walks, **1,170** surjective folded walks, and **16** top-equivariant walks; its polygon search tested **253** reductions, **48** equivariant cases, **26** equivariant nonrealizable cases, and **205** nondivisibility controls. The delivered output was reproduced byte-for-byte, SHA256 `25993204ff3fd24ba009c5538a6c9f1553276b22e20542c9ed47a71061322137`.

These finite checks support the definitions and concrete obstructions. They do not implement sphere recognition, test the infinite generality of A–E, or substitute for the proofs.

## 8. Build, page inspection, and limitations

The final candidate was compiled in three successful `pdflatex` passes using the project’s established TeX environment. The final log has **no warnings, undefined references, multiply defined labels, overfull boxes or underfull boxes**. An earlier default-environment attempt failed before document content because its TeX file database did not resolve the installed Latin Modern font metric; that failure and the successful environment are preserved separately. No source typography change was used to conceal the environment problem.

The exact final PDF has **23 pages**. Every page was rendered with Poppler at 110 dpi and inspected individually. The page-level inspection record binds the images to the final PDF hash and records the conclusion for each page. The rendered text, mathematical displays, references, page numbers and margins are readable; no clipping, overlap, blank unintended page or missing symbol was found.

Remaining limitations are explicit and do not change the proof decision: the optional original cote 76 facsimile transfer was unavailable; some external works were read only at the stated primary loci; the literature search is bounded; no Lean files were executed; and no human referee has checked the text. No unproved adjunction, dimension-five decision result, infinite-cell extension, or higher-parameter contractibility theorem has been promoted into a claim.

The version is suitable for consolidation with these qualifications and the precise prior-work credit now in the manuscript.


## Continuation response and final page reading — 3 December 2026

The complete final mathematical text and all pages were read again, including normalized cellwise lifts, the specified lower-boundary data, joint continuity, and the repaired morphism category. The strict A–E reconstruction and answered referee report retain their original dates. This continuation changes abstract/title attribution/date only.

The current PDF has 23 pages. All 23 were visually inspected in this continuation, with no layout correction required; the final build reports no overfull box or unresolved reference. Current source and PDF hashes, the exact reading scope, and the page evidence are recorded in `VOL_IV_B_COMBINATORIAL_papers_CONTINUATION_REVIEW.json`. The historical report and proof freezes above retain their original dates and exposure status. No human has checked the paper.
