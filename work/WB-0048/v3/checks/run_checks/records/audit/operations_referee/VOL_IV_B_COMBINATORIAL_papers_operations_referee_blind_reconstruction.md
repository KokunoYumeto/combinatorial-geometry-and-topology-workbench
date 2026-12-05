# Frozen independent reconstruction of the operations paper

**Referee:** `historical/root/operations_referee`, an uninvolved worker.  
**Date:** 2 December 2026 (UTC).  
**Purpose:** reconstruct both principal statements before reading any candidate proof.

## 1. Exposure boundary

Before freezing this document I opened only the statement-only extract
`audit/operations_root/VOL_IV_B_COMBINATORIAL_papers_OPERATIONS_STATEMENTS_ONLY.tex`
within the author project. Its SHA-256 is
`fe4ac0d89b3f1cdd0d32f68fc0afb14b7460168c937375c05a33c76b3a33fcb1`.
I did **not** open the manuscript, its local inputs, any original program,
author proof notes, another referee's report, or the root's independent proof.
The parent task disclosed the headline groups and orders, but no proof.

I independently derived the universal-quotient argument below and wrote the
accompanying checker from group definitions. I used no candidate program,
table, claimed permutation representation, or precomputed group file.

The following standard external results were explicitly permitted inputs:
Roman'kov's topological non-finite-generation theorem and Gaschütz lifting.
One web search, before freezing, used the queries “Roman’kov automorphism group
free pro-p group not finitely generated rank 2” and “Gaschütz lifting theorem
generating tuples profinite group”. The returned excerpts exposed:

* Roman'kov (1993), *Infinite generation of automorphism groups of free pro-p
  groups*, *Siberian Mathematical Journal*, 34, 727–732, DOI
  `10.1007/BF00975176` (bibliographic metadata and later-paper snippets through
  ResearchGate; the original paper has **not** yet been read).
* Herfort and Zalesskii, *Virtually free pro-p groups*, through the Numdam PDF
  `https://www.numdam.org/item/10.1007/s10240-013-0051-4.pdf`; the returned
  passage explicitly says that Aut of a finite-rank free pro-p group of rank
  at least two is not topologically finitely generated. This is an author's
  later primary paper citing Roman'kov, not direct examination of Roman'kov.
* G. R. Wilkes's lecture notes, Theorems 2.5.12–2.5.13, at
  `https://www.dpmms.cam.ac.uk/~grw46/LectureNotes.pdf`, stating both finite and
  profinite Gaschütz lifting; only the search excerpt was read.
* The introduction of *Generating pairs of projective special linear groups
  that fail to lift*, DOI `10.1002/mana.201900354`, including the finite-kernel
  version of Gaschütz and a reference to its profinite version. Again only
  the search excerpt was read.

The other mathematical inputs used below are elementary linear algebra over
finite fields, Maschke's theorem, Schur–Zassenhaus (only coprime complements
and their conjugacy), the standard Nielsen generating theorem for Aut(F2),
and the Hopf property of finitely generated profinite groups. The places
where these enter are stated. The commutator preservation required for the
new tetrahedral structure is checked directly on the three stated maps;
no published theorem about tetrahedral operation groups is used.

## 2. Elementary discrete generators

Write composition as `(alpha beta)(w) = alpha(beta(w))`. Let

* `p: x -> x^-1, y -> y`;
* `q: x -> y^-1, y -> x^-1`;
* `r: x -> y, y -> y^-1 x^-1`.

These are among the stated operations. The conjugate `p_y = q p q` fixes x
and inverts y. Let `D = p p_y`; then `S = q D` swaps x and y. Finally
`L = S r p_y` fixes x and sends y to yx. Thus the usual Nielsen generators
(inversion, interchange, and multiplication of one free generator by the
other) lie in the stated discrete elementary group. Therefore

`E_0 = Aut(F_2)`.

In particular all inner automorphisms of the discrete free group lie in
E_0. Continuity of conjugation and density of F2 in its profinite completion
give `Inn(Fhat_2) <= T <= E` after taking closures.

For `c=[x,y]=xyx^-1y^-1`, direct free-word calculation gives

* `p(c) = x^-1 c^-1 x`;
* `q(c) = (xy)^-1 c^-1 (xy)`;
* `r(c) = (xy)^-1 c (xy)`.

Hence these operations preserve the conjugacy class of c up to inversion.
This calculation will be more useful than just their group orders.

## 3. Reconstruction of the continuum-index statement

Fix a prime p, and let P be the free pro-p group of rank two. Its canonical
quotient from Fhat_2 has characteristic kernel. The induced map
`Aut(Fhat_2) -> Aut(P)` is surjective: apply profinite Gaschütz lifting to the
images of a free basis under any given automorphism of P, obtaining a
topologically generating pair of Fhat_2 with those exact images. Freeness
produces an endomorphism, and surjectivity plus the Hopf property makes it an
automorphism.

The image of E in Aut(P) is topologically finitely generated. Indeed, the
power maps in each of the three marked bases factor through `(Z_p^*)^2`, and
`Z_p^*` is topologically finitely generated. Adding finitely many signed
permutations still gives a finitely generated closed subgroup. For p=2 one
can even use p, the x-power map with exponent 5, q, and r: `-1,5` topologically
generate `Z_2^*`, and q,r move the marked bases.

Roman'kov's theorem says that Aut(P) itself is not topologically finitely
generated. A finite-index closed subgroup of a compact group is open; an
open finitely generated subgroup, together with a finite transversal,
topologically generates the whole group. Therefore the image of E has
infinite index in Aut(P), and E has infinite index in Aut(Fhat_2).

Aut(Fhat_2) is a compact metrizable profinite group. A countable cofinal
system of characteristic finite quotients is obtained by intersecting the
finitely many open subgroups of each bounded index. The quotient by a closed
subgroup of infinite index is an infinite compact metrizable homogeneous
space without isolated points. Every such space has cardinality continuum
(the usual nested disjoint-open-sets/Cantor-set argument). Thus

`[Aut(Fhat_2):E] = 2^aleph_0`.

Since the full inner automorphism group is contained in E, passing to outer
automorphisms gives a bijection of coset spaces and exactly the same index.

On abelianization, T contains the closure of SL2(Z), which is SL2(Zhat):
elementary matrices generate SL2(Z/nZ) for every n, and reduction is
compatible. Every determinant of an element of T is the global integer sign
`+1` or `-1`, because those are the determinants of discrete automorphisms.
The elementary power map `x -> x^u, y -> y` has determinant u for every
`u in Zhat^*`. These diagonals and SL2(Zhat) generate all GL2(Zhat). In
particular E has the asserted full abelianized image, while T is proper in E.

The determinant map gives at least
`|Zhat^*/{+1,-1}| = 2^aleph_0` distinct T-cosets in E (one may already vary
the 2-adic factor in `1+4Z_2`). Compact metrizability supplies the opposite
cardinality bound. Consequently `[E:T]=2^aleph_0`.

This argument proves the continuum-index and closure distinctions without
using the 256-element witness. It gives Roman'kov the substantive credit for
the non-finite-generation input and does not mislabel it as a new theorem.

### The finite witness H

The displayed matrices form a group because their first superdiagonal adds
under multiplication, preserving the two specified equalities. There are
eight free binary coordinates, hence 256 elements. For a strictly upper
triangular 5 by 5 binary matrix N, `(1+N)^8=1`; the product XY_t has all four
first-superdiagonal entries equal to one, so its fourth power is
`1+E_15 != 1`. Thus the exponent is exactly eight.

The accompanying checker builds these matrices directly, multiplies them
by the matrix definition, and enumerates the generated subgroups and
elementary orbits. Both seeds generate all 256 elements. The units modulo
eight are generated by 3 and 5, so the four pair maps

`(A^3,B), (A^5,B), (B^-1,A^-1), (B,B^-1 A^-1)`

generate the entire elementary action: signed permutations transport the
first-coordinate power operation to the other marked bases. Its two seed
orbits are disjoint and each has 12,288 elements. None of the 128 simultaneous
conjugates of the second seed lies in the first orbit. A positive control
checks a genuine elementary image; false controls reject a repeated
generator and an incorrect assertion that the seeds share an orbit.

Finally, profinite Gaschütz lifting makes Aut(Fhat_2) transitive on the
generating pairs of every finite two-generated group, in particular on these
two pairs. No unstated claim that discrete automorphisms are transitive is
needed.

## 4. Independent structural proof of the tetrahedral theorem

### 4.1 Generating pairs and their natural quotient labels

Use the affine description `A4 = F4 (additive) semidirect F4^*`, with
`(v,a)(w,b)=(v+aw,ab)`. Write `a=omega^i`, `b=omega^j`, with
`s=(i,j) in F3^2`.

A pair generates A4 precisely when s is nonzero and the two affine
transformations have nontrivial commutator. For fixed nonzero s, the
commutator criterion is the nonvanishing of the nonzero F4-linear form
`(1-b)v+(a-1)w`. Its kernel has four elements, so exactly twelve choices of
(v,w) generate. A nonzero commutator and a nontrivial C3 quotient generate
the whole irreducible normal subgroup F4, so the criterion is sufficient.

There are eight nonzero s, giving 96 pairs. Simultaneous inner conjugation
acts freely because a generating pair has centralizer `Z(A4)=1`; each fiber
of s has exactly twelve elements and is one inner orbit. Conjugation by an
odd permutation gives the field automorphism of F4 and changes s to -s.
Aut(A4)=S4 consequently has four free orbits, naturally the four projective
lines of F3^2.

If one of `i,j,-i-j` is zero, the corresponding triple member is a nonidentity
translation of order two and the other members have order three. The three
lines `i=0`, `j=0`, `i+j=0` produce the three ordered types with an entry two,
and the remaining line produces type (3,3,3). Each line has two nonzero
labels and twelve pairs per label, so every stated type occurs 24 times.

On exponent labels, the three operations are the linear maps
`(i,j)->(-i,j)`, `(i,j)->(-j,-i)`, and `(i,j)->(j,-i-j)`.
They generate GL2(F3), either by the Nielsen calculation above and elementary
matrices modulo three, or by a direct 48-element enumeration. Thus the
actions on the eight inner classes and four automorphism classes are the
natural GL2(F3) and PGL2(F3) actions, respectively.

### 4.2 The universal A4 quotient

Let K be the intersection of kernels of every epimorphism F2 -> A4 and let
Q=F2/K. Its profinite version is the same finite quotient. K is characteristic
for both discrete and profinite automorphisms, since precomposition permutes
the epimorphisms. Postcomposition with Aut(A4) does not change a kernel.
Taking one epimorphism from each of the four Aut(A4)-orbits therefore embeds
Q as the subdirect product generated by two universal elements in A4^4.

The image of Q in `(A4/V4)^4=C3^4` is T=F3^2. Its four component characters
have kernels equal to the four distinct lines in T, so the four normal V4
factors are pairwise nonisomorphic nontrivial irreducible F2[T]-modules.
The commutator c=[x,y] has a nonzero component in every V4 factor, because
each coordinate pair generates A4.

By Maschke's theorem, the T-submodule generated by c is the full direct sum
of these four inequivalent simple modules. Therefore

`Q' = V = V4^4`,  `Q/V = T`,  `|Q|=2^8*3^2=2304`.

Schur–Zassenhaus supplies a complement T. None of the four constituents is
trivial and their kernels intersect trivially, so `V^T=0` and the T-action is
faithful; hence `Z(Q)=1`.

Now consider the regular F2[T]-module R and its augmentation ideal I. As
`|T|=9` is odd, R is the direct sum of its trivial module and I, and I is
exactly the sum of the four nontrivial two-dimensional simple modules.
Thus `V ~= I` as T-modules and

`Q ~= I semidirect T`.

There is a canonical useful normalization of this isomorphism. Put
`J=sum_{t in T} delta_t` and `e=delta_0+J` in I. The vector e has a nonzero
projection to each of the four simple constituents, so it is cyclic. It is
fixed by the natural GL2(F3) action. Since c is also cyclic, there is a
T-module isomorphism I -> V taking e to c. Choose this identification from
now on. The stabilizer of c in T is trivial, giving its conjugacy class
`T c` exactly nine elements. This is the source of the eventual index nine.

### 4.3 The complete automorphism group of Q

V is the unique Sylow-2 subgroup and therefore characteristic. Every
automorphism of Q sends a complement T to a complement. Conjugacy of
coprime complements lets one correct it by an inner automorphism from V so
that it preserves T. The correcting element is unique because `V^T=0`.
Consequently

`Aut(Q) ~= V semidirect N_GL(V)(T)`.

The centralizer of T on V is

`D = End_T(V)^* ~= (F4^*)^4 ~= C3^4`,

by the four inequivalent two-dimensional irreducibles. The natural action
of GL2(F3) on the basis of R preserves I and normalizes T, giving an explicit
section of the normalizer map onto Aut(T). Multiplying by the inverse of
this section leaves a centralizer element, proving

`N_GL(V)(T) = D semidirect GL2(F3)`.

This is a genuine splitting, not an inference from the order. The action on
D is the conjugation action on the four character-pair factors, including
the possible field automorphism; it should not be silently replaced by the
unsigned permutation action on four coordinates.

It follows that

`Aut(Q) ~= I semidirect (C3^4 semidirect GL2(F3))`,
`|Aut(Q)| = 256*81*48 = 995328`.

The action of Aut(Q) on all epimorphisms Q -> A4 is faithful by the defining
intersection-of-kernels property of Q. Profinite Gaschütz lifting makes
`Aut(Fhat_2) -> Aut(Q)` onto: any automorphism of Q sends its universal
generating pair to a generating pair, which lifts to a basis of Fhat_2.
Thus 995328 is the order of the full profinite automorphism image, rather
than merely an abstract upper bound.

### 4.4 Exact identification of the elementary image

The exponent of A4 is six, so profinite units induce only the exponents +1
and -1. The elementary image therefore equals its discrete elementary
image, which is generated by p,q,r. The direct commutator identities above
show that it preserves the conjugacy orbit `T c`, since c has order two in
Q. Under the explicit splitting of Aut(Q), V acts trivially on V and GL2(F3)
fixes c. A diagonal d in D preserves `T c` if and only if `d c=t c` for some
t in T. Since c is cyclic, this is equivalent to d=t. Therefore the full
stabilizer of this conjugacy orbit is exactly

`V semidirect (T semidirect GL2(F3))`.

Conversely the elementary image contains all inner automorphisms of Q, of
order 2304, and its image on T is all GL2(F3), of order 48. Hence its order
is at least 2304*48, the order of the stabilizer just displayed, and the
inclusion is equality. This proves the claimed abstract group with its
specified module action:

`E(A4) ~= I(F3^2;F2) semidirect AGL2(F3)`.

The action of `(t,M)` on I is induced by `delta_s -> delta_{t+Ms}`; this is
precisely the natural affine action on the augmentation ideal specified in
the statement. Its order is `256*432=110592`, and its index in the full
image is `|D:T|=81/9=9`.

### 4.5 Independent finite checks and controls

The delivered program enumerates A4 as the even permutations of four
letters. It finds all 96 generating pairs, all inner and automorphism
orbits, their triple types, the 110592-element permutation group generated
by the three stated operations, and quotient image orders 48 and 24.

It then constructs Q from one representative of each of the four
Aut(A4)-orbits, checks order 2304, checks its derived group is elementary
abelian of order 256, and finds nine conjugates of c. A coordinatewise
conjugation in one A4 factor gives an automorphism of Q outside the
elementary image. Adding its pair permutation yields exactly 995328
permutations. These computations use no candidate files.

The controls distinguish a genuine new automorphism from an inner map:
conjugation by the universal x is already in the elementary group, and the
false assertion that it enlarges the image is rejected. Deleting a pair
also fails the action-domain check, and incorrectly calling c central is
rejected. The abstract identification in §§4.2–4.4 is independent of these
numerical matches.

## 5. Small and extreme cases attacked

* The zero exponent vector gives only translation pairs and never generates
  A4. It is deliberately excluded from the eight-label action.
* Vanishing commutator at nonzero exponent vector gives a cyclic complement
  and fails generation. Nonvanishing is sufficient by irreducibility.
* All three marked entries of order three are allowed; they constitute an
  entire projective line, not an omitted exceptional family.
* Characteristic two makes `c^-1=c`, but does not make c central: its orbit
  has nine elements, checked both structurally and computationally.
* The four simple constituents are all needed. Matching orders without
  establishing their inequivalence, nontriviality, cyclic commutator, and
  explicit GL2 section would not prove the claimed semidirect product.
* The p=2 unit group is not procyclic; the finite-generation argument uses
  both -1 and 5. No odd-prime-only shortcut is used.
* T is a closure. The determinant argument uses the two **global** signs
  in Zhat, not independently chosen p-adic signs.
* A finite closed subgroup index would force openness. Infinite index plus
  compact metrizability is what yields continuum rather than merely an
  unspecified infinite cardinal.
* The repeated H generator fails to generate, while each stated seed does.
  Simultaneous conjugation is explicitly included in the orbit attack.

## 6. Frozen conclusion and limits

Both stated principal results survive independent reconstruction. The new
tetrahedral isomorphism has an explicit structural proof through the
universal quotient and its commutator orbit; it is not justified merely by
the two orders. The full-image theorem admits the stronger explicit
description in §4.3, provided the action on C3^4 is stated correctly.

The H witness has been verified by exhaustive definition-based enumeration;
I have not yet derived a compact symbolic invariant separating its two
orbits. Roman'kov has not yet been read in its original full text, and the
permitted use of his theorem is stated above. No conclusions about the
candidate's actual proof, citations, presentation, or typesetting are made
in this frozen record; those will be a separate post-exposure audit.

The checker is a single standard-library Python file with no input files.
It can be copied into an empty directory and run there. Its JSON output is
delivered beside this document. The freeze manifest hashes the statement
extract, this reconstruction, the checker, and its observed output before
any manuscript file is opened.
