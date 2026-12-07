# Direct recheck of the explicit three-puncture calculations

Worker: /root, GPT-6 Astra Pro, ChatGPT Work; exact effort selector not exposed. Date:7December2026, Europe/Berlin. The parent read all1405 source lines by this stage. These calculations were done directly from the printed formulas without reading the historical example program. The separate source worker reran that unchanged program; its receipt is independent evidence, not the derivation below.

## Example7.1: slit disk

For z=4u/(1+u)^2,

\[
z'=4(1-u)/(1+u)^3,\quad
z-1=-(1-u)^2/(1+u)^2.
\]

Dividing (z')^2 by z^2(z-1) gives exactly -1/u^2. The derivative z'(0)=4 gives the radius. The inverse branch is u=(1-sqrt(1-z))/(1+sqrt(1-z)), with square root1 at zero. This maps the slit complement to the disk, fixing zero. The radius endpoint follows from the separately checked weighted-extremal input and large-length theorem; the rational calculation alone is not that theorem.

## Example7.2: half-planes and the regular marked point

For z=u/(1+u), z'=1/(1+u)^2 and z-1=-1/(1+u). Thus the pullback of -dz^2/[z^2(z-1)^2] is -du^2/u^2. The inverse u=z/(1-z) satisfies |u|<1 exactly when 2 Re z<1. The derivative at zero has modulus1; exchanging0 and1 gives the other disk with radius1. The limiting product is1 and the finite cap inequality is strict by TheoremA's support condition.

At infinity this quadratic differential is regular: in s=1/z it is -ds^2/(1-s)^2. The separating line is a circle through that regular marked point. Thus the relevant graph and characteristic domains are taken on the marked punctured surface: that trajectory is cut at the removed mark, and the two characteristic disks avoid it. The statement packet explicitly places zero-weight marks on its graph. The exact marked-surface convention in the cited extremal theorem is still being source-checked; this calculation does not itself assign a new-error verdict.

## Example7.3: symmetric domain and derivative

The numerator z^2-z+1 has roots alpha=(1+i sqrt3)/2 and beta=conjugate(alpha), with alpha beta=1. The printed evaluations on z=1/2+it and on z=exp(i theta) are positive on the stated open arcs: the first numerator is3/4-t^2, and the second is1-2cos(theta), with positive denominator2(1-cos(theta)). Reflection z->1-z supplies the third arc. The arcs form the three edges between the two zeros and cut the sphere into the three stated marked regions.

For the disk at0, the square root with residue i is single valued on the punctured disk. Its period around0 is-2pi, so exp(-i integral sqrt(Q)) is single valued and has one simple zero at0. Horizontal boundary arcs give constant boundary modulus; continuity at the zeros makes the constants agree. After scaling this modulus to1, the map is proper to the unit disk, of degree1 by its only zero. The argument also checks that no interior critical point occurs. This verifies the identification with a characteristic disk, once the cited uniqueness theorem is supplied.

For m=(z-alpha)/(z-beta),

\[
m(0)=e^{2\pi i/3},\qquad m'(0)/m(0)=i\sqrt3.
\]

The rotated sector has argument between0 and2pi/3 and contains e^{-i pi/3}m(0)=e^{i pi/3}. Its3/2 power has v(0)=i and v'(0)=-3sqrt3/2. For U=(v-i)/(v+i),

\[
U'(0)=3i\sqrt3/4,\qquad |U'(0)|=3\sqrt3/4,
\qquad R=4/(3\sqrt3).
\]

The transformations z->1-z and z->1/z generate the mark permutations, and have derivative modulus1 in the listed coordinates z,z-1,1/z. They therefore preserve these radius normalizations. No equality of differently normalized radii is assumed.

## Proposition7.4: geometric and numerical contradiction

The asserted containment gives |z+1/2|^2<=7/4<16/9; the difference16/9-7/4=1/36 is positive. The annulus with radii4/3 and7/5 is outside that region. The marked point1 is at distance3/2 from its center, with3/2-7/5=1/10; infinity is also outside. Its core curves encircle the cap at0 and represent the required boundary class. Domain/curve-family monotonicity of extremal length gives the stated upper bound2pi/log(21/20). The hyperbolic metric supplies the lower bound1024/(2pi), with core area2pi and boundary-minimizing geodesic length32.

The numerical comparison can be justified without a decimal approximation. Integration gives log(1+t)>t/(1+t) for t>0, hence log(21/20)>1/21. Also

\[
1024/21-4(22/7)^2=1360/147>0.
\]

For the remaining pi bound, polynomial division gives

\[
\frac{x^4(1-x)^4}{1+x^2}
=x^6-4x^5+5x^4-4x^2+4-\frac4{1+x^2}.
\]

Integrating over[0,1] yields22/7-pi; the original integrand is strictly positive in(0,1). Therefore pi<22/7 and the full displayed contradiction is strict. This checks every constant in the obstruction.

## Corollaries7.5–7.6 and graph comparison

For two separate one-active components, the weighted supports add to2a log4=a log16; for a loop using the two equal-weight marks, the support is H(a,a,0)=0. The graph theorem then gives respectively the punctured disks0<|q|<16 and0<|q|<1, with all phases and unique common length.

The finite-type curve argument uses the topological genus/puncture classification explicitly: a compact genus0 curve has trivial fundamental group; a compact positive-genus curve is not cyclic; a genus-g curve with k>=1 points removed has free fundamental group of rank2g+k-1. Rank1 therefore gives g=0,k=2 and the surface C*. Every bounded holomorphic function on C* extends across both missing points and is constant on the compact sphere. The punctured disk's coordinate is bounded and nonconstant, ruling out a biholomorphism with that algebraic curve. The property is tested through actual maps and fundamental groups.

The manuscript graph proof agrees with the parent's earlier statement-only Hessian, summed-defect, phase-inverse and equivariant retraction reconstruction. The manuscript proves nonproperness using TheoremB's all-positive limiting radii; the independent record also supplies a subsequence proof using only TheoremA's uniform defect and coordinate upper bounds. Both arguments exhibit a compact target set with an escaping inverse sequence. No correction follows from that alternative proof.

## Disposition

The explicit algebra, constants, domains and topological argument above pass direct recheck. Their uses of the global radius and weighted-extremal theorems remain subject to the ongoing independent/source checks. This record supplies no new numerical run claim and no complete-paper certification.
