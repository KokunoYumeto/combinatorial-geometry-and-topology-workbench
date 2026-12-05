# Cartographic morphisms: new root derivation

Produced by GPT-6 Astra (OpenAI), ChatGPT Pro mode, reasoning effort not separately exposed by the runtime, 2 December 2026. No human check. This is a working proof, not an accepted paper. The root has read the earlier recognition proof and the transcription of cote 76, scans 36–43, so this is not a statement-only reconstruction of the earlier recognition theorem. The new morphism arguments below were derived before reading a candidate proof or a published treatment of this exact correction. Independent checking and literature comparison remain necessary.

## 1. The source category needs a correction even before fullness

The recorded definition on cote 76, scan 37, asks that a map of admissibly filtered spaces be continuous with finite point fibres, pull each filtration level back to the corresponding level, and be a covering on each open stratum. It does not impose local injectivity across a codimension-one stratum. Hence its maps need not preserve the top flag involution. This is a stronger defect than the object-realization defect in the earlier manuscript.

Let the source be a circle subdivided into six edges, with vertices numbered cyclically 0,…,5. Let the target be a circle subdivided into three edges, with vertices 0,1,2. Map the source vertices successively to

    0, 1, 2, 0, 2, 1, 0.

Map every closed source edge homeomorphically to the indicated closed target edge. This defines a continuous surjective finite map. The inverse image of the target vertex set is exactly the source vertex set. Every target open edge has two source open edges over it, each mapped homeomorphically; the vertex map is a covering of finite discrete sets. Thus every condition on scan 37 is satisfied, even with surjectivity on every stratum. At source vertices 0 and 3, however, the two incident source edges map to the same target edge incidence. Changing that source incidence and then mapping differs from mapping and changing the target incidence. The induced flag map does not commute with the top involution σ₁. The map has degree zero, so it cannot be isotopic, even by arbitrary maps, to a covering of circles.

The conclusion is precise: for the morphisms written on scan 37, the proposed functor to Gₙ-sets on scans 37–39 is not defined on all morphisms. The counterexample does not contest the construction on objects or the internal involutions of an individual normalized cell. It also does not depend on whether an empty covering is allowed.

## 2. Equivariance alone still permits forbidden maps

For p≥3 let Xₚ be the sphere obtained by gluing two closed p-gons along their boundary circles, matching all p vertices and edges. These are regular finite cell decompositions and hence admissible. Its flags can be written

    Fₚ = {(i,ε,f): i∈Z/p, ε∈{0,1}, f∈{0,1}}.

Here i is the edge, ε chooses its initial or terminal vertex, and f chooses the incident face. The flag changes are

    σ₀(i,ε,f) = (i,1−ε,f),
    σ₁(i,0,f) = (i−1,1,f),
    σ₁(i,1,f) = (i+1,0,f),
    σ₂(i,ε,f) = (i,ε,1−f).

They are fixed-point-free involutions; σ₀ and σ₂ commute. The full action is transitive. If q divides p, the reduction map

    φ:Fₚ→F_q,  (i,ε,f)↦(i mod q,ε,f)

is G₂-equivariant. If d=p/q>1 it cannot be induced by an admissible map Xₚ→X_q. Indeed, each source open face must map as a connected covering to the indicated target open face. Since an open disk is simply connected, that map is a homeomorphism. The finite-sheet extension lemma in the earlier recognition proof then makes the map of normalized closed disks a homeomorphism. Its induced boundary map has degree ±1. The flag map φ instead specifies degree d on that boundary, a contradiction. Equivalently, the flags of one normalized source face number 2p and map d-to-one to the 2q flags of the target face; a homeomorphism of normalized cells cannot do this.

Thus restricting to maps which preserve the top flag involution is necessary but does not restore fullness into all equivariant maps. This example uses two valid objects of the essential image. It is not the known two-dart example that fails the object criterion.

## 3. The correct maps of cascades

For an admissibly filtered finite space X, write Eᵢ(X) for its incidence-sensitive flags ending in an i-cell. For i≥1 this is a finite Gᵢ₋₁-set, obtained as the disjoint union of the flag sets of the normalized boundary spheres of its i-cells. The group orbits are exactly those individual normalized i-cells. Let E₀(X) be its vertices. Forgetting the last cell gives transition maps Eᵢ→Eᵢ₋₁, equivariant for the operators that occur on both sides. A map of cascades is a compatible family ψᵢ commuting with all the operators on Eᵢ. Require the additional condition:

    For every i≥1, ψᵢ restricts on each Gᵢ₋₁-orbit to a bijection onto its image orbit.

Call this the cell-residue condition. On E₀ it imposes no extra restriction.

Candidate theorem: the functor from finite admissibly filtered spaces, with the maps on scan 37 modulo isotopy through such maps, to their flag cascades is fully faithful after restricting the target morphisms by this cell-residue condition. Its image on objects is obtained by the same recursive normalized-sphere and attachment-compatibility conditions as the multicone construction; no ambient-manifold condition is imposed for general filtered spaces.

Here an isotopy of maps means a continuous family of admissible maps, with source and target fixed. The following stronger uniqueness assertion is sufficient: if f and g induce the same cascade map, then f=g∘h where h is a filtration-preserving self-homeomorphism of X inducing the identity on every incidence flag, and h is isotopic to the identity through such self-homeomorphisms.

### Necessity

Each open source i-cell maps to one target open i-cell, because connected components of the i-stratum are exactly its open cells. The restriction is a connected covering of an open ball, hence a homeomorphism. The finite-sheet extension lemma applies to the source characteristic map followed by f and the target characteristic map. It extends the interior homeomorphism uniquely to a homeomorphism of normalized closed balls. This extension preserves inverse-image filtrations. Restrict it to normalized boundary cells and repeat in lower dimension. Its action on boundary flags is therefore equivariant and bijective, and the uniquely determined lifts agree on each incidence. These are precisely the cascade and cell-residue conditions.

### Existence

Use the compatible conical coordinates supplied by the recognition proof, separately for source and target. At level zero take ψ₀. Suppose a map has been constructed on the (i−1)-skeleton. For each normalized source i-cell, ψᵢ is an equivariant bijection of its complete boundary flag set onto that of one target i-cell. The coordinate quotient therefore gives a homeomorphism of the normalized boundary spheres. Its restrictions on each boundary cell agree with the previously constructed skeleton map after the attaching maps, by compatibility of ψᵢ with the entire cascade. Cone this boundary homeomorphism radially to obtain a homeomorphism of the normalized i-balls, and glue these maps along their boundaries. Repeat to dimension n. The finite quotient construction proves continuity. The map is finite because each of finitely many normalized source cells maps homeomorphically to a target normalized cell and characteristic maps are finite. The inverse-image filtration is exact, and each open target cell has a finite disjoint union of homeomorphic sheets over it. Hence the resulting map is admissible and has the prescribed cascade map.

### Uniqueness up to isotopy

Let f and g have the same cascade map. On each normalized source i-cell, both normalized maps have the same target normalized cell and are homeomorphisms. Define h on that normalized source cell as the inverse normalized g-map composed with the normalized f-map. On a boundary cell the two maps use the same target incidence because the cascade map, including its flags, is the same. Their restrictions therefore agree with the h already defined on the corresponding lower source cell. By induction the cellwise maps glue to a filtration-preserving homeomorphism h of X, and f=g∘h.

The map h preserves every cell and every incidence flag. Such a homeomorphism is isotopic to the identity. Start at the vertices, which it fixes. Inductively an isotopy already constructed on the lower skeleton lifts to every normalized boundary sphere: it preserves each incidence, and on each normalized boundary cell it is the conjugate of the corresponding normalized lower-cell isotopy. The cellwise definitions agree on all overlaps by induction. Extend this boundary isotopy over each ball by radial coning. After that extension, the remaining homeomorphism of each i-ball is the identity on its boundary and is isotopic to the identity relative to that boundary by the Alexander trick. Carry the skeleton isotopy to higher cells by the same radial extension, dimension by dimension. There are finitely many cells, so all gluings and concatenations are continuous. This gives a filtration-preserving ambient isotopy from h to the identity. Composing with g gives the required isotopy of admissible maps from f to g.

Conversely, an isotopy through admissible maps cannot change any discrete cell or incidence assignment: each is locally constant in the parameter by the normalized lift description, or by restricting to an interior flag point in compatible local cell charts. This last assertion needs to be written carefully in the paper. For uniqueness of the constructed classes, it suffices to show directly that a stratum-preserving isotopy sends each open cell to one fixed target cell, and recursively preserves the finite boundary-sheet incidence. The normalized homotopy lifts continuously by the parametric version of the finite-sheet lemma, proved by the same connected-cluster argument on product neighborhoods. The interior product map (x,t)↦(hₜ(x),t) is a homeomorphism; this follows from invariance of domain after extending the family constantly beyond the endpoints of the parameter interval. These observations prove the needed constancy.

## 4. Corrected cartographic equivalence on manifolds

For filtered n-manifolds retain only those admissible maps that are local homeomorphisms on X∖Xₙ₋₂; set X₋₁=∅ when n=1. In compatible chamber coordinates this is equivalent to preserving the two top incidences at every codimension-one flag, hence to commuting with σₙ. All lower flag changes already commute by the normalized-cell homeomorphisms. The source restriction therefore gives a functor to Gₙ-sets.

Candidate theorem: this isotopy category is equivalent to the category whose objects are finite cartographic sets satisfying the exact sphere, residue-compatibility and ambient-manifold conditions (S), (R), (M), and whose morphisms are Gₙ-equivariant maps which restrict to bijections on every orbit of ⟨σ₀,…,σₙ₋₁⟩. The latter is the normalized-top-cell condition. The quasi-inverse is the multicone construction, with each morphism coned from its boundary map. In particular every admitted morphism class has a canonical coordinate representative, and its isotopy class is determined by the finite permutation map.

The top-cell condition forces the lower cell-residue conditions. To see this, let O be a lower i-cell orbit in Fᵢ. Choose a full flag above it and let P be its normalized top-cell orbit. Quotient P by σᵢ₊₁,…,σₙ₋₁. By object condition (R), the relevant lower orbit U in this quotient maps bijectively to O. A bijection P→P′ induced by the proposed morphism gives an equivariant bijection of the quotients and sends U bijectively onto U′. Condition (R) for the target identifies U′ with the target lower-cell orbit. The induced map O→O′ is consequently a bijection. The cascade theorem now proves existence and uniqueness. Equivariance with σₙ makes the coordinate representative a local homeomorphism across codimension-one faces. Thus both directions meet the exact restricted category.

The equivalence is a correction, not the unrestricted assertion on scan 39. The unrestricted cascade assertion on scans 39–40 likewise needs the cell-residue condition. No adjunction into all finite cascades or all cartographic sets is claimed.

## 5. Checks and credit gates still to perform

Write and replay a definition-based finite program for the circle fold and the doubled polygons, with identity maps as positive controls and false unrestricted-functor/fullness assertions as negative controls. Check the nearest literature on map coverings, generalized-map homomorphisms, and Voevodsky's chamber realization before asserting any novelty. Review all cote-76 mathematical notes and the precise doubts/change logs for scans 36–43. A fresh worker must attempt independent proofs from a statement-only packet. The old recognition/algorithm theorem also requires a fresh statement-only proof; its mathematical ingredients are classical and must retain that credit.

The dimension-four manifold criterion must cite its prior complete scope accurately: a contemporary exposition attributes the general result to Edwards and Freedman. A short proof using three-dimensional Poincaré may be useful for the low-dimensional algorithm, but is not a new manifold characterization.
