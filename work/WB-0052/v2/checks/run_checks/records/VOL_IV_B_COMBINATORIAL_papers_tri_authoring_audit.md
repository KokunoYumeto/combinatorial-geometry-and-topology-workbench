# Authoring and auxiliary-result audit

Prepared 2 December 2026 by GPT-6 Astra Pro; separate reasoning-effort setting not exposed. This continues, without modifying, the frozen mathematical preparation in `../../audit/triangulations/`. No human checking is claimed.

## Main mathematical state

All four family statements in the frozen statement sheet have been proved in the manuscript. Root's independent reconstruction was completed before root opened the preparation proof; its memo SHA-256 is `3fe79533e049980164c85bfd86d29d546cb63b5a5886ea7189c8b4c7ec842564`. The author read that memo only after freezing the initial independent proof. The two arguments agree on the integral affine quotient, translation-lattice index dividing 96, the determinant test for the links, and the explicit exchange map. The final manuscript uses those arguments in full, rather than referring to either audit as a proof.

The principal arithmetic mechanism is exact: Γ(12) lies in Γ′ with index96; Γ′ maps onto Z² by the integral affine representation; the image of Γ(12) has index dividing 96; reduction modulo m coprime to 6 gives the full translation group. The kernel is Γ(12)∩Γ′(m), with Γ′(m) the Babei–Fiori–Franc isogeny subgroup. The noncongruence deduction uses Hsu's statement of Wohlfahrt's theorem, and does not rely on an order heuristic or an asserted unfamiliar congruence classification.

## Every earlier A.2 result and its disposition

| Earlier formal claim | Current location/status | Mathematical and historical assessment |
|---|---|---|
| A2-noncongruence | Proposition `prop-tri-family-torus` | Full elementary proof retained as the valence-six boundary case. The genus-one affine factor is known; singleton homothety group does not meet the later nontriviality margin. |
| A2-nontrivial | Main Theorems A–D | Earlier m=5 construction becomes a specialization of the uniform coprime-modulus theorem, with exact kernel and cover tower. Full group and centralizer proofs are included. No minimality claim. |
| A2-pinned | Lemma `lem-tri-family-pinned-general` and Proposition `prop-tri-family-pinned` | General B∩N=T proof is already in Grothendieck's scan270. The stronger B∩U1=1 and triple-product injectivity require separate verification, which is given for this family and located historically at scans248–249(89). |
| A2-congruence-test | Proposition `prop-tri-family-congruence-test` | Hsu/Wohlfahrt level recognition plus a direct Cayley-representative argument; known criterion in the present notation, not a new algorithmic theorem. |
| A2-envelope | Theorem `thm-tri-family-envelope` | Independently reconstructed by induction on integral primitive vectors and primitive integral lifting modulo n. Exact ungauged relations use every basis pair with unit determinant. Scope Z and Z/n, n≥2 only. The source poses exactness on79/83; it does not prove it there. |
| A2-distance-conditional | Theorem `thm-tri-family-distance` | Reconstructed with explicit directed-edge transitivity, all graph triangles being faces, connected polygonal links and H1. Triangle/edge-in-old-star/displacement≤3 are equivalent. This does not imply polygonal links for the twisted graph or strictness. The distance-two exception is exactly octahedral antipodism. |
| A2-distance-counterexample | Proposition `prop-tri-family-distance-counterexample` | Entire finite marking independently recomputed from matrices, without reading the older A234 program. Full 24-orbit certificate is printed; it proves displacement 7 and hence triangle-free twist. The underlying Hurwitz-map class is classical. |

The source file `source/returns/RESEARCH_SA04/sections/A234.tex`, read at A.2 and A.4 in full, has SHA-256 `a6bdccaa314ec95b90df63ae55c47b297ad0c4131254058b866bfaef02daa7d8`. Its A2 nontrivial local input has SHA-256 `07f30aa335749feb77b1ddb4989ab0a0b01f495992f821da9cc5de0bf2350a4e`. A.3 belongs to the separate regular-figures paper. A.4 is a different all-dimensional cartographic essential-image theorem and has a separate pending disposition; it is not silently discarded or treated as an elementary-divisor calculation.

## Independent auxiliary calculation

The original program `code/VOL_IV_B_COMBINATORIAL_papers_triangulations_auxiliary_checks.py` was written from the displayed matrices before reading the old A234 computation. It uses exact integer residues, finite sets and breadth-first distances. It generated all 1092 elements of PSL2(F13), all 156 cosets, all 546 edges and 364 faces; checked the seven-cycle links, equality of all graph triangles with faces, the centralizing involution, its displacement 7, and all 24 certificate rows. It also checked the negative torus control m=3 (27 graph triangles against18 displayed faces) and the valid m=4 case (32 each).

Program SHA-256: `ca84182269e2187eb20fa2b84d9e3a20d8e5834fe4bb0243d46c5574a4997eeb`.

Output SHA-256: `53751c94c516abd94e4dfef5b60b7e9bf1a3f61500b8b42406b633f1cae10c1b`.

The uniform family proof does not depend on these bounded calculations. The finite genus 14 proof is fully specified in the text through its matrices, seven powers of z, explicit transvections proving generation, the double-coset membership rule, and the complete orbit-neighbour table.

## Distinct PSL2(F13) markings

The TRI marking is x=((0,1),(12,0)), y=((1,4),(9,11)), z=(xy)⁻¹, a=((1,2),(12,12)). Its displacement is7 and its spheres have sizes 1,7,21,49,49,21,7,1. The separate regular-figures marking changes y to((1,2),(5,11)) and a to((1,10),(5,12)); root independently reports displacement 5 and spheres 1,7,21,56,63,8 for that marking. These are different specified coset graphs and involutions. The TRI proof uses no numerical result from the second marking and makes no identification from equal group order, cardinalities or genus.

## New primary-source closure during authoring

The earlier exact-source manifest remains `../../audit/triangulations/VOL_IV_B_COMBINATORIAL_papers_external_sources.json`. Its primary article PDFs and arXiv source packets were reread at the cited claims. The Hsu presentation at p.1351 and the complete proof of Theorem 2.4 at p.1353 were additionally read; the presentation agrees with X²=(XU)³=1.

Hua's primary PDF, https://hexagonmath.org/pdf/2611.00125v3, has SHA-256 `91bca0c58d8622873bf6e208dcc95dd63612e20723d6e17ddf2a268cb98c4656`, 3610273bytes. Section 59, printed pp.295–306, was read completely, including the previously missing intermediate passage. It preserves the H1 condition, the old-star triangle requirement, and the octahedral exception. No Lean execution of Hua's development or this new family is claimed.

Bokowski, J., & Kevin H. (2025), *Polyhedral embeddings of triangular regular maps of genus g, 2≤g≤14, and neighborly spatial polyhedra*, Symmetry17(4),622, https://doi.org/10.3390/sym17040622, was opened at the publisher's HTML. Read scope: metadata, abstract, Table 1, Sections 5.15–5.19. The downloaded primary HTML at https://www.mdpi.com/2073-8994/17/4/622 has 2692040 bytes and SHA-256 `0b956d2d41942dcb0b455cf0061692a9aef8469cd03b13070edebac39b58f480`. It explicitly distinguishes the three Hurwitz maps R14.1, R14.2, R14.3 of genus 14, with Petrie lengths 12,26,14. The paper cites it for the known triplet and does not claim that equal counts alone identify our marking with a catalogue entry. Only the original record and hash, not the HTML, is included in the output.

The Singerman–Strudwick publisher record was reopened to verify author names and publication details. It gives David Singerman and James Strudwick, volume 89(1),39–52, issue year 2020, with online publication 21 October 2019. The bibliography uses the printed issue year 2020. The source's determinant±1 and Gamma1-normality errors are stated precisely and do not enter any proof here.

The Babei–Fiori–Franc mathematical comparison is to the opened arXiv author source 2206.12442v2, especially Sections 3.1 and 3.2.2, not an unexamined publisher proof. The final journal metadata are Mathematika 69(4),1104–1144(2023), DOI 10.1112/mtk.12218. The distinction between their Γ′(m) and principal Γ(m) is explicit in the main definitions and theorem.

## Layout and review boundary

The initial integrated document has 21 pages. Compiler checks give no warnings, undefined references or overfull boxes. Every page was visually inspected in a contact-sheet pass; the first table placement left row 24 alone on the next page, which was corrected by keeping the entire table together. Pages 19–21 were then inspected individually at readable resolution. The final author-year bibliography is explicit APA-style text, with an editable `.bib` metadata companion.

The author has reread the entire mathematical argument at proof level; the remaining independent whole-paper referee and the root expert/newcomer/page passes are not yet claimed. The historical notes worker has read all 52 cote 79/85 note packets; its frozen full handoff remains the gate for final historical closure. All communicated source corrections have already been incorporated.
