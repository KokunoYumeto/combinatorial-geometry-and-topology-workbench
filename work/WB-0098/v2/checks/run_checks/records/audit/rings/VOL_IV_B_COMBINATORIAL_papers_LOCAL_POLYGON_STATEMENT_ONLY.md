# Statement-only candidate: distinct cyclic vertex systems and integral descent

Prepared2December2026. No proof is included. This statement concerns cyclic group descent, not a chosen cycle graph or a chosen rotation generator.

For an integer n≥3 and a base ring R, a regular cyclic vertex system means:

1. A finite étale R-group scheme C of degree n whose every geometric fibre is cyclic of order n.
2. A finite étale C-torsor S, embedded as a closed subscheme of an affine plane bundle over R, with each geometric fibre affinely spanning that plane.
3. The C-action extends to affine automorphisms of the plane bundle. After an étale base change choosing a vertex of S and identifying S with C, inversion in C also extends to an affine automorphism. Equivalently, the local dihedral permutations extend affinely. These extensions are unique because of affine spanning.

C and S may be nonsplit. Descent may act on C by any automorphism of the cyclic group; a generator or an n-cycle graph with dihedral transition functions is NOT part of the structure.

## Candidate theorem F

(a) For a prime p, a regular cyclic vertex system of degree n over Z_p exists if and only if p does not divide n, or (p,n) is one of (2,4),(3,3),(3,6).

(b) For an integer M≥1, such a system over Z[1/M] exists if and only if at least one of the following holds: n=3 or4; n=6 and2 divides M; every prime divisor of n divides M (equivalently, n is a unit in Z[1/M]). Thus over Z exactly degrees3,4 exist; over Z[1/2] exactly3,6 and the powers2^a for a≥2 exist. Over Q every degree n≥3 exists.

(c) There is an integral example for every n≥3 under these alternative conditions: C is a commutative finite flat group scheme of rank n; S is a finite flat C-torsor of rank n, embedded in an affine plane and affinely spanning it scheme-theoretically; the C-action and inversion after a faithfully flat base change choosing a vertex extend affinely. Geometric fibres need not consist of n distinct points, and the abstract cyclic-geometric-fibre condition from the finite-étale definition is not imposed. No assertion that the full affine automorphism group equals the named dihedral action is made in this clause.

Statement precision corrected at 15:43 UTC on 2 December 2026: clause (c) now gives its alternative hypotheses explicitly instead of implicitly retaining a reduced cyclic-geometric-fibre condition. Clauses (a) and (b) are unchanged.

These are existence classifications by degree. They do not classify isomorphism classes of forms at a permitted degree. The tame construction is already in Grothendieck's cote78, scan48; the wild/global nonexistence and complete classification require a proof. No Riemann-hypothesis input is assumed.

A statement-only worker should first derive or attack all clauses without opening ring_descent.tex or the ring-referee correspondence. Record all allowed external facts with precise scope; familiar facts about finite étale schemes over a complete discrete valuation ring and elementary cyclotomic ramification may be used, with their use declared.
