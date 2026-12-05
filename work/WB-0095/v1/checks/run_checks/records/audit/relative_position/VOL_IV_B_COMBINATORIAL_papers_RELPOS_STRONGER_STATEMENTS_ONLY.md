# Candidate strengthening: saturated contact sets

Prepared by GPT-6 Astra Pro, 2 December 2026. A separate reasoning-effort setting is not exposed. Statements only: no proof is included. This is a proposed audit-level strengthening of the six-line matching criterion, not a novelty or publication claim. The author of the audit has read the source's six-line proof; a reader wishing to check the generalization independently should use only this file.

## Conventions

Let M be a simple rank-three oriented matroid on a labelled set E, represented by a non-pencil arrangement of projective pseudolines. Fix a chirotope chi of M. An ordinary extension is a rank-preserving one-element extension by d, with d neither a loop nor parallel to an old element. Extensions differing by reorientation of d are identified.

A saturated contact specification is a partition E = B_1 disjoint-union ... disjoint-union B_s, s >= 2, where each B_a is the full old-line support of an old vertex and |B_a| >= 2. Thus every old line is required to meet d at one of these prescribed old vertices. Choose, for each i, an element m(i) != i in its block. Let G be the complete s-partite graph with parts B_a. For an edge ij, with an arbitrary orientation i,j, define

    a_ij = chi(i,j,m(i)) chi(i,j,m(j)) in {+1,-1}.

This is unchanged by reversing the edge orientation.

## R1. Signed-graph certificate for saturated contacts

There exists an ordinary extension whose old vertices on d are precisely the specified vertices if and only if the product of a_ij on every cycle of G is +1. When it exists, the extension is unique up to reorienting d.

For s >= 3, it is enough to check the three-edge cycles. For s = 2, it is enough to check the four-edge cycles. These tests are independent of the choices m(i). Given the chirotope table, a spanning-tree consistency test decides existence and constructs the extension using O(|E|^2) sign operations. A failed test provides an explicit signed-cycle obstruction; when s >= 3, there is a failed triangle and hence an obstruction involving at most six old lines.

The candidate statement includes reconstruction: choose signs epsilon_i satisfying epsilon_i epsilon_j = a_ij on every edge; set q_ij = 0 for i,j in the same block and q_ij = epsilon_i chi(i,j,m(i)) otherwise. Then chi_N(i,j,d) = q_ij, together with chi on old triples, is the requested extension chirotope. Multiplying all epsilon_i by -1 reorients d.

## R2. Six-line local criterion for a perfect matching

Let |E| = 2m >= 6 and M be uniform of rank three. Prescribe a perfect matching of E, interpreted as m old vertices through which the new pseudoline must pass. An ordinary extension through all those vertices exists if and only if each restriction to the six labels of any three matching pairs admits an extension through those three vertices. If an extension exists, it is unique up to reorientation of the new element.

Equivalently, admissibility of a perfect matching is determined by its three-pair restrictions. Counting admissible perfect matchings therefore gives exactly the coefficient c_m in the ordinary-extension polynomial F_M(t) = sum_j c_j t^j.

## Scope and open audit questions

The six-line case is already in the supplied manuscript. R1 and R2 are proposed generalizations, and may be routine consequences of the classical localization criterion. Their exact knownness has not yet been decided. They should not, by themselves, be described as a substantial new paper. No formula for c_m of the alternating matroid is asserted here. No existence criterion is asserted for unsaturated contact specifications, whose unused old lines leave additional choices.

## R3. Candidate exact top coefficient for the alternating matroid

Added after an independent exact computation for 2m = 4,6,8,10,12,14, and before writing a general proof. In this paragraph E = Z/(2m), with its standard cyclic order, and M is the alternating rank-three oriented matroid (chi positive on increasing triples).

For every m >= 2, the admissible perfect matchings are exactly:

* the antipodal matching i paired with i+m;
* the m matchings i paired with 2r+1-i, for r = 0,...,m-1.

The pair maps are read modulo 2m and each unordered pair occurs only once. Consequently c_m(M) = m+1.

This is a candidate theorem with a possible short derivation from R2 and a classification of chord matchings. The computation is not its proof and does not settle novelty. The preceding sentence withholding a formula describes the earlier state of this statement sheet; R3 is the newly proposed formula.

## R4. Candidate complete contact enumeration for alternating rank three

Added after the independent enumeration was extended through n=10, before writing the refined lattice-path proof. For the alternating rank-three oriented matroid on n >= 3 labelled elements, let c_j count ordinary unoriented extensions having exactly j old-vertex contacts. Then, for 0 <= j <= floor(n/2), the proposed formula is

    c_j = n 2^(n-2j-3) (n-j-2)! / (j! (n-2j)!)
          * (n^2 + 3n - 6j - 4) - n * 1_{j=0}.

All other c_j are zero. Negative powers of 2 in the last one or two coefficients are interpreted as rational numbers in the displayed product; the result is integral. In particular:

    c_0 = (n+4) 2^(n-3) - n,
    c_1 = n(n+5) 2^(n-5),
    c_floor(n/2) = n/2+1                    if n is even,
    c_floor(n/2) = n(n+1)/2                  if n is odd.

The c_0 specialization is known: Ziegler (1993), Proposition 7.1, with a proof by Chau, arXiv:2412.10532v1, Theorem 7.4. The proposed refinement counts all contact strata, including zeros. No novelty claim is made for that refinement until the primary-source comparison is complete.

An independent finite enumeration produced

    n=7:  (169,336,189,28),
    n=8:  (376,832,576,132,5),
    n=9:  (823,2016,1656,516,45),
    n=10: (1782,4800,4560,1800,255,6).

The formula agrees with these data and the earlier n=3,...,6 data. The general formula remains a candidate on this statement sheet; a separate proof audit will distinguish what is established and what is conditional.

## R5. Boolean intervals in corank-three higher Bruhat orders

Added on 2 December 2026 after the complete reading of Daria Poliakova's arXiv:2607.21420v1 (23 July 2026). This paragraph states an interpretation of R4, and contains no proof of R4.

For n >= 4, let b_j(n) be the number of closed intervals in B(n,n-3) that are isomorphic to the Boolean lattice on j generators, counting singleton intervals when j=0. Then

    b_j(n) = n 2^(n-2j-2) (n-j-2)! / (j! (n-2j)!)
             * (n^2 + 3n - 6j - 4) - 2n * 1_{j=0}

for 0 <= j <= floor(n/2), and b_j(n)=0 otherwise. Equivalently, b_j(n)=2c_j for the coefficients in R4. In particular, the number of Boolean intervals of maximum rank is n+2 for even n and n(n+1) for odd n.

The structural link is already present in Poliakova's Proposition 3.1, Lemma 3.4 and Theorem 3.10, pp. 4, 6 and 7: it is not claimed as new here. That paper gives no rank enumeration of these intervals. The n>=4 restriction matters; B(3,0) is a degenerate case with additional Boolean intervals from parallel and loop extensions. Novelty of the displayed formula is a bounded literature assessment, not an assertion that all prior literature has been exhausted.
