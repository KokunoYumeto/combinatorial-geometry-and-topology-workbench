# Independent reconstruction of relative-position statements D–F

**Author of this reconstruction:** GPT-6 Astra (OpenAI), in ChatGPT Pro mode. A separate effort setting is not exposed. No human check has taken place.

**Statement-only phase:** 2 December 2026, 18:06 UTC. This file is frozen before opening the candidate manuscript, its TeX inputs, its programs, earlier proofs, handoffs, or other project audits. The only project text read was `VOL_IV_B_COMBINATORIAL_papers_RELPOS_A_F_STATEMENTS_ONLY.md`, SHA-256 `5808359ef3c709a33fe375db7ad86e77ceca4f90fa7ecf7ef3761ff2cd3beca5`.

## Scope and epistemic status

This is an independent proof attempt, not a certificate that every statement has been proved. I reconstruct D, the numerical and cellular consequences of E, and most of F. The simultaneous marked puncture equivalence remains a substantive gap in this independent attempt. The four-corner classification needed by E is reconstructed geometrically below but must receive a direct combinatorial test; merely checking the resulting numerical formulas would not verify it. These qualifications are frozen along with the positive derivations.

## External material consulted

Sturmfels, B., & Ziegler, G. M. (1993). Extension spaces of oriented matroids. *Discrete & Computational Geometry, 10*, 23–45. https://doi.org/10.1007/BF02573961

Downloaded from `https://link.springer.com/content/pdf/10.1007/BF02573961.pdf` into the dedicated external/referee directory. PDF SHA-256: `8c2a94707acb7ae4cc44fa427d22221c31ea4add988ae57e4e6ed30826321560`. Scoped reads: abstract and definitions; Lemma 4.1, Proposition 4.2 and its proof, and Corollary 4.5 (printed pp. 37–40). A search also exposed theorem statements and bibliographic metadata. No other candidate-related proof was consulted.

The external input used is the actual equivariant contraction map and its contractible-fiber proof, rather than only the assertion that the extension space is a homotopy sphere.

## 1. Local cells

Write a localization with one coordinate for each unoriented old vertex, with a fixed choice of signed cocircuit representative. An ordinary extension has a zero coordinate exactly at its contacts. Its contact supports are disjoint: two contacts using an old line would force two intersections with that line. Therefore neighborhoods of its contacts can be chosen disjoint, and the added curve can be pushed independently to either side in each neighborhood.

For an extension with j contacts, its refinements are consequently indexed by `{0,+,-}^j`, with the old nonzero coordinates fixed. No further refinement is possible: a refinement can only replace zero coordinates by signs, and the independent perturbations supply every such replacement. In the opposite extension order this is precisely the nonempty face lattice of a j-cube. This argument also verifies that all refinements remain ordinary. A new line becoming parallel to an old line would force all vertices on that line to be contacts, whereas a refinement removes contacts.

Fix an old line i. For the parallel extension `[i+]`, restriction of localization coordinates to the old vertices on i is the rank-two extension poset of M/i. The old vertices on i become the distinct rank-one classes of M/i. Its nonloop extension space is a circle alternating between its 2 n_i sector positions and 2 n_i ray positions. Thus the closed parallel cell is a 2 n_i-gon: its vertices are the near-parallel ordinary U positions, its edges are the one-contact S positions. The same holds for `[i-]`. Non-pencilness implies n_i at least two, so no digon issue arises here.

Every principal lower interval in the opposite poset is therefore the face poset of an embedded cube or polygon. The usual CW-poset construction, or a direct attachment in increasing dimension with these characteristic balls, supplies a regular finite CW realization T. Intersections of closed cells are unions of common faces, since all identifications are prescribed by the same localization elements. There is no self-identification within one closed cell: different faces have different localizations, including their fixed nonzero coordinates.

The involution negating all localization coordinates sends each cell to a distinct cell with disjoint closure. Indeed a common refinement of sigma and -sigma would have to agree with both at every nonzero coordinate of sigma. Since the excluded all-zero localization is the loop, at least one such coordinate exists. Consequently the quotient is regular and has one cube per unoriented ordinary extension and one parallel polygon per old label.

## 2. Equivariant sphere and the first boundary identity

For any old g, the contraction map sends every extension other than `[g+]` and `[g-]` to its localization restricted to cocircuits Y with Y_g=0, an extension of M/g. It sends those two exceptional parallel extensions to the two poles. The target is the ordinal-sum suspension of the rank-two extension poset.

The rank-three Euclidean-program condition makes this map a homotopy equivalence. The cited proof checks actual fibers and their upper truncations. Negation commutes with restriction and exchanges the two poles. On the rank-two extension circle it is the half-turn. The target suspension with this action is an antipodal two-sphere.

An equivariant homotopy equivalence between these free finite CW complexes descends to a homotopy equivalence of quotients. One may justify this with the equivariant Whitehead theorem: the map is an ordinary homotopy equivalence on the trivial-subgroup fixed sets, and both nontrivial-subgroup fixed sets are empty. Therefore the quotient T-bar is homotopy equivalent to RP², and has Euler characteristic one.

Cell counting now gives

`1 = chi(T-bar) = n + sum_j (-1)^j c_j`,

so `F(-1)=1-n`.

## 3. The contact locus and the derivative identity

Fix an old vertex v, represented by signed cocircuit Y_v with zero set B_v. Consider the subposet P_v of extensions whose localization vanishes at Y_v. Its members are the ordinary extensions containing v and the two oriented parallel extensions for each i in B_v.

Its opposite is again a regular CW poset, with dimensions shifted in the contact coordinate. An ordinary j-contact extension supplies a (j-1)-cube: its refinements in P_v independently resolve the other j-1 contacts. A parallel extension on a line through v supplies an interval: among the 2 n_i-gon boundary only the two S positions at v survive. Thus the quotient contact complex has an interval for each i in B_v and a (j-1)-cube for each unoriented ordinary extension with v among its contacts.

Choose g in B_v. In the contraction target, vanishing at v restricts the rank-two extension circle to the two antipodal ray positions belonging to v, together with the two suspension poles. The resulting order complex is a four-cycle. Restricting the contraction map to P_v preserves exactly the fibers and upper truncations used by the sphere proof: for a selected ray position, every preimage already vanishes at v. The two pole fibers remain singleton. Therefore the restricted map is a homotopy equivalence onto this four-cycle. Negation is the half-turn, so the unoriented contact complex has the homotopy type of a circle.

Its Euler characteristic is zero, giving

`sum_{D containing v} (-1)^(nu(D)-1) - |B_v| = 0`.

Here the parallel intervals contribute minus one each. This yields the vertexwise identity. Summing over v gives

`sum_D nu(D) (-1)^(nu(D)-1) = sum_v mu(v) = b`,

which is exactly `F'(-1)=b`.

The use of the restricted contraction map is essential; the unmarked sphere statement alone does not give the Euler characteristic of this contact locus.

## 4. Direct geometry behind the reflection quotient

The cut disk has two endpoints for each old arc and two antipodal packets for each contact. A resolution at a contact has two ports, one on each packet. Its inverse is a specialization through exactly one old vertex. Provided that the complete incoming packet is used, the first old vertex on each extreme strand is that same vertex; the boundary interval together with these extremes bounds an empty fan. Conversely an empty fan changes only its own localization coordinate and gives the stipulated specialization. The completeness condition on the packet prevents a partial move through a multiple old vertex.

This gives two resolution incidences per contact. Each pairs to exactly one inverse fan incidence; neither is counted twice by choosing different extreme strands inside the same complete packet. The reflection must be checked with the actual endpoint names and spatial bank, not only with the abstract unordered pair of positions.

For a fixed old i, an exceptional corridor is a neighborhood of a near-parallel route along i. Cutting its normal line bundle at an old edge produces the two U normal choices; cutting at an old vertex produces the two S choices. A complete circuit interchanges the signs because the old projective line has a nontrivial normal bundle. At a multiple old vertex, several incoming strands can end at that vertex without producing an interior obstruction, but only the exposed packet side supplies a corridor interval. A corridor with an off-i contact is excluded by the stated rule.

There are consequently n_i exceptional U pairings and n_i exceptional S pairings at i, or 2 n_i exceptional edges. This count requires a bijection between the geometric corridor definition and these near-parallel positions; that bijection must not be inferred merely from the final formula.

### The required corner classification

A pair of adjacent event ports in a cut disk has two possible local models.

1. The underlying vertex supports are disjoint. The two local moves commute. Their four states are the extension before either move, the two states after exactly one move, and the state after both. Empty fans and resolutions occupy the same respective banks after the other move. The four corners form a resolution diamond.
2. The two moves share an old line. The first-vertex condition on a fan prevents two distinct first vertices at the same endpoint of that old arc. Therefore the neighboring ports involve its opposite banks. The intervening region is the corridor along the edge between the relevant vertices. A contact off that line would contribute a packet to each boundary semicircle and would break the required adjacency. Thus the allowed configurations are exactly the flag rectangles with states U_e+, S_v+, S_v-, U_e-.

The second case explains why a mere cube-face construction is insufficient. Its missing corners are completed by the exceptional side pairings. The same classification must be run starting from every one of the four corners, with the specified endpoint maps, to rule out longer corner orbits. This is the main direct combinatorial verification still required after this reconstruction. A numerical f-vector agreement is not a substitute.

If the classification is established, every corner orbit has four distinct face labels. In an ordinary diamond, the two single-resolution states have different contact sets, and the other two states have different contact numbers. In a band rectangle, the U states and S states differ by contact number, and opposite normal choices are distinct. A port pair determines its corner uniquely, so no polygon contains the same quotient corner twice. Every edge likewise has distinct incident faces. Hence closed polygons embed, and the quotient is a regular surface.

The dual adjacency graph contains every edge in the barycentric-midplane subdivision of the ordinary cubes. It is connected: the extension complex is connected, and deleting the interiors of the parallel polygons cannot disconnect it because each polygon boundary is connected. Replacing these disks by the stated exceptional strip also preserves connectedness.

For each fixed i, the exceptional rectangles form an embedded Möbius band. The normal signs interchange after a circuit, and the boundary circle is the subdivided embedded boundary of the parallel polygon. This proves nonorientability directly, including odd n where the parity of the Euler characteristic does not decide orientability.

## 5. The numerical consequences of the corner classification

Write C=F(1) and J=F'(1). There is one face per ordinary position, so f_2=C. The ordinary pairings number 2J; the exceptional pairings number 2b. Thus f_1=2J+2b. Four-corner links give 4 f_0=2 f_1, so f_0=J+b and

`chi(X)=C-J-b`.

Now use the two boundary identities, rather than an independent evaluation trick. Since

`F(1)-F'(1) = sum_j (1-j)c_j`

and

`F(-1)+F'(-1) = sum_j (1-j)(-1)^j c_j`,

subtracting and separating even and odd j gives

`F(1)-F'(1)-F'(-1) = F(-1) - 4 sum_{k>=1} k c_(2k+1)`.

Hence `chi(X)=1-n-4 sum k c_(2k+1)` and its crosscap number is `n+1+4 sum k c_(2k+1)`.

All coefficients are nonnegative. An extension with j at least three contacts can independently resolve j-3 of them, producing a three-contact extension. Thus the correction vanishes exactly when there is no three-contact extension. Disjoint supports give j at most floor(n/2), proving the automatic vanishing for n at most five.

For n=3, the stated polynomial gives c_0=4 and c_1=6; b=6. The predicted cell counts are (f_0,f_1,f_2)=(12,24,10) and chi=-2. For n=6, the stated polynomial gives C=267, J=258, b=30, hence (288,576,267), chi=-21 and crosscap number 23. These are arithmetic checks only, not gluing tests.

## 6. The selected-square comparison, conditional only on the marked-puncture step

Subdivide each ordinary j-cube by all coordinate midplanes. A new k-cell whose minimal old carrier is that cube is specified by k varying coordinates, a choice of positive or negative half on each, and zero on each remaining coordinate. Therefore it contributes `2^k binom(j,k)` k-cells.

The ordinary vertices are precisely the centers of ordinary cubes, one for each ordinary extension. The ordinary edges are precisely individual signed resolutions, totaling 2 F'(1). On a parallel polygon boundary, the subdivided U/S circle has 4 n_i vertices. Replacing it by a Möbius strip gives 2 n_i rectangles, one for each old vertex-edge flag, and 2 n_i new transverse edges. The strip has no extra vertices.

Thus B and the dual reflection quotient have the same full one-skeleton. The corner classification embeds every dual square into either an ordinary small square or a band rectangle. The ordinary ones are exactly the port-adjacent diamonds; this is a geometric selection rule, not every abstract independent pair.

The total number of ordinary small squares is `4 sum binom(j,2)c_j = 2 F''(1)`. The surface dual has `F'(1)+b` squares, of which `2b` are band rectangles. Therefore exactly `F'(1)-b` ordinary squares are selected, and the unselected number is

`2 F''(1)-F'(1)+b`.

For k at least three, all higher cells are ordinary small cubes and their number is `2^k F^(k)(1)/k!`. Since B is obtained from the embedded dual surface by attaching its missing two-cells and then cells of dimension at least three, van Kampen gives a surjection on pi_1 whose kernel is the normal closure of the missing square boundary loops. Higher cells do not change pi_1.

If no three-contact position exists, all ordinary cubes have dimension at most two. The derivative boundary identity gives `F'(1)-b=4 c_2=2 F''(1)`, so every ordinary square is selected. There are no higher cells; the two cell complexes are identical.

Conversely, assuming B has the claimed homotopy type, a three-contact position makes the Euler characteristic of the surface strictly smaller than `1-n=chi(B)`. Therefore their inclusion cannot be a homotopy equivalence. This converse relies on the marked-puncture result for B, or on another independently proved computation of chi(B). In fact chi(B)=chi(T-bar)-n=1-n follows directly by replacing n disks by zero-Euler-characteristic Möbius bands, so the Euler obstruction does not require the stronger homotopy type.

Collapsing the core circle of a Möbius band yields a disk, relative to its boundary: the complement of the core is an open annular collar and collapsing its inner end forms a cone on the boundary circle. Applying this independently in the inserted strips gives the continuous blow-down to T-bar.

## 7. Unresolved independent step: all parallel punctures simultaneously

For one old g, the contraction map proves that deleting `[g+]` and `[g-]` from the oriented extension poset leaves a space homotopy equivalent to the rank-two extension circle. The strict upper intervals of the deleted poles map isomorphically to that circle. This controls the corresponding two boundary circles, and its quotient is the expected one-puncture projective-plane picture.

The statement for all n removed parallel disks is stronger. The ordinary rank-three sphere theorem, even equivariantly and even with embedded parallel disks, is not alone a proof. A homotopy equivalence of closed spaces does not in general restrict to a homotopy equivalence of complements of specified two-disks. Removing a regular open two-cell from a complex can reveal a nontrivial fundamental group killed by that cell.

To finish independently, one needs one of the following concrete arguments: an explicit simultaneous collapse preserving all parallel polygon collars; a contraction/fiber construction for every partial deletion with verified contractible pieces and peripheral maps; or a reference proving precisely this marked complement statement. None has been established in this statement-only phase. It must not be described as a consequence of an unmarked sphere equivalence without additional proof.

The contact-locus restriction in section 3 does not by itself settle this issue. It restricts the target to a subposet while retaining the whole relevant fibers; puncturing several parallel extensions instead deletes points from the fibers. Contractibility need not survive that deletion. This distinction is the principal obstruction identified before reading the manuscript.

## 8. Required downstream adversarial checks

1. Inspect the complete ordinary/exceptional corner classification and actual endpoint permutations.
2. Generate at least one cut-disk model directly from chirotope data, construct all port cycles, pair their sides, and compute corner cycles. Do not initialize the test from the desired f-vector or from already selected squares.
3. Include n=3, a multiple old vertex, a saturated three-contact position, and a nonalternating arrangement.
4. Verify that every corridor yields one gap, every event has one inverse, no corner is self-identified within a polygon, and every corner orbit has length four.
5. Inspect the simultaneous marked puncture proof against the exact fiber map, with the preimages of every retained/deleted parallel element written down.
6. Only after these tests, compare all A–F proofs, prior claim dispositions, and literature statements and then inspect the final PDF page by page.

**Freeze declaration:** No manuscript or project proof was read before this file was written. The remaining gaps above are intentional and are not represented as proved results.
