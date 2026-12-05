# Independent derivation of the labelled puncture assertion in Main Theorem F

## Status and exposure record

**Conclusion: the marked puncture assertion follows from the stated definitions, the granted regular cell construction D, and the stronger fiber statements in Sturmfels and Ziegler's original contraction proof.** The proof below also gives the asserted homotopy type after attaching the labelled Möbius bands. An unmarked sphere equivalence alone would not justify either conclusion.

This is an AI mathematical reconstruction by the `historical/root/convolution_final_referee` agent, GPT-6 Astra Pro / OpenAI / ChatGPT Pro, on 2 December 2026. A separate reasoning-effort setting is not exposed. It is not a human review or a formal proof-assistant certification.

The strict independent task began at **2026-12-02 18:24:56 UTC**. Before this task this thread had no relative-position proof exposure. Up to this freeze I opened no relative-position manuscript body, candidate proof, author handoff, other referee's reconstruction, or audit other than the following authorized statement packet:

`audit/relative_position_authoring/VOL_IV_B_COMBINATORIAL_papers_RELPOS_A_F_STATEMENTS_ONLY.md`

SHA-256: `5808359ef3c709a33fe375db7ad86e77ceca4f90fa7ecf7ef3761ff2cd3beca5`.

I used only that packet and original primary literature. In particular, I did not see a proposed marked-puncture proof before deriving this argument. The separate Main E surface/corner claim is not certified by this report. The later cube, square-kernel, counting, and comparison clauses of F are outside this report's assigned scope.

## 1. Precise goal and notation

Let $M$ be the simple rank-three oriented matroid of the labelled non-pencil arrangement in the statement packet. Let $P=\mathcal E(M)$ be its poset of nonloop, rank-preserving single-element extensions, ordered coordinatewise by $0<+$, $0<-$. Write $p_i^+$ and $p_i^-$ for the extensions parallel and antiparallel to the old element $i$, and let $\tau\sigma=-\sigma$.

Put $X=|\Delta P|$. By granted D, this is a subdivision of the regular cell complex $T(M)$. The closed star of $p_i^\epsilon$ is the corresponding polygonal disk. The involution pairs its positive and negative copies.

We prove that, after choosing one small open disk in each parallel polygon of $X/\tau$, its complement $U(M)$ admits a homotopy equivalence

\[
 f:\mathbb {RP}^{2}\setminus\bigcup_{i=1}^{n}\operatorname{int}D_i
       \longrightarrow U(M)
\]

that maps the $i$-th boundary circle homeomorphically to the $i$-th target boundary. Consequently, attaching the indicated Möbius bands gives

\[
 B(M)\simeq\#^{\,n+1}\mathbb {RP}^{2}.
\]

The proof is valid with multiple old lines through a vertex, with $n_i=2$, and with high-dimensional ordinary cubes in $T(M)$. It does not assume that $T(M)$ itself is a surface.

## 2. Original source and exact inputs

Sturmfels, B., & Ziegler, G. M. (1993). Extension spaces of oriented matroids. *Discrete & Computational Geometry, 10*, 23–45. https://doi.org/10.1007/BF02573961

Primary published PDF: https://link.springer.com/content/pdf/10.1007/BF02573961.pdf

The published PDF was opened and read directly. Its SHA-256 is `8c2a94707acb7ae4cc44fa427d22221c31ea4add988ae57e4e6ed30826321560`. The original author preprint was also read, copied from the permitted pre-existing primary-source cache, with SHA-256 `f43d574ad3d401f98e59fd2d6373ed8a1aaebe04a716a6ce6aca7cb200cebe0e`. Both copies and their text extractions remain only in `external/relative_position_marked_independent/`; they are not deliverables. Page numbers below refer to the **published pagination**, which differs from the preprint.

The exact published inputs are:

| Source locator | Input actually used |
|---|---|
| Lemma 3.1, p. 29 | The upper-fiber form of the Quillen poset theorem. |
| Lemma 3.2 and proof, p. 29 | The exact-fiber/upper-fiber criterion used in Proposition 4.2. |
| Definition 3.4, p. 30 | The extension-poset conventions and the fixed-contraction fiber. |
| Lemma 3.10, p. 34; Corollary 3.12 and proof, p. 35 | Contractibility of the Euclidean-program fibers and their prescribed-sign subposets. |
| Lemma 4.1 and its displayed maps, p. 37 | The two link sections $\kappa_g^\pm$. |
| Proposition 4.2 and full proof, pp. 37–38 | The contraction maps, their homotopy equivalences, and the two stronger fiber statements recorded below. |
| Beginning of the proof of Theorem 1.2, p. 38 | Rank-two extension spaces are circles. The rank-two localization description makes their posets alternating two-level cycle posets. |
| Minimal noneuclidean program discussion, p. 39; Corollary 4.5 and proof, p. 40 | Every rank-at-most-three program is Euclidean: a noneuclidean one would have a minimal noneuclidean minor, which the proof excludes. This is stronger than merely choosing one favorable old element. |

Fix an old element $g$, and write

\[
 P_g=P\setminus\{p_g^+,p_g^-\},\qquad Q=\mathcal E(M/g).
\]

Contraction gives $\pi_g:P_g\to Q$. For a localization $\rho$ of $M/g$, Lemma 4.1 defines

\[
 \kappa_g^\pm(\rho)(Y)=
 \begin{cases}
  \pm Y_g,&Y_g\ne0,\\
  \rho(Y),&Y_g=0.
 \end{cases}
\]

Its images are exactly $P_{>p_g^\pm}$, and $\pi_g\kappa_g^\pm=\mathrm{id}$. Proposition 4.2 gives homotopy equivalences

\[
 \pi_g:P_g\longrightarrow Q,
 \qquad
 \Pi_g:P\longrightarrow\{p_g^+,p_g^-\}\oplus Q,
\]

where $\Pi_g$ takes the two exceptional vertices to the two suspension poles.

We need the proof's stronger conclusions, not just this displayed equivalence:

1. For every $q\in Q$, $F_q=|\Delta\pi_g^{-1}(q)|$ is contractible.
2. If $q<r$ in $Q$ and $x\in\pi_g^{-1}(q)$, then
   \[
    |\Delta(\pi_g^{-1}(r)\cap P_{\ge x})|
   \]
   is contractible. The original proof identifies this poset with a prescribed-sign space $\mathcal E(I',I)$ and applies Corollary 3.12.

Because $M$ is simple and not a pencil, $M/g$ is loopless of rank two and has at least two parallel classes. Its extension poset $Q$ has only minimal parallel extensions and maximal open-sector extensions. Its order complex is a subdivided circle, each vertex incident with two edges. Sign reversal acts as the antipodal involution on that circle.

## 3. Every parallel polygon carries nonzero local degree

For every old element $i$, put

\[
 C_i^\epsilon
   =p_i^\epsilon*|\Delta P_{>p_i^\epsilon}|.
\]

By Lemma 4.1 this is a cone on the rank-two extension circle, hence a closed disk. By D it is the closed parallel polygon in the subdivision. The vertex $p_i^\epsilon$ is an interior point of this disk and has a disk neighborhood open in $X$.

The order map $\Pi_i$ has inverse image of the relevant suspension pole exactly $\{p_i^\epsilon\}$. On $C_i^\epsilon$, it is the cone on the isomorphism $P_{>p_i^\epsilon}\cong\mathcal E(M/i)$. In particular, it is a homeomorphism on a neighborhood of that interior point.

Consider, with coefficients in $\mathbb F_2$, the square from absolute to local homology induced by

\[
 (X,X\setminus\{p_i^\epsilon\})
    \longrightarrow
 (S^2,S^2\setminus\{\text{pole}\}).
\]

The map on absolute $H_2$ is an isomorphism by Proposition 4.2. The map on relative $H_2$ is an isomorphism by the local homeomorphism and excision. The bottom absolute-to-local map is an isomorphism for the sphere. Consequently

\[
 H_2(X;\mathbb F_2)
    \longrightarrow H_2(X,X\setminus\{p_i^\epsilon\};\mathbb F_2)
    \cong\mathbb F_2                                      \tag{1}
\]

is an isomorphism for every $i,\epsilon$.

It follows that **every homotopy equivalence $S^2\to X$ must hit every $p_i^\epsilon$**. Indeed, a map missing that point factors through its complement and has zero composite to the local group in (1), whereas a homotopy equivalence has nonzero composite.

This is the extra local information absent from an arbitrary unmarked sphere equivalence.

## 4. The contraction fibers near all other marked points

Continue to fix $g$. Let

\[
 Y=|\Delta P_g|.
\]

Then $X$ is obtained from $Y$ by adjoining the two disks $C_g^\pm$ along the circles $L_g^\pm=|\Delta P_{>p_g^\pm}|$. These circles are disjoint: the non-pencil hypothesis supplies an old vertex off $g$, and the two section localizations take opposite nonzero values there. Both inclusions $L_g^\pm\hookrightarrow Y$ are homotopy equivalences, since $\pi_g\kappa_g^\pm=\mathrm{id}$ and $\pi_g$ is a homotopy equivalence.

Call the $2(n-1)$ points $p_j^\epsilon$, $j\ne g$, the remaining markers. Each maps under $\pi_g$ to a **minimal** element $q$ of $Q$: the parallel extension to $j$ in $M/g$. Several $j$'s can give the same $q$ when their old lines meet $g$ at the same vertex. This possibility is retained throughout.

Here is the complete local description at such a marker $p=p_j^\epsilon$. Its link is $\mathcal E(M/j)$, a circle. For a refinement of $p$, all coordinates $Y$ with $Y_g=0$, $Y_j\ne0$ remain fixed. The only cocircuit pair on which its image under $\pi_g$ can change is the pair at $v=g\cap j$, where $Y_g=Y_j=0$.

On the rank-two link circle, keeping that pair zero gives exactly two vertices: the extensions parallel and antiparallel to $g$ in $M/j$. The two complementary arcs give the two possible nonzero signs at the pair. Thus:

* The fiber $F_q$ meets a small disk neighborhood of $p$ in a diameter, and $p$ is an interior point of an interval open in $F_q$.
* There are exactly two $r>q$ in $Q$. For the carrier
  \[
   A_{qr}=|\Delta\pi_g^{-1}(\{q,r\})|,
  \]
  the same neighborhood is a half-disk. The two carriers give the two halves, sharing the fiber diameter.

One can also see this directly as cones: the intersection of the link with the exact fiber is two isolated vertices; its intersection with either carrier is the closed arc between them. The cone on the two vertices is a diameter, and the cone on either arc is a half-disk. This reasoning uses the full old vertex support and is unchanged when several old lines meet at $v$.

## 5. Two elementary topological lemmas

### 5.1. Marked interval points in a contractible finite polyhedron

Let $F$ be a contractible finite polyhedron with $m$ distinct marked points. Suppose each has a closed interval neighborhood whose interior is open in $F$, and choose these neighborhoods disjoint. Let $F^*$ be obtained by removing their open interiors.

Then $F^*$ has precisely $m+1$ components, and every component is contractible. Moreover, the graph obtained by contracting these components to vertices and retaining the $m$ removed intervals as edges is a tree.

For completeness, excision identifies $H_k(F,F^*;\mathbb Z)$ with the direct sum of $m$ copies of $H_k(I,\partial I;\mathbb Z)$. The long exact sequence shows that $\widetilde H_0(F^*)\cong\mathbb Z^m$ and that each component is acyclic. The interval-attachment graph is connected, with $m$ edges and $m+1$ vertices, hence is a tree. Applying van Kampen while attaching along that tree expresses $\pi_1(F)$ as the free product of the component fundamental groups. Since $F$ is contractible, each free factor is trivial. Each component is thus a simply connected acyclic finite CW complex and is contractible by the Hurewicz and Whitehead theorems.

In particular, every marked interval is a bridge. A simple path between two specified unmarked vertices can cross each such bridge at most once. At this stage there is no justification that it crosses every bridge; that fact will be forced by (1).

### 5.2. Each edge carrier remains contractible after removing its marked half-disks

Fix $q<r$. Remove from $\pi_g^{-1}(\{q,r\})$ all remaining marker vertices that it contains. They all lie over $q$. Call the remaining poset $R_{qr}$.

The inclusion $\pi_g^{-1}(r)\hookrightarrow R_{qr}$ satisfies the upper-fiber criterion of Sturmfels and Ziegler's Lemma 3.1. For a point already over $r$, the upper fiber has that point as its least element. For a point $x$ over $q$, it is the contractible poset $\pi_g^{-1}(r)\cap P_{\ge x}$ from the proof of Proposition 4.2. Thus $R_{qr}$ is contractible.

Deleting the marker points from $A_{qr}$ deformation retracts onto $\Delta R_{qr}$: renormalize the barycentric coordinates on the undeleted vertices. Distinct markers are incomparable minimal elements, so a simplex contains at most one; a point other than that vertex always has a positive undeleted coordinate. Removing a sufficiently small relative open half-disk at each marker has the same homotopy type, by radial retraction in the local half-disk chart. Therefore

\[
 W_{qr}=A_{qr}\setminus\bigcup_{p\text{ over }q}
           \operatorname{int}_{A_{qr}}D_{p,qr}
\]

is contractible. Its intersection with $F_q$ is the fiber with its marked open intervals removed.

All neighborhoods may be chosen polyhedral after subdivision, so all subsequent gluings are along cofibrations.

## 6. Construct an annulus and force every marked passage

Use the cylinder $C=|\Delta Q|\times[0,1]$, with its two boundary circles mapped to $L_g^-$ and $L_g^+$ by the sections.

For each vertex $q$ of the subdivided base circle, choose a simple piecewise linear edge path

\[
 \gamma_q:[0,1]\longrightarrow F_q
\]

from $\kappa_g^-(q)$ to $\kappa_g^+(q)$. The two endpoints are distinct: a vertex off $g$ gives opposite fixed signs for the two sections. Neither endpoint is a marker. A simple path exists because $F_q$ is a connected finite polyhedron. If it passes through a marker, the local interval description forces it to traverse a small interval neighborhood homeomorphically, exactly once. Make the finitely many neighborhoods sufficiently small that paths avoiding a marker also avoid its chosen neighborhood.

For each base edge $q<r$, consider the rectangle $e\times[0,1]$. Its four boundary paths are $\gamma_q$, $\gamma_r$, and the two section edges. On its $q$-side, each traversed marker is assigned a small boundary half-disk. Map that half-disk homeomorphically to the corresponding target half-disk in $A_{qr}$, agreeing with $\gamma_q$ on its diameter. The unassigned portion of the source rectangle is still a disk. Its boundary maps to the contractible $W_{qr}$ of Section 5.2, so the boundary map extends over this remaining disk. This extension avoids every target marked half-disk, including those whose marker the chosen path did not traverse.

Make the same construction for the edge on the other side of $q$. The two half-disk maps agree along their diameter and together form a homeomorphism of a full disk onto a neighborhood of the marker. Adjacent rectangle maps agree on their fiber paths. They therefore define

\[
 H:C\longrightarrow Y.
\]

It has the following exact properties:

1. Its restrictions to the two cylinder boundaries are $\kappa_g^\pm$.
2. Every marker it hits has exactly one prescribed source disk, mapped homeomorphically onto its target disk.
3. Outside these disks the map avoids all target marked disks.
4. It hits precisely those markers crossed by the chosen fiber paths.

The map $H$ is a homotopy equivalence. Indeed, either boundary inclusion into $C$ is a homotopy equivalence, and its composite with $H$ is $\kappa_g^\pm$, already a homotopy equivalence into $Y$. Two-out-of-three applies.

Cap the cylinder at both ends, mapping the two caps homeomorphically onto $C_g^\pm$. Their boundary parametrizations are already the required section homeomorphisms, and a circle homeomorphism extends over a disk. The gluing lemma for CW cofibrations gives a homotopy equivalence

\[
 \widehat H:S^2\longrightarrow X.
\]

If any remaining marker were not crossed by its fiber path, the entire map $\widehat H$ would miss it. This contradicts the local fundamental-class conclusion (1). **Every remaining marker is therefore crossed exactly once.** In particular, in any exact fiber containing several marked intervals, their bridge tree is a path between the two section components. This proves their needed simultaneous separation; it is not assumed from a drawing of a generic arrangement.

## 7. Prove the punctured restriction is a homotopy equivalence

One cannot simply reverse the capping argument. A homotopy equivalence after filling disks does not in general imply an equivalence of their complements. We instead compare the decompositions of the complements.

Remove the $2(n-1)$ prescribed open disks from the source cylinder and target $Y$, obtaining $C^*$ and $Y^*$. The preceding construction restricts to $H^*:C^*\to Y^*$, homeomorphic on the new boundary circles.

Both spaces decompose over the edges of the base circle:

* A source edge piece is a rectangle with finitely many half-disk bites on its $q$-side; it is contractible. Its target edge piece is $W_{qr}$, contractible by Section 5.2.
* Over a maximal vertex $r$, the intersection piece is an interval in the source and the contractible $F_r$ in the target.
* Over a minimal vertex $q$ with $m$ markers, the source intersection is an interval minus $m$ open intervals, hence has $m+1$ contractible components. By Section 5.1 the target intersection $F_q^*$ likewise has $m+1$ contractible components. The path $\gamma_q$ crosses every marked bridge once, so it maps the successive source components bijectively to the target components. Its restriction is therefore a homotopy equivalence.

There are no additional intersections: the two-level base poset has a circular order complex, and distinct closed edge carriers intersect precisely in their common exact fiber, if any. This gives a map of finite graph-of-spaces diagrams which is a homotopy equivalence on every vertex and edge space.

Here the required gluing fact can be stated concretely. Replace each fiber-to-edge inclusion by a mapping cylinder, giving the homotopy colimit of the diagram. An objectwise homotopy equivalence induces a homotopy equivalence of these mapping-cylinder assemblies, by the homotopy-pushout gluing lemma. Because the original inclusions are CW cofibrations, collapsing the extra cylinders gives a homotopy equivalence to the ordinary unions. Thus the original map of unions is a homotopy equivalence. Applying this fact proves

\[
 H^*:C^*\simeq Y^*.
\]

Now retain, in each of the two caps at $g$, only the annular collar outside a small disk about $p_g^\pm$. The cap homeomorphisms restrict to homeomorphisms of these collars. Gluing them to $H^*$ gives

\[
 S^2\setminus\bigcup_{i,\epsilon}\operatorname{int}D'_{i,\epsilon}
 \simeq
 X\setminus\bigcup_{i,\epsilon}\operatorname{int}D_{i,\epsilon},       \tag{2}
\]

homeomorphic on every boundary and with each source boundary assigned the required old-line label.

## 8. Equivariance, the projective quotient, and Möbius attachments

All choices can be made equivariantly. On the cylinder use

\[
 a(q,t)=(\tau q,1-t).
\]

Choose paths on one representative of every $\tau$-orbit and set

\[
 \gamma_{\tau q}(t)=\tau\gamma_q(1-t).
\]

This agrees with the endpoints because

\[
 \tau\kappa_g^+(q)=\kappa_g^-(\tau q).
\]

No base vertex or edge is fixed: sign reversal has no fixed rank-two localization and preserves the two vertex types. Choose the half-disk charts and rectangle fillings for one edge in each orbit and obtain the other by $\tau$. The cap homeomorphisms can likewise be paired. On the capped source sphere, this is the usual antipodal involution: on an equatorial cylinder it reverses the circle coordinate by a half turn and reverses the height, and it exchanges the two caps. The disks in (2) occur in antipodal pairs with the same old-line label.

Hence (2) descends to a map

\[
 \mathbb {RP}^2\setminus\bigcup_{i=1}^{n}\operatorname{int}D_i'
    \longrightarrow U(M)
\]

with the stated boundary homeomorphisms. It is a homotopy equivalence: the map on the connected two-sheeted covers is a homotopy equivalence; the covering exact sequences for fundamental groups, together with the identity map on the deck group $C_2$, imply an isomorphism on quotient fundamental groups. Covering invariance gives the higher homotopy isomorphisms. Whitehead's theorem applies to these CW types.

The construction used sufficiently small polyhedral disks. Any other small disks chosen in the interiors of the same parallel polygons give homeomorphic pairs: within each open polygon, a homeomorphism supported in that disk region carries one chosen embedded disk to the other, and the finitely many supports are disjoint. Thus the result is independent of the permissible neighborhood choices in the statement.

Finally attach one Möbius band at each labelled boundary. Pull back each target attaching map through the boundary homeomorphism, and use the identity on the abstract band. The gluing lemma gives a homotopy equivalence after all attachments. Replacing a disk of a surface by a Möbius band takes its connected sum with $\mathbb {RP}^2$, since a projective plane minus an open disk is a Möbius band. Starting with $\mathbb {RP}^2$ and making $n$ replacements yields

\[
 B(M)\simeq\#^{\,n+1}\mathbb {RP}^2.
\]

## 9. Adverse cases and proof-boundary checks

### The unmarked claim alone is insufficient

Take a sphere and attach an extra closed disk to it at one boundary point of that disk. The resulting finite polyhedron is homotopy equivalent to $S^2$, and a point in the added disk has a disk neighborhood. Removing a smaller open disk about that point gives a space homotopy equivalent to $S^2\vee S^1$, whereas puncturing the original sphere gives a contractible disk. The attached disk has zero local fundamental-class coefficient.

For a free involution version, attach two such disks to antipodal points of a sphere and interchange them. The quotient is homotopy equivalent to $\mathbb {RP}^2$; puncturing the added quotient disk yields $\mathbb {RP}^2\vee S^1$, not a punctured projective plane. This directly tests the extra information needed here. Equation (1) excludes exactly this obstruction.

### A contractible fiber alone does not order all its markers

A tree can have a marked bridge in a branch off the path between the two section endpoints. Thus contractibility and a local interval neighborhood do not show that the section-to-section path visits every marker. Section 6 uses nonzero local degree in the *whole extension complex* to force that conclusion. No generic-position assumption replaces this step.

### Deleted fibers need not stay contractible

The exact fibers with markers removed generally split. Applying the unpunctured fiber theorem directly after deleting parallel vertices would be invalid. The proof instead keeps their precise $m+1$ component structure and proves an equivalence on each component. Only the *edge carriers* with their boundary half-disks removed stay contractible.

### Small and nonuniform arrangements

The least case is a non-pencil arrangement of three lines. Every contraction is still rank two with at least two parallel classes, the two section images are distinct, and the circle/carrier construction applies. An old line with only two distinct vertices causes no change: its parallel polygon still has a circular link. Several lines through $g\cap j$ give several markers in a common exact fiber; Section 6 forces all of them onto the section path and Section 7 keeps every resulting component. No assertion here requires distinct contracted labels to remain distinct parallel classes.

### What was and was not checked

This is a uniform mathematical proof from the definitions, not an inference from finite fixtures. No checking program or sampled enumeration was used to establish it. Ordinary cells can have dimension larger than two; all fiber, local-degree, and gluing arguments are formulated for finite polyhedra. The boundary maps are explicit local disk homeomorphisms, not merely maps of degree one. The quotient proof does not assume that an arbitrary equivariant homotopy equivalence comes with a chosen equivariant inverse.

No mathematical gap remains in this assigned marked-puncture derivation. Comparison with the candidate proof is deliberately deferred until after the immutable freeze, and the separate strict Main E reconstruction must also be frozen before any such exposure.
