# Independent reconstruction of the contact theorems

2 December 2026. GPT-6 Astra Pro; no separate numerical reasoning-effort setting was exposed. This is a separate same-model reconstruction, not a human or formal check.

## Exposure boundary

Before writing this record I read the statement-only sheet for R1–R5 and the following primary sources, but did not open the preparer's stronger proof audit or handoff, the earlier 41-page manuscript's proofs, or its checking programs. The primary-source inputs are Las Vergnas' localization theorem in Backman–Santos–Yuen's published Lemma 2.4, printed p.978 (2026), Chau's arXiv:2412.10532v1, entire Section7, and Poliakova's arXiv:2607.21420v1, all nine pages. In particular, Chau's published-source argument is an expressly declared starting point for the refinement below; independence means independence from our candidate proof, not invention without literature. No full-literature novelty conclusion is part of this reproof.

The definitions-based scripts in this directory were written before candidate-proof access. The first script enumerates rank-two orders and checks all old-line localizations, reproducing the stable counts through n=9. The second enumerates coconsistent sign arrays and their contact coarsenings. An initial endpoint-zero condition was too weak: a zero at the end of a row whose nonzero part already changes sign does not give a rank-two localization. Requiring both resolutions of each zero to have at most one sign change repairs it. The initial mistaken ternary counts were rejected by the n=4 positive control; none was used in a proof. This defect did not affect the earlier stable enumeration, which had no zero entries.

## R1: signed graph and localization

Use the conventions of the statement-only sheet. Fix i and contract the simple rank-three matroid M by i. The members of the chosen vertex support B containing i become one parallel class. An extension through that vertex must put d parallel to m(i) in this rank-two contraction. Consequently there is one sign epsilon_i such that

\[
q_{ij}=\chi_N(i,j,d)=\epsilon_i\chi(i,j,m(i))
\]

for j outside B, and q_ij=0 for j in B. Antisymmetry on an edge ij is precisely

\[
\epsilon_i\epsilon_j
=\chi(i,j,m(i))\chi(i,j,m(j))=a_{ij}.
\]

The complete multipartite graph is connected because there are at least two blocks. Such vertex signs exist if and only if every signed cycle has product +1: propagate a sign from one root along a spanning tree, and check each remaining edge. They are unique up to simultaneous negation. Propagation and checks use O(|E|²) operations.

Conversely, construct q from any solution. It gives a well-defined antisymmetric localization on the old vertices, including vertices incident to more than two old lines. Indeed, in M/i the other members of any such old vertex are parallel, so the ratios between the values computed from different representatives are exactly the ratios between the associated cocircuit orientations; the same fact for j gives compatibility when the representative line is changed. Each restriction at i is the localization obtained by placing d parallel to m(i). Las Vergnas' rank-two-minor criterion therefore extends it to a rank-preserving one-element extension. It is not a loop, because entries between blocks are nonzero. It is not parallel to an old element: a selected block has at least two lines, and another selected block exists, so the zero contacts do not consist of all old vertices on one old line. The zero set is exactly the specified vertices, since each B is a full old-vertex support and every other pair crosses between blocks. The localization uniquely determines the extension, so the only ambiguity is reversal of d.

Every cycle in a complete multipartite graph with at least three parts is generated, over the binary cycle space, by triangles. Chords reduce a cycle until only a triangle or a four-cycle alternating between two parts remains; the latter is the sum of four triangles through a vertex of a third part. In a complete bipartite graph, chords reduce all cycles to four-cycles. A failed triangle involves three labels and at most their three chosen partners, hence at most six old lines. If m(i) is changed inside its block, rank-two parallelism multiplies every value chi(i,j,m(i)) by the same sign c_i, independent of j outside the block. The edge signs change to c_i c_j a_ij, a vertex switching, so cycle products do not change. This proves all assertions of R1, including its nonuniform scope.

## R2: the three-pair test

For a perfect matching of at least six elements the graph has at least three two-element parts. Its triangles use three different parts. Restriction to those six labels preserves each corresponding triangle sign. Thus every three-pair restriction is admissible exactly when every global triangle has positive product; R1 gives existence and uniqueness. This is a finite localization consequence, and no separate priority is claimed for the classical localization ingredient. The n=4 matching case is handled separately below, not by an empty three-pair test.

## R3: saturated matchings in a cyclic order

For six cyclically ordered labels, direct substitution of the alternating chirotope in the triangle condition gives four admissible matchings: the three noncrossing matchings whose complementary-region dual tree is a path, and the unique matching whose three chords all cross. With labels 0,...,5 these are

\[
\{03,14,25\},\quad\{01,25,34\},\quad
\{03,12,45\},\quad\{05,14,23\}.
\]

This six-label calculation can also be made by listing the fifteen matchings and their triangle products; the accompanying definition-based test performs that finite check.

For m>=3, apply R2 to every three chords. The crossing graph on the m chords has every induced three-vertex subgraph either complete or empty. It is therefore complete or empty: one edge forces every third vertex adjacent to both endpoints, and then every other pair is an edge. In the complete case, each chord must separate the endpoints of every other chord. Each of its two arcs therefore contains exactly m-1 other endpoints, so its endpoints are antipodal. There is exactly one such matching.

In the empty case, all chords are noncrossing. Their complementary-region dual graph is a tree with one edge for each chord. If a region has three incident chords, restrict to those chords: the three exterior regions are ears and the six-label pattern is one of the two forbidden noncrossing patterns. Thus the dual tree is a path. Conversely, contraction of edges in a path remains a path, so every three-chord restriction is one of the three allowed noncrossing patterns.

A path dual tree has two leaf regions, hence two ear chords. Starting from an ear joining consecutive vertices i,i+1, the next chord on the dual path must join i-1,i+2: otherwise a vertex between those endpoints contributes an additional branch of the complementary-region tree. Repetition forces i-k paired with i+1+k. Thus the matching is a fixed-point-free reflection of the cyclic order. There are 2m possible initial ears, each resulting matching has two ears, and hence m such matchings. They are exactly the involutions i -> 2r+1-i, r=0,...,m-1. For m=2, all three matchings are directly admissible, one antipodal and two reflections. This proves c_m=m+1 for every m>=2.

## R4: weighted refinement of the copacket count

Represent an oriented ordinary extension of the alternating rank-three matroid by signs on the unordered pairs ij. In the order of the other labels at any fixed i, the signs have at most one change. A row containing one zero consists of one constant sign before that zero and the opposite sign after it, with either block allowed to be empty. Equivalently, both replacements of its zero by + or - are consistent. The zeros form a matching. This is exactly the rank-three localization criterion. Reversing all signs is the free orientation-reversal action.

Let g_n(t) count unoriented extensions for which the distinguished label n is incident to no zero. Orient uniquely by choosing the all-negative row at n, or a nonconstant row consisting of r positive signs followed by n-1-r negative signs, 1<=r<=n-2. The complementary choices are global sign reversals.

### Constant row

Let A_n(t) count arrays whose row at n is entirely negative. Every remaining row must be a positive prefix followed by a negative suffix, with an optional zero at the transition. Inspect the corner pair (1,n-1). A positive corner forces all of row1's other entries positive and leaves an array counted by A_(n-1). A negative corner forces all entries incident to n-1 negative and leaves another A_(n-1). A zero forces the former positive row and latter negative row, consumes those two labels, and leaves A_(n-2), with weight t. The inverse insertions are unique. Hence

\[
A_1=A_2=1,\qquad A_n=2A_{n-1}+tA_{n-2}\quad(n\ge3).
\]

The auxiliary A1 is the empty remainder, not a rank-three matroid. In particular A3=2+t and A4=4+3t. If P_l(t) is defined by

\[
\sum_{l\ge0}P_l(t)z^l=(1-2z-tz^2)^{-1},
\]

then A_n=P_(n-2)+tP_(n-3) for n>=2, with P_(-1)=0. Thus H(z)=sum_(l>=0) A_(l+2)z^l=(1+tz)/(1-2z-tz²).

### Nonconstant row

Fix its cut r and set s=n-1-r. If the pivot sign on (r,r+1) is positive, consistency forces every pair crossing from the first block to the second positive. The two triangular blocks are independent and contribute A_(r+1)A_(n-r). This follows by the same prefix/suffix propagation as in Chau's Lemma7.3; its weighted version allows contacts only inside these two triangles.

If the pivot is nonpositive, all pairs inside each of the two blocks are negative. The remaining cross-block rectangle is a monotone sign diagram. Its boundary is a path with horizontal and vertical steps, and a zero is a diagonal step. Diagonals use distinct rows and columns, exactly the matching condition. The weighted count for the r by s rectangle is the Delannoy polynomial D_(r,s)(t), where each diagonal has weight t. One diagram, the all-positive rectangle, belongs to the positive-pivot case and must be removed. This leaves D_(r,s)-1. It includes the unique zero-pivot diagram, of weight t; one must not subtract it a second time. This also explains the small-case counts D_(1,2)-1=2+2t and D_(2,2)-1=5+6t+t².

Consequently

\[
g_n=A_n+\sum_{r=1}^{n-2}\bigl(A_{r+1}A_{n-r}+D_{r,n-1-r}-1\bigr).
\tag{1}
\]

Summing paths over all endpoints with r+s=n-1 gives P_(n-1); the two extreme endpoints each contribute1. Therefore (1) is also

\[
g_n=A_n+[z^{n-3}]H(z)^2+P_{n-1}-n.
\tag{2}
\]

At t=0 this is exactly Chau's refinement by contraction and gives the known Ziegler count. The new ingredient is that the diagonal steps and the distinguished-line double count retain every contact number.

### Recovering all coefficients

The cyclic action on the alternating matroid is transitive on its n old labels and preserves the number j of contacts. Each ordinary extension with j contacts has exactly n-2j contact-free old labels. Double counting pairs of an extension and a contact-free distinguished label gives

\[
(n-2j)c_j=n[t^j]g_n.
\tag{3}
\]

For j<n/2, extract coefficients from (2). The explicit identity

\[
[z^a t^b](1-2z-tz^2)^{-h}
=\binom{a-b+h-1}{h-1}\binom{a-b}{b}2^{a-2b}
\]

for h=1,2, with coefficients outside their natural ranges zero, gives

\[
[t^j]g_n
=(n-2j)2^{n-2j-3}
\frac{(n-j-2)!}{j!(n-2j)!}
(n^2+3n-6j-4)-n\mathbf1_{j=0}.
\tag{4}
\]

To check the algebra directly, the three contributions in (2), divided by 2^(n-2j-3), are respectively

\[
2\left\{\binom{n-j-2}{j}+2\binom{n-j-2}{j-1}\right\},
\]
\[
(n-j-2)\left\{\binom{n-j-3}{j}+4\binom{n-j-3}{j-1}+4\binom{n-j-3}{j-2}\right\},
\]
\[
4\binom{n-j-1}{j}.
\]

Their sum is the coefficient in (4) before subtracting n at j=0; the n=3 boundary is also immediate from g3=4+2t. Insert (4) into (3), obtaining exactly

\[
c_j=n2^{n-2j-3}\frac{(n-j-2)!}{j!(n-2j)!}
(n^2+3n-6j-4)-n\mathbf1_{j=0}.
\]

When n=2m and j=m, equation(3) gives no information; R3 supplies c_m=m+1, which equals the same displayed formula. Thus no division by zero or omitted highest stratum is hidden in the argument. All other coefficients vanish because a contact uses two different old lines. The specializations c0, c1 and the odd maximum follow by substitution.

## R5: Boolean intervals and the factor two

Use the coconsistent graph description of B(n,n-3), whose order is inclusion (Ziegler's Theorems4.4–4.5 as used in Poliakova's Proposition2.2). For an oriented ordinary extension, resolve each of its j contacts negatively or positively. Since the contacts form a matching, all2^j choices are consistent; their extrema form a Boolean interval of rank j. Conversely, an interval with matching difference has exactly these refinements, by Poliakova's Proposition3.1 and Lemma3.4. This structural correspondence is known and receives its exact credit.

For completeness of the independent check, there cannot be another Boolean interval when n>=4. In a Boolean interval, every subset of its difference set occurs, since the rank is its number of edges and every cover adds one edge. If two difference edges meet at i, choose a third position in row i; there is one because n-1>=3. Freeze that position, and vary the first two among all four choices. One choice has two sign changes in their ordered three-position subsequence, contradicting coconsistency. Thus the difference is a matching. This also excludes full-star and full-graph facial intervals. For j=0 the same statement is the count of singleton intervals.

Orientation reversal exchanges two distinct signed localizations, while each Boolean interval records its oriented sign localization. Therefore b_j(n)=2c_j(n). Poliakova's Theorem3.10 proves the broader spherical/facial classification; it is not our theorem, nor does the nine-page paper give the coefficient enumeration derived here. The restriction n>=4 is used in the three-position argument and cannot be dropped casually.

## Decisive tests and scope

The decisive weighted step is equation(1), together with the factor n-2j in (3). The programs independently enumerate old-line localizations; they do not generate arrays from (1) or from the final coefficients. They obtain c3=(4,6), c4=(12,18,3), c5=(31,50,15), c6=(74,132,57,4). The no-contact stable count through n=9 agrees with the primary published formula. Corrupted endpoint zeros and two contacts on one line are rejected. The matching test enumerates the independent six-label obstruction and the top matching family. The constant-row recurrence and rectangle decomposition prove all n, whereas these finite computations only try to falsify them.

No claim here treats nonordinary parallel extensions or loop extensions as ordinary contacts. R1 is restricted to saturated contact specifications; its uniqueness is not extended to unsaturated ones. None of these proofs uses RH, Dirichlet GRH, a representability assumption for the arbitrary oriented matroid in R1–R2, or a realization of the new pseudoline by a straight line.
