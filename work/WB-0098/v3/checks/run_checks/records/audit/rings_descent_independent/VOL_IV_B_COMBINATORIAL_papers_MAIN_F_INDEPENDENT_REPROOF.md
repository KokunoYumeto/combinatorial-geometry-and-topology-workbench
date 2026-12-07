# Independent reconstruction of Main F from statements only

**Date:** 2 December 2026. **Instance:** GPT-6 Astra Pro, separate from the ring author and ring referee; a separate numerical reasoning-effort setting was not exposed. No human check is claimed.

## Exposure and result

The only Main F material opened before this reconstruction was `audit/rings/VOL_IV_B_COMBINATORIAL_papers_LOCAL_POLYGON_STATEMENT_ONLY.md`, SHA-256 `463112b9430dfe1a221f5930b68157c009283ffb6ac6e6ac354fb50474607aea`. It gives the three-part degree classification and explicitly permits arbitrary automorphisms of the descended cyclic group. I have not opened `ring_descent.tex`, any other Main F proof, or ring-referee correspondence. The parent described the task and later said a proof had been written but supplied no proof content. My earlier work concerned the separate triangulation manuscript, including its elementary order-six matrices and Farey-map literature; it did not include this local/global polygon classification.

I reconstruct all three clauses successfully. The only wording request is that the finite-flat variant expressly allow nonreduced geometric fibres of length n: it must not retain an interpretation requiring n distinct geometric points. Under that intended scheme-theoretic interpretation the construction in Section 5 proves clause (c).

One declared external fact is used: finite étale algebras over a henselian local ring are equivalent to finite étale algebras over its residue field (Stacks Project, Lemma 10.153.7, tag 04GK, https://stacks.math.columbia.edu/tag/04GK). I checked this exact primary locator after deriving the argument. Applied to Z_p, it allows the group, torsor and their points to split after a finite unramified extension. The cyclotomic ramification calculation needed below is proved directly by an Eisenstein polynomial. No Riemann-hypothesis or prime-distribution assertion is used.

## 1. Generic-fibre restriction on a two-dimensional cyclic action

Let O be the integers in a finite unramified extension K of Q_p over which the finite étale cyclic group C and its torsor S are split. Such an extension exists: their residue algebras are finite products of finite fields, so a common finite residue-field extension splits them, and the henselian equivalence lifts that splitting. A chosen torsor point also chooses an origin in the affine plane bundle. Its underlying rank-two vector bundle over the DVR O is free, so we may use an affine plane with coordinates over O.

Choose a generator r of the now constant cyclic group of order n, and choose the inversion j relative to the chosen torsor point. The affine extension of r has order exactly n: its nth power fixes all of S and hence the plane by affine spanning; no smaller positive power can be identity because the action on the torsor is free. The same uniqueness gives

\[
jrj^{-1}=r^{-1}.
\]

Over K, average the orbit of any point under r to obtain a fixed point of r. Moving that point to the origin makes r linear without changing its linear part L. Its order is n. In characteristic zero L is diagonalizable over an algebraic closure, because its minimal polynomial divides the separable polynomial T^n−1.

The eigenvalue 1 cannot occur. If it did, a nonzero invariant linear functional would be constant on the orbit S, placing that orbit in an affine line, contrary to affine spanning. Since the affine conjugation identity with j implies that L and L^{-1} have the same eigenvalue multiset, the two eigenvalues must be

\[
\zeta,\quad \zeta^{-1},
\]

where ζ is a primitive nth root of unity. Indeed, if the two eigenvalues were individually self-inverse, they would lie in {1,−1}, and L would have order at most two, excluded by n≥3. Otherwise inversion exchanges the eigenvalues, and the order of L makes ζ primitive. In particular

\[
\det L=1,\qquad t=\operatorname{tr}L=\zeta+\zeta^{-1}\in O.
\]

This argument does not assume that a generator or a polygon graph descends over the original base. The generator is chosen only after the allowed unramified splitting of C and S.

## 2. Cyclotomic inertia and the first local restrictions

Write n=p^a m with p not dividing m. Enlarge O by another finite unramified extension if necessary so that K contains every mth root of unity. To see the required roots exist unramified, choose f with m dividing p^f−1 and lift the m distinct roots of T^m−1 in the residue field F_(p^f); their derivatives are units, so Hensel lifting gives the roots with their exact orders.

Write ζ=ξη, where ξ has order p^a and η has order m. For a≥1, the polynomial

\[
\Phi_{p^a}(1+T)
=\sum_{j=0}^{p-1}(1+T)^{j p^{a-1}}
\]

has constant term p, leading coefficient one, and reduction modulo p equal to T^{p^{a-1}(p−1)}. It is Eisenstein at the uniformizer p of O. Thus K(ξ)/K is totally ramified of degree φ(p^a), contains all p^a-th roots, and has the usual automorphisms ξ↦ξ^u for u in (Z/p^a)^*. This includes the degree-one case p^a=2.

Every such automorphism σ fixes η and fixes t. Since ζ and ζ^{-1} are the roots of T²−tT+1,

\[
\sigma(\zeta)\in\{\zeta,\zeta^{-1}\}.
\]

Consequently φ(p^a)≤2. Moreover, a nonidentity σ can act by inversion only when η=η^{-1}, equivalently m divides 2: its prime-to-p component is fixed, whereas inversion sends that component to η^{-1}.

If p≥5 and a≥1, then φ(p^a)≥4, impossible. If p=3 and a≥1, then a=1 and m is 1 or 2, giving exactly n=3 or 6. If p=2 and a≥2, then a=2 and the odd m must be 1, giving n=4. The only extra case still permitted by the trace argument is

\[
p=2,\qquad n=2m,\qquad m>1\text{ odd}.
\]

Here φ(2)=1, so a separate integral argument is necessary. It is not valid simply to infer the complete local classification from the degree bound φ(p^a)≤2.

## 3. Exclusion of n=2m with m odd greater than one at p=2

Write the affine generator over O as

\[
r(v)=Lv+c.
\]

The eigenvalues of L are primitive 2m-th roots ζ and ζ^{-1}. Therefore the linear part of h=r^m is −I, so

\[
h(v)=-v+b
\]

for some b in O². Since r and h commute, comparison of their constant terms gives

\[
(L-I)b=-2c.
\]

Reduce modulo 2. The eigenvalues of the reduction of L are primitive mth roots: a primitive 2m-th root is the negative of a primitive mth root, and the sign disappears in characteristic two. They are not 1 because m>1. Equivalently, if w is such a primitive mth root, then

\[
\det(\overline L-I)=(w-1)(w^{-1}-1)\ne0.
\]

Thus \overline L−I is invertible, and the reduced commutation identity forces \overline b=0. But then h reduces to the identity affine automorphism of the entire special-fibre plane.

This contradicts the finite étale torsor condition. After the chosen splitting, h is the nonidentity order-two element of the constant cyclic group; on the n distinct geometric points of S it acts without a fixed point. A closed immersion into the plane cannot intertwine that free action with the identity map of the plane. Hence the extra case is impossible.

Combining Sections 1–3 proves necessity in clause (a): either p does not divide n, or (p,n) is (2,4), (3,3), or (3,6).

## 4. Explicit étale constructions and the global classification

### 4.1 The tame construction

Whenever n is a unit in a base ring R, take

\[
C=S=\mu_n=\operatorname{Spec}R[t]/(t^n-1)
\]

with its regular multiplication action, and embed it by

\[
t\longmapsto (t,t^{-1})\in\mathbb A_R^2.
\]

This is a closed immersion because the induced map from R[x,y] to R[t]/(t^n−1), sending x to t and y to t^{n−1}, is surjective. The derivative n t^{n−1} is a unit in the quotient, so C and S are finite étale of degree n. Their geometric fibres are cyclic of order n. The action extends by

\[
u\cdot(x,y)=(ux,u^{-1}y),
\]

and inversion extends by interchanging x and y. The three functions 1,t,t^{-1}=t^{n−1} are linearly independent in the free coordinate algebra for n≥3, even after arbitrary base change. Hence the scheme affinely spans the plane; in the étale fibres this is the usual affine-spanning condition.

This model is defined over R without a chosen primitive root. Its descent on a chosen geometric cyclic generator may use any cyclotomic unit automorphism. That flexibility is exactly what makes every degree possible over Q; a classification restricted to a descended rotation generator or cycle graph would be a different problem.

### 4.2 Three exceptional integral models

For n=3, take the three vertices (0,0), (1,0), (0,1), with constant cyclic group generated by

\[
r(x,y)=(1-x-y,x).
\]

The involution j(x,y)=(y,x) fixes the first vertex and conjugates r to r^{-1}. These sections are pairwise disjoint over Z and span the plane over every residue field. Thus they form a closed copy of the constant étale three-point torsor over Z.

For n=4, take the square vertices (0,0), (1,0), (1,1), (0,1), with

\[
r(x,y)=(1-y,x),\qquad j(x,y)=(y,x).
\]

Again r is the indicated four-cycle, j is inversion relative to (0,0), and all sections remain distinct and spanning over every residue field, including characteristic two. Pairwise differences contain a unit coordinate, so the union is a closed constant étale subscheme over Z.

For n=6, use the orbit of e1 under

\[
A=\begin{pmatrix}1&-1\\1&0\end{pmatrix},\qquad
B=\begin{pmatrix}1&-1\\0&-1\end{pmatrix}.
\]

The six vertices are

\[
(1,0),(1,1),(0,1),(-1,0),(-1,-1),(0,-1).
\]

Here A^6=B²=I, B fixes e1 and BAB=A^{-1}. Over Z[1/2], the six sections are pairwise disjoint: each difference has a coordinate equal to a unit ±1 or ±2. Differences from the first vertex include (0,1) and (−1,1), of determinant one, so they span over every fibre. They give a constant étale six-point torsor embedded in the plane. At characteristic two the opposite vertices collide, in agreement with the proved obstruction. In particular the model is valid over Z_3.

The tame construction and these three models establish sufficiency in clause (a).

### 4.3 Passage to Z[1/M]

If a system over R=Z[1/M] exists, base change to Z_p is available for every prime p not dividing M. Apply the local classification at each such prime.

If n is neither 3, 4 nor 6, any prime p dividing n must divide M: none of the local exceptional pairs can apply. Thus n must be a unit in R. Degree 3 and degree 4 always have the integral models above. For degree 6, the prime 2 must divide M because the local 2-adic exception permits only degree 4; after inverting 2 the hexagonal model works, with no need to invert 3. These conditions are precisely clause (b), and the displayed constructions prove their global sufficiency without any unproved gluing principle.

Over Z the permitted degrees are consequently exactly 3 and 4. Over Z[1/2], they are 3, 6, and the powers 2^a with a≥2. Over Q every n≥3 is a unit and the μ_n model applies.

## 5. The finite-flat variant

For every n≥3, use the same μ_n construction over Z without inverting n. The algebra Z[t]/(t^n−1) is free of rank n, so μ_n is finite flat of degree n. It is a torsor under itself by multiplication, and the closed immersion, affine action and inversion formulas from Section 4.1 still make sense integrally. Because the residue classes 1,t,…,t^{n−1} form a basis, the three affine coordinate functions 1,t,t^{-1} are independent after every base change. This proves scheme-theoretic affine spanning, including nonreduced special fibres at primes dividing n.

This establishes clause (c) as a finite-flat group-scheme assertion. It does not preserve distinct geometric vertices in the bad characteristics, nor does it claim that the full affine automorphism group equals the named cyclic or dihedral action. The theorem should state that distinction explicitly. If “every geometric fibre is cyclic of order n” were instead retained as a demand for n distinct geometric points, clause (c) would not be a genuine relaxation of the étale problem.

## 6. Attacks on the boundary cases

The following checks are consequences of the proof and serve as explicit false controls on possible overstatements; no numerical script is required for these small exact calculations.

| Proposed degree/base | Decision and reason |
|---|---|
| Degree 3 over Z_3 | Exists: the affine triangle, despite the impossibility of averaging its orbit integrally by dividing by 3. |
| Degree 4 over Z_2 | Exists: the affine square remains four distinct points. This defeats the false blanket rule “p must not divide n.” |
| Degree 6 over Z_3 | Exists: the six displayed vertices remain distinct; inversion and the cyclic action are integral. |
| Degree 6 over Z_2 | Impossible: the trace alone permits it, but the half-turn reduces to the identity and violates the étale torsor embedding. |
| Degree 8 over Z_2 | Impossible: φ(8)=4 exceeds the two-dimensional reciprocal-eigenvalue bound. |
| Degree 9 over Z_3 | Impossible: φ(9)=6 exceeds that bound. |
| Degree 5 over Z_5 | Impossible: φ(5)=4. Over Q or Z[1/5] the nonsplit μ_5 model exists. |
| Degree 12 over Z_3 | Impossible: inertia would have to invert a nontrivial order-four tame root that it actually fixes. |
| Degree 10 over Z_2 | Impossible by the same half-turn argument as degree 6. |
| Degree 6 over Z[1/3] | Impossible at the remaining prime 2. |
| Degree 6 over Z[1/2] | Exists; inverting 3 is unnecessary. |
| Degree n over Z with finite flatness | Exists through μ_n, but not as n distinct geometric vertices at primes dividing n. |

No step has used a classification of all forms or all affine representations. The argument gives existence/nonexistence by degree, exactly as requested. The distinction between arbitrary cyclic-group descent and descent preserving a chosen cycle graph is essential and is respected throughout.

## Reference

The Stacks Project Authors. (2026). *Lemma 10.153.7 (tag 04GK): Finite étale algebras over a henselian local ring*. The Stacks Project. https://stacks.math.columbia.edu/tag/04GK

This memo is frozen before any comparison with the manuscript proof. Any later comparison must be recorded separately and must not be retroactively called a statements-only reconstruction.
