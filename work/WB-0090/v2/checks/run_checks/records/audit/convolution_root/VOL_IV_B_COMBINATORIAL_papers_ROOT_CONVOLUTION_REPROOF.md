# Independent reconstruction of the convolution statements

2 December 2026. GPT-6 Astra Pro (OpenAI), separate reasoning-effort setting not exposed. This is a new derivation in this run, not an inherited check.

## Exposure boundary

Root read the statement-only packet, and no old convolution manuscript proof, new author proof packet, or author program, before deriving the weighted two-point theorem, the co-singleton criterion, complementation, the core reduction, and the elementary negative interval results below. The preparer's messages supplied the claims and source roles, not their proofs. Root pointed out that Candidate2 must require an injective **group homomorphism**, not merely an injective set map; that ambiguity was repaired before publication.

For the later coset generalization, the preparer suggested the subgroup-averaging mechanism. Root then derived the exact torsion-lift condition before seeing the statement-only addendum containing the same condition. This is a separate corroborating derivation, with that mechanism exposure recorded; it is not labeled a strictly blind reconstruction of the coset extension. A further worker should receive the strongest addendum alone. The extension from index3 to index2 was expressly announced by the preparer and is verified below. None of these qualifications is suppressed in the final check record.

All notation follows the packet: convolution is (f*g)(x)=sum_y f(y)g(y^{-1}x); M_k is the sum of the k largest values, with zero padding; weak majorization means all those inequalities, without requiring equal total mass. A chain cone is the nonnegative span of indicators of nested finite sets.

## 1. Two-point concentration and its full inverse statement

Let alpha >= beta >0, let |A|=m>=1, and b!=c. Write d=cb^{-1}. Directly from convolution,

    1_A*(alpha delta_b+beta delta_c)=alpha 1_(Ab)+beta 1_(Ac).

Right multiplication of the intersection by b^{-1} shows that its size is r=|A intersect Ad|. The decreasing profile therefore has r copies of alpha+beta, m-r copies of alpha, m-r copies of beta, and zeros. This computation does not require the group to be abelian.

Increasing r by one replaces an alpha and a beta by alpha+beta and zero. The new profile majorizes the old one: concentrating two nonnegative coordinates in this way increases every top-k sum. The domination is strict at k=r+1, where the increase is beta. Thus the extremal profile is exactly the one with maximum possible overlap.

Overlap m means that A=Ad. A finite nonempty set invariant under right multiplication by a nonidentity d is a union of finite orbits of length ord(d)>1. Hence ord(d) divides m, and some prime p dividing m is the order of an element of the group. Conversely, if an element has prime order p dividing m, choose m/p of its right orbits. This is possible whenever m is an admissible cardinality, and yields overlap m.

If no such prime-order element exists, every overlap is at most m-1. Choose any nonidentity d. If it has infinite order, a segment of m consecutive powers has overlap m-1. If its order is t<infinity, no prime dividing t divides m. In particular, writing m=qt+s gives 1<=s<t. Take q complete right-d orbits and one proper segment of length s in another orbit. There are enough orbits because the group has at least m elements and all its right-d orbits have size t. This also has overlap m-1. Therefore the exact maximum is the packet's D_G(m). For a finite group, Cauchy's theorem converts the prime-order criterion to gcd(m,|G|)>1.

The inverse statement is exact. On each infinite orbit, the occupied finite subset splits uniquely into consecutive segments. On each finite cyclic orbit, a proper occupied subset similarly splits into cyclic consecutive segments; a complete orbit has no exit. The number of elements of A whose successor is outside A is m-|A intersect Ad|, and is exactly the number of these incomplete occupied segments. Thus defect zero means a union of complete finite orbits; defect one means such a union together with one proper segment in one further orbit. For infinite-order d there are no complete finite orbits, so defect one means one geometric progression. This proves both the equality cases and the quantitative statement. At m=1 the description gives one segment. At beta=0 or m=0 all products in question are trivially extremal and the positive-weight inverse criterion is not asserted.

### Why this handles all weak-majorization competitors

For f' weakly majorized by an m-point indicator, 0<=f'<=1 and total mass<=m. On a sufficiently large finite set containing its support, increase coordinates to a vector f''>=f' of mass m with coordinates in [0,1]. It is a convex combination of m-point indicators: the vertices of the slice [0,1]^s with sum m are exactly its zero-one vectors. A vertex with two fractional coordinates admits a nontrivial perturbation in opposite directions, and a single fractional coordinate is impossible because the sum is integral.

Likewise, g' weakly majorized by (alpha,beta,0,...) satisfies 0<=g'<=alpha and total mass<=alpha+beta. Increase it to total mass alpha+beta in a finite padded set. The vertices of that capped slice are precisely the permutations of (alpha,beta,0,...), with the evident two-alpha form when alpha=beta. The same two-fractional-coordinate perturbation proves this claim. Nonnegative convolution is monotone, convolution is bilinear, and M_k is convex. Hence every f'*g' is majorized by the common maximum over indicator/two-point rearrangements just calculated. Conversely, any pair with smaller overlap is defeated by an attained maximal-overlap rearrangement. This proves the claimed equivalence with extremality, not just maximality among fixed supports.

## 2. A local co-singleton criterion

Let G be finite of order N>=2, let J=1_G, and let f=J-delta_v. Since J*J=NJ and J*delta_g=delta_g*J=J, direct expansion gives, for every k>=1,

    f^{*k}=c_k J+(-1)^k delta_(v^k),
    c_k=((N-1)^k-(-1)^k)/N.

If f belongs to a cone with label a, its kth power belongs to the cone with label a^k. Any two functions in one chain cone are comonotone: for any x,y, the product of their differences at x,y is nonnegative. This follows by ordering the nested indicator generators once and observing that all their nonnegative combinations have that common weak order.

Suppose a has order r. If r is even, compare f and f^{*(1+r)} in the same cone. They have negative spikes at v and v^{1+r}; two different negative-spike positions are not comonotone. Therefore v^r=e. If r is odd, comparison of f and f^{*(1+2r)} similarly gives v^{2r}=e. Comparison of f and f^{*(1+r)} has opposite spike signs, and forces their positions to be different. Thus v^r!=e. These are precisely the stated two parity conditions. The argument works at N=2 as well; index1 is the zero-function exception.

### Explicit sufficient systems

Assume first that r is even and v^r=e. For j modulo r, take the chain generated by G together with {v^j} when j is even, and G minus {v^j} when j is odd. The cyclic index makes both parity and the point well-defined. Products of the nonconstant generators have the three forms

    delta_p * delta_q = delta_(pq),
    delta_p * (J-delta_q) = J-delta_(pq),
    (J-delta_p)*(J-delta_q)=(N-2)J+delta_(pq).

Here all points are powers of v, so multiplication follows addition of labels. Products with J are nonnegative multiples of J. This proves the entire cone grading, including N=2.

If r is odd and w=v^r is a nonidentity involution, use exponents modulo2r. For each label j, let e_j be the even exponent and o_j the odd exponent congruent to j modulo r. Put p_j=v^{e_j} and q_j=v^{o_j}. Then q_j=p_j w and p_j!=q_j. The three generators are {p_j}, G minus {q_j}, and G, in that nested order. The same three product identities show closure, because sums of even/odd exponents select the required type at the sum label.

In both constructions, rho(j)=v^{2j} is a well-defined homomorphism from C_r. Reflection fixes each generator: the special point p has p^2=v^{2j}, and inversion followed by multiplication by rho(j) sends it back to itself. For the odd-r construction the same holds for q_j. Alignment after left translation is also explicit. For odd r, translating p_l to p_j simultaneously translates q_l to q_j. For even r, align equal-type special points; for opposite types choose a translation that puts the singleton inside the complement. Thus these are core systems, not merely graded cones.

If G has odd order, it has no nonidentity involution. Hence an odd-order label cannot support a co-singleton. Every label in a finite odd-order H has odd order, giving the obstruction without any rho. An injective group homomorphism H->G forces H to have odd order when G is finite odd. For a finite H mapping homomorphically to odd G, cardinality completeness requires |H| even; since |image rho| is odd, |kernel rho| is even. The cyclic interval system below attains kernel two for odd cyclic G.

## 3. Complements of subgroup cosets and the exact reflection lift

Let K<=G be a proper subgroup and v normalize K. Write k=|K|, n=[G:K]>=2, E=1_K/k and J=1_G/k. Then E*E=E, J*J=nJ, and J*E=E*J=J. For v in the normalizer, E commutes with delta_v and the elements E_j=delta_(v^j)*E satisfy E_i*E_j=E_(i+j). The normalized complement is F=J-E_1, and

    F^{*s}=((n-1)^s-(-1)^s)J/n+(-1)^s E_s.

The supports of the E_s are cosets v^sK, either identical or disjoint. Comparing same-label powers as above forces q^r=K when r is even, and q^r a nonidentity involution when r is odd, where q=vK in N_G(K)/K. Different same-sign exceptional cosets violate comonotonicity; equal opposite-sign exceptional cosets do so as well. This remains true at index two.

Conversely, replace the singleton sets in Section2's construction by the corresponding cosets of K. If r is even there is one coset or complement generator at each label. If r is odd there is a coset P_j and the complement of the distinct coset Q_j, with P_j contained in that complement. Include G. The normalized product identities are exactly those of Section2 with N replaced by n; multiplying by k merely rescales nonnegative coefficients. Hence the chain grading exists. The same left translations give pairwise alignment.

For a reflection homomorphism rho:C_r->G, reflecting G minus vK at label1 requires

    rho(1) K v^{-1} = vK,

so h=rho(1) lies in v^2K and h^r=e. This is necessary even if that indicator was initially only a member of its cone: each generator, and hence each cone element, is invariant under the common reflection.

Conversely, if h in v^2K satisfies h^r=e, it normalizes K and h^jK=v^{2j}K. Define rho(j)=h^j. For any special coset v^sK used at label j, the construction gives 2s=2j modulo2r in the quotient, so

    h^j (v^sK)^{-1}=v^sK.

Its complement is therefore fixed as well. This proves the exact additional lift condition. In C9 with K={0,3,6}, v=1 and r=6, the quotient condition holds, but the coset2+K={2,5,8} has no element annihilated by6. Thus a graded aligned system exists and a reflection homomorphism does not. Quotient data alone cannot supply that homomorphism.

## 4. Complementation preserves indicator extremality

For finite G of order N, fix |A|=a and |B|=b, and put u=1_A*1_B. Complementing the first factor gives bJ-u. Since the total mass of u is ab,

    M_k(bJ-u)=kb-ab+M_(N-k)(u),  0<=k<=N.

Thus among vectors of the common mass ab, majorization of u is equivalent to majorization of the complemented vector. The map A' -> G minus A' bijects all rearranged supports. The weak-majorization reduction of Section1, now using two hypersimplices, reduces arbitrary input competitors to indicators of the prescribed sizes. Consequently extremality is unchanged by complementing either factor. Empty/full sets cause no exception. Two co-singletons are extremal because complementing both reduces to two singleton indicators, whose convolution is a unit point mass, the maximal possible profile of total mass at most one. The weighted theorem's unweighted case therefore also classifies pairs with an N-2-point factor.

## 5. The core comparison mechanism, separately reconstructed

A reflection identity B=rho(b)B^{-1}, together with a left translation t making both chains nested, gives a point x=t rho(b) where each indicator intersection has size min(|A|,|B|). Summing the layer-cake decompositions proves that every pair from the core is peak-extremal.

For full pair extremality, the important property is that all products of generator indicators from labels a,b lie in the same chain cone C_ab. Their top-k sums are therefore additive under nonnegative linear combinations. If every generator pair is extremal, this proves extremality for all cone elements after applying weak-majorization decomposition to each input. A complete finite-dimensional justification of the decomposition is as follows. The polytope defined by all subset inequalities sum_(i in S)u_i<=sum_(j<=|S|)f_j^down and u_i>=0 has support function obtained by sorting the nonnegative coefficients of a linear functional and summing successive differences. It is the convex hull of permutations of truncated vectors (f_1^down,...,f_l^down,0,...). Every such truncation is a partial permutation of f. Thus any competitor is Df for a convex combination D of partial permutation matrices. Applying D to each nested indicator gives a function weakly majorized by that indicator. Top-k subadditivity for the competing sum and top-k additivity for the original common-chain products prove the desired inequality. The reverse implication follows by taking generators.

If the original class is convolution closed, induction gives all ordered-factor majorization inequalities from pair extremality. Conversely that collection includes two factors. With cardinality completeness, three-factor peak inequalities force pair extremality: to test M_k(f'*g'), choose a cardinality-k original indicator h, and replace it by the inverse of a maximizing k-point support for f'*g'. Its convolution peak is M_k(f'*g'); the original three-factor peak is at most M_k(f*g). This proves every required partial-sum bound.

A translation-stable core containing one singleton contains every singleton. Assign delta_g and delta_h any labels a,b. Reflection gives rho(a)=g^2 and rho(b)=h^2. Their convolution delta_(gh) is in C_ab, so reflection there gives rho(ab)=(gh)^2. The homomorphism law yields g^2h^2=(gh)^2 and hence gh=hg. This proves abelianness; cardinality completeness is unnecessary once the singleton and translation assumptions are stated.

Universal symmetry of peak extremality also characterizes abelian groups. The forward direction for abelian groups is immediate. If x,b do not commute, take f=2delta_x+delta_(xb^{-1}) and g=2delta_e+delta_b. The convolution f*g attains the rearrangement bound5 at x. Attaining5 in g*f would require its unique weight-two entries to align, forcing the evaluation point x, and then its weight-one entries require b^{-1}x=xb^{-1}. This is impossible. The strict weights avoid the inversion ambiguity of two unweighted points. Inversion/reversal and two-sided outer translations preserve all profiles and their competitor classes, proving the packet's invariances.

## 6. Interval boundary and its literature limit

For cyclic intervals whose doubled midpoints and cardinality parities match a label in C_(2N), convolution closure follows by the ordinary interval trapezoid when the support sum does not wrap: all level sets are concentric intervals whose lengths differ by two. If the two lengths a,b have a+b>N, use

    1_A*1_B=(a+b-N)1_G+1_(G minus A)*1_(G minus B).

The complementary intervals have midpoint labels shifted by N, whose sum has the same label modulo2N; their lengths sum to less than N. Reflection and alignment are immediate from integer representatives of doubled centres differing by zero or one. This proves the graded-core framework, not the positive unrestricted rearrangement theorem. The latter is a known input from Lev and needs its exact primary citation, not a purported new proof here.

For composite N choose a subgroup of prime order p<=N/2 and compare two length-p intervals with two copies of that subgroup. The subgroup product has p entries equal to p and hence M_p=p^2. The interval product has a nonzero triangular profile on2p-1>p points, without wrap, so M_p<p^2. Taking a third size-p interval gives the same strict failure for the three-factor peak bound, while the three subgroup indicators have peak p^2. This verifies the negative part for every composite N. No proof of the packet's assertion involving the as-yet-undefined symbol T(C_N) is claimed here; that notation must be supplied before its own targeted check.

## 7. Check status and limits

The accompanying original standard-library program constructs finite multiplication and convolution tables directly, checks the weighted profiles and their common majorization maxima, all complemented support pairs in selected groups, same-label power compatibility, explicit coset chain gradings, all their generator products, left-translation alignment, and every displayed reflection when a lift exists. Known positive cases and deliberately false assertions are separated. Its exact coverage and isolated replay are recorded in the JSON output and replay manifest. These finite checks support the uniform arguments above; they do not prove an untested infinite case by extrapolation.

The strongest coset theorem still requires a further statement-only reader because its averaging mechanism was suggested before this derivation. The primary-source comparison, full manuscript referee and final publication judgment are separate gates. No human or proof-assistant verification is claimed.
