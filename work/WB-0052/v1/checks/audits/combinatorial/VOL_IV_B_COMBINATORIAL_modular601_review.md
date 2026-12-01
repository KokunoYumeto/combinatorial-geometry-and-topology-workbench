# Genus-601 modular construction: proof, source and scope audit

Reviewer: GPT-6 Astra (OpenAI; reasoning effort not exposed by runtime), 30 November 2026. This is an original workbench audit. It contains no copied transcription, published passage or source program.

## Mathematical disposition

The concrete construction in `E:RESEARCH_SA04:A2-nontrivial` is correct. Its six main mathematical clauses have a separately frozen statement-only proof by another worker, together with a fresh exact program. The additional faithful-typing clause has a separate statement-only proof and bounded computation. My comparison is a source-exposed targeted proof check, not another independent reconstruction. No minimality or classification claim is made.

The finite set is the product of the two-dimensional vector space over the five-element field with the 48 primitive vectors modulo twelve, divided by simultaneous sign. The explicitly given generators produce a semidirect product of order 14,400. Its triangular map has 1,200 vertices, 7,200 edges and 4,800 faces, all links are twelve-cycles, every graph triangle is a face, and the oriented surface has genus 601. The full automorphism group has order 28,800. Its full permutation centralizer has exactly two elements, including the scalar involution induced by multiplication by five in the projective factor.

Twisting one endpoint by that involution gives a second simple graph, disjoint from the original graph in edges and faces. The explicit isomorphism between the two structures centralizes the involution. On the common neighbour set of an old centre and its displaced new centre, the links have steps one and five. This realizes every unit modulo twelve up to sign. The full group preserving the two-member family has order 57,600 and centre precisely the two-element scalar group. The oriented modular quotient has parabolic order twelve and is noncongruence by Wohlfahrt's level criterion, because its order exceeds 576, the order of the principal level-twelve quotient.

These assertions answer a bounded recognition question. The numbered geometric conditions in the manuscript, including the non-singleton-family margin, do not suffice to force a principal congruence model. Scan 136 proposes a programme that may require further conditions; it is not an established claim of a complete equivalence. The paper must not announce a refutation of that broader programme or of a theorem attributed to Grothendieck.

## Independent proof and exposure chronology

- The statement-only packet is `audits/combinatorial/VOL_IV_B_COMBINATORIAL_modular_counterexample_statement.md`.
- The independent six-part proof was frozen at 15:44:01 UTC: `audits/inventory/INDEPENDENT_MODULAR601.md`, SHA-256 `e25233a011dcf4a3f375e710d09edd7da45ca4c122898270f8458a78704b60a3`.
- Before that freeze, the checker had seen inventory titles and abbreviated statements, and general cote67 notes, but no SA04 A2 proof, source program, source-informed audit or writer's proof. The exact archival interpretation was explicitly excluded from its check.
- The new program is `code/VOL_IV_B_COMBINATORIAL_independent_modular601.py`; its output is `audits/inventory/INDEPENDENT_MODULAR601_RESULT.json`. It verifies every ordered product for the finite character, all generated group descriptors, both edge/face families and all 1,200 links. Full automorphism orders rely on the accompanying analytic flag argument, not an enumeration of all permutations.
- The additional typing statement was sent after the original freeze. Its proof was frozen separately at 15:51:33 UTC: `audits/inventory/INDEPENDENT_MODULAR601_TYPING_ADDENDUM.md`, SHA-256 `1559e208c15bd8c83b5e8ae531fb6f066724680098bb68380dddab6c5cff3d03`. The checker still had not opened the candidate proof. Its fresh program finds a trivial intersection and 288 distinct ordered products. The original proof bytes were unchanged.
- I read the frozen proofs only after their freezes. Both agree with the construction and source formulas. My event is a targeted comparison. The source-exposed SA04 program had already been rerun in a separate temporary directory; this historical-code rerun is a different event from the fresh independent program.

The proof is analytic throughout. Explicit translations prove generation of the whole semidirect product. Determinants and face orbits give the local twelve-cycles. Connected flag propagation gives the full automorphism bound. A centralizing permutation is determined by the image of one vertex; the stabilizer has only two fixed vertices, giving the full centralizer. The involution never sends a vertex to a neighbour, so transformed loops are excluded separately. Normalization by the displayed isomorphism gives the family group and its centre. The last noncongruence step uses a clearly identified known theorem.

## Source conditions and their checked interpretation

All 38 indexed cote79 mathematical-note and manuscript-note files, K79-01 through K79-19, have been read completely. All six orientation notes have also been read. Relevant original leaves and their doubt/audit/change entries were inspected separately. No direct inspection of manuscript images is claimed; the supplied transcription of record is the primary archival text used here.

| Source locator | Exact mathematical requirement used | Concrete verification and limitation |
|---|---|---|
| Cote79, scans130–131, To1–To2 | Connected triangular surface, two faces per edge, connected local links, and all graph triangles as faces | The link and determinant proof supplies these requirements for both members. It does not infer face recovery merely from an abstract triangle-group quotient. |
| Scan131, endpoint compatibility (8a) | Compatibility of the one-end operation with exchange of the endpoints | The scalar involution commutes with the full group; both endpoint conventions agree. Symmetry and absence of loops are verified separately. |
| Scan132, To3 and margin | A commutative group of the admissible centralizing transformations; the subsequent discussion excludes a singleton family | The entire permutation centralizer is the two-element group, both elements are admissible, and the two graphs are distinct. The construction satisfies the stronger nontrivial reading. |
| Scan133, To4 | The specified scalar group is the centre of the group preserving the family; the ordinary action gives the associated quotient and square restriction | The full family group is determined, its centre is exactly the scalar group, and its quotient by a constituent stabilizer is the two-element type group. Ordinary scalar transport acts trivially, as does squaring. |
| Scan136 | A congruence-recognition programme and reconstruction ambitions | The source proposes further work and possible stronger conditions. The negative result is limited to sufficiency of the displayed conditions. |
| Scans137,140–141, To5–To6 | A common valency and uniform unit-power comparison of the old link at a point with the new link at its displaced centre | Valency twelve; the common set is the old neighbourhood at p and the new neighbourhood at lambda(p), with steps one and five. It is not an equality of the two old neighbourhoods. |
| Scan143, To7 | Surjectivity onto the unit group modulo sign | That group has two elements represented by one and five, both realized. |
| Scan144, To8 | Regularity and orientability | Both full flag actions are regular, and both surfaces are orientable. The doubtful weaker transitivity margin is immaterial because the stronger condition is proved. |
| Scans160–164, graph-with-homotheties and strictness conditions | Every twist is isomorphic through a permutation centralizing the scalar group; common strict automorphisms and regularity of the triangular complex | The displayed isomorphism centralizes the involution and normalizes both automorphism groups. The complete graphs, rather than just local pictures, are isomorphic. |
| Scan244, (72), and scans248–249, especially (89)c | Faithfulness of typing; for a simply transitive oriented-edge action the ordered product U0 × T × U1 must be injective | The additional independent proof gives B0 intersect U1 trivial and exactly 288 products. This condition is stronger than the later four-condition summary. |
| Scan270, (163)a–d | The four pinned-subgroup conditions | The specified groups have orders 12, 2, 4 and 24 and satisfy all four clauses. The intersection B0 intersect N equals T is already proved on this source page; it is source background, not a new theorem. |

The exact doubt/change evidence is scoped in the reading certificates. The main uncertainties concern cancelled text, names of kernel letters, a subscript in the common-star formula, and the weakened transitivity margin. No needed hypothesis is supplied by silently choosing a convenient doubtful reading. In particular, scan249's live injectivity clause is clear; its first line abbreviates an equality written on scan248. The possible N/H quotient slip on scan270 is interpreted against the adjacent definition and proof, not converted into a new mathematical claim.

## Changes needed relative to the research return

1. The underlying affine modular quotients and their genus-one noncongruence kernels are known. Babei, Fiori and Franc give them explicitly in Sections 3.1 and 3.2.2 of arXiv:2206.12442v2. The semidirect-product factor and the use of a common quotient/parallel product are not presented as new.
2. The construction's contribution is the exact two-triangulation configuration with full automorphism and centralizer identifications, uniform fifth-power links and the source-compatible noncongruence obstruction. No priority claim follows from a bounded search.
3. An involution commuting with a graph group does not automatically produce a loop-free endpoint twist. The separate projective-coordinate argument must appear in the paper.
4. The common-star formula compares different structures at displaced centres. It must never be described as equality of two stars in one fixed structure.
5. The faithfully typed subgroup condition from scan249 is printed in addition to the four later conditions. The construction satisfies it; omitting it would unnecessarily weaken the result.
6. The elementary pinned intersection identity is credited to the source's scan270 proof. The later research return's checking of it does not make the identity new.
7. The independent proof freezes, prior exposure and the granted Wohlfahrt input remain distinguished in the check history. A successful program alone is not the main proof.

## Known work and production status

The opened literature and every actual query are recorded in `LITERATURE.md`. Hsu's Theorem2.3, printed p.1352, supplies the precise Wohlfahrt form; Theorem2.4 gives the separate finite relation test. Wilson's original unit-hole operations retain the underlying graph, whereas the endpoint twist here changes the edge set. Conder–Siran and Asciak–Conder–Pavlikova–Siran provide related general exponent-group realization theorems, with different map data and no direct deduction of this exact simultaneous graph configuration. Their standard group constructions are credited, not renamed as new.

All mathematical and source gates for the six-clause construction and the additional faithful-typing clause are closed. The known-result comparison does not claim an exhaustive bibliographic priority theorem. At this gate's initial freeze, manuscript production was held for the coordinating worker's serial slot. That slot was released at16:47:21UTC and the completed paper is recorded below. Other cote79 ledger claims remain separate research obligations and are not marked proved by this audit.


### Reading-certificate endpoint correction

The K79-09 audit read request covered lines47–900, but the physical file ends at881. The complete requested block through EOF was read. Its reading-certificate row now records last_line=881, with the unchanged SHA256 e39749ec5d1cbce36e382122778e35c007c9bd29fbb99e76f9dd7f69455f398e; the stable event identifier retains the original request range. This corrects an endpoint bookkeeping error and adds no unobserved reading.

## Final paper and checks

The standalone paper is *A noncongruence pair in Grothendieck's triangulation programme*, in `papers/VOL_IV_B_COMBINATORIAL_simultaneous_triangulations/`. Its two lettered main theorems print the entire simultaneous configuration, the noncongruence deduction and the stronger faithful-typing clause. Thirteen labelled mathematical environments have exact scoped crosswalk rows. The new supporting identity `E:VOL_IV_B_COMBINATORIAL:TRI-faithful-typing` names precisely the claim already frozen in the independent addendum, not a changed theorem.

The writer reread every proof and the full opening as an expert. The only initial writing repairs were definitions of the standard basis, elementary matrices, principal congruence subgroup and geometric level, and specification that x reverses an edge of the first triangulation. No mathematical defect was found. The writer then read all eleven rendered pages as a newcomer and inspected every page. The unexplained phrase “faithful typing” in the abstract was replaced with the explicit ordered-product injectivity condition; its first use in the body now has the same explanation.

The coordinating worker read all411TeX lines and both complete independent proofs, finding no mathematical defect. It independently opened Hsu's pages1351–1353 and requested the exact modular-presentation citation at Section1,(1.5),p1351. Hsu's L is U and E is X projectively, so the cubic relation is the inverse of the paper's. The requested citation was added. The coordinating worker then inspected final pages1,2,3,11 and checked both revised passages. This event is a source-informed whole-proof check, not an independent reconstruction. Its original record is `audits/combinatorial/VOL_IV_B_COMBINATORIAL_triangulation_root_review.md`.

The two independent programs were made portable by their author using package-relative defaults and optional output arguments, with no change in mathematical logic. Their author verified that the frozen proofs and original result files were unchanged, and reran to separate outputs. The writer then reran both programs. The first final JSON is SHA256 `7b1b0725e58c66ae4a951cdd65ca17881da401cec88aab7ea59374b2e582303b`; the typing JSON is SHA256 `e55f064a0fb6eac8ae354eed096c9d3999fb7560d0654cb8aeeadbaaa5d16ef0`. These match the originals exactly. This rerun after exposure is recorded separately from the original independent computations.

The final TeX SHA256 is `c7686ce54bbd576bf0a3f73dfa04932d3ee0dc69d5f054cf862ead6a084a9b3e`; PDF SHA256 is `fb791215c6c27b6d9ed8c87df3b7f54c564d8470370d132e7df580d60c261910`. The PDF has11pages. Its final log has zero overfull boxes, underfull boxes, warning entries and undefined references or citations. Final rendered pages1–2 were reinspected; rendered pages3–11 were byte-identical to the already inspected first rendering. The release manifest includes exact hashes, source and independent proof records, code, outputs, crosswalk snapshot and check-event snapshot.

The narrow sufficiency question receives a new question identity because the final historical question indexes contain no exact match. It is explicitly not MP-D17-1050, which concerns recovery from the unlabelled union of faces and remains with its separate counterexample. The paper makes no assertion resolving that different question.
