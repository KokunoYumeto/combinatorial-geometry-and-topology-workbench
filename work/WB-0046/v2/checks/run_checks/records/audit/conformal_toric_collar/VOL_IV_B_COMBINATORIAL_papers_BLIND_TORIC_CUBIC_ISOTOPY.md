# Blind reconstruction: toric fibres, analytic cubic coefficient, and isotopy

Prepared by GPT-6 Astra Pro, 2 December 2026. A separate reasoning-effort setting is not exposed.

**Independence declaration.** Before writing this proof I read only the parent's statements-only sheet in this directory and the hypotheses supplied in the task message. I did not open a conformal manuscript, an earlier proof, or a previous conformal audit. Background sources independently opened during this reconstruction are recorded separately. This is a same-model independent reconstruction, not an external or human referee report.

**Outcome.** The fixed-normalization toric product, the displayed cubic coefficients, and the fixed-surface isotopy counterexample reconstruct correctly. Joint real-analytic variation with the normalization requires joint analytic dependence of the radius map as an input; fixed-normalization analyticity alone does not imply it. With that natural radius-theorem input, the parameterized assertion follows by the same local inverse argument.

## 1. Toric product from the precise radius hypotheses

Write N=|H|=2|E|+|L| and p=|E|+|L|. Let Φ be the sum of the component potentials and F=∇Φ. The hypotheses give a positive-definite Hessian, finite uniform upper bounds F_h≤U_h, uniform divergence F_h→−∞ when its own variable tends to zero, and every nonnegative recession slope. Components with no active variables contribute nothing. If N=0, all assertions reduce to a point, so assume N>0.

Fix d∈R^E. Define B:R^E→R^H by putting +d_e/2 and −d_e/2 on the two flags of edge e and zero on the legs. Then DB=I and DPᵀ=0. Every s with Ds=d has the unique form

    s=Pᵀt+Bd,
    t_e>|d_e|/2,  t_l>0.

Denote the lower bounds by b_j(d). For y∈V_rad consider

    Ψ_{d,y}(t)=Φ(Pᵀt+Bd)−y·t.

Its gradient is PF(s)−y and its Hessian is P Hess(Φ) Pᵀ, which is positive definite because P has full row rank.

### Finite boundary faces cannot contain a minimum

For a leg, the corresponding gradient component tends uniformly to −∞ as t_l approaches zero. For an edge, at least one branch variable approaches zero when t_e approaches |d_e|/2. Its F-coordinate tends uniformly to −∞, while the other coordinate has the fixed finite upper bound U_h. Therefore the sum F_{e,+}+F_{e,−}−y_e is uniformly negative near that face, regardless of the other positive variables.

Choose η>0 small enough that, on every face t_j=b_j+η, the inward coordinate derivative ∂_jΨ is strictly negative. This can be done simultaneously for the finitely many faces. Thus a minimum on the truncated orthant t≥b+η cannot occur on its boundary.

### Positive recession slopes imply coercivity on the truncated orthant

Set t*=b+η, so s*=Pᵀt*+Bd is strictly positive. For a≥0,

    lim_{T→∞} [Ψ(t*+Ta)−Ψ(t*)]/T
       = H_Γ(a)−a·y.

This uses exactly the supplied recession theorem, including directions with zero coordinates. The right side is strictly positive on the compact set A={a≥0: ||a||=1}. It is continuous there and hence has a positive minimum c.

For each fixed T>0, the secant-slope function of a is continuous on A. Convexity in T makes these secant slopes nondecreasing. Their limit is the continuous function above. Dini's theorem applied to integer T, or the equivalent finite-subcover argument, gives a common T0 after which every slope is at least c/2. Any point of the truncated orthant is t*+Ta with a∈A. It follows that Ψ tends to +∞ uniformly at infinity on that orthant.

Consequently Ψ has a minimum on t≥t*. The finite-face argument makes it an interior minimum, so PF(s)=y. Strict convexity makes this solution unique. This proves existence and uniqueness for every pair (y,d)∈V_rad×R^E. The area-defect estimate is among the accepted radius inputs but is not additionally needed once all these recession slopes have been granted.

### Necessity and analytic inverse

If s>0 and a≥0 is nonzero, then Pᵀa≥0 is nonzero. Apply the strict support inequality to each active component and add. At least one component has a nonzero weight, so

    a·PF(s)<H_Γ(a).

Hence PF(s)∈V_rad. We have proved that G(s)=(PF(s),Ds) is bijective onto V_rad×R^E.

To check its differential, suppose DG_s(v)=0. The equation Dv=0 gives v=Pᵀw. The other equation and positive definiteness imply

    0=wᵀ P Hess(Φ)(s) Pᵀw,

so w=v=0. Source and target have the same dimension, and the real-analytic inverse theorem makes every local inverse analytic. The global bijection therefore has a real-analytic inverse. Appending the unchanged circle phases proves the stated product theorem.

This also proves PK=V_rad for K=∏K_v. A radial fibre in F-coordinates is precisely K∩P⁻¹(y), a nonempty relatively open convex set of dimension N−p=|E|. Its parametrization by d is global and analytic, although it is generally nonlinear in these logarithmic coordinates.

### Retraction, symmetries, and variation

In product coordinates, send (y,c,d) to (y,c,(1−u)d), 0≤u≤1, and return using G⁻¹. This is a fibre-preserving strong deformation retraction fixing d=0 pointwise. At d=0, the paired squared lengths agree, so the boundary lengths agree and the circle pairing is precisely equal-length geodesic sewing, with full integral marked twists already divided out as specified in the statement.

Edge reversal changes the sign of the corresponding d-coordinate; graph relabelling permutes such coordinates, possibly with these signs. These actions commute with scalar contraction. A tangent-frame change scales each cap radius by the inverse absolute frame scale and adjusts the phase by the inverse unit scale, giving the corresponding affine shift of log radii and rotation of phases while leaving s,d unchanged. The physical tangent tensor transforms by the inverse product of the two frame scales, as it should. Thus these operations commute with the product description.

A finite stabilizer acts on the d-factor by the signed permutation representation. The quotient is a vector orbibundle in the orbifold category. Its coarse fibre over a point with stabilizer A is R^E/A and need not be a vector space.

For local marked-normalization parameters z, if F(s,z) is jointly real analytic, the map (s,z)↦(PF(s,z),Ds,z) has an invertible block differential in the s directions. The analytic inverse theorem proves joint analytic variation. **This conditional sentence identifies the one additional input that must appear in, or be cited from, the radius theorem.** An arbitrary convex-gradient diffeomorphism would not suffice for the toric result: F(s)=s on a two-dimensional positive orthant has fixed-difference sum range (|d|,∞), illustrating the role of the supplied collapse/recession conditions.

## 2. Analytic plumbing and a direct Laurent computation

Put α=1/2 and write g_i(z)=z+αz²+β_i z³+γ_i z⁴+…. Let u_i=g_i(z_i), with inverse z_i=G_i(u_i). The seam relation is u_1u_2=t.

### Why the formal computation is the Taylor series of the actual family

The local model u_1u_2=t and the unchanged exterior coordinate patches define a proper flat holomorphic family π:C→Δ. Its central fibre is the two spheres joined at their zero points. Let A be the first marked infinity and let L=O(A) on the family. On the central fibre, the normalization exact sequence has terms O_{P1}(1), O_{P1}, and the one-dimensional matching space at the node. It gives h⁰(L_0)=2 and h¹(L_0)=0. The smooth fibres are genus-zero curves with a degree-one line bundle and also have h⁰=2, h¹=0.

Analytic cohomology and base change therefore makes π_*L locally free of rank two and identifies its fibres with these section spaces. The precise independently opened source is Grauert (1960), §7, Satz 5, printed p.64 (also numbered292). This is an explicitly invoked standard analytic input, not a result reproved in this audit.

There is a unique meromorphic function Z_t whose only possible pole is a simple pole at the first infinity, whose coefficient of z there is one, and whose value at the second infinity is zero. These are two independent linear conditions on the section space and remain independent near t=0. Therefore Z_t depends holomorphically on t. At t=0 its restrictions are z and 0. The normalized coordinate in the question is

    Λ(t)=Z_t(second 1)/Z_t(first 1),

whose denominator equals one at t=0. Thus it is holomorphic. Laurent matching of Z_t computes its genuine Taylor coefficients, rather than only a prospective formal solution.

### A basis adapted to the local coordinate

Let P_{i,n}(z) be the principal part at z=0 of g_i(z)^(-n), with zero constant term. It is a meromorphic function on the component sphere, has its only pole at zero, and vanishes at infinity. In u-coordinates write

    P_{i,n}(G_i(u))=u^(-n)+c_{i,n,0}+Σ_{k≥1}c_{i,n,k}u^k.

The first facts needed below are

    G_i(u)=u−αu²+(2α²−β_i)u³+O(u⁴),
    P_{i,1}(z)=z⁻¹,
    P_{i,2}(z)=z⁻²−2αz⁻¹,
    P_{i,3}(z)=z⁻³−3αz⁻²+(6α²−3β_i)z⁻¹,
    c_{i,1,0}=α,
    c_{i,1,1}=β_i−α²,
    c_{i,2,0}=2β_i−3α².

Expand the restrictions of Z_t as

    Z_1(z,t)=z+b(t)+Σ_{n≥1}A_n(t)P_{1,n}(z),
    Z_2(w,t)=Σ_{n≥1}B_n(t)P_{2,n}(w).

Matching Laurent coefficients using u_2=t/u_1 gives, with G_{1,k} the coefficient of u^k in G_1,

    B_k=t^k (G_{1,k}+Σ_n A_n c_{1,n,k}),
    A_k=t^k Σ_n B_n c_{2,n,k},
    b=Σ_n B_n c_{2,n,0}−Σ_n A_n c_{1,n,0}.

These equations may be read coefficientwise in the convergent Taylor series just established. Alternatively they form the usual convergent Cauchy-matching system on smaller fixed coordinate circles; insertion of t/u makes its off-diagonal operator small. At each displayed order only finitely many terms matter.

Set δ_i=β_i−1/4. The equations give

    A_1=δ_2 t²+O(t³),     A_k=O(t^(k+1)),
    B_1=t+δ_1δ_2 t³+O(t⁴),
    B_2=−t²/2+O(t⁴),
    B_3=(1/2−β_1)t³+O(t⁵),
    b=t/2+(1/2−3β_2/2)t²+O(t³).

The useful cancellation is P_{i,2}(1)=1−2α=0; also P_{i,3}(1)=1−3β_i. Hence

    Z_2(1,t)=t+[δ_1δ_2+(1/2−β_1)(1−3β_2)]t³+O(t⁴),
    Z_1(1,t)=1+t/2+(1/4−β_2/2)t²+O(t³).

Dividing gives

    Λ(t)=t−t²/2+
      [9/16−5(β_1+β_2)/4+4β_1β_2]t³+O(t⁴).

The result is symmetric in β_1,β_2, as required by the normalization after exchanging the two components appropriately. No γ_i or higher germ coefficient enters any of the terms needed for this quotient. Terms involving those coefficients occur in intermediate higher Laurent coefficients, but first affect orders beyond the displayed cubic coefficient.

## 3. The canonical cap coefficient by a Schwarzian calculation

Consider a sphere marked at 0,1,∞, with a geodesic cap of boundary length 2πλ at zero and cusps at 1,∞. The hyperbolic developing map extends projectively through the full grafted cap. In its pointed cap coordinate g, it has the form of a Möbius transform of g^(iλ): the arclength parameter around the geodesic gives hyperbolic holonomy with multiplier exp(2πλ). The irrelevant constant Möbius transform does not change the Schwarzian.

The resulting projective connection has poles only at the three marked points. At the geodesic cap its double-pole coefficient is A=(1+λ²)/2; at either cusp it is 1/2. There are no accessory parameters for these three prescribed poles: the behaviour at infinity determines the simple-pole term. Therefore

    Q(z)=A/z² + 1/[2(z−1)²] − A/[z(z−1)].

Near zero,

    Q(z)=A z⁻² + A z⁻¹ + A+1/2+O(z).

The Schwarzian chain rule gives

    Q={g,z}+A(g'/g)².

For g=z+αz²+βz³+O(z⁴), direct differentiation gives

    {g,z}=6β−6α²+O(z),
    (g'/g)²=z⁻²+2αz⁻¹+(4β−α²)+O(z).

The z⁻¹ coefficient forces α=1/2. The constant term then gives

    (6+4A)β−(6+A)/4=A+1/2,
    β=(5λ²+21)/[16(λ²+4)]
      =5/16+1/[16(λ²+4)].

Substitution into the preceding cubic polynomial gives

    C(λ_1,λ_2)=11/64+
       1/[64(λ_1²+4)(λ_2²+4)].

The projective-extension assertion here uses the definition of the **full** infinite-grafted cap: the exponential coordinate on its flat cylinder agrees analytically across the geodesic boundary with the hyperbolic annular coordinate. An arbitrary shortened cylinder would change the radius data and would not be the same input.

### Uniformity at zero length needed below

The local normalized germ g is analytic in σ=λ² down to σ=0. This can be seen directly from the regular-singular equation Y''+(Q/2)Y=0. Its exponents are (1±iλ)/2. The Frobenius recursions for the two normalized solutions have nonzero denominators n(n±iλ), n≥1, and hence depend analytically on λ near every real value, including zero. If their analytic factors are V_±, then

    g(z)=z exp[(log V_+(z)−log V_−(z))/(iλ)].

The numerator is odd in λ, so the apparent singularity at λ=0 is removable and the expression is even in λ. This proves analytic dependence on σ and a common disk of convergence for σ in a sufficiently small compact interval [0,σ0]. The same plumbing construction therefore gives an O(t⁴) remainder uniform for both parameters in that interval. No differentiability of the global radius function at σ=0 is needed.

## 4. A fixed surface with two isotopic cuts and different tensors

For a one-active-flag three-marked sphere write r(σ) for its canonical radius. The supplied radius hypotheses imply that it is continuous, strictly increasing and tends to zero as σ→0. Choose a fixed σ*=a>0 sufficiently small that its entire cap is within the common coordinate neighbourhood used for the analytic plumbing.

For every sufficiently small positive real q, define the unequal and balanced parameters uniquely by

    r(a) r(σ_u(q))=q,
    r(σ_b(q))²=q.

Both σ_u(q) and σ_b(q) tend to zero. Sew the unequal pair (a,σ_u(q)) with phase 1, and sew the balanced pair (σ_b(q),σ_b(q)) with phase 1. Both have the same tangent tensor q. They are the corresponding analytic plumbing families, because moving the cutting circles inside a fixed plumbing annulus does not change the resulting uncut surface.

Their four-marked sphere coordinates obey the uniform expansions above. Subtract and divide by q³. The limit is

    1/[256(a+4)]−1/1024,

which is strictly negative. Thus, for all sufficiently small q, these two labelled uncut surfaces are not biholomorphic.

Now fix one such q and let X be the **unequal** sewn surface. Its seam C is analytic, separating and torically paired by construction, with tensor q. Its complete-hyperbolic geodesic representative C_geo exists in the same separating isotopy class. Cutting along C_geo produces two two-cusped hyperbolic pairs of pants with the same boundary length. Their arclength sewing is toric in the canonical cap coordinates. After the labelled capped components are normalized to the same three-marked spheres, let its tensor be q_geo.

If q_geo=q, the uniqueness of the balanced source over this numerical target gives precisely the balanced parameter σ_b(q) and phase 1. Consequently X would be the balanced sewn surface just proved different from it. This contradiction proves q_geo≠q. Both cuts are now on one fixed X, so this is the required failure of isotopy descent, not merely two varying surfaces having a common tensor.

## 5. Inputs, limits, and attribution

The convex radius theorem, its own-coordinate boundary collapse and recession slopes were granted inputs and were not reconstructed here. The optional normalization-variation clause requires joint analytic dependence as noted in §1. The proof also uses bordered hyperbolic uniformization and existence/uniqueness of the separating geodesic, the standard Schwarzian development of a hyperbolic collar and a cusp, and analytic cohomology and base change. These uses are explicit.

The main nontrivial deductions—global fixed-difference surjectivity, the exact cubic expression, the cap coefficient, uniformity at zero length and the passage to two cuts on a fixed surface—were independently reconstructed. No claim of novelty is made for the background analytic or convex tools. No prior conformal proof was consulted.

Grauert, H. (1960). Ein Theorem der analytischen Garbentheorie und die Modulräume komplexer Strukturen. *Publications Mathématiques de l’IHÉS, 5*, 5–64. §7, Satz 5, p.64 (parallel page292). https://doi.org/10.1007/BF02684746 . The exact source and its relevant final section were opened independently; the full sixty-page proof of this external theorem was not rechecked.
