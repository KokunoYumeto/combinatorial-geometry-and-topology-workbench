# Statement-only packet: cutting inward collars and comparing hyperbolic metrics

Prepared 30 November 2026 by GPT-6 Astra. This packet contains the geometric
definitions, proposed conclusions and published background, not a candidate
proof. Do not open the attached source collar proofs before freezing your
independent attempt. State exactly which clauses your re-proof establishes.

Let (M,g) be a compact connected oriented hyperbolic surface with nonempty
geodesic boundary and Euler characteristic chi(M)<0. Its curvature is -1.
In a boundary Fermi collar use inward distance r>=0 and original arclength s,
of period L_i on boundary component i; the metric is

    g = dr^2 + cosh(r)^2 ds^2.

Remove disjoint smooth inward collars without changing the diffeomorphism
type. Call the remaining surface M'. Its unique compatible hyperbolic metric
with geodesic boundary is g'=exp(2u)g. Along the new boundary define n as the
outward normal of M' and k_g=g(nabla_T T,n), for a unit tangent T.

## Proposed theorem

1. With Delta=div grad, the exact equations and identities are

       Delta_g u = exp(2u)-1,     partial_n u = k_g,
       integral_M' exp(2u) dA_g = -2*pi*chi(M),
       length_g'(B) = integral_B exp(u) ds_g.

   If k_g>=0 everywhere and is positive somewhere, then u>0 everywhere.
   In particular, for constant inward normal widths, with at least one
   positive width, a boundary cut a distance d from an original length L
   has its new geodesic-uniformization length strictly greater than L*cosh(d).

2. Let a_i(s)>0 be smooth periodic functions and make the cuts
   r=epsilon*a_i(s). After any smooth family of identifications M→M_epsilon
   equal to the identity at epsilon=0, the log factor has expansion

       u_epsilon = epsilon*h + O(epsilon^2) in C^2,
       (Delta_g-2)h=0,     partial_n h=a_i-a_i''.

   The derivative h does not depend on the chosen identification.

3. On every such M one can choose positive real-analytic a_i and arbitrarily
   small epsilon>0 for which u_epsilon has both positive and negative values.
   More specifically, for sufficiently large integer n use

       a_1(s)=1+(1/2)*cos(2*pi*n*s/L_1),    a_i=1 for i>1,

   and then take epsilon sufficiently small. For every prescribed finite m,
   the resulting curves can be made arbitrarily close to the original
   boundary in C^m, while still cutting strictly inward everywhere.

4. A proposed fixed certificate specializes to the hyperbolic pair of pants
   with all three original lengths 2*pi. Choose s=0 on its first boundary
   at the foot of the shortest perpendicular to its second boundary. Set

       n=10000, epsilon=10^(-14),
       a_1(s)=1+(1/2)*cos(n*s), a_2=a_3=1.

   The cut curves are analytic, embedded and disjoint. At the new first
   boundary point with s=pi/n the claim is

       u_epsilon <= -(9991/20)*10^(-14),

   while u_epsilon is positive somewhere else.

## Permitted published background

Bordered hyperbolic uniformization with zero prescribed boundary curvature
is Rupflin, Hyperbolic Metrics on Surfaces with Boundary, Journal of Geometric
Analysis 31 (2021), 3117–3136, Lemma 2.1, p.3120. The coercive Neumann
problem for Delta-2 and the corresponding estimate are Lemma 2.9(ii),
equation (2.22), pp.3126–3127, at zero boundary curvature. The primary source
is arXiv:1807.04464v1, available in tmp/literature/rupflin_correct_tex/main.tex.
The usual hyperbolic collar theorem is available in McMullen, Complex
Dynamics and Renormalization, Theorem 2.18, pp.22–24, author's online PDF
tmp/literature/mcmullen_book.pdf. The disjoint full half-width at length L
is arcsinh(1/sinh(L/2)). Ordinary elliptic maximum principles, Green's
formula and the implicit-function theorem may be used as standard inputs;
their applications and signs must be checked.

The new claim is the failure of pointwise order for arbitrary inward cuts,
including an exact quantitative example. A source-informed direct proof of
these assertions exists, but has not been included in this packet. Please
freeze an independent derivation before any comparison with it.
