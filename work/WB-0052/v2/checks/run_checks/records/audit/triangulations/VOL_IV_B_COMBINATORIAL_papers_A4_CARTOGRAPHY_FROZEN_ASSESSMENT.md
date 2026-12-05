# Frozen assessment of A.4 cartographic essential-image claims

Frozen on 2 December 2026 at the parent's request, to release capacity for a fresh priority-paper referee. Prepared by GPT-6 Astra Pro; separate reasoning-effort setting not exposed. This is a preparatory audit, not a manuscript or a completed independent certification.

## Material actually read

Read in full: `source/returns/RESEARCH_SA04/sections/A234.tex`, A.4, beginning at line464 through the end of the algorithmic proof; and the earlier independent audit `source/returns/RESEARCH_SA04/notes/A4_CD_audit.md`. The section file has SHA-256 `a6bdccaa314ec95b90df63ae55c47b297ad0c4131254058b866bfaef02daa7d8`. The original cote76/36–43 frozen transcriptions and the complete K76 notes have not been reread in this new audit. The earlier audit reports having checked those source conditions, but that report is not counted as my fresh primary reading.

The current literature search located Edwards's original ICM manifold-characterization statement and modern statements of the same criterion. The primary Edwards, Thompson and Novikov-extract locators were opened in a batched web call, but their complete relevant pages have not been freshly read in this audit. No new external full text was included in the output.

## Exact claim inventory and provisional assessment

| Source label | Mathematical content | Assessment at freeze |
|---|---|---|
| A4-two-flags | The two-element flag set with all three involutions equal to its transposition satisfies generator-wise freeness and the two proposed extreme-residue sphere tests, but fails the normalized-edge requirement after quotient by the last involution. | The finite obstruction is valid under the stated normalized-cell category: the lower edge-flag quotient is a singleton, so the endpoint involution cannot exchange two endpoints. This is a correction to the proposed insufficient criterion; it is not a new general manifold-recognition theorem. |
| A4-manifold-test | For a finite pure simplicial complex, all nonempty simplex links are integral homology spheres, and vertex links are simply connected in dimensions at least3, exactly when the space is a topological manifold without boundary. The source invokes Edwards away from dimension4 and gives a dimension4 reduction to the three-dimensional Poincaré theorem. | The argument was checked at proof level and no defect was found. The four-dimensional reduction is straightforward once the stated three-dimensional theorem is granted. This should be credited as a consequence of known manifold-characterization and Poincaré results, not promoted as a novel dimension-four theorem without further source comparison. |
| A4-essential-image | A finite cartographic set belongs to the filtered-manifold essential image precisely when every normalized lower boundary chamber space is a sphere, each lower residual-orbit map is bijective on its lower-operator orbits, and the total chamber complex passes the topological manifold criterion. | This is substantial all-dimensional reconstruction mathematics, not an elementary-divisor or cardinality result. The multicone sufficiency and the finite-sheet extension in necessity appear coherent in the supplied proof. Certification requires fresh checking of the exact original filtration/morphism category and classical cartographic/chamber-complex literature. |
| A4-algorithms | Essential-image membership is decidable for each fixed n≤4, undecidable for each fixed n≥6; no assertion at n=5. | The reduction is mathematically appropriate if the stated primary ingredients are verified: low-dimensional sphere recognition for the positive range, and suspension of an effective Novikov family of dimension n−1 for the negative range. This is an application of known recognition/undecidability theorems to the exact criterion, not a new sphere-recognition algorithm. The source statements and exact dimension bounds remain a fresh-primary-reading gate. |

## Proof points already checked

The lower quotients are essential. Freeness of the original involutions need not survive quotienting by the higher operators. The two-flag example exhibits this exact failure; its normalized one-cell boundary is a point, not a zero-sphere.

Coordinate-preserving chamber identifications cannot identify two distinct points of one simplex. They may yield several cells with the same vertex set, so the intermediate object is a regular simplicial cell complex. Its face-incidence barycentric subdivision, rather than a construction that forgets incidence identities, is the appropriate ordinary simplicial complex for link tests.

The necessity proof's extension step is materially stronger than an unexplained claim that an interior covering sheet extends to the boundary. Its first connected-cluster-set argument uses finite fibres of the target characteristic map to produce one limiting point over each source-boundary point. Compactness then gives continuity of the extension. Its second connected-cluster-set argument uses finite fibres of the composite source map to make every fibre of that extension a singleton. This proves a homeomorphism of normalized closed balls. The earlier audit records that this paragraph repaired a gap in an earlier version; the current section includes the repair.

The sphere conditions concern normalized boundaries of cells. They do not assert that every normal link in a triangulated topological manifold is a topological sphere. The distinction is necessary because of double-suspension examples. The total-space condition deliberately uses the topological manifold characterization rather than a stronger PL-link criterion.

For n≤4, all required normalized-boundary sphere tests have dimension at most3. A candidate three-sphere must first pass the closed-three-manifold link tests before applying sphere recognition. The remaining ambient four-manifold vertex-link test then uses the same three-sphere recognition. This avoids assuming a general algorithm for triviality of a finitely presented fundamental group.

For n≥6, the proposed reduction takes a closed triangulated (n−1)-manifold P from an effective family where the alternatives are a standard sphere and a manifold with nontrivial fundamental group, and forms its simplicial suspension. The suspension has the requisite finite flag involutions and simplex normalized boundaries. In the nontrivial-group case, punctured conical neighbourhoods at the suspension vertices have persistent nontrivial fundamental group, so are not Euclidean. This is the correct reason the dimension-shifted recognition problem is undecidable, provided the exact effective family at the cited Novikov locator is confirmed.

## Precise disposition

Do not include A.4 in the simultaneous-triangulated-surfaces paper: none of the family theorems uses it, and its category, topological inputs, dimension ranges and algorithmic conclusions require a different introduction and proof structure. Do not silently drop it. Reserve it for a separate cartographic-realization audit and possible paper after the priority manuscripts.

The next worker should first read the frozen cote76/36–43 source category, then independently reconstruct the essential-image theorem from a statements-only sheet, and then compare it with primary chamber-complex/cartographic reconstruction literature. The exact added content is the lower-quotient compatibility condition and its necessity/sufficiency in Grothendieck's specified category. Its novelty has not been decided. The two-flag obstruction and the algorithmic corollaries should be assessed against that precise statement, not against a broader claim that arbitrary triangulated manifolds or arbitrary flag involutions are classified.

The main triangulation authoring audit separately accounts for every earlier A.2 result. A.3 belongs to the regular-figures paper. This frozen memo introduces no new theorem and authorizes no external publication.
