# Independent full-paper referee report

**Manuscript:** *Noncongruence towers of simultaneous triangulations, after Grothendieck*.

**Review date:** 2 December 2026. **Reviewer:** a separate GPT-6 Astra Pro instance, not an author of this manuscript. A separate numerical reasoning-effort setting was not exposed. No human review is represented by this report.

**Initial object reviewed:** the main TeX file and all seven local inputs in `papers/triangulated_surfaces/`, together with the 21-page PDF having SHA-256 `ee551881078c5e779156fcbaace1fd228b7347988fd33a81d90649ff270978b5`. The main source's workbench URL macros were corrected by the author during review; the mathematical source was unchanged at the completion of the initial pass. The accompanying statement inventory records the actual source hashes when the inventory was written. Final acceptance must be attached to a rebuilt PDF and the responses below, rather than silently transferred to an unspecified later version.

## 1. Recommendation and exposure declaration

I find no false mathematical assertion in Theorems A–D or the nineteen body proofs. The uniform construction, its exact modular kernel, its two simultaneous unramified covering towers, the additive presentation, and the distance-seven counterexample survive the checks described below. I recommend acceptance after the limited presentation and literature requests R1–R5 have been answered and the resulting PDF checked. None of these requests calls for changing a theorem.

I read every line of the main file and its seven inputs, including the complete orbit table, before consulting the root's independent reconstruction. I did not consult the author’s earlier computation before writing my own program. After completing my mathematical pass I inspected audit metadata and short matching passages to verify the closing claims about earlier checks, including the already recorded modulus 25 calculation. I have not used those records as a substitute for this review. This is a full-paper referee review, not the separate statements-only main-proof gate; the latter belongs to the root's already frozen reconstruction.

I read the entire frozen historical handoff, `audit/triangulation_notes/VOL_IV_B_COMBINATORIAL_papers_TRI_NOTES_HANDOFF.md`, including its scope declarations, dispositions and source corrections. I additionally read the primary transcription files for cote 79 scans 83, 132, 143, 150, 151, 189, 249 and 270. I have not personally inspected every original handwritten image; I therefore distinguish the handoff's larger transcription audit from my own direct transcription reading. The report does not claim that I independently deciphered all 52 note/mathnote files or all 43 primary transcriptions.

All 21 pages of the frozen PDF were rendered and visually inspected. Primary literature was independently searched under regular maps, modular/Farey maps, noncongruence modular subgroups, isogeny subgroups, parallel products, exponent groups, primitive/unimodular vector presentations and Grothendieck’s homotheties, including searches for 2025–2026 work. The precise reading limits appear in Section 6.

## 2. Numbered requests and response slots

### R1. Restore the prescribed public-record macros and rebuild

**Classification:** editorial and provenance requirement; no mathematical defect.

The initial source used the older combinatorial-geometry-and-topology workbench address directly in the closing text and did not declare the prescribed pair of macros. The task prompt specifies the shapes-and-stratifications workbench and the mathematics-workbenches record index. The author has already corrected the main source macros during this review. The reviewed PDF still carries the old address, so the repair needs a fresh build and inspection of the changed closing page.

**Exact repair:** retain the prescribed `workbenchurl` and `recordurl` macros, use them in the closing record paragraph, and attach final hashes to the rebuilt result. Do not copy external primary sources into the deliverable tree.

**Author/root response (2 December 2026):** Accepted. The prescribed workbenchurl and recordurl macros are declared once and used in the closing paragraph. The rebuilt22-page PDF has the correct live targets, independently checked by the referee.

**Referee disposition after response:** Closed; see the separately frozen TRI_FINAL_ACCEPTANCE record for the exact final source/PDF assessment. The metadata-only synchronization is verified in the author response.

### R2. Close the small self-containedness gap in the tree argument

**Classification:** proof exposition; the invoked statement is true and the argument's conclusion is correct.

Lemma 3.2 establishes that the commutator subgroup acts freely on the standard free-product tree and then invokes the fact that a group acting freely on a tree is the fundamental group of the quotient graph. Under an ordinary journal convention this standard fact is sufficient. The user's explicit requirement asks that mathematical ingredients be proved or accompanied by exact published locators.

**Exact repair:** add the spanning-tree explanation. Lift a spanning tree of the quotient graph to the original tree; each quotient edge outside the spanning tree determines one deck transformation joining its lifted endpoints. Lifting reduced edge paths proves that these transformations generate freely. Here the quotient has six edges and five vertices, hence two edges outside a spanning tree and free rank two. This avoids adding a bibliography dependency. The classical modular presentation can also be accompanied by Hsu (1996), §1, equation (1.5), p. 1351, an exact source already present in the bibliography.

**Author/root response (2 December 2026):** Accepted. Lemma3.2 now gives the spanning-tree lift, generators from the remaining quotient edges, and reduced-edge-path proof of freeness. Its quotient graph has6edges and5vertices, giving rank2. The modular presentation has the exact Hsu equation locator.

**Referee disposition after response:** Closed; see the separately frozen TRI_FINAL_ACCEPTANCE record for the exact final source/PDF assessment. The metadata-only synchronization is verified in the author response.

### R3. Credit the later common-orientation argument in the notes

**Classification:** historical attribution, not an omitted hypothesis in the new proof.

The frozen handoff correctly distinguishes the earlier orientation questions from the later regular-axiom argument in cote 79, scans 150–151. I read both transcriptions. The manuscript proves equality of the two orientation-preserving subgroups directly, which is correct, but its source comparison currently mentions scans 130–144 and 184–189 without crediting this later source argument.

**Exact repair:** add a short sentence such as: “The later discussion at cote 79, scans 150–151, already establishes a common orientation character under the regular axioms; our coordinate proof verifies that property in this family.” Include these scans in the descriptive bibliography entry. Do not turn the source result into an unconditional assertion about arbitrary simultaneous graphs.

**Author/root response (2 December 2026):** Accepted. Section1 credits cote79 scans150–151 for the common orientation character under the regular axioms, and distinguishes our verification in this family. Both the printed bibliography and editable metadata now cite scans130–151.

**Referee disposition after response:** Closed; see the separately frozen TRI_FINAL_ACCEPTANCE record for the exact final source/PDF assessment. The metadata-only synchronization is verified in the author response.

### R4. Strengthen the close literature comparison through September 2026

**Classification:** current literature completeness and fair scope.

The existing comparison with Babei–Fiori–Franc, Singerman–Strudwick, Wilson and Asciak et al. (2023) is materially correct. Two additional references improve the comparison:

* Stanier (2022), published p. 7, Definition 3.1 and the following paragraph, describes the paired-generator parallel product and the intersection of its map subgroups. This is a particularly close Farey-map precedent for the intersection and covering mechanism. Do not rely on the general covering-degree formula in that paper's Lemma 2.1: that formula is false for some composite steps. The p. 7 definition and kernel-intersection statement do not depend on that error.
* Asciak, Conder, Reade and Širáň (2026), DOI `10.1007/s00026-026-00846-6`, appeared on 7 September 2026. Its publisher abstract states a parallel-product proof for orientably regular maps of arbitrary hyperbolic type with exponent group `{1}`, and the corresponding nonorientable existence statement with exponent group `{±1}`. The accessible author version has weaker nonorientable conclusions; its §1, p. 3 defines exponents by fixing the endpoint involution, and §3, Theorem 2 gives the orientable result. A contextual citation must not pretend that the older author version proves the stronger final abstract's full nonorientable theorem.

**Exact repair:** add a brief comparison, not a long detour: parallel products and prescribed exponent groups are established mechanisms, including this latest work, whereas the theorem here verifies a changed endpoint involution, two disjoint edge sets, displaced-centre link powers, exact centralizers and a fixed-valence noncongruence tower. That is the defensible scope of the extension.

Jones (1979), *Triangular maps and non-congruence subgroups of the modular group*, BLMS 11(2), 117–123, DOI `10.1112/blms/11.2.117`, is a genuine close predecessor. I verified the primary OUP issue metadata and Stanier's p. 3 attribution to its Theorem 1, but did not obtain its full text. It would be inaccurate to claim that I checked its proof. For an opened primary statement of universal Farey triangulations, Jones (1987), *The Farey graph*, p. 1, is available and was read in full. An author may cite the 1979 paper cautiously through the explicitly identified later account or locate its primary text independently.

**Author/root response (2 December 2026):** Accepted. Section1 and the bibliography cite Stanier2022 p.7 Definition3.1 and its kernel-intersection paragraph, and the published September2026 Asciak–Conder–Reade–Širáň abstract. The final abstract and the older author version are not conflated. No unchecked Jones1979 theorem was inserted as a supporting premise. Both added entries are present in the editable bibliography.

**Referee disposition after response:** Closed; see the separately frozen TRI_FINAL_ACCEPTANCE record for the exact final source/PDF assessment. The metadata-only synchronization is verified in the author response.

### R5. Attach the final review to the actual final sources and PDF

**Classification:** reproducibility and version control, not a request for additional mathematical claims.

The reviewed closing method paragraph accurately distinguishes finite checks from the analytic full-automorphism proofs. Earlier delivered audit records support its modulus 25 statement. My separate checks add modulus 35 and verify every printed orbit row. The new code has been replayed in an empty temporary directory containing only that code, with byte-identical output. The final record should identify this review, its final dispositions, and the actual final source/PDF hashes without importing an unperformed human or cross-model review.

**Exact repair:** preserve blank authors, the exposed model name, the fact that no separate effort setting was exposed, and the no-human-check statement. Keep audit paths and run labels out of the article. Rebuild after R1–R4; inspect all changed pages and confirm no undefined references or overfull boxes. Link this report and its replay record from the deliverable audit manifest.

**Author/root response (2 December 2026):** Accepted. The referee inspected every page of the final22-page PDF f5874f3d9b81977f76f2e82f702b936da597e4c9060ec1223c20b8a58fbae166 and all changed source passages, and recorded positive final acceptance. The independent replay and manifests remain distinct from inherited records. The remaining metadata synchronization is complete: .bib SHA-256 ac4cd7957e57eaf6246c073d77903ef9cdc7b284c0c6d911d6bdae44368bba69. Root whole-text and visual reading is separately recorded before release.

**Referee disposition after response:** Closed; see the separately frozen TRI_FINAL_ACCEPTANCE record for the exact final source/PDF assessment. The metadata-only synchronization is verified in the author response.

## 3. Complete statement and proof inventory

The machine-readable companion inventory contains 29 numbered statement environments in eight source files and records the nineteen explicit proof environments. Every source file was read in full. The following table gives the mathematical disposition of every numbered item; a row without an immediate proof is a definition, main theorem proved later, or an explanatory consequence.

| Item | Content and proof location | Referee finding |
|---|---|---|
| Definition 1.1 | Matrices, vertex set, two edge relations and clique face sets | Well defined. Global sign quotient is essential; the second graph's simplicity is correctly postponed. |
| Definition 1.2 | Modular group, principal kernels, geometric level and commutator isogeny subgroup | Correct projective convention; `Gamma'(m)` is clearly distinguished from `Gamma(m)`. Exact presentation locator can be added under R2. |
| Theorem A | Simultaneous surfaces, counts, automorphisms, centralizers and displaced links | All clauses proved in Propositions 3.3 and 4.1–4.6; checked at the base and composite moduli. |
| Theorem B | Congruence iff m = 1 and pinned subgroups | Propositions 5.1–5.2 prove all clauses, including the stronger product injectivity. |
| Theorem C | Compatible regular unramified covers and full deck groups | Proposition 5.3 proves the local simplicial covering and full deck assertion. |
| Theorem D | Exact kernel `Gamma(12) intersect Gamma'(m)` | Proposition 3.3, using Lemma 3.2; the m = 1 convention works. |
| Lemma 3.1 | Level-twelve group, primitive classes, generation and C6 character | Correct CRT, quaternion and faithfulness calculations; 576 and 48 are correct. |
| Lemma 3.2 | Integral affine quotient and kernel `Gamma''` | Correct rank-two argument and explicit commutator images. R2 asks only for the tree-action explanation. |
| Proposition 3.3 | Full semidirect product, faithful action, stabilizer and exact kernel | The index-dividing-96 argument works for every modulus coprime to six, including nonprime powers. |
| Remark 3.4 | Why excluded moduli are outside the claim | Correct; independent m = 2, 3 calculations give disconnected prescribed vertex sets. |
| Proposition 4.1 | Oriented surface, links, all graph triangles and counts | Disk-and-band construction and determinant obstruction correctly exclude all nonfaces and degeneracies. |
| Lemma 4.2 | Flag determines an automorphism | Correct propagation across the connected dual graph. |
| Proposition 4.3 | Full graph/simplicial automorphism group and orientation subgroup | Constructed group attains the flag bound; no unsupported exhaustive search is invoked. |
| Proposition 4.4 | Full centralizers and fixed points of r | Both possible projective signs are handled; exactly two fixed points for every m. |
| Proposition 4.5 | Exchange involution and common full group | Explicit matrix conjugations are correct; edge disjointness and loop exclusion are proved. |
| Proposition 4.6 | Full unordered-pair group, centre and link-power comparison | The coset dichotomy gives the full group; the comparison is at the correct displaced centres. |
| Proposition 5.1 | Congruence characterization | Correct use of Hsu's exact Wohlfahrt statement and the index obstruction. |
| Proposition 5.2 | All pinned subgroup intersections and 288 products | Stronger intersection is independently established, not inferred from the weak lemma. |
| Proposition 5.3 | Reduction covers and deck group | Bijective links give closed-star isomorphisms; translations exhaust deck transformations. |
| Example 5.4 | Known congruence base and early members | Counts and stated known status are correct. No minimality is claimed. |
| Remark 5.5 | Conventions in Singerman–Strudwick | Correct corrections to determinant and normality conventions; source defects are not imported. |
| Lemma 6.1 | Pinned intersection under four assumptions | Correct short proof; no hidden assumption `T intersect U = 1` is used. It is explicitly credited. |
| Proposition 6.2 | Finite Cayley-relation congruence diagnostic | Correct equivalence and word checks. This is a concrete restatement of the factor-through-principal-quotient test. |
| Proposition 6.3 | Valence-six singleton torus diagnostic | Correct for m ≥ 4. Full automorphisms and trivial centralizer follow; m = 3 is genuinely excluded. |
| Theorem 7.1 | Primitive-vector additive envelope for Z and Z/n | Correct integral descent and finite lifting argument. Does not assert arbitrary-ring exactness or scalar-linearity. |
| Definition 8.1 | Antipodism, homothety condition and strictness | Distinctions are explicit; strictness is correctly additional. |
| Theorem 8.2 | Equivalence of old-star condition, triangle and distance ≤ 3 | Correct for the stated connected constant-valence simplicial surfaces, including identity and octahedral cases. |
| Corollary 8.3 | Distance exactly three in the main family | Correct application of strictness, nonidentity and valence twelve. |
| Proposition 8.4 | Marked PSL2(F13) distance-seven example | Correct analytic proof and full 24-row certificate; independent enumeration agrees. |

The unnumbered abstract, Section 1 source discussion, single Proof overview, final scope questions, method paragraph, bibliography and Table 1 were also read in full. Their mathematical claims are accounted for by the numbered results above. There is no hidden invocation of the separate profinite paper or the ring paper.

## 4. Detailed mathematical audit

### 4.1 Integral affine quotient and the uniform parameter

The determinant-one quotient at level twelve has order 576, not the full projective-unit quotient order. There are 96 unimodular columns and 48 simultaneous-sign classes. Faithfulness uses both basis columns and determinant one; it does not accidentally mod out by the scalar class 5I, whose nontrivial action is needed later. The CRT character to C6 has the stated values on X, U and 5I. Its composite with the modular map is exactly abelianization.

For the affine representation, the images of the modular commutator and its U-conjugate translate by (1,1) and (1,0). Their determinant is a unit over the integers. This proves surjectivity onto the integral lattice rather than merely onto a finite field. The free-product tree has the correct quotient counts, so the commutator subgroup has rank two and its abelianization maps isomorphically to this lattice. Thus the affine kernel is exactly the second commutator subgroup, not merely a subgroup containing it.

The decisive uniform step is sound: the translation image L of Gamma(12) has finite index dividing 96 in Z². The quotient by L + mZ² has order dividing both 96 and m². Coprimality with six therefore makes the quotient trivial. This avoids a prime-field generation assumption and covers composite m. The resulting simultaneous kernel is exactly the intersection of Gamma(12) with the inverse image of mZ². At m = 1 this is Gamma(12), since Gamma(12) is already inside the commutator subgroup. The order and faithfulness claims do not collapse when the translation coordinate is trivial.

### 4.2 Geometry and full groups

The construction of a triangular map from the directed edges is followed by the necessary extra checks for an abstract simplicial surface. At the root the twelve endpoint representatives `(j,1)` are distinct modulo sign and do not equal the root. The faces through that root are the twelve consecutive triples. An edge between two such neighbors must have determinant ±1 in the fixed coordinate, hence the index difference must be ±1 modulo twelve. Every permitted difference already occurs in a constructed face. This proves both the link-cycle statement and equality of graph triangles with faces. It is stronger than merely verifying the modular relation `(xr)^3 = 1`.

The reflection doubles the directed-edge group and reverses the root link. A flag stabilizer in a connected closed simplicial surface is trivial by propagation to the unique face across each edge. Consequently the constructed 1152m²-element group attains the flag bound and is full. There is no overlooked need to search all vertex permutations.

The centralizer calculation handles the potentially delicate negative projective sign in the fixed-point equation for r. Since `det(A^5 − I) = 1`, the affine coordinate is zero for a fixed point over every modulus. The positive sign gives two primitive classes, and the negative sign gives only nonprimitive columns. The two fixed points are therefore exactly s and lambda s. A commuting permutation is determined by the image of s; the two available possibilities are realized by the identity and lambda. This proves the full permutation centralizer, not only the centre of a constructed subgroup.

The exchange f has the correct affine and residue coordinates. Its conjugations are `x -> lambda x` and `r -> r^5`. Since it takes the base edge to an endpoint-twisted edge and normalizes H, it maps the entire graph and all clique faces correctly. The old and twisted root neighbors have second coordinates 1 and 5 modulo simultaneous sign, so they are disjoint. The link-power statement uses the common neighbors of s in the first surface and lambda s in the second, with `f(n_j) = n_(5j)`. It would be false to replace these displaced centres by the same centre; the manuscript explicitly avoids that error.

The full pair-preserving group has exactly two cosets of the common automorphism group. A central element of this larger group lies in the already computed permutation centralizer, and both of its elements commute with f. Thus its centre is exactly the asserted order-two group.

### 4.3 Congruence, pinned subgroups and covers

The image of U has exact order twelve, including at the base m = 1. Normality gives a common cusp width twelve. Hsu's Theorem 2.3 then implies that a congruence kernel contains Gamma(12). The constructed kernel is already contained in Gamma(12), so equality and comparison of the exact index force m = 1. This is an application of an exact published theorem, not an unproved assertion that cusp width alone equals level in arbitrary settings.

All three pinned intersections are proved. The strongest one, `TU0 intersect U1 = 1`, is needed for injectivity of `U0 × T × U1`; it does not follow just from `TU0 intersect N = T`. The manuscript uses the residue coordinate to prove the stronger statement directly. The domain and image have 288 elements. I separately constructed a dihedral-order-eight false control showing why the weaker abstract lemma cannot be used to replace that step.

For d dividing m, reduction on the translation coordinate preserves every displayed permutation and fixes the level-twelve coordinate. It maps the twelve neighbors bijectively and preserves their consecutive face pairs, giving a simplicial isomorphism on each closed star. Thus the topological covers are unramified; this is not just a group-index count. The kernel translations act freely and transitively on each vertex fibre. A deck transformation is determined by its value at one vertex, because the local star bijections and connectedness propagate that value, so there are no additional deck transformations. Compatibility with f, theta and lambda follows directly from their integral formulas. The tower is a fixed-valence unramified tower and should not be confused with general principal-level Farey covers, which can ramify at vertices.

### 4.4 The auxiliary assertions

The general pinned intersection lemma is valid with exactly its stated assumptions. If an element of TU lies in N outside T, its U-factor also lies in N outside T and, by the index-two structure and normalization by T, belongs to the conjugate of U by the chosen outside element. This contradicts the assumed trivial intersection. No unmentioned square relation or triviality of T intersect U is necessary.

The congruence diagnostic uses a word for every element of the finite principal quotient and checks the right-multiplication Cayley relations for X and U. Those equations define a genuine quotient homomorphism; conversely a factorization supplies them. The choice of representatives does not introduce an ambiguity once the relations are checked. Together with the geometric-level theorem this is equivalent to congruence. Its role as a diagnostic is correctly distinguished from a new characterization using only simultaneous surface geometry.

For the torus diagnostic, m ≥ 4 prevents extra small-modulus graph triangles. The six explicit directions form the needed link cycle, and the translation group together with the dihedral stabilizer attains the flag bound. Its full permutation centralizer is trivial. The index obstruction at geometric level six is correct. The excluded m = 3 case has 27 graph triangles but only 18 displayed faces; m = 4 gives 32 of each. These finite controls directly target the hypothesis, not merely the arithmetic formula.

For the additive envelope, the relations are basis-pair addition relations, with determinant any unit, and oddness under negation. The integral Euclidean descent reduces a primitive vector using smaller positive first coordinates; unit first coordinates and signed or zero coordinates supply the base cases. Every finite unimodular vector admits a primitive integral lift, with the needed avoidance of prime divisors supplied by CRT. The integral identities descend, and the relations kill n times the two basis generators; this constructs the inverse to the map onto (Z/n)². The conclusion concerns the additive group. The manuscript does not assert that scalar-linearity follows automatically, nor that the proof works over every ring.

### 4.5 The conditional distance theorem and the marked counterexample

Commutation with a vertex-transitive group makes displacement constant and makes any commuting permutation with a fixed point the identity. Equality of the two point stabilizers and directed-edge transitivity exclude displacement one. If the distance is two, their neighbor sets agree. Because every graph triangle is a face, the two poles and the equatorial cycle fill all incident faces. Connected links force a double cone, and constant valence forces the octahedron. The graph-triangle hypothesis is used at the right place and is not tacitly discarded.

The identity `N_twist(eta p) = N_old(p)` and edge transitivity equate the old-star condition with existence of a twisted triangle. A twisted triangle gives a three-step old walk to `eta^(-1)p`; a length-three geodesic gives a genuine triangle because the possible vertex coincidences would violate the geodesic property or the excluded distance-one case. Identity and octahedral antipode handle the remaining distances ≤ 3. Strictness supplies a triangle but is not claimed to follow from one. The final statement therefore has exactly the necessary local scope.

For the PSL2(F13) example I checked the specified matrices, generation, cosets, edges, faces and every orbit-table entry. The unipotent conjugation argument is a valid analytic generation proof. The seven root neighbors have a seven-cycle induced graph, so all graph triangles are faces. Right multiplication by a normalizes the vertex group and its edge double coset, is fixed-point-free, and centralizes the left action. The flag bound shows that the resulting direct product is the full group; the involution reverses orientation.

The 24 C-orbits have sizes 1, twenty-two copies of 7, and 1. Each printed neighbor multiset agrees with direct exact calculation. The level constraints and lower-level neighbors give both bounds needed to identify the BFS levels, not merely an upper bound. The distribution is `1, 7, 21, 49, 49, 21, 7, 1`; the unique vertex at distance seven is aC. The twist has no triangles. This is the specified marking; equal group order, genus and valence do not identify it with the differently marked distance-five example in the ring paper.

## 5. Independent exact experiments and replay

The new program `VOL_IV_B_COMBINATORIAL_papers_referee_checks.py` uses only Python's standard library and literal mathematical inputs printed in the manuscript. It reads no other files, no earlier output, no graph library and no remote data. The family graphs are constructed by taking the directed-edge orbit under the actual displayed permutations, without assuming that the generated group is the claimed semidirect product. Thus a failure of generation can be detected rather than built into the computation.

| Parameter | Prescribed vertices | Vertices reached by the edge orbit | Directed edges | Edges | Clique faces | Outcome |
|---|---:|---:|---:|---:|---:|---|
| m = 1 | 48 | 48 | 576 | 288 | 192 | Positive base control; all links are twelve-cycles |
| m = 5 | 1,200 | 1,200 | 14,400 | 7,200 | 4,800 | Positive known-specialization control |
| m = 7 | 2,352 | 2,352 | 28,224 | 14,112 | 9,408 | Positive different-prime control |
| m = 35 | 58,800 | 58,800 | 705,600 | 352,800 | 235,200 | Positive composite-modulus control |
| m = 2 | 192 | 48 | 576 | — | — | False full-surface claim rejected: 144 isolated vertices |
| m = 3 | 432 | 144 | 1,728 | — | — | False full-surface claim rejected: 288 isolated vertices |

For every positive row the program verifies simple undirected adjacency, every induced link, the modular relations, the involutions and conjugation formulas, the exchange of edge sets, edge disjointness, the two fixed points of r, the root link-power formula and displacement exactly three. It does not claim to compute the full automorphism group by searching permutations; that conclusion remains the analytic flag-bound proof.

The distance-example program independently generates PSL2(F13) from x and z and compares it with the complete determinant-one matrix set modulo sign. It obtains 1,092 group elements, 156 cosets, 546 edges and 364 faces. It checks every vertex link, equality of all graph triangles with faces, the centralizing involution, its conjugation identities, all 24 orbit representatives and their neighbor multisets, and the BFS distance distribution. The changed claims “distance five,” “last level six” and a corrupted neighbor-table entry are rejected. The identity twist is also correctly rejected as a triangle-free graph. These false controls target the actual marking and certificate, not an unrelated invariant.

Additional controls verify the torus m = 3 failure and m = 4, 5 successes, and an order-eight dihedral example satisfying the weak pinned-intersection conditions while its three-factor product has only four images for eight input triples. That last control prevents the historically tempting false implication from the weak intersection to faithful typing.

The complete output is `VOL_IV_B_COMBINATORIAL_papers_referee_checks_output.json`. A new empty temporary directory was created, only the program was copied into it, and the program was run there. Its stdout was byte-identical to the archived output, its exit status was zero and stderr was empty. No file other than the program was present before or after execution. The replay record is `VOL_IV_B_COMBINATORIAL_papers_referee_empty_folder_replay.json`.

* Program SHA-256: `a576133fde374cc9a344fd7f596889a48c05166ab18e450b88b8aa593f6ecb7f`.
* Output SHA-256: `45c761ee1772c7a82b1e999a2ad2e9c4c4bb8acc010516a865971c9e6790eda0`.

These are finite checks of instances and certificates. They supplement the uniform proofs; no claim about every modulus is inferred from this finite list.

## 6. Literature search, exact reading scope and novelty

### 6.1 Opened close sources

| Source | Primary material personally read | Relation to the manuscript |
|---|---|---|
| Babei, Fiori, and Franc (2023), *Mathematika*, 69(4), 1104–1144, DOI `10.1112/mtk.12218` | Author source arXiv:2206.12442v2, §§3.1, 3.2.1–3.2.2, including the projective switch and isogeny subgroup definition; publisher metadata | Establishes the affine commutator quotient and the prior genus-one isogeny family. The manuscript correctly identifies this ingredient as known. |
| Hsu (1996), *Proceedings of the AMS*, 124(5), 1351–1359, DOI `10.1090/S0002-9939-96-03496-X` | Primary PDF pp. 1351–1354, especially equation (1.5), Theorems 2.3–2.4 | Supplies the exact external modular presentation and level criterion. |
| Singerman and Strudwick (2020), *Acta Mathematica Universitatis Comenianae*, 89(1), 39–52 | Primary PDF and arXiv source, §§2–6 and subsequent star/distance discussion | Principal Farey maps, primitive-vector coordinates and local stars are established. The published §6 does contain the star calculation, despite an outdated introductory section outline. |
| Wilson (1979), *Pacific Journal of Mathematics*, 81(2), 559–568 | Primary PDF pp. 560–564 | Hole operations keep the edge graph while powering local rotations. The manuscript's changed endpoint involution is an additional feature. |
| Asciak, Conder, Pavlíková, and Širáň (2023), *Journal of Algebra*, 620, 519–533, DOI `10.1016/j.jalgebra.2023.01.004` | Primary author PDF, introduction, exponent definitions and §3, including Theorems 1–4 | Kernel intersections and parallel products are established. Exponent-group realization is not new here. |
| Stanier (2022), *Acta Mathematica Universitatis Comenianae*, 91(1), 1–18 | Primary published PDF pp. 1–3 and 6–7; Definition 3.1 and kernel-intersection paragraph in full | Close Farey-map covering/parallel-product context. Its general degree formula has a separate defect; the safe locator is p. 7. |
| Asciak, Conder, Reade, and Širáň (2026), *Annals of Combinatorics*, DOI `10.1007/s00026-026-00846-6` | Current publisher abstract, bibliography and dates; accessible author version §§1–3 and later theorem statements | Confirms current use of parallel products for restricted exponent groups. The final publication appeared 7 September 2026; the older author version does not prove the final abstract's full nonorientable assertion. |
| Hua (2026), *Énoncés des notes de travail de Grothendieck démontrés en Lean 4, et questions ouvertes*, Hexagon:2611.00125v3 | Primary PDF title page and complete §59, printed pp. 295–306 | Reconstructs conditional displacement and link-power statements, including the octahedral exception. It is not a proof of abstract congruence recognition. No execution of its Lean development was performed or claimed. |
| Bokowski and Kevin H. (2025), *Symmetry*, 17(4), Article 622, DOI `10.3390/sym17040622` | Publisher HTML metadata, abstract, Table 1 and §§5.15–5.19 | Confirms the distinct genus-fourteen Hurwitz maps. The manuscript does not identify its marking merely from their shared counts. |
| *A noncongruence pair in Grothendieck’s triangulation programme* (2026), Hexagon:2612.00009v1 | Public metadata and all 468 lines of the supplied earlier TeX, including every proof | The m = 5 simultaneous pair and faithful typing were already public. The new manuscript explicitly credits that specialization. |
| Jones (1987), *The Farey graph*, *Séminaire Lotharingien de Combinatoire*, B18e, 2 pp. | Complete primary two-page PDF and journal landing page | An accessible primary account of universal triangular Farey maps; p. 1 is the relevant locator. |

The source metadata and exact URLs were checked on 2 December 2026. Borrowed PDFs, source archives and HTML were kept under `external/` or `tmp/`; this report contains descriptions and short locators, not redistributed primary works.

### 6.2 Explicit limitations and source corrections

Jones's 1979 BLMS article is verified bibliographically by the publisher issue page, and its Theorem 1 is cited in Stanier (2022), p. 3. Both OUP and Wiley full-text retrieval attempts failed. It was not read and is not treated as an independently checked proof. Newman's 1964 *A complete description of the normal subgroups of genus one of the modular group*, *American Journal of Mathematics*, 86, 17–24, DOI `10.2307/2373033`, is credited through Babei–Fiori–Franc's opened historical discussion. A JSTOR retrieval produced a block page, not a primary PDF. I do not claim to have read Newman directly.

The projective conventions in Singerman–Strudwick need the corrections already present in Remark 5.5: determinant +1 for PSL2, and no general assertion that the vertex stabilizer subgroup Gamma1(n) is normal. The new paper proves its own action and counting facts, so these source slips do not contaminate the proof.

Stanier's Lemma 2.1 is not a reliable general degree formula. For m = 3, n = 15 the quotient orders give degree 120, whereas the displayed formula would give 125; for m = 4, n = 8 the degree is 8 rather than 4. The proposed arbitrary kernel matrix has determinant `1 − m²(k² + rs)`, which explains why its free three-parameter count need not apply. For m dividing n with m,n > 2, the group-index calculation gives `(n/m)^3 product_(p|n, p not|m)(1 − p^(−2))`. This correction is mentioned to delimit the citation; the new simultaneous-cover proof is independent of it.

The Babei–Fiori–Franc author source has a projective-level-six index typo in the proof of its isogeny noncongruence proposition: it prints 144 after passing to PSL2, where the principal index is 72. Its stated conclusion for N > 2 still follows by the correct divisibility argument. The manuscript independently computes the needed 576 index at level twelve and does not rely on that typo.

The later Artin primitive-root discussion in that source must not be used to replace the appropriate Kummer-field Dedekind zeta assumptions by Dirichlet GRH alone. The attached RH_AND_AFTER gives the user-stipulated Dirichlet result, not an automatic theorem for all such nonabelian fields. No Artin primitive-root existence assertion or such conditional number-theoretic input occurs in the present manuscript, so no change to its mathematics is required on that account.

### 6.3 Independent search coverage and limits of a novelty claim

Searches included the exact earlier title and combinations of “simultaneous triangulations,” “Grothendieck homothety,” “regular maps,” “parallel products,” “exponent groups,” “Farey maps,” “noncongruence modular subgroups,” “genus-one isogeny subgroups,” “primitive vectors,” “unimodular vectors” and “additive presentation.” Domain-specific searches covered arXiv, primary journal/author sites, Hexagon, MathOverflow, Zenodo and ECCC. The latter three did not produce an exact competing construction in this search. Absence of a search hit is not a priority theorem.

Recent screening included the following primary metadata/abstracts:

* Jones, Mačaj and Širáň (2025), arXiv:2508.10434, concerns nonorientable regular hypermaps of arbitrary hyperbolic type. It is relevant context for the 2026 exponent paper, but does not state this simultaneous triangulation tower.
* Panti (2026), DOI `10.1007/s10231-026-01693-1`, published 17 April 2026, uses “Farey map” for a multidimensional continued-fraction dynamical system. It was screened out because its object is different.
* Adžaga, Pădurariu and Saia (2026), arXiv:2611.36132, submitted 26 November 2026, studies isogenies of Jacobians and isomorphisms of Atkin–Lehner quotients. The primary abstract was opened; this is a different isogeny problem and is not a competing construction.
* The search also returned arXiv:2609.28514, *Noncongruence cusp forms, Veech groups and enumeration*. The direct primary abstract retrieval failed; this item remains a screened lead, not a source whose theorem or proof has been evaluated here.

No exact independent prior source was found for the primitive-vector additive-envelope theorem in its stated form. Related modular-symbol and Steinberg-module presentations concern different generators and targets; they should not be equated merely because they also use unimodular vectors. The source itself poses the exactness question. The manuscript's elementary proof for Z and Z/n is therefore a defensible explicit answer to that question, without a broad priority claim over all additive or modular-symbol constructions.

The strongest fair assessment is that the m = 5 pair, affine modular quotient, principal Farey base, parallel-product mechanism and unit-power operations are known ingredients. The substantive extension is the complete coprime-modulus simultaneous configuration with exact kernel and compatible fixed-valence unramified covers, together with the direct additive-envelope theorem and the fully marked distance-seven certificate. The search did not reveal a prior source already containing that package. The paper wisely claims neither a classification, a minimal genus, nor a universal congruence-recognition obstruction beyond the displayed conditions.

## 7. Historical handoff compliance

The complete handoff was treated as a frozen source audit, not a license to amplify claims. The current manuscript correctly incorporates its material corrections:

| Historical issue | Manuscript treatment | Disposition |
|---|---|---|
| Primitive columns are identified only by a simultaneous sign | Definition 1.1 makes the quotient explicit | Correct |
| The level-twelve base is already a principal congruence model | Source comparison and Example 5.4 credit it | Correct |
| Nontrivial-family margin at scan 132 matters | The order-two unit quotient is realized; the valence-six singleton is only a diagnostic | Correct |
| Surjectivity onto the unit quotient is an additional axiom at scan 143 | Source comparison calls it additional; no derivation from weaker axioms is asserted | Correct |
| Later common-orientation proof at scans 150–151 | New family has a direct proof, but historical acknowledgment should be added | R3 |
| Polygonal transformed links do not automatically imply the old-star triangle condition | Section 8 distinguishes them throughout | Correct |
| Scan 189's distance bound retains a local hypothesis | Theorem 8.2 states it explicitly; Proposition 8.4 refutes its removal | Correct |
| Scan 270 proves only the pinned intersection from its four assumptions | Lemma 6.1 is credited; the stronger intersection/product statement is separately proved | Correct |
| Scan 249 explicitly adds the stronger injectivity requirement | Theorem B verifies the complete stronger condition | Correct |
| Scan 83 poses additive exactness, with determinant-any-unit basis relations | Theorem 7.1 proves exactly the Z and integer-quotient cases | Correct |
| Additive exactness does not automatically give scalar-linearity over arbitrary rings | No such implication is claimed | Correct |
| Profinite operations and broader reconstruction problems remain separate | Final scope paragraph explicitly separates them | Correct |

The historical conclusion is a bounded counterexample to the sufficiency of specified conditions. It is not a claim that Grothendieck proved those conditions sufficient, nor that the broader recognition program has been settled.

## 8. Visual inspection of every original PDF page

All pages were rendered to PNG at 85 dpi and viewed, rather than relying solely on text extraction. Mathematical content was independently read from the complete TeX. Page 19's full table was also checked computationally. The original build log contained no overfull boxes, undefined references or citation warnings when searched.

| Page | Principal content | Visual result |
|---:|---|---|
| 1 | Title, abstract, opening recognition question | Legible; no clipping or overlap |
| 2 | Definitions and start of Theorem A | Matrix displays and notation fit |
| 3 | Theorem A group/link clauses and Theorem B | Long group-order sentence and displays fit; no logged overfull box |
| 4 | Theorems C–D and prior-work discussion | Statements and cross-references legible |
| 5 | End of introduction, Proof overview, start of Section 3 | One Proof overview; clean section transition |
| 6 | Level-twelve group and character proof | CRT/quaternion displays legible |
| 7 | Integral affine kernel and semidirect-product proof | Equations and tree-count paragraph fit |
| 8 | Kernel conclusion and first-surface construction | Neighbor and face displays legible |
| 9 | Surface counts, flag bound and full group | Clean proof transitions |
| 10 | Fixed-point calculation and exchange involution | All signs and diagonal-matrix displays legible |
| 11 | Displaced links and arithmetic/pinned proof | Group intersections and counts fit |
| 12 | Covers, base example and convention correction | Cover map and table/text readable |
| 13 | Pinned lemma and finite congruence diagnostic | Long Cayley-relation statement readable |
| 14 | Torus diagnostic and additive-envelope statement | Direction and relation displays fit |
| 15 | Additive proof and start of distance section | No broken equations or missing lines |
| 16 | Conditional distance theorem and first proof cases | Enumeration and neighbor-set displays clear |
| 17 | Distance equivalence, corollary, marked example statement | Matrix quartet and distance distribution fit |
| 18 | PSL2(F13) generation and certificate setup | Matrix calculations and coset formula readable |
| 19 | Certificate proof, full 24-row table | Entire table lies within page; all rows and columns readable |
| 20 | Scope, method, public-record links and bibliography start | Legible; old workbench address requires R1 rebuild |
| 21 | Remaining bibliography | Complete entries and URLs; no clipping |

The final PDF will change after the accepted revisions. This table certifies the original frozen PDF only. The final response record must identify and inspect the new pages; no claim of final inspection is made prematurely.

## 9. Delivery record and final response gate

This review's original files are the report, statement inventory, independent Python checker, its JSON output and the empty-folder replay JSON. No third-party PDF or source file belongs in this audit deliverable. The checker can be reproduced with one command in a directory containing only that file; the complete mathematical proofs remain in the article.

At the end of the initial pass, R1's source macros and R2's spanning-tree addition were reported by the root as implemented; R3–R4 and the final build were still in progress. This is a progress fact, not a final acceptance stamp. The root owns the author responses. A later referee disposition should record exactly which modified source passages and final PDF pages were checked, and whether every R1–R5 request is resolved.


### Author response insertion record

The original referee report before these responses had SHA-256 `d1f2ec152ba437e4c638104f3c3791a52a4dd9760530a63c8fa1738c3c46723b`. The responses were inserted by root after the separate final acceptance; referee findings are preserved. The metadata correction does not change the PDF.


## Continuation response — 3 December 2026

The full historical report above retains its original date and exposure scope. The supplement letter was separately examined in `REVIEWS/E_IVB_TRI/REVIEW.md`, with item-level verdicts, exact source checks, successor changes and a complete posted-text diff. The current paper incorporates those accepted changes. Its current title/abstract/credit metadata and all rendered pages were checked in this continuation; current source/PDF hashes are in the adjacent continuation or3December review record. No human check is claimed.
