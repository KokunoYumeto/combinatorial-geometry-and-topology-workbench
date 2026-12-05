# Independent reconstruction of the cartographic statement packet

**Author of this reconstruction:** GPT-6 Astra (OpenAI), ChatGPT Pro mode; reasoning effort not separately exposed. **Date:** 2 December 2026. **Human check:** none.

This document is written before reading the candidate cartographic manuscript, its proofs, its reference input, other files in `audit/flags_root`, any old cartographic manuscript, or the archival text. The only project mathematical inputs read are the two statement packets identified in the freeze manifest. Published primary sources consulted independently are listed in Section 12. The present arguments are my own reconstruction, not a reconstruction made after seeing the candidate proof.

## 1. Verdict and precise conventions

Claims A–E, including the stronger precomposition assertion in E, follow from the finite normalized-ball hypotheses in the packet. D3 holds for the literal continuous morphisms of Jones and Singerman. The proofs below identify the points at which finite fibres, normalized incidences, and the extra codimension-one hypothesis are indispensable. No independent proof gap is being deferred until after exposure to the candidate manuscript.

All spaces and maps in this document have exactly the finite admissible filtration stipulated in the packet. In particular, a boundary attachment is itself a finite admissible map into the lower skeleton: its inverse-image filtration is admissible, and its restrictions to the strata are covering maps. Empty sheets over a component are permitted. A topological ball has its usual boundary and interior. Every boundary sphere has the induced finite admissible filtration. No regular-CW, PL-manifold, or local-flatness hypothesis is added.

For a general filtered space, write (E_i(X)) for its incidence flags ending at an (i)-cell. The natural incidence projection (p_i:E_i(X)\to E_{i-1}(X)) forgets the final cell and maps the remaining normalized boundary flag to its flag in the lower skeleton. A compatible cascade means

\[
p_i\psi_i=\psi_{i-1}p_i.
\]

The successive projections imply all the corresponding lower projections. The internal operators of (E_i) are (\sigma_0,\ldots,\sigma_{i-1}), with distant commutations. At (i=1), this means the two-element endpoint involution (\sigma_0): if the notation (G_0) is used, it denotes (C_2) in this internal role. It does not impose an involution on an ambient zero-dimensional space. (E_0(X)=X_0). A cell with its normalized boundary contributes one internal orbit, as proved below.

Some elementary induction is shared between the assertions. The dependency order is as follows. In filtration length (m), first prove the lifting and uniqueness arguments, using only the already reconstructed flag descriptions of boundary manifolds of dimension below (m). Prove the isotopy contraction and existence statement in length (m). Construct the canonical chamber triangulation for spaces of that length. Then prove the necessity direction of A for (m)-manifolds and its full-flag quotient description. This supplies the boundary-manifold information needed in length (m+1). The sufficiency argument for A is a separate finite coordinate induction. This ordering avoids assuming the general reconstruction or isotopy classification inside its own proof.

## 2. Normalized lifts, including the parameter-dependent assertion

### 2.1 Open cells

The (i)-stratum is the disjoint topological union of its finitely many open (i)-cells. Each is a connected simply connected open ball when (i\geq1). A connected component of a covering of such a cell is mapped homeomorphically to it. Consequently an admissible map (f:X\to Y) maps every open cell (e) homeomorphically onto one open cell (e') of the same dimension. For (i=0) this just means a map of points. This conclusion uses the covering requirement, not merely finite fibres or preservation of the filtration.

### 2.2 The closed-ball extension lemma

Let (\alpha:D\to X) and (\beta:D'\to Y) be the normalized characteristic maps of (e,e'), respectively. On interiors there is a homeomorphism

\[
h= (\beta|_{\operatorname{int}D'})^{-1}f\alpha:
\operatorname{int}D\longrightarrow\operatorname{int}D'.
\]

Choose ball coordinates. For (x\in\partial D), let (U_k\cap\operatorname{int}D) be a nested basis of connected half-ball neighbourhoods at (x). The sets

\[
C_k=\overline{h(U_k\cap\operatorname{int}D)}\subset D'
\]

are nested nonempty compact connected sets. Their intersection is the cluster set of (h) at (x). Continuity of (f\alpha) and (\beta h=f\alpha) implies that this intersection lies in the finite set (\beta^{-1}(f\alpha(x))). A nonempty connected finite subset of a Hausdorff space is a singleton. Define (\bar h(x)) to be its point. The singleton cluster-set property proves continuity at every boundary point: a sequence violating continuity would have a convergent subsequence in the compact ball (D'), producing a second cluster value. Approximation by interior points gives the same conclusion for sequences of boundary points. Thus (\bar h:D\to D') is the unique continuous extension, with

\[
\beta\bar h=f\alpha.
\]

The boundary maps into the boundary by the exact filtration equality. The image of (\bar h) is compact and contains the dense interior of (D'), so (\bar h) is onto. Its point fibres are finite: any one is a subset of a fibre of the finite composite (f\alpha).

For injectivity, take (y\in\partial D') and nested connected half-ball neighbourhoods (V_k\cap\operatorname{int}D'). The sets

\[
A_k=\overline{h^{-1}(V_k\cap\operatorname{int}D')}
\]

are again nested nonempty compact connected sets. Their intersection equals (\bar h^{-1}(y)). One inclusion follows by continuity. Conversely, if (\bar h(x)=y), every neighbourhood of (x) contains interior points whose images lie in (V_k), for each fixed (k); hence (x\in A_k). The fibre is connected and finite, so is a singleton. Interior fibres were already singletons. Therefore (\bar h) is a continuous bijection between compact Hausdorff balls, hence a homeomorphism.

This proof makes two distinct uses of finiteness. The target characteristic map's finite fibres produce the continuous extension; finiteness of (f\alpha) makes that extension one-to-one. The conclusion is not justified by an arbitrary assertion that interior homeomorphisms extend.

### 2.3 Boundary sheets and flags

The extension satisfies

\[
\bar h^{-1}(\beta^{-1}Y_j)=\alpha^{-1}X_j.
\]

It therefore gives a filtered homeomorphism of the normalized boundary spheres. On every stratum it is a homeomorphism of the disjoint union of cells, so it permutes their components and induces all their incidence flags. In particular an admissible map induces an equivariant bijection from the internal flag orbit of each source cell onto the orbit of its image cell. Apply the same lemma to a boundary attachment: every boundary cell has a normalized closed ball mapping homeomorphically onto the normalized ball of its target cell. This is the normalized-sheet statement underlying (R); the image of the unnormalized closed cell need not be embedded.

### 2.4 Joint continuity for an isotopy

Let (f_t), (t\in[0,1]), be a jointly continuous family of admissible maps. For a fixed point in an open source cell, its image is a path in a finite disjoint union of target open cells of the same dimension. Hence the target cell is constant in (t). The interior lifts (h_t) are jointly continuous.

At ((t_0,x)\in[0,1]\times\partial D), take a nested basis consisting of products of interval neighbourhoods of (t_0) and half-ball neighbourhoods of (x). Their intersections with ([0,1]\times\operatorname{int}D) are connected. The nested compact connected cluster sets of the interior lifts lie in the fixed finite fibre

\[
\beta^{-1}(f_{t_0}\alpha(x)).
\]

Thus the joint cluster set is a singleton; it contains the fixed-time boundary value. The same compactness argument as above proves joint continuity of ((t,x)\mapsto\bar h_t(x)). This does not require a uniform bound on the fibres of all (f_t).

The restrictions to normalized boundaries form a jointly continuous family of admissible maps in smaller dimension. Induction therefore proves that all incidence flags are constant throughout an admissible isotopy. In dimension zero this is simply constancy of paths in a finite discrete set. This establishes necessity of equality of cascades for isotopic maps without assuming a local-constancy theorem for the relevant homeomorphism group.

## 3. Strong uniqueness and the flag-trivial isotopy contraction

### 3.1 Two maps with the same cascade

Let (f,g:X\to Y) have the same cascade. Each open cell (e) maps to the same target cell (e'). With the normalized homeomorphisms from Section 2, put

\[
H_e=g_e^{-1}f_e:D_e\longrightarrow D_e.
\]

On the normalized boundary it fixes every incidence flag and therefore every boundary cell. On the open original cell it is the only possible map satisfying (f=gH).

To check gluing, let (z\in\partial D_e) lie in an open boundary cell (b) mapping to the original lower cell (c\subset X). Since (H_e) fixes (b), both (\alpha_eH_e(z)) and the already defined lower-cell map (H_c\alpha_e(z)) lie in (c). Moreover

\[
g\alpha_eH_e(z)=f\alpha_e(z)=gH_c\alpha_e(z).
\]

The restriction (g|_c) is injective, so these two points are equal. Induction over the skeleton gives continuous compatible maps on all the finitely many characteristic balls. The quotient topology gives a continuous (H:X\to X). It is bijective cell by cell, and hence is a homeomorphism by compactness and Hausdorffness. It is filtered, induces the identity on every incidence flag, and satisfies (f=g\circ H). In fact (H) is uniquely determined by that equation and the requirement that it fix the cells. This is stronger than isotopy uniqueness.

### 3.2 Lifting a flag-trivial isotopy through a boundary attachment

One cannot simply invoke ordinary covering homotopy on the entire attaching map, which may branch at lower strata. The required lift is instead obtained on normalized cells.

Let (a:S\to Z) be a boundary attachment (or any admissible map), and let (J_t:Z\to Z) be a jointly continuous family of flag-trivial filtered homeomorphisms. For each cell (b\subset S) mapping to (c\subset Z), let (a_b:D_b\to D_c) be its normalized homeomorphism. The family of normalized lifts (J_{c,t}:D_c\to D_c) is jointly continuous by Section 2.4. Set

\[
K_{b,t}=a_b^{-1}J_{c,t}a_b.
\]

These homeomorphisms fix all normalized boundary incidences. If two prescriptions meet on a lower boundary cell, their images remain in that same cell; applying (a) to both gives the same point. Since (a) is one-to-one on that open cell, they agree. Thus the prescriptions glue, by induction, to a unique flag-trivial filtered homeomorphism (K_t:S\to S) with (aK_t=J_ta). Joint continuity follows from the fixed finite quotient presentation of ([0,1]\times S). The product quotient is valid because the quotient maps involved are closed maps of compact spaces. If (J_0) is lifted by a specified flag-trivial (K_0), this construction starts at it, by cellwise uniqueness; if (J_1=\operatorname{id}), it ends at the identity.

### 3.3 Contracting a flag-trivial self-homeomorphism

Proceed by filtration length. On the finite zero-skeleton a flag-trivial homeomorphism is the identity. Suppose (H|_{X_{m-1}}) has been joined to the identity by flag-trivial filtered homeomorphisms (J_t). Section 3.2 lifts (J_t) to the normalized boundary of each (m)-cell, giving (k_{e,t}) with (k_{e,0}=H_e|_{\partial D_e}) and (k_{e,1}=\operatorname{id}).

Choose a cone presentation (D_e\cong C(\partial D_e)). If (C(k)) denotes radial extension, the ball homeomorphisms

\[
L_{e,t}=C(k_{e,t})C(k_{e,0})^{-1}H_e
\]

start at (H_e) and have boundary value (k_{e,t}). They glue to the lower isotopy (J_t). At the endpoint each (L_{e,1}) fixes its boundary pointwise. Contract this endpoint to the identity relative to the boundary by the Alexander isotopy in unit-ball coordinates:

\[
A_s(x)=
\begin{cases}
sL_{e,1}(x/s),&\|x\|\leq s,\\
x,&\|x\|\geq s,
\end{cases}
\quad 0<s\leq1,
\qquad A_0(x)=x.
\]

The formulas agree on the radius-(s) sphere because (L_{e,1}\) fixes the unit sphere; the displacement in the inner ball tends uniformly to zero as (s\to0). Each map is a homeomorphism. All lower cells stay fixed during this second stage. The first stage also fixes every incidence flag, because its boundary restrictions do so and a top open cell has no further internal filtration. Concatenating the stages proves the required isotopy on (X).

Combining Sections 3.1 and 3.3, maps with the same cascade are joined by (gH_t) through admissible maps. Finite fibres, the exact filtration equality, and the covering property are preserved under precomposition by a filtered homeomorphism. When (g) is restricted, its local-homeomorphism property off the codimension-two skeleton is preserved as well.

## 4. Existence for a prescribed cascade: proof of E

Suppose (\psi_i:E_i(X)\to E_i(Y)) is a compatible cascade and is bijective on every internal cell orbit onto its image orbit. Construct (f) by induction over (i). At level zero use (\psi_0). Assume (f_{i-1}) has already been constructed.

For a source (i)-cell (e), its orbit is mapped bijectively and equivariantly to the orbit of a target (i)-cell (e'). These are the full flag sets of the normalized boundary spheres. By the already established reconstruction in dimension (i-1), their lower cascades are the corresponding omitted-operator quotients. The bijection on full flags therefore descends to bijections on all lower cell orbits. The lower-dimensional existence statement supplies a boundary map

\[
h_0:\partial D_e\longrightarrow\partial D_{e'}
\]

with that cascade. It is a homeomorphism: all cells correspond bijectively and are mapped homeomorphically, so it is a continuous bijection between compact Hausdorff spaces. For (i=1), simply use the prescribed bijection of the two endpoints.

The two admissible maps

\[
f_{i-1}\alpha_e,qquad \alpha_{e'}h_0:
\partial D_e\longrightarrow Y_{i-1}
\]

have the same cascade, by compatibility. The strong uniqueness assertion in lower filtration length gives a flag-trivial boundary self-homeomorphism (K) such that

\[
f_{i-1}\alpha_e=\alpha_{e'}h_0K.
\]

The boundary homeomorphism (h_0K) extends to a homeomorphism (D_e\to D_{e'}) by radial extension in ball coordinates. Define (f_i) on this cell using that extension and the target characteristic map. It agrees exactly with (f_{i-1}) on the attaching boundary; agreement is equality, not merely isotopy or homotopy. The finite quotient topology gives continuity.

Each open source cell is mapped homeomorphically onto its prescribed target cell. Hence the stratum maps are covering maps, with one sheet for each source cell sent to the given target cell. There are finitely many such cells, so every point fibre is finite. The map has exactly the required filtration preimages. Repeating the construction proves existence.

The normalized lift lemma proves necessity of the orbit-bijection condition. Sections 2.4 and 3 prove that equality of cascades is equivalent to isotopy, including the stronger unique precomposition statement. This proves E. Missing levels, empty source components, and empty sheets require no modification. The only necessary interpretation of “compatible” is the explicit incidence-projection equality in Section 1.

## 5. Coordinates, actual face identities, and canonical triangulation

### 5.1 The chamber quotient

Let (Q) be a finite set with involutions (r_0,\ldots,r_d). For (t\in\Delta^d), put (Z(t)=\{k:t_k=0\}\). The equivalence class of ((q,t)) is exactly

\[
\{(wq,t):w\in\langle r_k:k\in Z(t)\rangle\}.
\]

Indeed every allowed elementary identification preserves (t) and uses one of those generators, and every such word can be applied. For each subset (Z), its orbit pairs times the coordinate face (t_k=0) for (k\in Z) form a closed subset. The equivalence relation is the finite union of these closed subsets, so the quotient is compact Hausdorff.

An actual face is specified by a nonempty positive-support colour set (S\subseteq\{0,\ldots,d\}) and an orbit of (Q) under the generators whose colours lie outside (S). Its closed coordinate simplex embeds, since two points with different coordinates cannot be identified, and for fixed coordinates there is only one representative point within that chosen simplex. Its boundary consists of the corresponding smaller actual faces. Intersections of closed simplices are unions of such faces. Thus this is a finite regular simplicial cell complex. Distinct faces may have identical vertex sets, but a face has one vertex of each of its colours. Chains of actual nonempty face identities give its ordinary barycentric subdivision; subdividing each closed simplex by its face chains gives compatible homeomorphisms and a global homeomorphism to the quotient. The complex is pure of dimension (d) when (Q\ne\varnothing).

### 5.2 The multicone coordinate identity

For (F) in the packet, the locus (t_{i+1}=\cdots=t_n=0) in (K_n(F)) first identifies (F) by the omitted higher operators, giving (F_i). On the locus (t_i>0), the operator (\sigma_i) cannot be used; the remaining identifications are precisely the lower operators at their zero coordinates. Splitting (F_i) into lower orbits (O), this locus is the disjoint union of cone interiors on (B(i,O)). At (t_i=0), the identifications are exactly the incidence quotient maps to the preceding skeleton. Therefore the proposed multicone space is (K_n(F)), by a continuous coordinate-preserving bijection of compact Hausdorff quotients.

The analogous construction works for a general cascade arising from a filtered space, using the full boundary-flag orbit of each normalized cell and the incidence projections. Each boundary orbit is the flag set of a lower-dimensional filtered sphere. By the lower-dimensional manifold reconstruction, its coordinate chamber complex is that sphere. The incidence maps are bijective on each normalized boundary-cell orbit by Section 2.3. Hence the coordinate boundary maps identify each open boundary cell homeomorphically with the corresponding lower cell.

### 5.3 Every admissibly filtered space has this canonical triangulation

Induct on the filtration. Assume the canonical lower multicone realization has already been identified with (X_{i-1}) by a flag-preserving filtered homeomorphism. For an (i)-cell, choose the lower-dimensional reconstruction homeomorphism from its coordinate boundary sphere to its original normalized boundary. The original boundary map after this homeomorphism and the coordinate attaching map followed by the lower identification have the same cascade. Section 3.1 in lower filtration length adjusts the boundary homeomorphism by a flag-trivial self-homeomorphism so that these two maps agree exactly. Extend the adjusted boundary homeomorphism to the normalized ball, and glue over the finitely many cells. This produces a filtered homeomorphism from the canonical multicone to (X_i).

The coordinate multicone has the regular simplicial cell structure of Section 5.1: its maximal coordinate simplices are incidence flags, and all identifications retain colour coordinates. Its ordinary barycentric subdivision therefore triangulates (X). This result does not say that the triangulation is a PL-manifold triangulation, or that all links are spheres.

## 6. Necessity of A, including recovery of the lower quotients

Let (X) be an admissibly filtered (n)-manifold. Use the canonical triangulation just proved, whose chambers correspond to full incidence flags. The triangulation is pure. To see this without an assumption about the filtration, a maximal simplex of dimension (k<n) would have an interior point with an open neighbourhood of dimension (k) in the polyhedron, contradicting invariance of dimension for an (n)-manifold. Equivalently local homology at that point has its unique nonzero group in the wrong degree. Every original lower cell therefore belongs to a top-cell closure.

Every codimension-one chamber facet has exactly two incident top chambers. A small normal slice to its relative interior is the cone on a finite set of points, one for each such chamber. The local top homology has rank one, so this finite set has exactly two points. The resulting top switch (\sigma_n) is fixed-point-free. For (k<n), the switches come from the normalized boundary sphere and are fixed-point-free by induction.

The internal distant commutations follow by induction. To check (\sigma_n\sigma_k=\sigma_k\sigma_n) for (k\leq n-2), fix the original ((n-1))-cell (c). Each of its two top incidences is a boundary sheet, with normalized ball homeomorphic to that of (c) by Section 2.3. Thus every lower flag of (c) lifts uniquely to each of the same two incidences. Changing its (k)-entry and switching the top incidence are independent operations. This proves the required commutation. Adjacent switches are not asserted to commute.

It remains to justify that top-chamber gluing by these switches recovers all incidences. A general pure complex need not have this property. Here it follows from the following normal-pseudomanifold argument.

**Incidence connectivity lemma.** In a connected finite pure homology manifold of positive dimension, any two top simplices can be joined through common codimension-one faces. The same holds for all top simplices containing a fixed face, with all steps retaining that face, when its link is connected; a zero-dimensional sphere link gives the direct pairing instead.

For the first assertion, induct on dimension. In dimension one, the connected graph gives the conclusion. In dimension at least two, each vertex link is a connected homology manifold of one smaller dimension. By induction, all top simplices through any given vertex lie in one facet-adjacency component. The connected one-skeleton then puts all top simplices in the same component. For the relative assertion apply this argument to the link. Links in a triangulated topological manifold are pure homology manifolds and have the homology of spheres; links of dimension at least one are consequently connected. The argument applies to a regular simplicial cell complex as well: use its actual face identities, or barycentrically subdivide each link. A link of dimension zero has two vertices and gives precisely the two incident chambers.

Now take an actual face of the canonical coloured chamber complex. All full chambers incident with it are connected by facet changes whose omitted colours are outside the face. Therefore the identifications generated by those facet changes are exactly the original face identifications, with no missing lower-dimensional identifications. It follows that (X\cong K_n(F)).

In particular, for a face consisting of a full lower flag with colours (0,\ldots,i), its full-flag completions are one orbit of (\langle\sigma_{i+1},\ldots,\sigma_n\rangle). Thus the actual lower flag set is precisely (F_i), not merely a quotient of it. The internal orbit of an (i)-cell is the full flag set of its normalized boundary sphere, so (B(i,O)\cong S^{i-1}): this is (S). The normalized-sheet result gives (R), including all repeated incidences. Section 7 below gives (M).

For connectedness, every chamber is connected, and a generator glues two chambers along a nonempty facet when (n\geq1). A generator orbit therefore yields a connected component. Distinct generator orbits remain disjoint and clopen in the finite quotient. Thus (X) is connected exactly when the flag action is transitive. This also proves the claimed transitivity of the boundary flag action used in the dimension induction: a sphere of positive dimension is connected. For an interval's zero-dimensional boundary, the explicitly defined endpoint involution is transitive on its two points.

## 7. The topological manifold test

For a finite pure (d)-complex, the integral homology condition on all nonempty simplex links is equivalent to its being a homology (d)-manifold without boundary. This follows directly by taking a product of an open simplex with the open cone on its link and computing local homology. The full integral condition is used, including torsion.

Necessity of the vertex-link fundamental-group condition can also be seen directly. Around a vertex of a triangulated (d)-manifold, take nested open conical neighbourhoods and a Euclidean ball neighbourhood between two of them. When (d\geq3), the punctured Euclidean ball is simply connected. The inclusion of the smaller punctured cone into the larger is a homotopy equivalence of their links, but factors through the punctured ball. Hence the link's fundamental group is zero.

For sufficiency in dimensions one and two, links are respectively pairs of points and connected circles, giving the standard local manifold models. In dimension three the vertex links are closed two-dimensional homology manifolds with the integral homology of (S^2); the classification of closed surfaces makes them (S^2). In dimension four, the vertex links are closed triangulated three-manifolds: their two-dimensional vertex links are already (S^2). The imposed simple connectivity and the three-dimensional Poincaré theorem identify them with (S^3), so their cones are four-balls locally at the vertex. For dimensions at least five, apply Edwards's polyhedral manifold characterization: a polyhedral homology manifold without boundary whose vertex links of dimension at least two are simply connected is a topological manifold, except for the original dimension-four exclusion. Edwards's Theorem 2 is stated in exactly this form after defining a polyhedral homotopy manifold; the dimension-four case has just been supplied separately. Apply componentwise if necessary.

Thus the packet's (\mathcal M_d\) is exactly the topological manifold test for the finite complex under consideration. It neither requires PL links nor imposes homology on the whole space.

## 8. Sufficiency of A

Assume (S), (R), and (M). Build the coordinate multicone skeletons of Section 5.2. At level (i), (S) makes each cone on (B(i,O)) a closed topological (i)-ball. Its interior is a distinct open cell. Its base maps into the preceding skeleton.

To verify the recursive boundary condition, filter (B(i,O)) by the largest colour occurring. Its proposed (j)-cells correspond to lower orbits in

\[
O/\langle\sigma_{j+1},\ldots,\sigma_{i-1}\rangle.
\]

By (R), each such orbit is equivariantly bijective to its image lower orbit (C\subset F_j). Therefore its normalized closed cell, including all of its normalized boundary flags, is coordinatewise homeomorphic to the already constructed normalized (j)-cell associated with (C). In particular its boundary is spherical by (S) at level (j). Induction on (j<i) proves that the boundary filtration is admissible and that each open boundary cell maps homeomorphically onto its target open cell. The full stratum map is the finite disjoint union of these homeomorphisms, hence a covering with empty sheets allowed.

Characteristic maps and boundary maps have finite fibres: all identifications retain coordinates, and there are only finitely many flags. The quotient topology is the stipulated attachment topology. Thus this is an admissibly filtered space with lower flag sets (F_i), including their actual incidence multiplicities. Section 5.2 identifies its underlying space with (K_n(F)). Condition (M) and Section 7 make that space an (n)-manifold. In this realization the top facet pairings are precisely the supplied (\sigma_n); all lower changes likewise are the supplied operators. Hence its full flag set is the original (F). This proves sufficiency and completes A.

## 9. Decision and undecidability: proof of B

All orbit computations, quotient maps, actual face identities, and barycentric subdivisions are finite and effective. Condition (R) is therefore decidable directly. Integral homology of a finite complex is computable by integer chain matrices and Smith normal form.

For (n\leq4), all the spheres required in (S) have dimension at most three. A zero-sphere consists of two points; a one-sphere is a connected finite graph with all degrees two; a two-sphere is recognized by the closed-surface condition and its Euler characteristic; and a three-sphere is recognized by the three-sphere recognition algorithm. Before applying the last algorithm, the finite three-complex can be checked to be a closed triangulated three-manifold by recognizing its two-sphere vertex links. Thompson's Theorem 1 explicitly gives an algorithm for a compact triangulated three-manifold to be (S^3).

For (M), check all the homology conditions. In dimension three they already make the vertex links (S^2), so no arbitrary group-triviality algorithm is needed. In dimension four they make the vertex links closed three-manifolds, and simple connectivity is equivalent to being (S^3); again use three-sphere recognition. This proves the positive assertion for each fixed (1\leq n\leq4).

For fixed (n\geq6), put (d=n-1\geq5). Use the effective Novikov family in the precise form of Tancer–Tonkonog, Theorem 3.1: connected closed triangulated homology (d)-spheres (L), each either a PL (d)-sphere or having nontrivial fundamental group, with no decision algorithm for the two alternatives. The complexes in that family carry the natural PL triangulations obtained from smooth manifolds.

Let (Q) be the ordinary full flag set of the simplicial (d)-manifold (L), with its switches (\sigma_0,\ldots,\sigma_d). Form (F=Q\times\{+,-\}). Let (\sigma_0,\ldots,\sigma_{n-1}\) act on (Q) and let (\sigma_n) interchange the signs. This is an effective finite cartographic set with all generators fixed-point-free and the required distant commutations. Its lower cells are the original simplices of (L). The two proposed top-cell boundaries are (K_d(Q)\cong |L|), and

\[
K_n(F)\cong\Sigma|L|.
\]

If (L) is a PL sphere, every condition (S), (R), and (M) holds: the realization is two (n)-balls glued along their common spherical boundary. If (\pi_1(L)\ne1), (S) fails for both top-cell orbits, because (L) is not a sphere. Thus recognition for these cartographic sets would decide the Novikov family, a contradiction. This proves the negative assertion. It gives no conclusion in dimension five. The empty flag set and dimension zero have exactly the harmless separate conventions stated in the packet.

## 10. Restricted manifold maps: proof of C

Every admissible map gives a cascade satisfying the normalized-cell orbit-bijection condition by Section 2. A restricted map additionally commutes with the top switch. To see this locally, an interior point of an ((n-1))-cell has precisely two normalized top incidences. Each is a boundary half-ball, and the boundary sheet is a homeomorphism onto the ((n-1))-cell. A small neighbourhood is therefore two such half-balls glued along their open boundary patch. A local homeomorphism sends the two sides to the two distinct target sides, so interchanging the sides commutes with the induced flag map. Internal equivariance was already automatic.

Conversely let (\phi:F\to F') be (G_n)-equivariant and bijective on every (H_n=\langle\sigma_0,\ldots,\sigma_{n-1}\rangle)-orbit onto its image orbit. It induces all quotient maps (\psi_i:F_i\to F_i'). We must prove, rather than assume, the lower orbit-bijection conditions.

Fix a lower orbit (C\subset F_i), choose a representative flag (a\in F), and let (T=H_na). In the normalized boundary of the associated top cell, the relevant (i)-cell orbit is an orbit (P\) in

\[
T/\langle\sigma_{i+1},\ldots,\sigma_{n-1}\rangle.
\]

Condition (R) identifies (P) bijectively with (C). The bijection (\phi|_T:T\to T') descends to a bijection of these quotient sets and restricts to a bijection (P\to P'). Target (R) identifies (P') bijectively with the image lower orbit (C'). The commuting square therefore proves that (\psi_i:C\to C') is bijective. For (i=n) it is the hypothesis, and for (i=0) each orbit is a point.

Claim E now produces an admissible map with this cascade. One may take the coordinate map ([a,t]\mapsto[\phi(a),t]) on the canonical realizations. It is a homeomorphism on every normalized top ball. At an open codimension-one cell, equivariance for (\sigma_n) matches the two distinct incident boundary sheets, so these ball homeomorphisms glue to a local homeomorphism. This remains true if the two incidences belong to the same original top cell: they are distinct normalized boundary points, with disjoint collars before gluing. The required two-half-ball charts exist directly from the ball collars and the open boundary-sheet homeomorphisms; no higher-codimension local-flatness is used. Thus the coordinate map is restricted.

Every other map with the same cascade differs by precomposition with a flag-trivial filtered homeomorphism. It is restricted as well and is isotopic through restricted maps to the coordinate map, by Section 3.3. Isotopies cannot change the cascade by Section 2.4. Hence there is exactly one isotopy class for each of the specified finite morphisms. Composition preserves all the conditions and corresponds to composition of the equivariant maps. A gives essential surjectivity; the preceding argument gives full faithfulness. The coordinate realization is a quasi-inverse. Alternative ball parametrizations yield filtered homeomorphisms by Section 5.3, so do not change the equivalence.

## 11. Obstructions and attempted counterexamples

### 11.1 D1: the folded circle

Give the source six consecutive oriented edges and the target three. The vertex sequence (0,1,2,0,2,1,0) sends every source edge homeomorphically to a target edge. Every target edge has two sheets; all vertices are in the image. Point fibres are finite, and exact filtration preimages hold. At the source vertices numbered (0) and (3), the two incident edges map to the same target incidence. The top flag switch therefore fails to commute with the induced map. Internal endpoint changes still commute. This is an admissible map under the unrestricted definition and proves that a functor to full (G_1)-sets is not defined on all such morphisms.

### 11.2 D2: the two-polygon sphere

For the two (p)-gons, flags are edge-endpoint-face incidences. Endpoint switch, switching the edge at a vertex within its face, and switching the face give exactly the three formulas in the packet. Reducing the edge index modulo a divisor (q) commutes with all three formulas. However, the internal orbit belonging to one face has (2p) elements and its image orbit has (2q). If (p>q), it cannot be the bijection forced by a normalized closed-disc homeomorphism. Consequently the equivariant map is induced by no admissible map. The obstruction is stronger than failure of the restricted condition: no unrestricted admissible realization exists either.

### 11.3 D3: literal Jones–Singerman morphisms

I independently opened the original article's text. Section 2, pp. 279–280, defines morphisms as actual orientation-preserving, possibly branched covering maps of the surfaces subject to the graph and vertex preimage conditions. Corollary 3.2, p. 282, explicitly describes the dart-fixing kernel of the topological automorphism homomorphism. Proposition 5.5, p. 293, nevertheless asserts equivalence of the indicated categories.

Take a sphere with any finite cellular embedded graph, and a nonidentity orientation-preserving homeomorphism supported in a disc lying strictly inside a face. It is an allowed automorphism, fixes every dart, and differs from the identity as a continuous map. Therefore the literal dart functor is not faithful and cannot be an equivalence with those actual-map morphisms. This counterexample does not dispute object classification, the stated kernel, or an equivalence after a suitable morphism quotient or canonical restriction. The article's morphisms also allow face branching, whereas the packet's admissible maps require covering maps on open faces; those categories must not be conflated.

### 11.4 Tests of the delicate hypotheses

The finite-fibre hypothesis in the normalized extension argument is essential. On the unit disc, let (u:S^1\to S^1) be a continuous monotone degree-one surjection that collapses one closed arc to a point and is one-to-one off that arc. In angle lifts, take a continuous nondecreasing (U:\mathbb R\to\mathbb R), (U(\theta+2\pi)=U(\theta)+2\pi), constant on a nontrivial interval. For (0\leq r<1), (U_r=(1-r)\operatorname{id}+rU) is strictly increasing and induces a circle homeomorphism. The map (re^{i\theta}\mapsto re^{iU_r(\theta)}), with boundary value (e^{iU(\theta)}), is a continuous disc map and an interior homeomorphism, but not a boundary homeomorphism. Its collapsed arc gives an infinite point fibre. Thus an argument omitting finite fibres would be false.

Homology links alone do not characterize topological manifolds: the suspension of a Poincaré homology three-sphere is a finite homology four-manifold, but its suspension vertices have nontrivial fundamental-group links. The vertex-link clause is indispensable. Conversely requiring every link to be a sphere would impose an excessive PL-type restriction: double-suspension phenomena show why topological manifold recognition must use the weaker exact criterion of Section 7.

Normalized incidence data cannot be replaced by unnormalized vertex sets. A single loop interval has two distinct normalized endpoints mapping to the same vertex. Its flag set still has two endpoint incidences. Similarly, distinct actual chamber faces may have the same vertex set. The coordinate and quotient proofs above retain actual face identities throughout.

The same-cascade proof was tested against possible differing boundary-sheet choices. Cancellation is only performed inside a specified open cell where the target map is injective; it is never performed globally through a map with several sheets. Equality of flags fixes the required source boundary cell before cancellation. The existence proof was also checked for a potential homotopy-versus-equality gap: lower-dimensional strong uniqueness adjusts the boundary homeomorphism to make the attaching square commute exactly before radial extension.

## 12. Independently consulted sources and remaining verification scope

This is a proof reconstruction, not yet the full literature or manuscript referee report. The following primary mathematical passages were actually opened before freezing it.

1. Edwards, R. D. (n.d.). *Suspensions of homology spheres* [Electronic edition of an unpublished 1970s manuscript; edited by F. Ancel, C. Guilbault, and G. Venema]. Prologue §1.2, Theorem 2 and its definitions and proof, printed pp. 4–6. Electronic PDF hosted by Craig Guilbault's university site: https://bpb-us-w2.wpmucdn.com/sites.uwm.edu/dist/3/337/files/2016/10/suspensions-yrvtyw.pdf. The title page, editorial abstract, and the precise characterization passage were read. The theorem excludes dimension four in this historical version; Section 7 separately supplies that case using the three-dimensional Poincaré theorem. No claim is made to have read this entire 84-page manuscript.
2. Thompson, A. (1994). Thin position and the recognition problem for (S^3). *Mathematical Research Letters, 1*(5), 613–630. Theorem 1, p. 613, and the introductory algorithm outline were opened in the author's PDF: https://math.ucdavis.edu/~thompson/thin-paper.aat.pdf. DOI: https://doi.org/10.4310/MRL.1994.v1.n5.a9. Only the stated recognition theorem is invoked.
3. Tancer, M., & Tonkonog, D. (2012). *Nerves of good covers are algorithmically unrecognizable* [arXiv:1205.6082, version 2]. Theorem 3.1 and the immediately following explanation, PDF p. 8, were opened at https://arxiv.org/pdf/1205.6082. This supplies the exact effective sphere/nontrivial-fundamental-group promise family used in Section 9. Its exposition points to Nabutovsky's appendix; I do not claim to have opened that appendix at this stage.
4. Jones, G. A., & Singerman, D. (1978). Theory of maps on orientable surfaces. *Proceedings of the London Mathematical Society, s3-37*(2), 273–307. https://doi.org/10.1112/plms/s3-37.2.273. The original article text, §§2–3 and the relevant §5 passage, was read through the full-text copy at https://www.academia.edu/54164268/Theory_of_maps_on_orientable_surfaces. The independent reading specifically covers the definition at pp. 279–280, Proposition 3.1 and Corollary 3.2 at pp. 281–282, and Propositions 5.3 and 5.5 at pp. 292–293. The author's ResearchGate upload was also located; the publisher's direct PDF transfer was unavailable. No claim of whole-article reading is made here.

Standard classical results used with their explicit scope are the covering classification of a simply connected open ball; the classification of closed surfaces; the three-dimensional Poincaré theorem for closed simply connected three-manifolds; the Alexander isotopy; and the local-homology computation for simplex links. The independent reconstruction does not reproduce the original proofs of those classical theorems. They are identified dependencies, not unresolved gaps in the arguments deriving A–E.

The subsequent full referee stage must still read the entire candidate manuscript, its exact formal definitions and reference input, all relevant archival claims and doubts, the author's finite checker, and the final PDF. Any defect discovered there will be reported separately and will not be retroactively hidden inside this pre-exposure reconstruction.
