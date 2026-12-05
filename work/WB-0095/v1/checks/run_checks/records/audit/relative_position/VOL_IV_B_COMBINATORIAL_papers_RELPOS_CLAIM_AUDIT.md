# Relative-position source: mathematical claim audit

Prepared by **GPT-6 Astra Pro**, 2 December 2026. A separate reasoning-effort setting is not exposed. This is preparatory audit material, not a manuscript or a claim of human review. The controlling text is `source/held_back/E_IVB_RELPOS/paper.tex`. Its 3,004 lines were read in full. The 2,999-line first-run text was compared in full: its mathematical content agrees; the material differences concern presentation, provenance and references. Exact hashes and reading scopes are in the accompanying manifests.

## Decision

The supplied paper is not refuted by the observation that the final Euler-characteristic calculation is elementary. Its difficult content is the specified gluing, the proof that every vertex link is a four-cycle, and the marked comparison with the extension complex. Those claims depend on the exact convention and should be presented that way. They are not consequences of the unmarked rank-three sphere theorem alone.

Nevertheless, that 41-page collection is not the strongest arrangement-theory paper available from the material. The separate statements-only file now contains a complete contact enumeration for the alternating matroid and its interpretation as the rank enumeration of Boolean intervals in a higher Bruhat order. This removes the dependence of the central enumerative theorem on a chosen surface convention. See the separate literature/disposition memorandum. The new proof remains in a separate file for the parent's independent reconstruction.

No fatal mathematical error was found in the 31 formally labelled claims below. This is a source-informed audit: it does not replace the required fresh independent referee of a later manuscript. In particular, I did not write a second general endpoint-gluing implementation. I did independently enumerate extension signatures and verify the principal finite counterexamples, and I reran the supplied independent checker's gluing code.

## Conventions needed throughout

The old arrangement represents a simple rank-three oriented matroid, with labels and old orientations fixed. Multiple old vertices are permitted; a pencil is excluded. The new element is rank-preserving and nonloop. “Ordinary” also excludes extensions parallel to an old element. Quotienting by reorientation of the new element gives the unoriented positions counted by (c_j). Write (F(t)=\sum_j c_jt^j), let (\mu(v)) be the number of old lines through an old vertex, and put (b=\sum_v\mu(v)=\sum_i n_i).

The extension poset, its opposite cell order, its cubical realization, the new polygonal surface, the straight realization parameter surface, and a space of embedded curves are distinct objects. Any future text must state the map connecting two of them before using a theorem about one for the other.

## Inventory of all formally labelled claims

Line numbers below refer to the controlling `.tex` file and are discovery locators, not citations to a published version. The first five entries summarize later arguments; they are not five additional independent proofs.

| Source label / line | Audit conclusion and dependency |
|---|---|
| `thm-surface-main`, 92 | The specified reflection gluing with exceptional sweeps gives a closed connected nonorientable regular surface. The counts (f_2=F(1)), (f_1=2F'(1)+2b), (f_0=F'(1)+b) and crosscap number (n+1+4\sum_{k\ge1}k c_{2k+1}) follow once the local classification is established. The formula is convention-dependent, while (F) is intrinsic to the oriented matroid. |
| `thm-surface-examples`, 115 | Exact independent enumeration confirms (c_3=4) and crosscap number 23 for the alternating six-line example, and (c_3=10) and crosscap number 47 for the specified second example. These are two arrangements of the same size, not two realizations of one oriented matroid. |
| `thm-surface-identities`, 128 | (F(-1)=1-n) and (F'(-1)=b) are consistent with the classical rank-three extension-space topology. The local identity at each old vertex is stronger bookkeeping and its fiber argument was followed. |
| `thm-surface-comparison`, 148 | The marked puncture and band construction retains more information than an unmarked homotopy equivalence. The selected-square inclusion is a concrete map. Its fundamental-group kernel description is a cellular attachment argument. |
| `thm-surface-polygon-image`, 185 | Correct with all three ingredients: a valid extension chirotope, absence of an all-zero new-element row, and the calibrated packet-order expansion. Local triangle tests alone are insufficient. |
| `prop-surface-extension-quotient`, 367 | The extension complex and its new-element-reorientation quotient are homotopy equivalent to (S^2) and (\mathbb{RP}^2), respectively. This is classical background from Sturmfels–Ziegler, not a new sphere theorem. The equivariant comparison matters for the quotient. |
| `prop-surface-cubical-count`, 415 | The ordinary principal intervals are cubes; parallel-element intervals are polygons. The count of ordinary (k)-cells after the chosen subdivision is (2^kF^{(k)}(1)/k!). The cube itself is familiar localization theory; embedded attaching data must still be checked. |
| `prop-surface-derivative-count`, 474 | The signed sum over ordinary positions through a specified old vertex equals its multiplicity. The proof uses the rank-two fiber, its exceptional boundary cases and the local alternating sum. The exact independent enumeration checks this identity at every vertex of the five uniform test arrangements. |
| `lem-surface-fan-order`, 532 | The cyclic ordering of ordinary event bases follows by cutting along the new pseudoline and using the boundary order of a disk. Endpoint coincidences must be read with the source's full event order. |
| `lem-surface-corridor-neighbors`, 560 | The empty-corridor classification correctly includes the adjacent exceptional positions. The zero-length and repeated-end cases cannot be discarded by treating every event as a distinct generic triangle. |
| `prop-surface-lens`, 610 | The disk/lens argument isolates the sole repeated-old-vertex corner configuration. The proof uses simplicity of the old pseudolines and the chosen one-sided projective curve, not an arbitrary immersed-curve theorem. |
| `prop-surface-ordinary-links`, 682 | The ordinary corner circuits have length four; the four local configurations and the exceptional corridor continuation account for all cases. No general surface conclusion should be drawn before this classification. |
| `prop-surface-surface-counts`, 766 | Exceptional completion supplies the missing sweeps, regularity, connectedness and nonorientability. Counting half-edges then gives the displayed (f)-vector. The supplied checker reproduces these assertions for ten examples, including multiple points. |
| `prop-surface-matching`, 980 | The six-line fifteen-matching criterion is correct. Its generalization to saturated contact partitions is R1 in the separate statements sheet; its six-line locality consequence is R2. They are fairly direct applications of Las Vergnas's criterion. |
| `prop-surface-marked-punctures`, 1206 | The sectorwise maps, contractible fibers and boundary-meridian comparison give a marked punctured-projective-plane homotopy model. Replacing the marked disks by Möbius bands gives the connected sum of (n+1) projective planes. The result requires the pair-level comparison; a bare homotopy-sphere citation would not prove it. |
| `prop-surface-selected-squares`, 1380 | In the cube-midplane subdivision, the embedded dual of the polygonal surface contains the entire one-skeleton and precisely the specified ordinary squares, together with the band squares. An ordinary square is selected when the two resolution ports are adjacent in the full boundary event cycle. The missing-square count is (2F''(1)-F'(1)+b). Attaching the omitted cells gives the stated normal-closure kernel on (\pi_1). |
| `prop-surface-disk-criterion`, 1621 | Correct proper-arc criterion after antipodal identification, including the special one-parallel-class case. The latter requires two packets explicitly; the multi-class argument cannot be reused without modification. |
| `prop-surface-polygon-injective`, 1704 | Correct, but algebraic injectivity is already implied by Richter-Gebert–Ziegler (1994), Theorem 4.1: deletion and contraction determine the extension up to new-element reorientation. The signed-packet dictionary is the additional concrete content. |
| `prop-surface-packet-order`, 1749 | The packet comparison sign is well-defined with the stated outside label. Negation acts by a half-turn together with reversal inside every nontrivial packet. A literal half-turn alone fails at unstable contacts. |
| `prop-surface-polygon-image`, 1824 | The combined chirotope criterion and packet expansion give an effective necessary and sufficient finite test. This is an explicit encoding theorem based on classical chirotope axioms, not a new axiomatization of oriented matroids. |
| `prop-surface-polygon-obstruction`, 1886 | The displayed twelve-letter word passes the three stated local empty-triangle tests but violates one five-label Grassmann–Plücker test. The independent computation obtains the three products ((-1,-1,-1)). |
| `prop-surface-polygon-reconstruction`, 1958 | Once the full image and packet calibration are known, the graph, cyclic ports and weights are reconstructible. Using only polygon sizes or an undecorated graph would lose the required information. Contact weights (\mu(v)-1), corridor weights (n-\mu(v)+1), and their indicated modified versions satisfy the local sum. |
| `prop-surface-straight-blowup`, 2106 | The straight parameter surface is the real blow-up of the dual projective plane at the old line points; it has crosscap number (n+1). The exact second example has 49 dual vertices and 69 dual chambers before blow-up. This space is not the full pseudoline-extension surface. |
| `prop-surface-tether`, 2253 | The marked-chord correspondence is valid in its specified category of tethered representatives. It is a useful clarification of what is held fixed, rather than a theorem about arbitrary unmarked embeddings. |
| `prop-surface-torus-counterexample`, 2297 | The two primitive torus curves have identical sets of open cells met but different homology classes, hence are not ambiently isotopic. This refutes the unrestricted facet-set assertion. The curves are two-sided and do not refute the later one-shore/projective-pseudoline restriction. |
| `prop-surface-normal-arc-record`, 2328 | Ordered intersections on graph edges and the pairings inside disk faces form a complete finite record away from graph vertices. The classification follows by the disk isotopy/Alexander-trick argument. Meeting sets alone do not retain this information. |
| `prop-surface-contact-support`, 2411 | The three seven-line signatures are valid. One maximal contact support contains the first support but flips a nonzero sign, so it is not a specialization; another maximal support gives an actual specialization. This disproves the maximal-contact interpretation only. It does not settle an undefined archival meaning of “principal” or “critical.” |
| `prop-surface-transport-descent`, 2576; alias `prop-surface-reflection-parity`, 2578 | The affine reflection and parity computations are correct given the decorated ports and the complete two-cell relations. They are conditional descent criteria, not a proof of global descent from an undecorated graph. The half-turn shift has the asserted even/odd order. |
| `prop-surface-transport-obstructions`, 2687 | The three-square example has a proper Klein-four image despite formal flatness; the one-square torus half-turn has fixed points on the one-skeleton. Thus surjectivity and facet-center-only branching each need a separate geometric argument. |
| `prop-surface-eight-four`, 2752 | Eight local choices, four after the specified diagonal antipodal identification, and two after the additional identification are elementary orbit counts. They depend on which identifications are imposed. |
| `prop-surface-weighted-constraints`, 2815 | The parity, four-valent incidence and weighted-face equations are necessary. A side section exists precisely when the side cover has trivial monodromy, with two choices on each connected component. None of these numerical conditions proves realization. |

## Mathematical points requiring careful presentation

### The marked comparison is useful but does not erase the convention

Sturmfels and Ziegler prove the homotopy-sphere statement for the extension poset in rank three. Their author preprint's Theorem 3.11 and Corollary 3.12 give the equivariant comparison; Section 4 supplies the Euclidean-program hypotheses and the rank-three conclusion. The supplied paper goes further by organizing the distinguished parallel cells and their meridians. A homotopy equivalence of the underlying spaces alone need not carry an arbitrary collection of marked circles to standard puncture boundaries. The source's sector organization, pair maps and gluing argument are therefore essential.

The comparison also explains why the full cubical extension complex and the polygonal surface can have different topology. The dual surface chooses certain squares from higher-dimensional cubes. When a position has at least three contacts, the omitted two-cells can impose additional fundamental-group relations. A cube of all (3^\nu) specializations and generizations is not itself a two-dimensional surface neighborhood. This distinction already appears in the archival notes and in Hua's limitations.

### The straight six-line control has a narrower force

For the second arrangement, independent exact cross products give fifteen dual lines with 49 vertices: 42 double, one triple and six quintuple. There are 117 dual edges and 69 chambers. The triple dual point corresponds to the old contact pairs (12,34,56). In the fixed straight realization, moving the new line cannot resolve only one of these three simultaneous incidences while leaving the other two fixed. This distinguishes the fixed-realization parameter space from the combinatorial extension space. It does not by itself prove intrinsic nonstretchability of the resulting oriented matroid.

Dobbins's realization-space contractibility theorem is about the entire weighted-pseudosphere realization space of a fixed oriented matroid, modulo the specified orthogonal action. It is not automatically a theorem about a pointwise fiber of the deletion map over a fixed embedded old arrangement. The source's restriction on this use is appropriate.

### The historical monodromy assertion remains a gate

The Hua register entry `154-dihedral-monodromy-half-turn` and Hua's Section 61 distinguish monodromy with supersingular crossings allowed from the cut version. The source contains assertions of full dihedral image but also changes transport convention, retracts an order-four assertion, and records doubts about descent around the two-cells. The finite affine calculation alone cannot settle these issues. No unconditional full-dihedral monodromy theorem is certified here.

## Computation and independence record

The original program in this audit directory was written independently of `fork2_relpos_check.py`. It uses exact integer determinants and rank-two row constraints, with full signed-basis-exchange verification of every accepted extension for the alternating arrangements on three through six labels and the second six-line arrangement. It independently checks the local alternating identities, all perfect matchings through fourteen labels, the six-line signed-word obstruction, the seven-line contact example, and the straight dual arrangement.

| Old arrangement | Independently computed contact coefficients (c_0,c_1,\ldots) | Surface ((f_0,f_1,f_2)), from the audited formula | (\chi) |
|---|---|---|---:|
| Alternating, 3 labels | (4,6) | (12,24,10) | (-2) |
| Alternating, 4 labels | (12,18,3) | (36,72,33) | (-3) |
| Alternating, 5 labels | (31,50,15) | (100,200,96) | (-4) |
| Alternating, 6 labels | (74,132,57,4) | (288,576,267) | (-21) |
| Second 6-label arrangement | (80,150,75,10) | (360,720,315) | (-45) |

For seven through ten alternating labels, every extension was enumerated by the independent rank-two constraints and compared with R4 in exact rational arithmetic; full basis-exchange checking was not repeated for each of those larger lists. Every perfect matching on 4, 6, 8, 10, 12 and 14 labels was tested (3, 15, 105, 945, 10,395 and 135,135 cases); the accepted counts are 3, 4, 5, 6, 7 and 8. The accepted reconstructed signatures were also subjected to full basis-exchange checks.

After the original code was written, the complete 477-line supplied checker was read and freshly run. It reports success on ten arrangements, including a triple point, a near-pencil, two triple points and a complete quadrilateral. Its endpoint gluing is connected and nonorientable with four-corner links in all those fixtures. That is a fresh reproduction of another author's implementation, not a second independent endpoint-gluing program. Its source attribution is Claude Opus 5.5, 30 November 2026; it is not reassigned to this agent.

## Exact correction to make when a manuscript is authorized

The bibliography's Backman–Santos–Yuen item cites the 2026 journal article and then identifies arXiv:1904.03562v3 as the source for Lemma 2.4. The journal lemma exists, on **published p. 978**. In the 2023 arXiv v3, item 2.4 is a definition, not that lemma. Replace the source-version phrase by the published-PDF locator. This is a reference-version error, not a failure of the localization theorem. The journal PDF was opened and hashed in this audit.

## Scope boundaries

No original scan image was visually inspected in this audit; the central manuscript statements were checked against the supplied TeX transcriptions and the complete relevant reading notes. No new reading of all of Hatcher, Putman, Liu, the full oriented-matroid book, or Las Vergnas's original six-page article is claimed. Their use is either standard background or explicitly mediated by an opened primary statement. The separate source manifest records the precise sections actually read.

The paper cannot claim to classify principal positions, solve the full weighted realization problem, prove all dihedral monodromy assertions, identify the construction with a general moduli stack, or turn the finite cell poset into a general exit-path theorem. These are distinct remaining questions.
