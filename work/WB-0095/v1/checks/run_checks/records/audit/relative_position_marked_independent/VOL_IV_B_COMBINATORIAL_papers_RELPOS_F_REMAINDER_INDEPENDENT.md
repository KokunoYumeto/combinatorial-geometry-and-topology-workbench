# Strict independent reconstruction of the remaining clauses of Main Theorem F

## Scope and exposure record

**Conclusion: the selected-square embedding, full one-skeleton, fundamental-group kernel, cell counts, equivalence criterion, and blow-down follow from the independently reconstructed E corner geometry and the granted regular extension cells in D.** This record completes the strict independent reconstruction of F together with the earlier marked-puncture report.

This is an AI mathematical derivation by historical/root/convolution_final_referee, GPT-6 Astra Pro / OpenAI / ChatGPT Pro, on 2 December 2026. No separate reasoning-effort setting is exposed. It is not human review or formal certification.

Before this freeze I still had not opened any relative-position candidate manuscript/proof, author handoff, another referee's reconstruction, or audit other than the named statement-only packet. The authorized packet has SHA-256 **5808359ef3c709a33fe375db7ad86e77ceca4f90fa7ecf7ef3761ff2cd3beca5**. The following are my own independent prior records:

* Marked punctures and Möbius attachments: VOL_IV_B_COMBINATORIAL_papers_RELPOS_F_MARKED_INDEPENDENT.md, SHA-256 **19675c7a757c744bce88b9270a74d7a3b7ea7945f4f7c780721c752bdf883961**, frozen at 18:46:55 UTC.
* Main E, including the complete corner classification: VOL_IV_B_COMBINATORIAL_papers_RELPOS_E_INDEPENDENT.md, SHA-256 **70467da4e57ec5d2668ccba5e95d1b0ad066ec5772393fa7097f2ad4f38ea827**, frozen at 19:40:41 UTC.

Both are in audit/relative_position_marked_independent/. The original source supporting the E and marked constructions is Sturmfels and Ziegler (1993), with exact locators and source hashes in those reports. The remaining arguments below are explicit cell constructions and elementary CW topology; they do not cite an unseen proof as evidence.

## 1. A concrete model of the specified band replacement

Let $K$ be the ordinary cubical subcomplex of $\overline T(M)$. By D, its closed ordinary cells embed. A $j$-contact position labels a cube with one coordinate in $[-1,1]$ for each contact. The value $0$ retains that contact; the two ends resolve it to the two sides. The parallel polygon at old line $i$ attaches along its rank-two extension circle.

After subdivision at all coordinate midplanes, every small-cell vertex is the center of a unique original ordinary cell, hence a unique ordinary position. A small ordinary edge connects a position to a resolution of exactly one of its contacts. Conversely, every such resolution is one of these edges. Old labels and the chosen resolution sign distinguish the edge.

There is a useful explicit rectangle model for the inserted band at $i$. For each old flag $(v,e)$, with $v$ an endpoint of $e$ on $i$, take a rectangle with vertices

\[
 U_e^+,\quad S_v^+,\quad S_v^-,\quad U_e^-.
\]

The two sides $U_e^\epsilon S_v^\epsilon$ are the corresponding half-edges of the subdivided parallel polygon boundary. The other sides join opposite normal choices at $e$ and at $v$. Glue these transverse sides for consecutive flags. There are $2n_i$ rectangles. The normal labels reverse after one projective circuit of $i$, so their union is a Möbius band with the required boundary circle. All its vertices are on that boundary; no extra vertex or transverse midpoint is inserted.

This is exactly a band subdivided by the old vertex–edge flags as specified in the statement. It also shows directly that the band contributes $2n_i$ transverse edges and $2n_i$ rectangles. Its collar can be identified with the annulus retained in the original parallel polygon. Different band interiors are disjoint even if their boundary subcomplexes meet in $K$.

## 2. Define the dual embedding on vertices and edges

Put a dual vertex in each polygon of $\mathcal X_2(M)$, and send it to the center of the ordinary cube labelled by that position. This is a bijection onto the vertices of the subdivided $B(M)$.

An ordinary paired side connects a position with one of its contact resolutions. Send its dual edge to the corresponding small ordinary edge. There is exactly one such side for the specified contact and resolution sign; its inverse fan is the same edge from the other end.

An exceptional paired side at $i$ connects $U_e^+$ with $U_e^-$, or $S_v^+$ with $S_v^-$. Send its dual edge to the corresponding transverse band edge. The old label $i$ is retained. Distinct old labels can give distinct edges with the same position endpoints, and they remain distinct edges in the different inserted bands.

Thus the map identifies the entire dual one-skeleton with the entire one-skeleton of $B(M)$. It does not omit edges of a high-dimensional ordinary cube: a midplane subdivision edge has a unique original-cell carrier and varies precisely one contact from $0$ to one chosen endpoint.

## 3. Ordinary squares and the exact adjacency criterion

Every small ordinary square has a unique original-cell carrier. Its four vertices are

\[
 D,\quad D_{v,a},\quad D_{w,b},\quad D_{v,a;w,b},
\]

where $D$ is the position before either resolution, $v,w$ are two distinct contacts of $D$, and $a,b$ specify their chosen resolution ports. All other unresolved coordinates remain $0$ in this carrier. Conversely, every such specified pair determines one small ordinary square. A choice of the two contacts alone does not specify the square; the two resolution signs matter.

By the independent E classification, an ordinary–ordinary corner produces a four-corner orbit with exactly these four position labels and with the same intervening spatial bank preserved at every step. At the most specialized vertex of this orbit, its two events are precisely the selected resolution ports at $v,w$. They are adjacent in the **complete** event cycle, including fans and exceptional intervals.

Conversely, if these two specified resolution ports of $D$ are adjacent in its complete event cycle, they form an ordinary–ordinary corner. Their supports are disjoint, the E opposite-block barrier prevents an intervening event from appearing after a move, and the four-state calculation gives exactly the square above.

Therefore a small ordinary square occurs in the dual quadrangulation if and only if those two specified ports were adjacent before either resolution. This is a geometric correspondence of corners, not a conclusion inferred from matching cell counts.

There is no duplicate square in this correspondence. A position with the two contacts has at least their four resolution ports, so the two specified ports determine at most one corner in its boundary cycle. The E four-state orbit then determines one dual face. Distinct specified pairs or resolution signs give distinct small squares.

## 4. Band rectangles and the embedding on two-cells

The other E corner type is exactly the flag rectangle

\[
 U_e^+,\quad S_v^+,\quad S_v^-,\quad U_e^-.
\]

The ordinary identifications follow the local normal bank. The exceptional endpoint rule preserves $(v,e)$. Thus its attaching cycle agrees, edge for edge, with the corresponding rectangle of Section 1. Every old flag occurs, so every band rectangle is included.

Send each ordinary dual quadrangle homeomorphically onto its selected small square, and each exceptional dual quadrangle homeomorphically onto its band rectangle. The vertex and edge identifications already agree. Different dual two-cells have different target open cells. Both source and target have embedded closed cells in these dimensions, and the E corner calculation excludes additional identifications within any source face.

This defines an injective cellular map of finite complexes. Since the source is compact and the target Hausdorff, it is an embedding. Its image is a subcomplex, contains the full one-skeleton, contains every band rectangle, and has exactly the stated selected ordinary squares. This establishes the geometric inclusion independently of any subsequent counting or van Kampen consequence.

## 5. Cell counts

For a small $k$-cube, let its carrier be the unique original ordinary cell whose relative interior meets its relative interior. If that carrier has $j$ contact coordinates, choose the $k$ varying coordinates and, in each, the half-interval $[-1,0]$ or $[0,1]$. The other $j-k$ coordinates must be $0$; an endpoint value would put the cell in a proper original face and give a different carrier.

Hence the carrier contributes exactly

\[
 2^k\binom jk
\]

small $k$-cells. Summing over original ordinary positions gives

\[
 N_k
  =2^k\sum_{j\ge k}\binom jk c_j(M)
  =\frac{2^k}{k!}F_M^{(k)}(1).                         \tag{1}
\]

In particular, the total number of small ordinary squares is $2F_M''(1)$.

The dual quadrangulation has one face per vertex of $\mathcal X_2(M)$, so by E it has $F_M'(1)+b$ faces. Of these, $2b$ are band rectangles. The number of selected ordinary squares is therefore

\[
 F_M'(1)-b.
\]

Subtracting from the total gives precisely

\[
 2F_M''(1)-F_M'(1)+b                                \tag{2}
\]

unselected ordinary squares. Every additional cell of dimension at least three belongs to the ordinary cubical part, and its number is (1). The bands have dimension two and are already wholly included.

## 6. Fundamental groups

Choose a common base vertex. The embedded dual quadrangulation is connected by E and contains the full one-skeleton of $B(M)$. Thus every loop of $B(M)$ is homotopic to a loop in that graph, proving surjectivity on fundamental groups.

Build $B(M)$ from the embedded dual by attaching exactly the unselected ordinary squares and then all remaining cells in increasing dimension. Each square imposes the relation represented by its attaching boundary, with a path to the common base point. Van Kampen gives the quotient by the normal closure of these loops. Cells of dimension at least three do not change the fundamental group. Consequently

\[
 \ker\bigl(\pi_1(\mathcal X_2(M)^\vee)\to\pi_1(B(M))\bigr)
 =
 \left\langle\!\left\langle
   \partial Q:\ Q\text{ an unselected ordinary square}
 \right\rangle\!\right\rangle.
\]

The number in (2) counts attaching squares. It is not asserted to be the rank of a free kernel or the size of an independent relation set.

## 7. Exactly when the inclusion is an equivalence

If no ordinary position has three contacts, no ordinary position can have more than three either: resolving surplus contacts would produce a three-contact position. Thus the ordinary cubes have dimension at most two. Using the granted identity $b=F_M'(-1)$, the expression in (2) is

\[
 \sum_{j\ge0}j\bigl(2j-3+(-1)^{j-1}\bigr)c_j(M).
\]

The coefficient is zero for $j=0,1,2$ and positive for every $j\ge3$. Hence there are no unselected squares in the no-triple case. There are also no higher cells. All band rectangles and the full one-skeleton were already present, so the inclusion is equality of the specified cell structures.

Conversely, if a three-contact position exists, E gives

\[
 \chi(\mathcal X_2(M)^\vee)
 =1-n-4\sum_{k\ge1}k\,c_{2k+1}(M)<1-n.
\]

The Euler characteristic of $B(M)$ is $1-n$: $\overline T(M)$ has Euler characteristic $1$ by D, and replacing each of its $n$ parallel disks by a band decreases Euler characteristic by one. Equivalently, the independently established marked-puncture theorem gives the same value. Thus the two finite complexes cannot be homotopy equivalent.

This proves both directions. The argument does not infer failure of equivalence merely from the presence of an extra two-cell; higher cells can cancel Euler contributions, so the explicit Euler comparison is needed.

## 8. The continuous blow-down

A Möbius band with its core collapsed to one point is homeomorphic to a disk. To see this directly, its complement of the core is the product of its boundary circle with a radial half-open interval. Collapsing the core fills the missing radial end by the cone point, giving the cone on the boundary circle.

Collapse the core in each inserted band, keep $K$ fixed, and identify the resulting cone disk with the corresponding original parallel polygon through the prescribed boundary homeomorphism. The finitely many band cores are disjoint. These maps agree on all attaching boundaries and therefore give a continuous quotient map

\[
 B(M)\longrightarrow\overline T(M).
\]

Its target cell attachments are precisely the original ones. This is the asserted blow-down.

## 9. Adverse cases and completeness of the scope

* The geometric inclusion was proved before using cell counts. A graph with the correct size would not determine which ordinary squares belong to the surface.
* At a position with more than two contacts, the square criterion uses the complete event cycle and the two specified resolution ports. It does not include every pair of contacts automatically.
* Different exceptional old labels are retained even when their edge endpoints are the same ordinary positions.
* The $n_i=2$ case still has two different old edges at a vertex. The flag subdivision distinguishes them, so the band rectangle count is $2n_i$ without collapsing flags.
* The unique-carrier argument prevents multiple counting of small cubes lying in boundaries of larger original cubes.
* The alternating six-line example is a useful check of the cell dimensions. From $F_6=74+132t+57t^2+4t^3$ and $b=30$, there are $276$ small ordinary squares, $228$ selected ordinary squares, $48$ omitted squares, and $32$ small three-cubes. The Euler difference is $48-32=16$, matching the difference between crosscap numbers $23$ and $7$. The $48$ boundary loops need not be independent relations.
* In the three-line case there are no ordinary squares, $F_M'(1)=b=6$, and the $12$ band rectangles account for all dual faces. The inclusion is equality, as the theorem states.

No remaining mathematical gap is identified in these clauses. Together with the frozen marked-puncture proof, this completes the strict independent reconstruction of **all** clauses of Main F. The full Main E/F candidate-proof comparison may now begin after the accompanying freeze is recorded.

## Reference

Sturmfels, B., & Ziegler, G. M. (1993). Extension spaces of oriented matroids. *Discrete & Computational Geometry, 10*, 23–45. https://doi.org/10.1007/BF02573961
