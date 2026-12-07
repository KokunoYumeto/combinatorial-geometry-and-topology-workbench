# Independent reproof: three regular-figure targets

**Author/checker:** GPT-6 Astra Pro. The separate reasoning-effort setting is not exposed. No human check is claimed.

**Date:** 2 December 2026.

**Classification:** Independent reconstruction from definitions and statement-only conclusions. This is a new task, separate from the earlier conformal-paper targeted referee reading.

## 1. Scope, independence, and disposition

I read the definitions, matrices, parameters, and candidate conclusions in MAIN_STATEMENTS_ONLY.md, then developed the arguments and executable delivered here. Before completing this reconstruction I did not read a ring-paper proof, an existing ring audit, an old integral/F5/78 program, ADJOINT_ALL_ODD_PROOF_AUDIT, or PREPARATION_HANDOFF. I did not consult external literature for these reconstructions. The parent identified a suspected interchange of the final two golden labels; the identification below is derived from the matrices themselves. No proof of the all-odd adjoint theorem or polygon functor is included or claimed.

The frozen statement input is STATEMENT_INPUT.md, SHA256:

    9dbce585367129b76b3bb6a6327f26519931186eab1e3d0ec71ebf27fb2069d1

The mathematical disposition is:

1. The F5 weak-configuration theorem is correct. A direct geometric proof below gives all counts, the group of order 300, and the disconnected vertex residues.
2. The 78-vertex folded-incidence theorem is correct for the four supplied projective matrices. Exact exhaustive enumeration establishes the finite incidence assertions. An explicit outer involution supplies the three flag changes, and the coordinate-simplex realization proves the assertion over every nonzero ring.
3. The nine integral-model theorem, including all numerical entries and maximal shortest-word lengths, is correct after interchanging the names in its final two rows:
   - \((a,b)=(t,t')\) gives \(\{5,5/2\}\), the **great dodecahedron**.
   - \((a,b)=(t',t)\) gives \(\{5/2,5\}\), the **small stellated dodecahedron**.

The universal assertions for the integral models are proved by 6,457 explicit unit-ideal identities, not inferred from a sample of residue characteristics. The program performs exact arithmetic and exhaustive finite enumeration; it uses no randomized tests, floating-point tolerances, CAS tables, or precomputed group databases. This is a mathematical argument with an exact computational part, not a proof-assistant formalization.

## 2. A general flag argument used in all three proofs

The convention on automorphisms is essential: each automorphism must give one global permutation of each specified selected set. It is not enough to preserve a union of subschemes component by component.

In a thin incidence structure of ranks \(0,1,2\), each full flag has a unique neighbor obtained by changing any one rank. Therefore a combinatorial automorphism fixing one full flag fixes all its neighbors. If the full-flag graph is connected, induction along paths shows that it fixes every flag and hence every member occurring in a flag.

For an affine configuration whose selected points contain an affine frame, an affine transformation fixing every selected point is the identity. Consequently the full affine automorphism group acts freely on full flags.

Suppose a generated subgroup acts transitively on all full flags and the chosen generators change precisely ranks \(0,1,2\) of a base flag. Applying a group element to each of those three adjacencies shows that multiplying a flag by a generator moves along a flag-graph edge. Every group word is therefore a path from the base flag; transitivity implies connectivity. The full affine group then acts freely, and its subgroup already acts transitively. Thus the subgroup is the full affine automorphism group.

This argument remains valid over an arbitrary nonzero commutative ring when selected members and incidences survive base change and the affine frame survives. It rules out extra affine automorphisms involving nilpotent coefficients. It also explains why the global-permutation convention is sufficient over disconnected rings.

## 3. Direct proof of the 25-vertex example over F5

All calculations in this section take place in \(\mathbf F_5\).

### 3.1. The invariant paraboloid and its affine-plane coordinates

Let

\[
 Q(x,y,z)=x^2+y^2+z^2-xy-xz-yz-x-y-z.
\]

For fixed \(y,z\), the two roots in the \(x\)-variable of this quadratic have sum \(1+y+z\). Hence \(s_0\), which replaces \(x\) by \(1+y+z-x\), preserves \(Q\). The other two generators permute coordinates, so they also preserve \(Q\).

Put

\[
 u=x-z,\qquad v=y-z,\qquad w=z,\qquad
 q(u,v)=u^2-uv+v^2.
\]

Then

\[
 Q=q(u,v)-u-v-3w.
\]

The coefficient 3 is invertible. Thus \(Q=0\) is the graph

\[
 w=\frac{q(u,v)-u-v}{3}
\]

over all 25 points of \(\mathbf F_5^2\).

The quadratic form \(q\) is anisotropic. If \(v\ne0\), a nonzero solution of \(q(u,v)=0\) would make \(u/v\) a root of \(T^2-T+1\), whose discriminant \(2\) is a nonsquare in \(\mathbf F_5\). If \(v=0\), the equation gives \(u=0\).

On the \((u,v)\)-plane the three transformations are

\[
 R_0(u,v)=(1-u+v,v),\quad
 R_1(u,v)=(v,u),\quad
 R_2(u,v)=(u-v,-v).
\]

Their linear parts preserve \(q\). In particular \(R_1,R_2\) are linear, and

\[
 R_0R_2(\xi)=e_1-\xi.
\]

### 3.2. The group has order 300 and the vertex orbit is the graph

Let \(S=\langle R_1,R_2\rangle\). Both generators are involutions and their product has order 3. Its six matrices are distinct, so \(S\cong S_3\). The \(S\)-orbit of \(e_1\) is

\[
 \{e_1,e_2,(-1,-1)\}.
\]

Conjugating the map \(\xi\mapsto e_1-\xi\) by these linear transformations gives \(\xi\mapsto c-\xi\) for each of those three vectors \(c\). Products of two such maps are translations by differences of the corresponding vectors. The differences

\[
 (1,-1),\qquad (2,1)
\]

have determinant \(3\ne0\) in \(\mathbf F_5\). They generate all translations of \(\mathbf F_5^2\).

Removing the translation from \(R_0R_2\) supplies \(-I\). It is not in \(S\), since it sends \(e_1\) outside the displayed three-element orbit. Thus the linear subgroup

\[
 L=\langle S,-I\rangle=S\times\{\pm I\}
\]

has order 12. Conversely the linear part of \(R_0\) is \(-R_2\), so every generator belongs to the affine isometry group \(\mathbf F_5^2\rtimes L\). We have proved equality:

\[
 \langle R_0,R_1,R_2\rangle
 =\mathbf F_5^2\rtimes L,\qquad |\langle R_0,R_1,R_2\rangle|=25\cdot12=300.
\]

The action of the original affine group on these two coordinates is faithful. Every original generator preserves \(Q\); if a group element fixes \(u,v\) identically, the expression \(Q=q(u,v)-u-v-3w\) forces it to fix \(w\) too.

Translations make the orbit of the origin project onto all 25 pairs \((u,v)\). Since the original orbit lies on \(Q=0\), it is exactly the displayed graph. Hence \(|V|=25\).

The points \(0,e_1,e_2,e_3\) in the original three-dimensional coordinates all lie on \(Q=0\). They form an affine frame.

### 3.3. Edges are the unit-distance pairs

The six vectors with \(q(d)=1\) are

\[
 U=\{(1,0),(1,1),(0,1),(-1,0),(-1,-1),(0,-1)\}.
\]

They are exactly the \(L\)-orbit of \(e_1\). The image of the base edge is therefore a pair of vertices whose \((u,v)\)-coordinates differ by a vector in \(U\), and every such pair occurs.

The original \(x\)-axis meets \(Q=0\) in \(x^2-x=0\), namely its two points \(0,e_1\). Thus every selected line has precisely its two stated selected endpoints. The endpoint pair determines the line over the field, so there are

\[
 |E|=\frac{25\cdot6}{2}=75
\]

distinct selected lines.

### 3.4. Faces are the unit circles

Write \(B\) for the polar form of \(q\):

\[
 B((u,v),(r,s))=2ur-us-vr+2vs.
\]

Since \(B((u,v),(1,1))=u+v\) and \(q(1,1)=1\), the intersection of \(z=0\) with the paraboloid is the circle

\[
 q\bigl((u,v)-(1,1)\bigr)=1.
\]

The affine isometry group sends this to all 25 circles

\[
 C_c=\{\xi:q(\xi-c)=1\},\qquad c\in\mathbf F_5^2.
\]

These circles are sections of 25 distinct affine planes. Indeed their supporting planes, in the coordinates \((\xi,w)\), have equations

\[
 3w+u+v-B(\xi,c)+q(c)-1=0.
\]

The coefficient of \(w\) is the fixed unit 3. Equality of two such planes implies equality of the linear forms \(B(\,\cdot\,,c)\); nondegeneracy of \(B\) then gives equality of the centers. Hence \(|F|=25\), and every face has six selected vertices. Distinct planes have different selected vertex sets: their intersection has at most five points, whereas each of these sets has six.

For the base pair \(0,e_1\), a circle center \(c=(r,s)\) must satisfy

\[
 q(c)=q(c-e_1)=1.
\]

Subtracting gives \(2r-s=1\). Substituting \(s=2r-1\) into \(q(c)=1\) gives \(3r(r-1)=0\). Thus the two centers are

\[
 c=(0,-1),\qquad c=(1,1).
\]

There are exactly two selected planes through each selected edge.

For an incident vertex and circle, translate the center to the origin and use \(L\) to put the vertex at \(e_1\). Its neighbors on the circle at unit distance are exactly \((1,1)\) and \((0,-1)\). Hence precisely two selected edges lie between any incident vertex and plane.

The ordinary edge graph on a circle is the six-cycle whose successive vertices are the listed elements of \(U\). Thus each face residue is a connected bipartite twelve-cycle.

### 3.5. Flags, residues, and stabilizers

There are

\[
 25\cdot6\cdot2=300
\]

full flags.

The base flag consists of the vertex 0, the edge direction \(e_1\), and the circle center \((1,1)\). A group element fixing this flag must first fix the vertex and therefore lie in \(L\). It must then fix \(e_1\) and \((1,1)\). These are independent vectors, so it is the identity. The group of order 300 has a 300-element orbit on the 300 flags and is regular.

The original generators are the three rank changes:

- \(s_0\) changes the endpoint of the base \(x\)-axis while preserving that line and \(z=0\).
- \(s_1\) fixes 0 and \(z=0\) and changes the \(x\)-axis to the \(y\)-axis.
- \(s_2\) fixes 0 and the \(x\)-axis and changes \(z=0\) to \(y=0\).

The general argument in Section 2 proves flag connectivity and identifies this group with the full affine automorphism group.

At 0, the selected edges are indexed by \(d\in U\), and the selected planes are indexed by centers \(c\in U\). Their incidence condition is

\[
 q(d-c)=1.
\]

It is the adjacency relation of the six-cycle on \(U\), with one copy of \(U\) for lines and another for planes. The resulting bipartite double cover of an even six-cycle has two components, each a six-cycle: even-indexed line vertices connect to odd-indexed plane vertices, and vice versa.

Finally,

\[
 K_{\{0\}}=L,\quad |K_{\{0\}}|=12.
\]

The subgroup \(\langle s_1,s_2\rangle\) consists of all permutations of the three original coordinates and has order 6. It is contained in the vertex stabilizer, so the map \(G/P_{\{0\}}\to G/K_{\{0\}}\) has fibers of size \(12/6=2\).

### 3.6. Arbitrary nonzero F5-algebras

A nonzero homomorphism from \(\mathbf F_5\) into a nonzero \(\mathbf F_5\)-algebra sends every nonzero field coefficient to a unit. All incidence conditions here are exact zero conditions on finite lists of field coefficients in affine coordinates. A nonincidence has a nonzero coefficient, which remains a unit. Distinct selected points also have a nonzero coordinate difference. Distinct selected lines and planes remain distinct because their selected vertex sets are distinct and all point incidences remain unchanged.

The affine frame persists. The combinatorial flag argument therefore identifies the same 300 distinct generated transformations with the full affine group after every nonzero base change. This proves the complete stated F5 theorem, including its nonreduced and disconnected bases.

## 4. The 78-vertex folded incidence structure

### 4.1. Exact projective arithmetic and the finite construction

All four initial matrices are exactly those in the statement, with multiplication acting on the rightmost matrix first:

\[
 x=\begin{pmatrix}0&1\\12&0\end{pmatrix},\quad
 y=\begin{pmatrix}1&2\\5&11\end{pmatrix},\quad
 z=(xy)^{-1},\quad
 a=\begin{pmatrix}1&10\\5&12\end{pmatrix}.
\]

A nonzero projective matrix is represented uniquely by scaling its first nonzero entry to 1. The program enumerates every invertible \(2\times2\) matrix over \(\mathbf F_{13}\) and deduplicates these canonical representatives.

There are \((13^2-1)(13^2-13)\) invertible matrices: choose a nonzero first column and a second column outside its 13-element span. Dividing by the 12 nonzero scalar multiples gives

\[
 |\operatorname{PGL}_2(\mathbf F_{13})|=13(13^2-1)=2184.
\]

The determinant square class is unchanged by scalar multiplication. Its two classes have equal size, so the projective determinant-square subgroup has order 1092. It is precisely \(\operatorname{PSL}_2(\mathbf F_{13})\), since a matrix with square determinant can be scaled to determinant 1.

Starting from the identity and repeatedly multiplying by \(x,y\), the fresh enumeration reaches exactly these 1092 projective matrices. It also checks

\[
 |x|=2,\quad |y|=3,\quad |z|=7,\quad |a|=2,\quad
 a\notin Z=\langle z\rangle,\quad aZa^{-1}=Z.
\]

Thus \(K=\langle z,a\rangle\) has order 14. The 156 original vertices are the cosets \(gZ\). Since \(a\) normalizes \(Z\), the prescribed pairing is well defined, and its pairs are precisely the fibers of

\[
 G/Z\longrightarrow G/K.
\]

There are 78 folded vertices.

No incidence count is assumed in the enumeration. It forms the original edge and triangle sets, projects their vertex subsets, and then compares the actual resulting sets. It finds:

| Objects | Before folding | After folding |
|---|---:|---:|
| Vertices | 156 | 78 |
| Edges | 546 | 546 |
| Triangles | 364 | 364 |

Every projected edge has two distinct vertices and every projected triangle has three. All three pairs in every triangle are selected edges. Every edge is in precisely two triangles. Hence the number of full flags is

\[
 364\cdot3\cdot2=2184.
\]

The actual original/folded edges and faces, coset representatives, and complete permutations are supplied in ring_finite_witnesses.json. This includes the data needed to inspect each finite assertion.

### 4.2. An outer involution and the flag-changing generators

A projective matrix that commutes with \(x\) projectively and inverts \(z\) can be found by solving linear equations in its four entries. The resulting choice is

\[
 C=\begin{pmatrix}1&11\\11&12\end{pmatrix}.
\]

Direct multiplication gives \(C^2=5I\). Its determinant is \(8\), a nonsquare modulo 13, so \(C\) is outside the determinant-square subgroup. Conjugation

\[
 \sigma(g)=CgC^{-1}
\]

is an involutive automorphism of \(G\). Direct finite arithmetic verifies

\[
 \sigma(x)=x,\qquad \sigma(z)=z^{-1},\qquad \sigma(K)=K.
\]

It is an outer automorphism: the only projective matrix centralizing all of \(G\) is the identity. To see the latter, centralize the two determinant-one unipotent matrices with off-diagonal entry 1; their nonzero trace forces projective commutation to be ordinary commutation, and their common matrix centralizer is scalar. Thus conjugation by \(C\notin G\) cannot coincide with conjugation by an element of \(G\).

It acts on \(G/K\) by \(gK\mapsto\sigma(g)K\). For left multiplication \(L_h(gK)=hgK\), set

\[
 s_2=\sigma,\qquad s_0=L_x\sigma,\qquad s_1=L_z\sigma.
\]

They are involutions, and

\[
 s_0s_2=L_x,\qquad s_1s_2=L_z,\qquad
 s_0s_1=L_{xz^{-1}}=L_y.
\]

In particular their face and vertex products have orders 3 and 7.

Use the base flag

\[
 v=K,\quad e=\{K,xK\},\quad f=\{K,yK,y^2K\}.
\]

Since \(xy=z^{-1}\in K\), this is an incident flag. The explicit vertex permutations verify that \(s_i\) changes precisely its rank \(i\) in this flag. They also verify that each \(s_i\) preserves the complete selected edge and triangle sets.

For clarity, the geometric mechanism for the face change can also be seen from the relations. One has \(\sigma(f)=xf\), so \(L_x\sigma\) fixes \(f\); and \(zx=y^{-1}\), so \(L_z\sigma\) also fixes \(f\). The finite check confirms the required changes are distinct after folding.

Enumerating the permutations generated by \(s_0,s_1,s_2\) gives 2184 distinct permutations of the 78 vertices. Their orbit of the base flag is the entire set of 2184 flags. Consequently their action is regular and the full-flag graph is connected.

This calculation supplies a finite proof of faithfulness of the action; no simplicity theorem or classification of finite simple groups is being imported.

### 4.3. Links and the two partial-flag fibers

For each of the 78 vertices \(v\), form the ordinary link: its vertices are neighbors \(w\) for which \(\{v,w\}\) is an edge, and its edges are the pairs \(\{u,w\}\) from triangles \(\{v,u,w\}\). The program constructs the entire link for every \(v\), checks that every link vertex has degree 2, and computes its connected components. Each has exactly two components of seven vertices each. Since the graph is simple, both components are seven-cycles.

The bipartite line–plane residue is the subdivision of that ordinary link; it consists of two fourteen-cycles. The program additionally builds this bipartite graph directly and obtains the same component sizes.

There are 28 full flags through each vertex, so the vertex stabilizer of the regular group has order 28. The subgroup \(\langle s_1,s_2\rangle\) has order 14. This is also immediate from its two involutions and their product of odd order 7: it is the dihedral group of order 14. Therefore

\[
 |K_{\{0\}}|=28,\qquad |P_{\{0\}}|=14,\qquad
 [K_{\{0\}}:P_{\{0\}}]=2.
\]

### 4.4. The universal coordinate-simplex realization

For any nonzero commutative ring \(R\), let

\[
 X_R=\left\{(t_1,\ldots,t_{78})\in R^{78}:\sum_i t_i=1\right\}.
\]

The 78 coordinate sections form an affine frame: after choosing the last one as origin, the 77 differences \(e_i-e_{78}\) form a basis of the translation module.

The affine span of a subset of coordinate sections is characterized by vanishing of every coordinate outside that subset. In particular:

- A selected coordinate vertex lies on an edge line or face plane exactly when its label belongs to the corresponding pair or triple.
- An edge line lies in a face plane exactly when its pair is contained in the triple.
- Distinct pairs or triples give distinct selected subspaces.

These assertions hold over every nonzero ring because the obstructing coordinate for a nonincidence is exactly 1. They survive every further nonzero base change.

Every permutation of the coordinate sections extends uniquely to an affine automorphism of \(X_R\), by the same permutation of the 78 coordinates. Conversely every affine automorphism preserving the selected vertices is determined by that permutation. Thus affine automorphisms of the selected configuration are exactly combinatorial automorphisms of the finite incidence structure.

The thin, connected flag structure already has a subgroup regular on 2184 flags. By Section 2 the full group has exactly 2184 elements. This proves the theorem over arbitrary nonzero rings, including its dimension \(77>3\), residue, and two-element-fiber assertions. It makes no claim that these affine permutation involutions are rank-one reflections.

## 5. The nine models over Z and the golden ring

### 5.1. Exact arithmetic and exhaustive closure

Let

\[
 \mathcal O=\mathbf Z[t]/(t^2+t-1),\qquad t'=-1-t.
\]

The monic quadratic relation gives the unique integral representation \(a+bt\). Multiplication is

\[
 (a+bt)(c+dt)=(ac+bd)+(ad+bc-bd)t.
\]

Every program coefficient is such a pair of integers, with second coefficient zero for \(\mathbf Z\). There is no embedding into floating-point real numbers during enumeration.

The three affine transformations are represented by homogeneous \(4\times4\) matrices acting on the column vector \((x,y,z,1)\). The program verifies that each is an involution. Starting with the identity, it appends every previously unseen product of a known element with one of the three generators. A completed list is closed under the generators and consists of words in them. It is therefore exactly the generated group. Reversing a word gives its inverse, which is checked by exact multiplication.

This is breadth-first enumeration: every appended word has length one greater than the word of its parent, and parents are processed in nondecreasing length. The first word recorded for each matrix therefore has minimum length. Thus the maximum of these lengths is exactly the requested \(L\), not an upper bound from an arbitrary presentation.

The search has an independent guard at 10,000 elements; no target order is used to stop or prune the search. All nine enumerations terminate by closure at the reported order.

### 5.2. Enumerating genuine affine subspaces

Let \(H_v,H_e,H_f\) be the stabilizers of 0, the \(x\)-axis, and \(z=0\). For an affine matrix \(g\), they are recognized directly:

- \(g\in H_v\) exactly when its three translation entries vanish.
- \(g\in H_e\) exactly when the \(y,z\) coordinates of the translation and of its \(x\)-direction column vanish.
- \(g\in H_f\) exactly when the \(z\) coordinates of its translation and its \(x,y\)-direction columns vanish.

These conditions express containment of the corresponding coordinate subspace in itself. Because the affine transformation is invertible, its linear part has block triangular form with an invertible diagonal block on the coordinate subspace. Thus containment here is equality, even over a commutative ring.

The actual orbit members are indexed by the left cosets \(gH_v,gH_e,gH_f\), formed by multiplying stabilizer elements on the right of each representative. This avoids numerical row reduction or division by a coefficient that might cease to be invertible after a specialization.

For vertex representative \(p\), line representative \(e\), and plane representative \(f\), incidence is tested by the following exact residual coefficients:

\[
\begin{array}{c|c}
\text{Incidence}&\text{Residuals that must vanish}\\ \hline
p(0)\in e(\text{\(x\)-axis})&
  \text{\(y,z\) translation entries of }e^{-1}p\\
p(0)\in f(z=0)&
  \text{\(z\) translation entry of }f^{-1}p\\
e(\text{\(x\)-axis})\subset f(z=0)&
  \text{\(z,x\) linear entry and \(z\) translation entry of }f^{-1}e.
\end{array}
\]

These are coefficient equalities in the polynomial coordinates of the relative affine subspace. They express containment of the closed subspaces, not merely agreement on a finite set of rational points. The program computes every one of these residual lists for every possible pair, rather than only testing incidences predicted by a presumed polyhedron.

### 5.3. Universal nonincidence is a unit-ideal question

Suppose residuals \(r_1,\ldots,r_m\in A\) express a nonincidence over \(A\). It remains a nonincidence after every map \(A\to R\) with \(R\ne0\) if their ideal is the unit ideal. An explicit identity

\[
 c_1r_1+\cdots+c_mr_m=1
\]

proves this: the vanishing of all images would give \(1_R=0\).

The criterion is exact. If the residual ideal is proper, the nonzero quotient by that ideal is a base change in which the incidence occurs. The same argument applies to the coordinate differences of two distinct selected vertices.

Over \(\mathbf Z\), the extended Euclidean algorithm finds these identities. Over \(\mathcal O\), the ideal generated by \(r_i=a_i+b_it\) is, as a lattice in \(\mathbf Z^2\), generated by

\[
 r_i=(a_i,b_i),\qquad tr_i=(b_i,a_i-b_i).
\]

For two lattice columns \(u=(a,b)\), \(v=(c,d)\), one has

\[
 (ad-bc)(1,0)=d\,u-b\,v.
\]

Taking an extended-gcd combination of their \(2\times2\) determinants therefore constructs the coefficient vector for 1 whenever those determinants generate \(\mathbf Z\). The program assembles the coefficients of the \(r_i\) and \(tr_i\) back into coefficients in \(\mathcal O\), and verifies the resulting identity by exact multiplication.

There are two important distinct checks:

1. Every pair of distinct selected vertices has a unit-ideal coordinate difference.
2. Every nonincident point–line, point–plane, and line–plane pair has a unit-ideal residual list.

The program supplies one explicit identity for each such pair. It also verifies that distinct lines have distinct selected endpoint sets and distinct planes have distinct selected vertex sets. Hence lines or planes cannot coalesce after base change: their point incidences, already proved permanent, distinguish them.

No localization or inversion of a prime occurs in this procedure.

### 5.4. Results of the exhaustive calculation

The corrected table is as follows. The residue columns give the length of the single bipartite cycle; every residue at the corresponding rank was checked, not only the base residue.

| Configuration | \(A;(a,b)\) | \(V\) | \(E\) | \(F\) | \(|G|\) | \(L\) | Vertex residue | Face residue | Unit identities |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Tetrahedron | \(\mathbf Z;(-1,-1)\) | 4 | 6 | 4 | 24 | 6 | 6 | 6 | 34 |
| Cube | \(\mathbf Z;(0,-1)\) | 8 | 12 | 6 | 48 | 9 | 6 | 8 | 172 |
| Octahedron | \(\mathbf Z;(-1,0)\) | 6 | 12 | 8 | 48 | 9 | 8 | 6 | 159 |
| Icosahedron | \(\mathcal O;(-1,t)\) | 12 | 30 | 20 | 120 | 15 | 10 | 6 | 1,086 |
| Dodecahedron | \(\mathcal O;(t,-1)\) | 20 | 30 | 12 | 120 | 15 | 6 | 10 | 1,210 |
| Great icosahedron | \(\mathcal O;(-1,t')\) | 12 | 30 | 20 | 120 | 15 | 10 | 6 | 1,086 |
| Great stellated dodecahedron | \(\mathcal O;(t',-1)\) | 20 | 30 | 12 | 120 | 15 | 6 | 10 | 1,210 |
| **Great dodecahedron** | \(\mathcal O;(t,t')\) | 12 | 30 | 12 | 120 | 9 | 10 | 10 | 750 |
| **Small stellated dodecahedron** | \(\mathcal O;(t',t)\) | 12 | 30 | 12 | 120 | 9 | 10 | 10 | 750 |

The total number of explicit unit identities is 6,457. Their coverage can be checked numerically: each row contributes

\[
 \binom{|V|}{2}+|V||E|+|V||F|+|E||F|-6|E|.
\]

Indeed there are \(2|E|\) incidences of each of the three cross-rank types in these thin structures. Thus the count covers all point distinctions and every nonincidence, with no omission hidden in a sampling step.

For each row the program verifies:

- exactly two selected endpoints on every selected line;
- exactly two selected planes through every selected line;
- exactly two intermediate selected lines for every incident selected point and plane;
- extension of incident partial flags;
- equality between the entire set of actual geometric flags and the orbit of the base flag;
- equality between the number of flags and the number of generated matrices;
- that the three given generators change precisely their assigned ranks;
- degree two and connectedness of every vertex and every face residue.

The complete matrices, shortest words, subspace representatives, and incidence lists are in ring_finite_witnesses.json. Each universal nonincidence identity, with its precise object indices and residual coefficients, is in ring_incidence_certificates.json.

### 5.5. Why the full automorphism assertion follows over every ring

Independently of \(a,b\), the point orbit contains

\[
 0,\qquad s_0(0)=e_1,\qquad s_1s_0(0)=e_2,\qquad
 s_2s_1s_0(0)=e_3.
\]

Thus it contains an affine frame after every nonzero base change.

All selected objects and incidences remain distinct and unchanged by the preceding unit identities. The same group words therefore act on the same finite flag structure. No two original group elements can become equal after base change: if they did, they would give the same base flag, contradicting the original regular action and the permanence of its three members.

The generated group over the new ring is consequently isomorphic to the original \(G_A\). Its action on flags is still transitive, and the original generators remain the three rank changes. Section 2 makes the flag graph connected and bounds the full affine automorphism group by its flag count. Since the generated group attains that count, the natural map

\[
 G_A\longrightarrow\operatorname{Aut}_R(V,E,F)
\]

is an isomorphism. The combinatorial residue calculations are also unchanged. This establishes every universal clause of the integral-model theorem.

### 5.6. Determining the last two rows from the matrices

On the base face \(z=0\), the actual product \(s_0s_1\) is

\[
 (x,y)\longmapsto(1+ax-y,x),
\qquad
 M_{\mathrm{face}}=
 \begin{pmatrix}a&-1\\1&0\end{pmatrix}.
\]

Its determinant is 1 and its trace is \(a\). This formula is obtained from the supplied generators, without using either row name.

Under the real embedding

\[
 t=\frac{\sqrt5-1}{2}=2\cos(2\pi/5),\qquad
 t'=-1-t=2\cos(4\pi/5),
\]

the corresponding eigenvalue angles are \(2\pi/5\) and \(4\pi/5\). A finite real affine group has a fixed point by averaging an orbit and preserves a positive-definite inner product by averaging any positive-definite inner product. Thus this trace calculation identifies the actual regular face traversal: \(a=t\) traverses the convex pentagon, whereas \(a=t'\) traverses the pentagram.

For the vertex turn, direct multiplication gives

\[
 \chi_{s_1s_2}(X)=(X-1)(X^2-bX+1).
\]

It therefore gives the corresponding vertex-figure turns \(5\) for \(b=t\) and \(5/2\) for \(b=t'\). Consequently

\[
 (t,t'):\ \{5,5/2\},\qquad
 (t',t):\ \{5/2,5\}.
\]

These are the great dodecahedron and small stellated dodecahedron, respectively. Their counts and their shortest-word lengths require no alteration; only the names in the supplied table are interchanged.

### 5.7. The small characteristic and nonreduced fibers

Modulo 2, \(T^2+T-1\) becomes \(T^2+T+1\), which has no root in \(\mathbf F_2\). Modulo 3 the same quadratic has no root in \(\mathbf F_3\). Hence

\[
 \mathcal O/2\cong\mathbf F_4,\qquad
 \mathcal O/3\cong\mathbf F_9.
\]

Modulo 5,

\[
 T^2+T-1=(T-2)^2.
\]

With \(\epsilon=t-2\), this gives

\[
 \mathcal O/5\cong\mathbf F_5[\epsilon]/(\epsilon^2),\qquad
 t=2+\epsilon.
\]

The program directly checks that this 25-element ring has five nonunits and that \(\epsilon\ne0\) while \(\epsilon^2=0\). It also reduces every generated matrix and selected point of every row modulo 2, 3, and 5 and finds the expected number of distinct matrices and points. These reductions are controls; the unit identities already establish the result for all nonzero base rings.

At the further specialization \(t=2\) in \(\mathbf F_5\), one has \(t'=2\), and all three generating matrices for the final two rows coincide. This explicitly falsifies a stronger claim that different rows always remain different. It does not collapse any members within a row.

## 6. Computational controls and reproducibility

### 6.1. Positive controls

The executable includes the following independently recognizable cases:

| Control | Verified result |
|---|---|
| Tetrahedron | Four vertices, all six pairs as edges, and all four triples as faces |
| Cube | Boolean vertices \(\{0,1\}^3\), with precisely Hamming-distance-one edges |
| Projective enumeration over \(\mathbf F_3\) | \(|\operatorname{PSL}_2|=12,\ |\operatorname{PGL}_2|=24\) |
| Projective enumeration over \(\mathbf F_5\) | \(|\operatorname{PSL}_2|=60,\ |\operatorname{PGL}_2|=120\) |
| Integer ideal \((2,3)\) | Explicit unit-ideal certificate |
| Golden ideal \((2,t-2)\) | Explicit unit-ideal certificate although neither generator is a unit |

### 6.2. Deliberately false controls

The same machinery correctly rejects:

| False assertion or invalid certificate request | Observed reason for rejection |
|---|---|
| \((2,4)\) is the unit ideal in \(\mathbf Z\) | Extended gcd is 2 |
| \((5,t-2)\) is the unit ideal in \(\mathcal O\) | It has the nonzero quotient \(t=2\) in \(\mathbf F_5\) |
| The weak F5 vertex residue is connected | Computed components are \(6,6\) |
| The folded 78-vertex ordinary link is connected | Computed components are \(7,7\) |
| The two final golden rows remain different under every specialization | Their three generators coincide at \(t=2\) in \(\mathbf F_5\) |

The last three controls explicitly attempt the false condition and require its assertion to fail. The executable refuses optimized Python mode, which would disable assertions.

### 6.3. Empty-folder replay

The replay procedure first created a new empty directory and recorded that it contained no files. It copied exactly one delivered input, ring_reproof.py, into that directory. It then ran

~~~bash
python -I -S ring_reproof.py
~~~

Python isolated mode excludes incidental project/user path configuration, and the site module and site packages were disabled. The program imports only Python standard-library modules.

The process exited with status 0 and empty stderr. Its stdout was identical to its result JSON. All three generated artifacts were byte-identical to the first completed run:

| Artifact | Bytes | SHA256 |
|---|---:|---|
| ring_incidence_certificates.json | 526,664 | 033cb3191ccdc23c760c4f47503012306818b399a8b06154b44734700f235be0 |
| ring_finite_witnesses.json | 748,601 | 0e792b7e5a9499e2d092c0481160cc2bb445678210598c043781574cb5adcdc8 |
| ring_reproof_results.json | 9,135 | 8f9c03e0f72c89130fc64c97328d7320b1ef986ae04f96f8175952e0e3ac017c |

The executable used in both runs has SHA256:

    39ecf2facbb627c6b60569ce6b86a53c57021e99160ca2bd3a626a02f55c01cd

The recorded runtime was Python 3.12.16 on Linux. Exact command, version, input inventory, output comparisons, source-exposure declaration, and completion time are in REPLAY_AND_EXPOSURE.json. The script replay_from_empty.py repeats the procedure and refuses to reuse an already existing rerun directory.

## 7. Completion statement and boundaries

The three requested old targets have now been independently reconstructed from their definitions. The only required correction found is the interchange of the names in the last two golden rows. The F5 proof is direct; the 78-vertex and nine integral-model proofs combine explicit mathematical arguments with fully supplied, exact finite enumeration and certificates.

This record does not verify historical transcription, priority, or the attribution of these constructions to a particular primary passage. It does not certify proofs or exposition in a manuscript that I have deliberately not read for this task. It does not certify the all-odd adjoint theorem or polygon-functor theorem. It supplies the independent mathematical reproof gate requested for these three specified targets.

