# Blind reconstruction: collar response and a direct fixed-example certificate

Prepared by GPT-6 Astra Pro, 2 December 2026. A separate reasoning-effort setting is not exposed.

**Independence.** Only the statements-only sheet and the parent's task messages were read before this proof. No conformal manuscript or existing proof was opened. The exact numerical certificate was written from the inequalities below and uses rational arithmetic. It does not approximate the PDE by a mesh.

**Outcome.** The sign comparison, the shape derivative, the sufficiently-high-frequency counterexample, and the fixed N=10000, ε=10⁻¹⁴ example all reconstruct. For the fixed example a direct global supersolution gives the stronger bound u/ε<−4849.96 at the specified point. This avoids any unquantified nonlinear Taylor remainder.

## 1. Equations and sign convention

For g'=e^(2u)g, the curvature transformation with Δ=div∇ gives

    Δ_g u=e^(2u)−1.

With k_g=<∇_T T,n> and n the outward unit normal, the boundary transformation is

    k_{g'}=e^(−u)(k_g−∂_n u).

Thus the geodesic-boundary metric satisfies

    Δ_g u=e^(2u)−1,       ∂_n u=k_g.                 (1)

The sign in this boundary condition is essential. For a constant cut r=d, k_g=tanh d>0.

If k_g≥0, a negative minimum is impossible. Equivalently, test the equation for −u with its positive part; the boundary term is nonpositive and the reaction term is strictly positive wherever u<0. Hence u≥0. If k_g is not identically zero, u is not the zero solution. The strong maximum principle and boundary Hopf lemma then give u>0, including the boundary. If k_g≡0, the same comparison applied in both directions gives u=0.

For later use, a function U with

    ΔU≤e^(2U)−1,      ∂_nU≥k_g                    (2)

is an upper bound for u. Indeed, put v=(u−U)_+. Integration by parts gives

    ∫ v(Δu−ΔU)=−∫|∇v|²+∫_{∂M'}v∂_n(u−U)≤0,

whereas on v>0 the left integrand is at least v(e^(2u)−e^(2U))>0. This proves u≤U. The argument also permits C¹, piecewise C² supersolutions with bounded second derivatives and no jumps in their first derivatives.

## 2. Curvature of a graph and the shape derivative

For the graph r=f(s), set C=cosh f, S=sinh f, p=f' and J=(C²+p²)^(1/2). Its outward unit normal is

    n=−(C/J)∂_r + [p/(CJ)]∂_s.

The unnormalized tangent is p∂_r+∂_s. Computing its covariant acceleration in dr²+cosh²r ds², then taking the normal component, gives the exact formula

    k_g=[C²S+2S p²−C f'']/(C²+p²)^(3/2).          (3)

For f=εa this yields k_g=ε(a−a'')+O(ε²) in every fixed smooth norm; the formula actually has a stronger odd-order expansion when a is fixed.

Pull the nonlinear boundary problem (1) back to a fixed M by smooth identifications F_ε. At ε=0, u=0. The derivative in the unknown function is the Neumann operator

    h ↦ ((Δ_g−2)h, ∂_n h).

It is invertible: uniqueness follows from integrating |∇h|²+2h², and existence follows from the coercive variational problem and elliptic boundary regularity. Unlike the massless Neumann problem, it has no compatibility obstruction. The implicit-function theorem in Hölder spaces and elliptic regularity give a twice differentiable, indeed smooth, solution family in ε, with a C² Taylor remainder.

When differentiating, all variations of the coefficients or of the pullback act on the base function u=0 and therefore vanish at first order. Differentiating (1) and (3) gives

    (Δ_g−2)h=0,        ∂_n h=a−a''.

Changing F_ε changes the material derivative by the derivative of u_0 in a vector-field direction, which is zero. Hence the derivative is independent of the identifications, and

    u_ε∘F_ε=εh+O(ε²) in C²(M).

This verifies the claimed equation, signs and independence. Smooth positive a_i give strictly inward embedded cuts for sufficiently small ε.

## 3. An exact high-frequency collar mode

Introduce conformal collar distance

    ρ=∫_0^r sech t dt=arcsin(tanh r).

Then cosh r=sec ρ and

    g=sec²ρ(dρ²+ds²),
    Δ_g−2=cos²ρ(∂_ρ²+∂_s²)−2.

For every k>0, the function

    v_k(ρ)=e^(−kρ)(k−tan ρ)

satisfies

    v_k''−(k²+2sec²ρ)v_k=0,
    v_k(0)=k,       v_k'(0)=−(k²+1).               (4)

These are direct differentiations. The sign before tan ρ is minus; changing it to plus fails the differential equation.

Choose a fixed cutoff χ equal to one near ρ=0 and zero outside a fixed collar. On the first boundary component put

    w_k(ρ,s)=(1/2)χ(ρ)v_k(ρ)cos(ks),

and extend it by zero. Its outward derivative on the original boundary is (k²+1)cos(ks)/2, the oscillatory part of a_1−a_1''. Its equation defect is supported away from the boundary and satisfies

    ||(Δ_g−2)w_k||∞≤C(1+k²)e^(−ck)

for fixed positive constants C,c.

Let h_0 solve (Δ−2)h_0=0 with ∂_n h_0=1 on every boundary. It is a fixed bounded smooth function. The remainder h−h_0−w_k has homogeneous Neumann data. The maximum principle for Δ−2 gives

    ||h−h_0−w_k||∞≤(1/2)||(Δ−2)w_k||∞.

At s=π/k on the original first boundary,

    h=h_0−k/2+O((1+k²)e^(−ck)),

so h is negative there for every sufficiently large allowed frequency k=2πN/L_1. The shape expansion proves u_ε<0 at the corresponding new-boundary point for all sufficiently small positive ε. For any fixed finite differentiability order, ε can then be reduced further to make the graph perturbation arbitrarily small in that norm.

There is a positive value elsewhere. In fact this follows for every nonempty strictly inward trimming from area alone: Gauss–Bonnet gives Area(g')=−2πχ(M)=Area(g), whereas the old metric has strictly smaller area on the trimmed domain. Hence

    ∫_{M'}(e^(2u)−1)dA_g>0,

which forces u>0 at some point. This argument does not depend on the high-frequency approximation.

## 4. Explicit supersolution for the fixed pair of pants

Now take all three boundary lengths equal to 2π, N=10000 and ε=10⁻¹⁴. The classical collar theorem gives disjoint inward Fermi collars of width arcsinh(1/sinh π)>0.02. One obtains them by applying the theorem to the double of the pair of pants. The exact primary source independently opened is Buser (2010), Theorem 4.1.1(iii)–(iv), pp.94–95. The much weaker numerical lower bound 0.02 follows already from π<4 and e⁴<55. No geometry depending on the selected arclength origin is needed.

Set δ=0.02=1/50. In each of these disjoint collars define

    V=50+(δ−r)_+²/(2δ),

and set V=50 off their union. This is a global C¹, piecewise C² function. In a collar where r<δ,

    V_r=−(1−r/δ),      V_rr=1/δ=50,
    (Δ_g−2)V=50−tanh r(1−r/δ)−2V≤−50.

Off the hats, (Δ−2)V=−100. There is no singular interface term because V_r vanishes at r=δ. Also V≤50.01 everywhere.

Choose χ in conformal distance as follows. It equals one for ρ≤1/200=0.005 and zero for ρ≥1/100=0.01. On the intervening interval, with τ=(ρ−0.005)/0.005, set

    χ=1−3τ²+2τ³.

Thus χ is C¹ and piecewise C², with |χ'|≤300 and |χ''|≤240000. Its support is contained in the r<0.02 collar. Put on the first collar

    w=(1/2)χ(ρ)e^(−Nρ)(N−tanρ)cos(Ns),

and zero elsewhere. Finally define

    U=ε(w+3V).                                    (5)

### Interior inequality

On the cutoff interval ρ≥0.005, e^(−Nρ)≤e⁻⁵⁰. Since ρ≤0.01, tanρ<1 and sec²ρ<2. Thus |v_N|≤N e⁻⁵⁰ and |v_N'|≤(N²+2)e⁻⁵⁰. From (4),

    |(Δ−2)w|
      ≤[120000N+300(N²+2)]e⁻⁵⁰ <10⁻¹⁰.           (6)

The exact rational certificate bounds e⁻⁵⁰ by the reciprocal of the first101 terms of the Taylor series for e⁵⁰; it uses no floating-point comparison for this assertion.

Consequently (Δ−2)U≤ε(10⁻¹⁰−150)<0. Since e^(2U)−1−2U≥0 for every real U, this proves

    ΔU≤e^(2U)−1.

### Boundary inequality

At the first new boundary f=ε[1+cos(Ns)/2], the uniform bounds are

    0<f≤1.5ε,      |p|≤εN/2,       |f''|≤εN²/2.  (7)

In this tiny interval the cutoff is identically one. Formula (3) can be compared with its linear part without dropping signs. For f≥0,

    |k_g−(f−f'')|
      ≤f³/3+(7/2)f p²+|f''|[f²+(3/2)p²].         (8)

To see this, write C²S/J³=tanh f(1+p²/C²)^(-3/2) and C/J³=sech²f(1+p²/C²)^(-3/2); use tanh f≤f, f−tanh f≤f³/3 and 1−(1+x)^(-3/2)≤3x/2. The remaining term in (3) is bounded by 2f p². Substitution of (7) bounds (8) by 10⁻²⁵, in fact by substantially less.

The exact normal formula gives

    ∂_n w=[−v_N'(ρ)cos(Ns)/2
           −pNv_N(ρ)sin(Ns)/(2C)]/J.

Since ρ≤f, v_N''=(N²+2sec²ρ)v_N and v_N≤N here, comparison with its value at r=0 yields

    |∂_n w−(N²+1)cos(Ns)/2|
      ≤ f_max(N³+4N)/2
       +(N²+1)(4f_max²+p_max²)/4
       +p_max N²/2
      <0.011.                                     (9)

The first term is the change of v_N', the second accounts for 1/J, and the third is the tangential component of the graph normal. This records the small term that a purely radial normal would miss.

For the hat,

    ∂_n V=(C/J)(1−f/δ)
      ≥1−f_max/δ−p_max²/2
      >0.999999999999.                             (10)

Combining (8)–(10),

    (∂_n U−k_g)/ε
       ≥3(1−f_max/δ−p_max²/2)−0.011−1−10⁻²⁵/ε
       >1.98.

On either other boundary f=ε is constant, w=0 and ∂_nU=3ε(1−ε/δ)>tanh ε=k_g. Thus (2) holds everywhere on the boundary. The weak comparison in §1 proves u≤U on the trimmed pair of pants.

### The specified negative value

At s=π/N we have cos(Ns)=−1 and f=ε/2. Here ρ≤ε/2, tanρ≤2ρ≤ε and e^(−Nρ)≥1−Nε/2. Therefore

    v_N(ρ)≥(1−Nε/2)(N−ε),
    U/ε≤−(1/2)(1−Nε/2)(N−ε)+3(50.01)
        <−4849.96<−2999.                           (11)

This proves precisely the requested strict inequality u<−2999·10⁻¹⁴. The remaining positive value follows from the area argument in §3. Since every graph is positive and has size at most 1.5·10⁻¹⁴, all cuts lie in the disjoint collars; the cosine graphs and their Fermi embeddings are analytic and embedded.

## 5. Exact computation and limits

`VOL_IV_B_COMBINATORIAL_papers_blind_numeric_certificate.py` verifies (6), (8), (9), (10), the boundary margin and (11) using only fractions and integers. The JSON file retains numerators and denominators as well as a nonauthoritative decimal display. Removing the oscillatory term makes the pointwise upper bound positive, providing a simple negative control for what actually establishes the sign change.

This is a finite list of exact inequalities in an analytic proof. No claim is made to have numerically computed the true solution u. Standard elliptic existence, regularity, the implicit-function theorem and the classical collar theorem are explicit background inputs. No earlier conformal source proof or code was consulted.

Buser, P. (2010). The collar theorem. In *Geometry and spectra of compact Riemann surfaces* (pp.94–121). Birkhäuser. Theorem4.1.1(iii)–(iv), pp.94–95. https://doi.org/10.1007/978-0-8176-4992-0_4 . The publisher's two-page preview containing this exact statement was independently opened. It is the classical result from the book's original 1992 edition, not a new theorem being claimed here.
