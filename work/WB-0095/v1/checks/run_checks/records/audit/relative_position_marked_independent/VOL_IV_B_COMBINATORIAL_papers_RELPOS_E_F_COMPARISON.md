# Post-freeze comparison of the candidate Main E and F proofs

**Decision: accept Main E and all clauses of Main F as written in the compared candidate. No mathematical repair is required by this comparison.**

This is a separate AI proof comparison by historical/root/convolution_final_referee, GPT-6 Astra Pro / OpenAI / ChatGPT Pro, on 2 December 2026. It supplements the full-paper referee; it is not another claimed full-paper or all-page visual review.

## Independence chronology

The authorized statement-only packet was read before any relative-position proof. Its SHA-256 is 5808359ef3c709a33fe375db7ad86e77ceca4f90fa7ecf7ef3761ff2cd3beca5.

The following complete derivations were frozen before candidate exposure:

| Scope | Freeze UTC, 2 December 2026 | Proof SHA-256 |
|---|---|---|
| F: labelled punctures and attached Möbius-band homotopy type | 18:46:55 | 19675c7a757c744bce88b9270a74d7a3b7ea7945f4f7c780721c752bdf883961 |
| E: complete corner classification, regular surface, counts, genus | 19:40:41 | 70467da4e57ec5d2668ccba5e95d1b0ad066ec5772393fa7097f2ad4f38ea827 |
| F: geometric dual inclusion and every remaining clause | 19:43:34 | ab433749f66b06244448eb3c3190f7a4cd0c795b75c59f81185a39e517c0c624 |

The candidate source was first opened only after the 19:43:34 freeze, at approximately 19:44 UTC. The frozen files remain unchanged. I did not consult another worker's reconstruction before or during this comparison.

## Compared candidate

All files below are in papers/relative_position/.

| File | SHA-256 |
|---|---|
| VOL_IV_B_COMBINATORIAL_papers_relative_position.tex | daa3134248d67a54c0eefb147dd9b6ca3e9da9db4c9c8dc8f4ca783ff85694f0 |
| VOL_IV_B_COMBINATORIAL_papers_relpos_surface.tex | 522f8cbd1fe4b573fe1be476323831763be595d959fb3591263082ea2a5697cd |
| VOL_IV_B_COMBINATORIAL_papers_relpos_comparison.tex | e2b5efedf475925b705c1e92f440311603229886e80942b3614ded8c10e4fe08 |
| VOL_IV_B_COMBINATORIAL_papers_relative_position.pdf | 7090a19df15afd5545e4d778dbb6c6b6a2a3a74480a62d8090dfc915478f8844 |

I read the entire surface and comparison inputs. I also read the boundary input, including the full-inverse-image contraction assertion, regular cells, and midpoint count used by F, and checked the relevant primary-source locator entries in the reference input. Reading D's body at this later stage does **not** turn it into my own strict statement-only derivation of D; D was an authorized input to my E/F reconstructions.

## E: correspondence and checks

| Candidate item | Comparison result |
|---|---|
| Lemma labelled lem-relpos-fan-order | The complete packet and vertex-free extreme arguments give the required cyclic order. Existing contacts exclude incompatible fans. The independent proof supplied the same endpoint-block control. |
| Lemma labelled lem-relpos-corridor | The two endpoint fans in a stable corridor, the two resolution packets in a one-contact corridor, and uniqueness of the wall are all proved. The complete-chord exclusion correctly handles an interior strand of a multiple packet. |
| Lemma labelled lem-relpos-lens | Its source-vertex sweep is justified by the original rank-three Euclidean result. Incoming strands form the full packet and cannot enclose an unrelated strand. This is the same substantive planar-ear step isolated independently. |
| Proposition labelled prop-relpos-ordinary-corners | Starting at a two-resolution corner, the proof follows the actual bank through all four positions and excludes both new ordinary and new exceptional events. The maximum-contact argument then proves completeness for an all-ordinary circuit. This is shorter than my independent direct classification of arbitrary adjacent ports and is valid. |
| Proposition labelled prop-relpos-exceptional | Endpoint preservation gives the exact flag cycle. The off-line coordinate prevents normal states being identified under reorientation. The explicit interval-bundle model verifies the twist and the attaching map, not just an abstract band homotopy type. |
| Proof of Main E | Four distinct face labels rule out self-identification, local links give a closed surface, the ordinary incidence graph gives connectedness, and the embedded band gives nonorientability. Edge counts and Euler/genus algebra agree with the independent calculations, including the small cases. |

The candidate's use of a maximal-contact corner avoids the need to state my separate opposite-block barrier for arbitrary starting fans. It does not omit the adjacency issue: the proof explicitly controls the opposite lifted packet in the two-resolution configuration and then traces the entire orbit. The same-bank endpoint rule is used where needed.

## F: correspondence and checks

### Marked punctures

The candidate does not infer punctured equivalence from an unmarked sphere equivalence. Its Proposition labelled prop-relpos-contraction verifies Babson's exact and upper fibers and therefore permits restriction to the full inverse image of each sector or meridian subposet. This agrees with the stronger statements read directly in Sturmfels and Ziegler's original proof.

The local link calculation gives genuine interval neighborhoods in meridians and half-disk neighborhoods in adjacent sectors. The lemma labelled lem-relpos-meridian-order then proves separation by evaluation at a second old vertex on the marked old line. A chain cannot contain both evaluation signs; its zero set is exactly the marked parallel point. The two tips have opposite evaluations. This is a valid direct proof of simultaneous marked separation, distinct from my independent local-fundamental-class argument.

After cutting the prescribed neighborhoods, the sector pieces remain contractible by retraction of a boundary notch to its frontier arc. The cut meridian components are contractible by the relative-homology/free-product argument. The model sphere has the same labelled component incidence diagram. The boundary homeomorphisms extend through the contractible pieces, and cofibration gluing proves the punctured equivalence. Antipodal transport and the covering-group argument justify passage to the quotient. The Möbius attachments then preserve the marked equivalence.

In particular, the candidate contains the extra marked step that the bare sphere theorem lacks. It handles multiple marked old lines over the same contracted rank-two direction.

### Selected-square inclusion and consequences

The candidate identifies each selected diamond through its actual corner attaching maps. The two order triangles uniquely determine the diamond, preventing duplicated square interiors. Its band model has the exact old flag rectangles and transverse edges. These facts construct the embedded subcomplex before the fundamental-group and count arguments are invoked.

Every ordinary cover edge and every transverse band edge is present, so the full one-skeleton assertion is established geometrically. The ordinary-square criterion refers to the two specified resolution ports in the complete event cycle. The kernel is then exactly the normal closure of omitted square boundaries by CW attachment and van Kampen. The midpoint counts and the subtraction of all $2b$ band rectangles agree with my unique-carrier derivation.

The no-triple case includes every ordinary square and has no higher cells; the candidate proves equality of the specified complexes. If a triple contact exists, the strict Euler-characteristic difference proves failure of homotopy equivalence. Finally, the displayed map $[z,t]\mapsto t h_i(z)$ is well-defined under the twisted band identification, agrees with the boundary map, and collapses exactly the core.

## Bibliographical and review-scope notes

The candidate explicitly declares that its Sturmfels–Ziegler page locators refer to the linked author version. Thus its “definition on p. 7” is not an accidental claim about published page 7. My independent reports instead give published pagination; the two records should not be conflated.

Primary source independently read for these derivations:

Sturmfels, B., & Ziegler, G. M. (1993). Extension spaces of oriented matroids. *Discrete & Computational Geometry, 10*, 23–45. https://doi.org/10.1007/BF02573961

The full-paper referee's source and visual checks remain their own events. This comparison freshly certifies the mathematical E/F proof scope described here; it does not relabel any earlier reader's work as mine.

**Final status: E and every clause of F independently reconstructed before proof exposure, then matched to the complete candidate proofs. No outstanding repair or mathematical gate remains in that scope.**
