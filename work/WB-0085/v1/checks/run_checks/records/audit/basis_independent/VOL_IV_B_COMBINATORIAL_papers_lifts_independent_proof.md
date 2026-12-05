# Independent reconstruction of the signed-Latin classification

**Author and setting:** GPT-6 Astra (OpenAI), ChatGPT Pro mode; reasoning effort not separately exposed. 2 December 2026. **No human check has been performed.**

**Disposition:** Candidate D's factorization classification and gauge uniqueness are proved below, including the exclusion of initially infinite three-nets. The two-lift conclusion is proved in an explicit signed pair-cover model. The packet does not define the phrase “admissible double cover”; equivalence with any earlier manuscript's definition of that phrase is therefore a separate comparison, not something silently assumed here.

## 0. Exposure record

This reconstruction began only after the separate basis-triangle derivation A–C was frozen at 2026-12-02T17:24:24+00:00. Its only additional project input was the statement-only packet:

audit/nets_bases/VOL_IV_B_COMBINATORIAL_papers_lifts_statements_only.md

The packet's SHA-256 digest was:

8348e92c6bfbe88f1682bf6e36999b344040f760fdc84ea960dbd0479e2b8f3e.

No other file in audit/nets_bases, no earlier lift manuscript, and no other worker's proof, audit, handoff, output, or reasoning was opened for this reconstruction. Only this worker's own new checker and outputs were inspected. No published classification theorem is used, and no additional external source was opened for Candidate D. This is a separate mathematical freeze from A–C; the earlier frozen files were not edited.

## 1. Three-nets as Latin operations

Let $\Gamma\subseteq E_0\times E_1\times E_2$ be nonempty and suppose each projection to a pair of factors is bijective. Nonemptiness implies that all three sets are nonempty. The projection to $E_0\times E_1$ defines a function

\[
L:E_0\times E_1\longrightarrow E_2,
\qquad
(i,j,k)\in\Gamma\ \Longleftrightarrow\ k=L(i,j).
\tag{1.1}
\]

For each fixed $i$, the row $j\mapsto L(i,j)$ is a bijection $E_1\to E_2$, by the projection to $E_0\times E_2$. For each fixed $j$, the column $i\mapsto L(i,j)$ is a bijection $E_0\to E_2$, by the projection to $E_1\times E_2$. In particular the three classes have the same cardinality, without any initial finiteness assumption.

Define $\sigma(i,j,k)=1$ on $\Gamma$ and $-1$ otherwise. Suppose first that

\[
\sigma(i,j,k)=A(i,j)B(j,k)C(k,i),
\qquad A,B,C\in\{1,-1\}.
\tag{1.2}
\]

The values are required on the entire product, as in the packet.

## 2. Two rows force the order to be at most four

Assume $E_0$ contains two distinct elements $i,i'$. For every column $j$, the two symbols $L(i,j)$ and $L(i',j)$ are distinct because that column is injective. Put

\[
S_j=\{L(i,j),L(i',j)\}\subseteq E_2.
\]

The function

\[
R_j(k)=\sigma(i,j,k)\sigma(i',j,k)
\]

is $-1$ precisely on the two-element set $S_j$ and is $1$ elsewhere. On the other hand, (1.2) gives

\[
R_j(k)
=A(i,j)A(i',j)\,C(k,i)C(k,i')
=u_jv_k,
\tag{2.1}
\]

where $u_j,v_k\in\{1,-1\}$. Fix one column $j_0$ and write $S=S_{j_0}$. Equation (2.1) shows that each $R_j$ equals either $R_{j_0}$ or its negative. Equivalently,

\[
S_j=S
\quad\text{or}\quad
S_j=E_2\setminus S.
\tag{2.2}
\]

Every symbol of $E_2$ appears in row $i$, so

\[
E_2=\bigcup_{j\in E_1}S_j.
\tag{2.3}
\]

If every $S_j$ equals $S$, (2.3) implies $E_2=S$ and its size is two. If some $S_j$ is the complement of $S$, that complement has size two, since every $S_j$ does. Therefore $E_2$ is the disjoint union of two two-element sets and has size four. This argument excludes infinite sets directly; it does not use a finite-order theorem.

If $E_0$ has no two distinct elements, then it is a singleton. The column bijections imply that $E_2$ is a singleton, and the row bijection implies the same for $E_1$. Thus, in every case,

\[
|E_0|=|E_1|=|E_2|\in\{1,2,4\}.
\tag{2.4}
\]

The same row-comparison argument gives an additional property we will use: for any two distinct rows, the two-symbol sets in different columns are either identical or complementary.

## 3. Loop normalization forces the elementary abelian table

Choose $i_0\in E_0$, $j_0\in E_1$, and put $e=L(i_0,j_0)\in E_2$. The bijections

\[
f_0:E_0\to E_2,\quad f_0(i)=L(i,j_0),
\qquad
f_1:E_1\to E_2,\quad f_1(j)=L(i_0,j)
\]

identify both input classes with the symbol class. On the common set $E=E_2$, define

\[
x*y=L(f_0^{-1}(x),f_1^{-1}(y)).
\tag{3.1}
\]

This remains a Latin operation, and

\[
e*y=y,\qquad x*e=x.
\]

Thus it is a loop with identity $e$. Independent relabeling of the three classes preserves the factorization property, so the two-symbol conclusion of Section 2 remains valid for this normalized table.

Take $x\ne e$. Compare the two rows $e,x$ in the two columns $e,x$. Their two-symbol sets are

\[
S_e=\{e,x\},
\qquad
S_x=\{x,x*x\}.
\]

They both contain $x$, so they cannot be complementary. They must be equal, and consequently

\[
x*x=e.
\tag{3.2}
\]

The identity also satisfies (3.2). Hence every element of the normalized loop is an involution.

At order one, the table is the zero-dimensional elementary abelian group. At order two, the identity law and (3.2) give the group of order two. At order four, let the nonidentity elements be $a,b,c$. For distinct nonidentity $x,y$, the entry $x*y$ cannot be:

- $x$, because row $x$ already takes the value $x$ in column $e$;
- $y$, because column $y$ already takes the value $y$ in row $e$;
- $e$, because row $x$ already takes the value $e$ in column $x$.

It is therefore the third nonidentity element. These rules determine the entire table. Under

\[
e\longmapsto(0,0),\quad
a\longmapsto(1,0),\quad
b\longmapsto(0,1),\quad
c\longmapsto(1,1),
\]

every product becomes coordinatewise addition in $\mathbb F_2^2$. No associativity assumption was made: the determined table supplies it. We have proved that factorization (1.2) implies that the original three-net is independently relabelable to

\[
z=x+y\quad\text{on }\mathbb F_2^d,\qquad d\in\{0,1,2\}.
\tag{3.3}
\]

## 4. Explicit factorizations for all three permitted groups

It remains to prove the converse without relying on a finite search. For $V=\mathbb F_2^d$, define a function $q:V\to\mathbb F_2$ by

\[
\begin{array}{c|c}
d&q\\ \hline
0&q(0)=0\\
1&q(v)=v\\
2&q(v_1,v_2)=v_1+v_2+v_1v_2 .
\end{array}
\tag{4.1}
\]

In each case $q(0)=0$ and $q(v)=1$ for every nonzero $v$. Its polarization

\[
b(u,v)=q(u+v)+q(u)+q(v)
\]

is symmetric and bilinear: it is zero for $d=0,1$, and for $d=2$ it is

\[
b(u,v)=u_1v_2+u_2v_1.
\]

The quadratic identity gives

\[
q(x+y+z)
=q(x)+q(y)+q(z)+b(x,y)+b(y,z)+b(z,x).
\tag{4.2}
\]

Set

\[
\begin{aligned}
A(x,y)&=(-1)^{q(x)+b(x,y)},\\
B(y,z)&=(-1)^{q(y)+b(y,z)},\\
C(z,x)&=(-1)^{q(z)+b(z,x)}.
\end{aligned}
\tag{4.3}
\]

By (4.2), their product is $(-1)^{q(x+y+z)}$. This is $1$ exactly when $x+y+z=0$, equivalently $z=x+y$, and is $-1$ otherwise. Thus (4.3) is the required factorization on the entire product. Pulling it back under the independent class bijections proves the converse for any net isomorphic to (3.3).

Sections 2–4 prove the exact equivalence in Candidate D.

## 5. All factorizations differ by vertex signs

The gauge statement holds for any three nonempty sets whenever two factorizations have the same product; the Latin condition is not needed for this part. Let $(A,B,C)$ and $(A',B',C')$ be such factorizations, and put

\[
\alpha(i,j)=A'(i,j)A(i,j),\quad
\beta(j,k)=B'(j,k)B(j,k),\quad
\gamma(k,i)=C'(k,i)C(k,i).
\]

Because signs are their own inverses,

\[
\alpha(i,j)\beta(j,k)\gamma(k,i)=1
\quad\text{for all }i,j,k.
\tag{5.1}
\]

Fix $k_0\in E_2$ and $i_0\in E_0$, and define

\[
r(i)=\gamma(k_0,i),\qquad
s(j)=\beta(j,k_0),\qquad
t(k)=r(i_0)\gamma(k,i_0).
\tag{5.2}
\]

Using (5.1) first at $k_0$ gives $\alpha(i,j)=r(i)s(j)$. Using it at $i_0$ then gives

\[
\beta(j,k)
=\alpha(i_0,j)\gamma(k,i_0)
=s(j)t(k).
\]

Substituting these identities into (5.1) gives $\gamma(k,i)=t(k)r(i)$. Hence

\[
\begin{aligned}
A'(i,j)&=r(i)A(i,j)s(j),\\
B'(j,k)&=s(j)B(j,k)t(k),\\
C'(k,i)&=t(k)C(k,i)r(i),
\end{aligned}
\tag{5.3}
\]

as claimed.

For uniqueness, let another triple $(r',s',t')$ give (5.3), and define $R(i)=r'(i)r(i)$, $S(j)=s'(j)s(j)$, and $T(k)=t'(k)t(k)$. Then

\[
R(i)S(j)=1,\qquad S(j)T(k)=1,\qquad T(k)R(i)=1.
\]

Since the sets are nonempty, the first identity makes every $R(i)$ and $S(j)$ one common constant $\varepsilon\in\{1,-1\}$, and the second makes every $T(k)$ the same constant. Thus

\[
(r',s',t')=(r,s,t)\quad\text{or}\quad(-r,-s,-t).
\tag{5.4}
\]

Both possibilities occur and are distinct. In particular, if each class has finite size $n$, there are exactly $2^{3n-1}$ factorizations of a given factorizable sign function: there are $2^{3n}$ choices of vertex signs, their action is transitive by (5.3), and its kernel consists of the two constant triples in (5.4). The permitted orders therefore have 4, 32, and 2048 factorizations, respectively.

## 6. The precise two-lift statement

To make the word “lift” mathematically definite, form three doubled classes

\[
\widetilde E_i=E_i\times\{1,-1\},
\]

with involution $\tau(i,\varepsilon)=(i,-\varepsilon)$. Use a factorization $(A,B,C)$ to define pair relations by

\[
\begin{aligned}
(i,\varepsilon)\sim(j,\eta)&\iff\varepsilon\eta=A(i,j),\\
(j,\eta)\sim(k,\theta)&\iff\eta\theta=B(j,k),\\
(k,\theta)\sim(i,\varepsilon)&\iff\theta\varepsilon=C(k,i).
\end{aligned}
\tag{6.1}
\]

Each pair of quotient vertices gives a perfect matching of its two fibers. The simultaneous involution preserves every pair relation. A quotient triple admits three mutually related lifts precisely when $A(i,j)B(j,k)C(k,i)=1$, which is precisely membership in $\Gamma$. Indeed, after choosing $\varepsilon$, the first two relations force $\eta=\varepsilon A(i,j)$ and $\theta=\varepsilon A(i,j)B(j,k)$; the third then holds exactly when the product is one. Thus a triple in $\Gamma$ has exactly two coherent lifts, and a triple off $\Gamma$ has none.

Now let $\phi=(\phi_0,\phi_1,\phi_2)$ be an isomorphism of quotient nets, and let $(A',B',C')$ be the signs for the target cover. Pulling these signs back along $\phi$ gives another factorization of the source $\sigma$. Section 5 supplies exactly two gauge triples $(r,s,t)$, differing by simultaneous reversal. They yield maps

\[
\begin{aligned}
\widetilde\phi_0(i,\varepsilon)&=(\phi_0(i),r(i)\varepsilon),\\
\widetilde\phi_1(j,\eta)&=(\phi_1(j),s(j)\eta),\\
\widetilde\phi_2(k,\theta)&=(\phi_2(k),t(k)\theta).
\end{aligned}
\tag{6.2}
\]

These are bijections, commute with the involutions, and preserve the three pair relations by (5.3). Conversely, any equivariant map over $\phi$ has exactly the form (6.2): its value at the positive point of each fiber determines the vertex sign, and equivariance determines its value at the negative point. Preservation of the pair relations forces precisely the equations (5.3). Therefore there are exactly two equivariant lifts of $\phi$ in this model; they differ by the simultaneous deck involution. If net isomorphisms are allowed to permute the classes, relabeling the target classes first gives the same conclusion.

This proves the two-lift clause in the natural signed pair-cover interpretation. The packet's stronger descriptive phrase “complete admissible-double-cover classification” requires checking that the earlier manuscript's definition is equivalent to (6.1). No earlier manuscript was opened, so that comparison is deliberately not represented as completed.

## 7. Explicit failed extensions of the statement

### 7.1 The even-box obstruction

For any factorization (1.2), multiply the eight values of $\sigma$ over a box with two distinct choices in each class. Each pair factor appears twice, so the product is one. If $m$ of the box's eight triples lie in $\Gamma$, that product is $(-1)^{8-m}=(-1)^m$. Hence every such box must contain an even number of net triples.

This gives short exact counterexamples to plausible enlargements:

- For addition on $\mathbb Z/3$ or $\mathbb Z/4$, take rows $\{0,1\}$, columns $\{0,1\}$, and symbols $\{0,1\}$. There are three relation triples in the box. Neither cyclic net is factorizable.
- For addition on $\mathbb F_2^3$, use rows $\{0,a\}$, columns $\{0,b\}$, and symbols $\{0,c\}$, where $a,b,c$ are linearly independent. Exactly one of the eight triples satisfies $z=x+y$. Thus the bound $d\le2$ cannot be extended to $d=3$.

These are mathematical obstruction certificates, not numerical approximations.

### 7.2 The Latin and whole-product assumptions matter

If the Latin condition is removed, take $\Gamma=E_0\times E_1\times E_2$ with arbitrary nonempty classes. Then $\sigma=1$ factors with $A=B=C=1$, including for classes of size three or infinite classes. Hence the small-order classification depends on the three-net hypothesis.

If the equality in (1.2) is required only on $\Gamma$, the same constant signs work for every Latin operation. The values off $\Gamma$ are essential to the classification. In the order-two finite system, restricting equations to $\Gamma$ enlarges the solution dimension from 5 to 8, providing an explicit computational check of this failure.

Nonemptiness is also relevant to the exact “two” in the gauge statement: the proof uses actual elements of the three classes. The packet correctly includes that assumption.

## 8. Definition-first finite checker and empty-directory replay

The delivered checker uses only Python's standard library. It enumerates all labeled Latin squares of orders one through four by backtracking over row permutations and checking column injectivity. For each square it builds the literal binary linear system

\[
a_{ij}+b_{jk}+c_{ki}
=\begin{cases}
0,&(i,j,k)\in\Gamma,\\
1,&(i,j,k)\notin\Gamma
\end{cases}
\quad\text{in }\mathbb F_2.
\]

It solves this system by binary Gaussian elimination. Separately, it enumerates all independent row, column, and symbol relabelings of the elementary abelian tables, and compares those sets of tables with the accepted solutions. Thus the solver does not presuppose the claimed classification when generating its accepted cases.

| Order | All labeled Latin squares | Factorizable squares | Separately enumerated elementary abelian isotopes |
|---:|---:|---:|---:|
| 1 | 1 | 1 | 1 |
| 2 | 2 | 2 | 2 |
| 3 | 12 | 0 | 0 |
| 4 | 576 | 144 | 144 |

For each allowed order, the checker computes the homogeneous solution space directly, enumerates all vertex-sign triples, and verifies that the gauge image is the entire homogeneous space and every fiber contains exactly two triples. The computed factorization counts are 4, 32, and 2048. It also checks a nonidentity quotient automorphism of the order-four net between two explicitly different factorizations and finds exactly two lifts, differing by the global flip.

The cyclic order-three and cyclic order-four nets, and the order-eight elementary abelian net, are rejection controls with explicit odd-box certificates. Dropping the Latin condition and imposing equations only on $\Gamma$ are deliberately false relaxations; both are detected.

The checker was replayed in Python isolated mode in a newly created, initially empty directory containing only the delivered checker. It used no network, no project imports, and no third-party dependency. The original and replayed JSON files were byte-identical, with SHA-256:

07d0afe1d05817214177c4c28a01bd7d0679ef1fde3ae840abb5c386b1956e85.

For another replay without altering the frozen artifacts, copy the files named VOL_IV_B_COMBINATORIAL_papers_lifts_finite_check.py and VOL_IV_B_COMBINATORIAL_papers_lifts_reproduce.py into a fresh directory, then run the latter with Python. The harness writes the result and replay report in that fresh directory. The actual run used Python 3.12.16.

These finite checks support the proof and its controls. Exclusion of initially infinite nets rests on the two-row argument in Section 2, not on enumeration.

## 9. Final scope of this independent reconstruction

The exact sign-factorization equivalence, the vertex-gauge theorem, and the two-lift theorem in the explicit cover model are established. The derivation is elementary and does not invoke generalized-quadrangle classification, a finite-order theorem, or Hadamard matrix classification.

No claim of novelty is made. No claim is made that an earlier manuscript's definitions, hypotheses, or stated equivalence have been checked. The result remains separate from the basis-triangle theorem, closure properties of three-nets, and any analytic-number-theory topic.
