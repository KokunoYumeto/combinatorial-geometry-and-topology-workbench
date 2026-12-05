# Independent referee report: regular affine figures over rings

**Referee:** a fresh instance of GPT-6 Astra Pro, not an author of the manuscript supplied for review. No separate reasoning-effort setting was exposed. No human review is asserted.

**Review date:** 2 December 2026.

**Initial PDF:** 34 pages; SHA-256 `f69ebe323acb691443fec329f0f338f500d4e03565007a4f8876e5b9a864369d`.

**Scope:** every line of the main TeX manuscript and its six local inputs; all five initial main theorems and the added Main Theorem F; every lemma, proposition, example and mathematical remark; the all-rank representation and quadratic statements; the finite-type obstruction; descent; primary-source comparisons; fresh computational checks. The author was revising in parallel, so the final-source/page record below is separate from the initial PDF record. This review is not the independent statement-only reproof gate: the referee read the candidate proofs. No inherited computation or referee certificate was counted as a current check.

## Recommendation

The final revised manuscript receives a positive recommendation: no mathematical, source-credit, scope or typesetting objection remains unresolved in this review. The main theorems A–F have survived the referee's line-by-line attacks; A–E additionally survived fresh independent computations, and F has a full uniform arithmetic proof. All nine numbered objections are closed in the frozen source, and all 36 pages of the final PDF have been visually inspected. This recommendation applies to SHA-256 `08e3a158546b8b11758d13575c131bdb50e1672e6e0584eb956f4d92b3c844b8` and the final-source manifest below; it is an AI referee assessment, not formal verification or human review.

The most consequential issue was the distinction between descent of a cyclic rotation **group** and descent of an individual combinatorial cycle. The latter is a stronger condition than Grothendieck's system of regular vertices on cote 78, scans 41–49. Reading the original definition and tame construction exposed this discrepancy; the revised definition now uses the original cyclic-group torsor convention.

## Numbered objections and author-response slots

### R1. The hypotheses of Hua's normal-form theorem do not themselves prove the frame

**Location:** `prop-ring-pinned`, original normal-forms input, proof paragraph beginning “The canonical frame…”, originally lines 20–22.

**Reason:** Hua (2026a), Theorem 68.4, assumes that the successive vectors already form a basis. Theorem 68.6 assumes a split independent family. Theorem 68.7 is a local existence theorem with additional module and dual-surjectivity conditions. None directly states that the manuscript's fibre-spanning orbit and rank-one flag-preserving hypotheses produce the canonical frame. Saying those are “precisely” the source's hypotheses was inaccurate.

**Repair:** over a geometric field, if `s_i` preserved its own flag member `F_i`, every generator would preserve `F_i`, contradicting orbit spanning. Write the rank-one displacement as `aℓ`. Nonpreservation forces `a` outside the direction of `F_i`; preservation of `F_{i-1}` forces `ℓ` to vanish there. Induction therefore makes `e_{i+1}=s_i e_i` lie outside `F_i`. The successive points form a frame in every geometric fibre. The resulting map from the trivial homogenized bundle is globally an isomorphism by its determinant, which is a unit at every local base. Only then invoke Hua 68.4–68.5 for coefficient normalization. Involutivity gives the diagonal pairing `−2` without division because the vector and functional are unimodular.

**Author response (2 December 2026):** Accepted. The proof of prop-ring-pinned now first establishes the canonical frame over each geometric field by the rank-one flag induction, then uses the determinant to pass to the entire base, including nilpotents. Hua 68.4–68.5 is invoked only for normalization after its basis hypothesis has been established.

**Referee follow-up:** the replacement proof was read on 2 December. Its field induction, passage to the whole base, and subsequent use of Hua 68.4–68.5 are correct. Closed mathematically; retain the explicit source distinction.

### R2. Credit the general nilpotent-cone construction, not only its finite-field examples

**Location:** Section 1 source comparison; `lem-poly-adjoint-quotients`; `rem-ring-known-specializations`.

**Reason:** Hua's modernization of cote 83, §VI, manuscript pp. 59–60, explicitly gives the map from primitive columns over `Z/n` to rank-one square-zero matrices, and explains that scalar multiplication by `λ` on a column becomes multiplication by `λ²` on its nilpotent image. This is an immediate antecedent of the manuscript's map `v↦vvᵗJ` at general modulus. Stanier's generalized Farey maps also already quotient by subgroups of scalar square roots of one. The new information must be located in the precise affine-support stabilizers, their intersections and the support-collapse classification, rather than the underlying primitive-column construction or the map counts.

**Repair:** add the exact cote-83 locator to Section 1 and distinguish its construction from the all-odd affine-support computation. At composite levels the scalar kernel must contain all square roots of one; do not read the older descriptive word “realization” as a proved injectivity assertion for primitive columns modulo only the two global signs.

**Author response (2 December 2026):** Accepted. Section1 now credits the general primitive-column nilpotent-cone map and scalar-square behavior to Hua83, §VI, manuscript pp.59–60. The new conclusions are the literal affine-support stabilizers, their intersections and the all-odd collapse classification; the scalar-root kernel is kept in full.

**Referee follow-up:** the revised Section 1 paragraph was reread and now cites Hua's §VI, manuscript pp. 59–60, immediately before identifying the new support-stabilizer conclusions. The scalar-root distinction is explicit. Closed.

### R3. The icosahedral discriminant calculation is already in Hua 66.2

**Location:** `ex-ring-golden-quadrics` and Section 1 antecedent paragraph.

**Reason:** Hua (2026a), Example 66.2, pp. 339–340, gives the icosahedral polynomial, its uniqueness, direction half-discriminant 1, compactification determinant `−t−3`, characteristic-five singularity, and the cone consequence. The manuscript's all-rank continuants and dodecahedral comparison are meaningful extensions, but the icosahedral specialization should carry this exact credit where it is displayed.

**Author response (2 December 2026):** Accepted. The golden-quadric example and Section1 identify Hua Example66.2 and its proof, pp.339–340, as the source of the icosahedral specialization. The all-rank formulas and dodecahedral comparison are separately described.

**Referee follow-up:** the revised example now opens with exact credit to Hua, Example 66.2 and its proof, pp. 339–340, and distinguishes the all-rank formulas and dodecahedral comparison. Closed.

### R4. The initial descent definition excludes Grothendieck's own tame example

**Location:** `def-ring-etale-polygon`, `prop-ring-etale-obstruction`, `prop-ring-finite-flat-polygons`, and the introduction/conclusion's account of cote 78.

**Reason:** the initial definition requires changes of vertex labelling to be dihedral. This descends a particular cycle up to reversal and forces Galois action on its rotation generator to be only `±1`. Grothendieck's scan 48 instead explicitly constructs regular systems for every `n≥3` over `Z[1/n]` using `μ_n` acting on `(t,t^{-1})`, with automorphism group `μ_n⋊{±1}`. At `n=5`, the cyclotomic Galois permutation `t↦t²` does not preserve a chosen five-cycle, although it preserves the regular vertex system and its cyclic rotation group. Consequently the manuscript's initial definition was a strict subproblem, not an exact formulation of the cited question.

This is also explicit in the original definition, rather than only inferred from the example. Scans 40–43 define a quasi-polygonal structure modulo all unit-power stellations, equivalently a cyclic group and its torsor. Scan 43 requires only the sign-affine subgroup to extend to ambient affine maps. Proposition 7 on scan 46 uses a cyclic affine group, a spanning orbit and an inversion fixing a vertex. All seven scans 40–46 were read in full during follow-up. The cancelled and tentative assertions on scans 44–45 about recovery of the rotation group were not imported as theorems.

This distinction is substantive. Under the stricter definition rational traces restrict `n` over `Q` to 3, 4 and 6. Under Grothendieck's rotation-group descent convention every `n` occurs over `Q`. The referee initially confirmed the stricter theorem from its statement, then withdrew its relevance to the original question after reading scan 48. This is recorded as a scope correction, not concealed as a successful proof of the original problem.

**Recommended repair:** define a finite étale vertex system equipped with a finite étale cyclic rotation group acting simply transitively, locally extended with inversion to a dihedral affine action. Allow changes of a rotation generator by arbitrary units modulo `n`; do not require a fixed descended cycle. State this convention explicitly. The initial prime/twice-prime obstruction remains valid, because its proof uses only that the rotation-group Galois character is unramified, not that it takes the values `±1`.

The `μ_n` finite-flat example must then be explained accurately: over `Z[1/n]` it is already a finite étale example for this natural notion; at primes dividing `n` it ceases to have distinct geometric vertices. If the stricter notion is retained at all, it must be separately named and must not be used to claim a solution of scan 48.

**Author response (2 December 2026):** Accepted and corrected at the level of the question. Definition def-ring-etale-polygon now descends a cyclic group and its torsor through arbitrary cyclic-group automorphisms, with no chosen rotation generator or cycle graph. Primary scans41–43,46,48 were reread. The initial stricter functor is only a comparison remark; it no longer purports to answer the historical question.

**Referee follow-up:** the replacement definition in Section 1, Main Theorem F, `lem-ring-rotation-character`, `lem-ring-wild-descent`, the finite-flat proposition and the named proof of F were all reread line by line. They now allow the full automorphism group of the cyclic rotation group and credit scans 41–43, 46 and 47–49. The finite-flat construction is correctly identified as an already finite étale example when n is invertible. The two stale uses of “cycle” in the abstract and closing paragraph were also replaced and reread. Closed.

### R5. The natural local/global existence theorem is stronger than the initial prime cases

**Location:** the descent section after correction of R4.

**Reason and proposed strongest statement:** for the cyclic-rotation-group descent convention, a regular system of `n≥3` distinct vertices exists over `Z_p` if and only if

- `p` does not divide `n`; or
- `(p,n)` is `(2,4)`, `(3,3)`, or `(3,6)`.

For `Z[1/M]`, the complete criterion is that `n=3` or `n=4`, or `n=6` with 2 inverted, or every prime divisor of `n` is inverted. In particular `Z` admits exactly 3 and 4; `Z[1/2]` admits 3, 6, and every power of two at least 4. Every `n` occurs over `Q`.

**Necessity proof checked independently:** on the generic geometric fibre, use the barycentre as origin. A faithful two-dimensional representation of the cyclic rotation, inverted by a reflection, has eigenvalues `ζ_n^r,ζ_n^{-r}`, with `(r,n)=1`. If `b` is the Galois character on the finite étale rotation group and `χ_n` the cyclotomic character, equivariance gives `b=εχ_n`, with a uniquely determined sign. Since `b` is unramified over `Z_p`, cyclotomic inertia must take only the two global sign values. Write `n=p^a m`, `(p,m)=1`. For odd `p` and `a>0`, full cyclotomic inertia on the `p^a` part forces `p^a=3`; its nontrivial value is `−1` on that part and 1 on the tame part, so `m` divides 2. At `p=2`, `a≥3` is impossible; `a=2` forces `m=1`; `a=1` leaves `n=2m`, `m` odd. For `m>1`, reduction of the generic eigenvalues gives two distinct primitive `m`-th roots, neither equal to 1. The homogeneous affine matrix therefore has three distinct eigenvalues, all of order dividing `m`, and its reduction has order dividing `m`, contradicting a free cycle of length `2m` on the distinct specialized vertices. Thus the listed wild cases are exhaustive.

**Sufficiency:** use `μ_n` on the hyperbola whenever `n` is invertible. It is finite étale, and `1,t,t^{-1}` are universally linearly independent; geometric fibres with at least three distinct points span. The explicit triangle, square and hexagon supply the three wild cases. The global localization criterion follows by applying necessity at each uninverted prime divisor and using these same constructions.

**Author response (2 December 2026):** Accepted. MainF now gives the complete Z_p and Z[1/M] degree classifications and the Q/Z/Z[1/2] consequences. Its proof includes the full cyclotomic inertia obstruction, the extra characteristic-two exclusion, and explicit global constructions. A separate statement-only worker independently reconstructed all clauses; its frozen memo and precision addendum are in audit/rings_descent_independent/.

**Referee follow-up:** Main Theorem F now states the entire local and localization criterion, and its body proof is complete. The rotation-character argument, inertia calculation, exclusion of every case n=2m at p=2, constructions and global necessity/sufficiency were reread and checked independently. The final remark accurately separates the stricter cycle-graph problem. Closed.

### R6. State the nondegenerate scope when preserving Stanier's coprime argument

**Location:** `prop-ring-farey-degree`, `rem-ring-stanier-degree`, Section 1 paragraph on Stanier.

**Finding:** the corrected degree for `m|n`, `m,n>2`, is correct. The published Lemma 2.1's `d³`/exceptional-4 formula is false: the proposed kernel matrices have determinant `1−m²(k²+rs)`, so arbitrary parameter triples need not be determinant-one. At `15→3` the degree is 120; at `8→4` it is 8. The global sign subgroup has order two on each side under the manuscript's hypotheses and cancels in the ratio.

**Scope qualification:** the coprime central double-cover proof is separate and valid for both factors greater than two. Its printed positive-integer wording literally includes the degenerate factor 1, where a double cover would be false. Qualify “valid” by the intended nondegenerate scope rather than endorsing every literal boundary case. Stanier's thesis Theorem 3.7.6 repeats the faulty general degree argument; Lemma 3.7.1 and Theorem 3.7.7's central-quotient construction remain the valid antecedents used here.

**Author response (2 December 2026):** Accepted. The corrected group-index formula is proved for m|n with m,n>2, with explicit15→3 and8→4 counterexamples to the source count. The independent coprime double-cover argument is explicitly restricted to both factors greater than two.

**Referee follow-up:** both the introduction and `rem-ring-stanier-degree` now restrict the independent coprime argument to factors greater than two. The revised correction and its examples were reread. Closed.

### R7. Distinguish the base locus of smooth fibres from the smooth locus in the total space

**Location:** final sentence of the second paragraph in the proof of `prop-ring-quadric-loci`.

**Reason:** the discriminant open is the locus in the parameter base over which the whole projective quadric is smooth. The relative smooth locus in the total space also contains nonsingular points of singular fibres, so those two loci should not be identified by that terminology. This is a wording issue, not a flaw in the determinant or half-discriminant calculation.

**Repair:** say that the displayed open subset is exactly the base locus over which the projective quadric is smooth.

**Author response (2 December 2026):** Accepted. The quadric proof now identifies the locus in the parameter base over which the whole projective quadric is smooth, rather than calling it the relative smooth locus in the total space.

**Referee follow-up:** the revised proof now identifies exactly the locus in the base over which the projective quadric is smooth, including nonreduced base changes. Closed.

### R8. Specify the finite-flat variant independently of the discrete fibre condition

**Location:** Main Theorem F(c), as first rewritten after the descent correction.

**Reason:** replacing the words “finite étale” by “finite flat” does not, literally, remove the definition's additional requirement that geometric fibres of the rotation group be cyclic of order n. At n=p in characteristic p, μ_p has only one geometric point. The intended finite-flat replacement uses a group scheme of rank n, not a discrete cyclic geometric-point group of order n.

**Repair:** state the alternative explicitly as a finite flat group C of rank n acting simply transitively on a finite flat vertex scheme S of rank n, with the affine action, local inversion and scheme-theoretic spanning conditions. The printed μ_n proposition already proves this assertion; no new proof is needed.

**Author response (2 December 2026):** Accepted. MainF(c) separately states a commutative finite flat rank-n group, a finite flat rank-n torsor, affine extensions of the action and local inversion, and scheme-theoretic affine spanning. It expressly does not retain the discrete cyclic-geometric-fibre condition.

**Referee follow-up:** the final Main F(c) was reread. It now states the commutative finite flat group and torsor of rank n, affine extensions, faithfully flat local inversion and scheme-theoretic spanning explicitly, and expressly drops the discrete cyclic-geometric-fibre condition. The printed μ_n proof verifies every one of these hypotheses. Closed.

### R9. Match Main F's item labels to its cross-references

**Location:** Main Theorem F's enumeration and the prose references to its parts.

**Reason and repair:** ordinary `enumerate` prints 1, 2 and 3, whereas the following paragraph and the named proof refer to (a), (b) and (c). Set the displayed item labels to (a), (b), (c), or change those prose references to the displayed numbering.

**Author response (2 December 2026):** Accepted. MainF has explicit (a),(b),(c) item labels, matching the references in its proof and explanation. The final36-page PDF renders them correctly.

**Referee follow-up:** the source now uses explicit (a), (b), (c) item labels, matching every prose reference. Their correct rendering was visually verified on page 7 of the final PDF. Closed.

## Whole-proof assessment

### A. Faithful polygon parameter scheme

The closure criterion agrees exactly with Hua 42.1, including nonreduced rings. The invariant-Laurent-polynomial argument and cyclotomic factorization are integral and require no invalid cancellation. Localization cancels a factor only after that factor is proved to be a unit. The geometric exact-order condition is correctly equivalent to a unit condition because every nonunit lies in a maximal ideal. Identifying equal opens inside the same scheme is sufficient to preserve the entire structure sheaf, hence nilpotents. The affine order calculation treats the characteristic-two length-three Jordan block separately and retains the square. The `n=3,4,5,6` examples, higher prime powers, mixed-prime factors, nonreduced coefficients, disconnected bases and zero ring were all considered. No correction to Theorem A was needed.

### B. All-odd affine support theorem

The determinant-sign restriction is global, not componentwise. The kernel consists of all scalar square roots of one, including extra Chinese-remainder signs. Primitive columns, their determinant-one completions and the equality criterion for `vvᵗJ` are correct over rings with zero divisors. The point stabilizer is exactly the stated dihedral group; line points are precisely idempotents. The level-one plane stabilizer correctly fixes the defining covector, not only its line, and the resulting signed centralizer is the quadratic norm-one group. The line/plane intersection argument correctly uses the global three-dimensional determinant sign to exclude independently chosen componentwise reflections. The local norm counts include the ramified prime 3, and the support fibre criterion gives exactly 3, 5 and 7. The parabolic intersections imply the rank-three string C-group property. The support-vertex partitions are actual complete intersections with the point orbit, not merely selected face vertices. No correction to Theorem B was needed.

### C. The 25-vertex weak configuration

The coordinate change has nonzero determinant 3 in characteristic 5. The anisotropic form has six unit vectors. The affine isometry lift, independent translations and order-12 orthogonal group prove the order 300 group. Literal line/plane intersections yield the claimed hexagons and two circles through each selected edge. The vertex residue is the bipartite double cover of an even six-cycle, hence two six-cycles. The affine frame gives the full affine automorphism group and makes all nonzero field-algebra base changes faithful. No correction to Theorem C was needed.

### D. The 78-vertex universal configuration

The matrix groups and all 24 double-coset neighbour rows were regenerated. The triangular map has the stated counts and seven-cycle links. The pairing is fixed-point-free, has distance five, and sends the edge orbit to a disjoint orbit. Both the distance condition and the disjoint-edge condition are used in ruling out collisions; distance alone would not justify the all-endpoints-changed case. Folded flags remain bijective and vertex residues split into two components. The three displayed reflected permutations generate the group of order 2184. The coordinate-simplex lemma gives exactly subset containment over every nonzero ring. The theorem expressly avoids calling its high-dimensional coordinate permutations rank-one reflections. No correction to Theorem D was needed.

### E. Nine integral configurations

All nine groups, their exact maximum shortest-word lengths, complete object/flag counts, incidence tables, and 9,907 forbidden relations were recomputed from the defining matrices in exact integer/golden-ring arithmetic. Every forbidden coefficient ideal is the unit ideal. The line/plane equality tests use unimodular Plücker vectors and covectors, so vanishing of the cross-minors is sufficient over every algebra, not merely over fields. The selected affine frame ensures no extra affine automorphisms after specialization. The residue argument via dihedral stabilizer orders is valid, including the two five-by-five star rows. No correction to Theorem E was needed.

### F. Finite étale cyclic vertex systems

The final definition requires a cyclic finite étale group and its torsor, without a generator or cycle graph. This matches the explicit original definition. A barycentre exists on the characteristic-zero generic fibre, and the two-dimensional faithful rotation representation has primitive reciprocal eigencharacters because inversion conjugates the generator to its inverse. Galois transport gives the sign-twisted cyclotomic character; the sign is unique for n>2 and is itself a character. The proof correctly uses triviality of the rotation-group character on inertia, without imposing that character's global image to be two signs.

Full cyclotomic inertia follows from the printed Eisenstein polynomial. The odd-prime argument forces the whole degree to be 3 or 6, and the exponent-two wild case at p=2 forces degree 4. In the remaining degrees 2m with odd m≥3, the two nontrivial reduced eigenvalues are distinct primitive m-th roots and differ from 1. Thus the homogenized characteristic polynomial really is a squarefree divisor of T^m−1, and Cayley–Hamilton forces order dividing m, contradicting the torsor action on 2m distinct vertices. The finite unramified splitting used here is justified by the exact Stacks henselian-equivalence lemma.

The explicit small systems have disjoint sections over the stated bases, affine frames and the required reflected cyclic actions. The μ_n model is a closed immersion; its free coordinate algebra and independence of 1,t,t^{-1} prove universal scheme-theoretic spanning. Its étaleness when n is invertible follows from the unit derivative. Applying the proved local obstruction at every uninverted prime gives exactly the printed localization criterion. The exceptional lists over Z and Z[1/2], the occurrence of every degree over Q, and the finite-flat distinction all follow with no missing gluing argument: sufficiency is supplied by global explicit models. No unproved classification of forms is claimed.

### Additional body propositions

The corrected pinned-frame proof is sound. The faithful-incidence locus is a finite intersection of finite unions of standard opens for a fixed finite quotient. The non-finite-type argument correctly applies Chevalley after base change to the parameter curve: the complement of all roots of unity is neither finite nor cofinite. Over an algebraic closure of a finite field, finitely many projective matrices are defined over one finite field, so an infinite faithful flag orbit is impossible.

For invariant quadratics, cancellation by each `ℓ_i` is valid after a linear coordinate change using its unit coefficient; cancellation by `1+ℓ_0` follows from its constant term 1, even over rings with nilpotents. Symmetry forces `c_{i+1}=b_i c_i` without division. The two determinant recurrences are integral polynomial identities. Dividing the odd-rank polar determinant by two is an operation on the integral polynomial before specialization. In characteristic two the half-discriminant, not the polar determinant, tests smoothness in odd rank. The monic quadratic equation supplies flatness, and fibrewise smoothness therefore applies after nonreduced base change. The centre equation is correct, and necessity of nonzero determinant over a field genuinely uses the nonvanishing neighbouring coefficients. When a neighbour vanishes, centres may exist with singular polar matrix; the statement retains that hypothesis correctly. The golden and tetrahedral specializations agree with direct arithmetic. No mathematical correction to these quadratic propositions was needed beyond R3's credit.

## Fresh computational evidence

Two programs were written for this referee review, using Python's standard library only and no external inputs. Both were copied into an initially empty replay folder and rerun successfully. Their outputs agree byte-for-byte with the first executions. The replay manifest records program hashes and outcomes.

1. `VOL_IV_B_COMBINATORIAL_papers_referee_checks.py`: exact matrix generation for all nine integral rows, 9,907 unit tests, full flag bijections and residue connectedness; PSL2(F13) and the folded group; all 24 double cosets; F5 configuration; 19,440 direct affine-closure comparisons over `Z/q`, `2≤q≤25`, for powers 1–60; support-vertex enumeration at levels 3, 5, 7, 9, 11, 15, 21, 25, 27, 33 and 35.
2. `VOL_IV_B_COMBINATORIAL_papers_quadric_checks.py`: coefficient-level invariance and quadratic geometry in 337 parameter cases, ranks 2–6 and characteristics 2, 3 and 5, including zero adjacent coefficients. Polynomial coefficients are compared directly; finite-field function interpolation is not used.

Positive controls include the simplex tetrahedron, faithful support levels 3, 5 and 7, and the square in characteristic two. False controls reject connectedness of both counterexample vertex residues, universal injectivity of adjoint supports, universal separation of `0` and `2e1`, the centre criterion without the neighbouring-coefficient hypothesis, and the polar-determinant smoothness criterion for an odd-dimensional quadratic form in characteristic two. These checks supplement uniform proofs; no claim is made that finitely many tests prove every rank, modulus or ring.

## Literature and novelty assessment

Primary-source reading was performed independently of the earlier literature reports. The natural audience is researchers in abstract regular polytopes, modular reflection representations, arithmetic regular maps and scheme-valued incidence realization problems. The paper has one coherent subject: the distinctions between faithful parameters, faithful affine supports, faithful incidence and quadratic geometry.

- Grothendieck's cote 78, scans 115–117, already gives the integral parameter rings, including the exceptional square. Theorem A is a proof and scheme-theoretic clarification of those formulas, not a discovery of the formulas.
- Hua 42.1 supplies the all-ring polygon closure criterion. Hua 66.3–66.4 and 68.4–68.7 establish the stated normalized representation results with the exact assumptions described in R1. Hua 66.2 supplies the icosahedral quadratic specialization. Hua's integral icosahedral proof already includes universal nonincidence and order 120, but explicitly leaves additional edge-orbit and geometric-incidence identifications outside its claimed theorem. The nine-row calculation has a genuine extension in scope.
- Vince (1983), Theorems 3.1–3.3, already identifies the residual-connectivity issue and exhibits a disconnected-residue incidence structure. The contribution of C–D is the explicit affine realizations at the stated universality, not the abstract connectivity criterion.
- Monson's 1991 report explicitly gives determinant-±1 groups modulo `n`, central quotients and regular maps. Stanier's thesis §3.7 gives the generalized Farey maps, scalar quotients and level-15 counts. Their underlying construction and counts are not new here. The exact point/line/plane support stabilizers and their all-odd injectivity classification are the strongest new uniform result located by this review.
- Ji (2023), §§2, 3.1 and 3.3, uses a different normalization and explicitly discusses bad-reduction limitations. The manuscript does not confuse that normalization with an impossibility of integral realization. Current 2026 university seminar announcements by Ji describe joint classification work with Voight through triangular modular curves. The announcements were opened directly; a full theorem/proof for that classification was not located in this review. Their existence rules out saying the whole finite-field classification is simply open. The manuscript's cautious stated scope is appropriate.
- Borger and de Smit's Chebyshev periodic locus and Huck's real affinely regular polygons use related trace/cyclotomic information for different functors. Neither gives the manuscript's exact global-closure-plus-geometric-order open merely by a change of wording.
- Dolgachev and Duncan (2018), §2.2, Proposition 2.2, provides the characteristic-two half-discriminant criterion. The manuscript correctly uses it for smoothness rather than treating determinant degeneracy as identical to quadric singularity.

No unsupported global priority assertion should be added. In particular the elementary crystallographic trace restriction belongs to the stricter descended-cycle problem and must not be mistaken for the original unpinned vertex-system problem.

## Independent searches and opened sources

Searches used the field's names: regular polyhedra over finite fields/rings; modular reflection representations; generalized/generalised Farey maps; Farey maps and affine/nilpotent supports; faithful regular polygon parameters; affinely regular polygons; triangular modular curves; and Ji–Voight classification. Time-sensitive searches were restricted to recent years where appropriate. Search systems 1 and 2 were both used, with source-sensitive verification through system 1. Search-result absence is not evidence that no other paper exists.

The strengthened descent theorem prompted additional independent searches for regular polygons with finite étale, unramified, local-field, cyclotomic-inertia and integral terminology, including the French “polygones réguliers” and “étales”. These searches located the archive and general background but did not identify a primary publication of the exact corrected local/global classification. This limited search finding supports careful source comparison, not an unconditional priority assertion.

Direct primary pages opened include Hua's v3 Hexagon record; the University of Michigan 23 September 2026 announcement; the UNSW and Melbourne 2026 announcement records returned by primary-source search; John Voight's current research listing; the JIS article page; and the published Stanier PDF result. Some DOI/landing-page requests failed, while the corresponding local downloaded primary texts remained available and were read. No outside article or extraction has been copied into this deliverable directory.

Bokowski and Kevin H. (2025) was subsequently opened successfully at the publisher. The abstract, Table 1, §§5.15–5.19 and §6 were read directly. They give the genus-fourteen Hurwitz triplet with 156 vertices, 546 edges and 364 triangles and spatial embeddings, so the manuscript's limited comparison with that setting is supported. The manuscript does not claim that their spatial embeddings perform the present 78-vertex identification. The publisher's table uses “2184 PSL(2,13)” as a group label; the present paper correctly distinguishes the rotation group of order 1092 from its reflected extension of order 2184 and does not inherit that imprecise label.

The separate reading/source manifest records precise local materials, SHA-256 values and the sections actually used. The complete statement inventory records each mathematical environment; the main-theorem proofs are cross-referenced to their component lemmas.

## References central to the objections

Bokowski, J., & Kevin H. (2025). Polyhedral embeddings of triangular regular maps of genus g, 2≤g≤14, and neighborly spatial polyhedra. *Symmetry, 17*(4), Article 622. https://doi.org/10.3390/sym17040622

Dolgachev, I., & Duncan, A. (2018). Regular pairs of quadratic forms on odd-dimensional spaces in characteristic 2. *Algebra & Number Theory, 12*(1), 99–132. https://doi.org/10.2140/ant.2018.12.99

Grothendieck, A. (n.d.). *Notes on regular polygons* [Unpublished manuscript, cote 78; descriptive title]. Archives Grothendieck, Université de Montpellier. https://grothendieck.umontpellier.fr/78.pdf

Hua, M. (2026a). *Énoncés des notes de travail de Grothendieck démontrés en Lean 4, et questions ouvertes* (Version 3) [AI-assisted edition and mathematical commentary]. Hexagon:2611.00125v3. https://hexagonmath.org/2611.00125v3

Hua, M. (2026b). *Icosaèdres, bi-icosaèdres et algèbres d'Azumaya de rang 4: Lecture modernisée du dossier 83* [Edition and mathematical commentary; descriptive title]. Grothendieck project. https://github.com/Commutator-IO/grothendieck-project/blob/main/transcripts/83/83.modern.tex

Ji, C. (2026, September 23). *Regular polyhedra over finite fields and triangular modular curves* [Seminar announcement; joint work with J. Voight]. Algebraic Geometry Seminar, University of Michigan. https://events.umich.edu/event/149714

Stanier, M. (2022a). *Farey maps, spectra and integer continued fractions* [Doctoral thesis, The Open University]. https://doi.org/10.21954/ou.ro.00014cd6

Stanier, M. (2022b). Regular coverings and parallel products of Farey maps. *Acta Mathematica Universitatis Comenianae, 91*(1), 1–18. https://www.iam.fmph.uniba.sk/amuc/ojs/index.php/amuc/article/view/1723

The Stacks Project Authors. (2026). *The Stacks Project*. Tags 01V8, 04GK and 054K. https://stacks.math.columbia.edu

## Final-source and page inspection record

The frozen final PDF has **36 pages** and SHA-256 **`08e3a158546b8b11758d13575c131bdb50e1672e6e0584eb956f4d92b3c844b8`**. The final-source manifest records the SHA-256 of the main TeX file, each of its six local inputs, the PDF and the final build log. The statement and proof inventories were checked against this exact source: all **57 mathematical environments** and **49 proof environments** are present, every recorded starting line matches its environment, and every review status is `pass`. The separate source-reading manifest has **39 primary-source records**; those records state the actual portions read and do not imply that every complete external book or paper was read.

Every page was rendered with Poppler at 110 dpi and actually inspected. Pages 1–6 and 13–18 in the final build have identical raster hashes to the corresponding pages already visually inspected in the immediately preceding build. Pages 7–12 and 19–36 were inspected directly from the final build. The page-inspection TSV records all 36 pages individually, their raster hashes, the applicable inspection method and the layout result. The earlier hashes remain historical evidence and are not represented as the final PDF hash.

The title, blank author area, abstract, contents, full main statements in Section 1, single proof overview, displayed matrices and formulas, all tables, theorem/proof endings, closing scope statements, method disclosure, CC0 dedication and bibliography were inspected. Table 1's nine integral configurations on page 6, the incidence-certificate table on page 21, the complete 24-orbit table on page 25, the support examples on page 30 and the local models on page 32 are legible and fit their pages. Main F's corrected (a)–(c) labels render on page 7. The source correction to Stanier appears on page 31, and the final descent proof and finite-flat distinction appear on pages 31–33. Ordinary continuation of statements and proofs across page breaks causes no loss of content. No clipping, text collision, illegible table, unresolved reference or other defect requiring a repair was found. The final log contains no warning, overfull-box or underfull-box entry.

Evidence files accompanying this report are the statement inventory, proof inventory, source-reading manifest, two new checking programs and their outputs, isolated-replay manifest, final-source manifest, and page-inspection TSV with all 36 rendered images. Author-response slots above intentionally remain for the author; the referee follow-up under every objection records the independent assessment of the implemented repair. No further source change is requested by this review.


### Author response insertion record

The root inserted the nine responses after the referee froze its positive report. The referee text and its source/PDF assessments were preserved. The report before response insertion had SHA-256 `cf167f192dfa351c13f47db2d2559d7681c0ef6b548f8ef934b75efb8c34b389`; the final package manifest gives this answered report’s new hash. No mathematical source or PDF was changed by this insertion.


## Continuation response — 3 December 2026

The full historical report above retains its original date and exposure scope. The supplement letter was separately examined in `REVIEWS/E_IVB_POLYHEDRA/REVIEW.md`, with item-level verdicts, exact source checks, successor changes and a complete posted-text diff. The current paper incorporates those accepted changes. Its current title/abstract/credit metadata and all rendered pages were checked in this continuation; current source/PDF hashes are in the adjacent continuation or3December review record. No human check is claimed.
