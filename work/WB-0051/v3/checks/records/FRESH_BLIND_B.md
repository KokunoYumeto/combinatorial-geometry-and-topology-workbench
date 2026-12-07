# Fresh statement-only reconstruction of Theorem B

**Paper:** hexagon:2612.00008v2. **Worker:** `/root/prompt_requirements`. **Model:** GPT-6 Astra Pro, session identity. **Environment:** ChatGPT Work; mode and exact reasoning selector are not exposed. **Frozen:** 2026-12-07T01:14:51.185034+00:00.

## 1. Input boundary and result

The only target-paper input read was `STATEMENT_ONLY_PACKET.md`, SHA-256 `784723d096e1e57b21eb3269228a24ef4668d981cd8833160ff41a6834240440`. Its stated original-manuscript SHA is `3f725add21a45660a10fe645033b0147f7500296a41f3607ed8bef52fef7078a`; I did not open that manuscript, a previous review, or any other paper-2 worker's notes. Theorem A is used as the declared preceding dependency, already separately re-proved in this run. This record supplies a fresh proof of B, not another proof of A. The parent explicitly supplied one defining condition: **all characteristic domains of the intended limiting differential are punctured disks at the positive-weight marks**. That condition is included throughout this reconstruction.

**Result:** every assertion of B follows, including zero-weight collapse, the support identity, the recession formula, and the stable three-punctured sphere omitted by Liu's standing hypothesis. The latter is proved by an explicit degree-two covering and an exact transformation of weights and conformal radii. No target-proof comparison has occurred at freeze time.

The precise statement checked is as follows. On the stable marked surface of the packet, let positive vectors x^(m) have sums T_m tending to infinity and a^(m)=x^(m)/T_m tending to a nonnegative vector a with sum 1. Set J={i in I:a_i>0}. The canonical cap domains at J converge in pointed conformal-kernel sense to the characteristic disks of the unique disk-only differential Q_a with double-pole coefficient -a_i at J and at most simple poles at the other marks. Their radii converge to the positive radii R_i(a). At every i in I\J the radii tend to zero and every normalized map limit is the constant p_i. Also H(a)=sum_{J} a_i log R_i(a). Finally, for every x_0>0 and every a>=0, the potential's ray recession slope is H(a). Indices outside I carry no radius variable in the packet and are not assigned one here.

## 2. Primary-source checks and exact conversion

The sole external source consulted was Jinsong Liu, *Jenkins–Strebel differentials with poles*, Commentarii Mathematici Helvetici 83 (2008), 211–240, [publisher PDF](https://ems.press/content/serial-article-files/43156). The downloaded PDF is 241,118 bytes, SHA-256 `1198aee06fa702b6cc26def3192764d537af96dbb7c4bab6e42ea281d77bf99a`.

The directly checked inputs are:

| Locus | Checked input |
|---|---|
| p.212 | Standing condition 3g+n-3>0. |
| p.215, Lemma 1.2 | Reduced modulus M=(log R)/(2pi) in the chosen coordinate. |
| p.216 | The Koebe quarter-disk inclusion used in Lemma 1.4's proof. |
| pp.217–218 | Double coefficient -b^2 gives circumference 2pi b; the Jenkins–Strebel complement has measure zero. |
| pp.218–219, Lemma 1.7 | Weighted reduced-modulus inequality and equality only for the characteristic domains. |
| p.226, Theorem 3.4 | Existence and uniqueness with all characteristic domains the specified punctured disks. |

Text read bounds were printed p.212, pp.215–219 and pp.223–228, plus title/metadata on p.211. The seven pages 212,215,216,217,218,219,226 were rendered and directly inspected as images. The theorem and inequality were checked against those primary images. Liu attributes Lemmas 1.2 and 1.7 to Strebel and refers to the monograph for their proofs; that monograph was not opened. This is a checked use of those classical results with their exact hypotheses, not a claim to have newly proved every result in Liu or Strebel. All source copies and images remain in `/tmp`; no external article text or images are included in this output.

Here is the conversion needed for this proof. Set c_i=2pi sqrt(a_i). A differential with circumference c_i has coefficient -(c_i/(2pi))^2=-a_i. In the fixed frame, a normalized disk map f has derivative R; its inverse multiplied by R has derivative 1 and image the radius-R disk. Thus Liu's mapping radius is exactly this R. Consequently

    sum c_i^2 M_i = 2pi sum a_i log R_i.

The common positive factor 2pi cancels from the extremal inequality and its equality statement. At a positive mark the model -a_i dw^2/w^2 has horizontal circles and circumference 2pi sqrt(a_i), directly by integrating sqrt(a_i)|dw|/|w|. The frame affects R; the double-pole coefficient is invariant under a change of nonzero first derivative.

## 3. Removing zero-weight disks from the optimization without changing H

Fix a nonzero nonnegative a and J={a_i>0}. Let H_J(a) be the supremum of sum_{J} a_i log R(Omega_i) over only the J disks, still required to avoid every other marked point. Every full I-system gives such a system, so H(a)<=H_J(a).

Conversely, take any such J-system with normalized maps f_i. For 0<rho<1, the disks f_i(rho D) have disjoint compact closures contained in the original disks. Each marked point outside J has positive distance from their union. Small mutually disjoint coordinate disks can therefore be placed at the remaining active marks, avoiding those compact closures and all other marks. The resulting full I-system has objective

    sum_{J} a_i log R(Omega_i) + (sum_{J} a_i) log rho.

Letting rho increase to 1 proves H(a)>=that J-objective. Taking its supremum gives H(a)=H_J(a). This argument does not assert that a full family with nonempty zero-weight disks attains the supremum. It also shows that each single pointed embedded disk has log radius at most U_i:=H(e_i), where finiteness of U_i is part of A.

## 4. The extremal disk system on all stable types

### 4.1 Types covered directly by Liu

Because I is nonempty, n>=1. For g>=1, 3g+n-3>0. For g=0, stability says n>=3, and the strict condition fails precisely for n=3. Thus only the three-punctured sphere needs an additional argument.

For every other stable type, apply Liu's Theorem 3.4 to X\P, with distinguished punctures J and circumferences c_i=2pi sqrt(a_i)>0. It produces the unique differential with all characteristic regions the prescribed punctured disks. Filling their centers gives pairwise disjoint embedded disks D_i^*. Other marks stay outside them. A further double pole would supply another characteristic punctured disk, so the remaining marked poles are at most simple. The finite family of radii is positive and finite; finiteness also follows from the U_i bounds just established. Its reduced norm is therefore finite.

Apply Lemma 1.7 with no annular components to any J-system. The conversion in Section 2 yields

    sum_{J} a_i log R(Omega_i) <= sum_{J} a_i log R(D_i^*),

and equality holds exactly when every Omega_i=D_i^*. Section 3 now gives

    H(a)=sum_{J} a_i log R(D_i^*).

In particular the maximizing J-system is unique. The complement of its punctured characteristic disks, and hence the complement of the filled disks apart from finitely many centers, has measure zero and empty interior. Every zero-weight mark lies in this complement. A mark may be a regular point of the extended quadratic differential; it is still a puncture of X\P and may terminate a critical trajectory there.

### 4.2 Exact transfer for the three-punctured sphere

Choose a Möbius coordinate on the base with the marks 0,1,infinity. Consider

    pi: CP^1_t -> CP^1_z,       z=t^2,
    P'={0,1,-1,infinity}.

This is an unbranched covering away from the marked sets; its ramification indices at the filled marks are e_0=e_infinity=2 and e_1=e_-1=1. The upstairs surface has type (0,4), so Liu applies. For each u in P' prescribe weight

    a'_u=e_u^2 a_{pi(u)}.

Positive upstairs marks are precisely the inverse images of J. Apply the disk-only theorem there. The deck involution t->-t preserves the marked positive-weight data and all-characteristic-domain condition. Its pullback differential satisfies the same uniqueness problem, so the resulting differential Q' is invariant.

Away from branch points it descends to a quadratic differential Q. At a branch point choose local coordinates z=u^2. Invariance makes the Laurent coefficient function of Q' even. At a positive branch mark its leading term is -4a du^2/u^2; division by (dz/du)^2=4u^2 gives -a dz^2/z^2. At a zero-weight branch mark Q' has at most a simple pole, but evenness removes the possible u^-1 term; its coefficient starts at order at least 0. Division by 4u^2 then gives at most a simple pole downstairs. This proves the claimed extension and coefficients at every mark.

A characteristic disk centered at a branch mark is invariant under the involution; its quotient is a disk with the branched center filled. The two disks over an unbranched marked center are interchanged and have one common disk image. Different marked centers have disjoint disk images: an intersection would lift to intersecting distinct characteristic disks. These images exhaust the complement of the quotient critical set. Their maximality follows by lifting an enlargement to an enlargement upstairs. Thus every characteristic domain downstairs is one of the required punctured disks. Pulling back any other differential solving this same problem would give the unique Q', which proves uniqueness downstairs as well.

For completeness the extremal inequality also transfers exactly. Choose upstairs coordinate germs w_u so that z_i composed with pi equals w_u^{e_u}, where z_i is the specified base coordinate germ. Such germs exist by taking a local holomorphic e_u-th root of its nonvanishing leading unit. They define legitimate upstairs tangent frames.

The inverse image of a pointed disk Omega_i avoiding the other base marks has one disk component Omega'_u for each u over its center. The covering has degree e_u on that component and has no branching except at its center. One can see the disk assertion by lifting the punctured disk and using its cyclic degree-e_u covering, then filling the center. For normalized Riemann maps f_i and g_u, the map

    f_i^(-1) composed with pi composed with g_u : D -> D

is proper of degree e_u, has its sole zero at 0 of order e_u, and therefore equals exp(i theta) zeta^{e_u}. Equivalently, remove its zero and use the maximum principle for a proper disk map. Comparison of leading coefficients in z_i composed with pi=w_u^{e_u} gives

    R(Omega'_u)^{e_u}=R(Omega_i).

Hence, since sum_{u over p_i} e_u=2,

    sum_{u in J'} a'_u log R(Omega'_u)
      = sum_{i in J} sum_{u over p_i} e_u a_i log R(Omega_i)
      = 2 sum_{i in J} a_i log R(Omega_i).

The same identity holds for the characteristic disk systems. Liu's upstairs extremal inequality and equality statement therefore give the downstairs inequality and its uniqueness, after division by 2. This supplies every extremality assertion of Section 4.1 for type (0,3), including all possible zero weights. It also gives the empty-interior complement needed below.

## 5. Compactness of pointed embedded disk maps

This section records the normal-family step explicitly, including the low-topology cases. It uses no convergence assertion about grafting beyond A's coordinate bound F_i<U_i.

First take a univalent plane map g:D->C. Its image is a proper subset of C: an inverse defined on all C would be a nonconstant bounded entire function. Let d be the distance from g(0) to its boundary, and choose q on that boundary at distance d. The inverse on B(g(0),d) and Schwarz's lemma give d<=|g'(0)|. Apply the Koebe quarter theorem after precomposing g with a disk automorphism sending 0 to z. Since q is outside the image,

    (1-|z|^2)|g'(z)| <= 4 |g(z)-q|.

Integrating the logarithmic derivative along a radius yields, for |z|<=r<1,

    |g(z)-q| <= d ((1+r)/(1-r))^2,
    |g(z)-g(0)| <= |g'(0)| [1+((1+r)/(1-r))^2].          (N)

Thus fixed center and bounded derivative give local boundedness and subsequential compact convergence, by Cauchy estimates and diagonal Arzelà–Ascoli. Derivative tending to zero forces convergence to the constant center by the same estimate. A nonconstant limit of univalent functions is univalent: for any fixed w, apply Hurwitz to g_m(z)-g_m(w) on D\{w}.

For X of genus at least 1, lift each normalized embedded disk map to the universal cover C or D, with a fixed lift of its marked center. The lift is univalent. Its derivative at 0 is a fixed nonzero coordinate factor times the radius, and is bounded because r_i<=exp U_i. Estimate (N) applies. In the disk-cover case a limit cannot take a boundary value while retaining its fixed interior center, by the maximum principle. Projection of the limit therefore defines a holomorphic map into X. For the sphere, choose one other marked point and send it to infinity by a fixed Möbius map; every disk avoids that point, so (N) applies directly in this plane coordinate. Stability ensures such a point exists in genus 0.

A nonconstant projected limit remains embedded. Indeed a self-intersection would give two disjoint small parameter neighborhoods whose limiting images contain the same coordinate disk; Rouché's theorem makes that coordinate disk lie in both corresponding approximating images for large m, contradicting injectivity. The same local argument shows that a nonconstant limit avoids every other marked point, and that nonconstant limits from two disjoint disk families have disjoint images. Consequently any sequence of the finite collection of normalized cap maps has a simultaneous subsequence in which every map is either constant at its center or an embedded pointed disk, with radii converging to their derivatives.

For a nonconstant map limit f, its domain f(D) is exactly the pointed conformal kernel. Compact subsets of f(D) lie in the approximating domains by local inversion and a finite covering argument. Conversely, on a relatively compact connected candidate kernel neighborhood containing the center, the inverse maps are bounded maps into D. A subsequential inverse limit has derivative 1/R at the center, so it is nonconstant and maps into D. Passing to the identity f_m composed with f_m^(-1)=id shows that this candidate neighborhood lies in f(D). Exhausting any candidate kernel by such neighborhoods proves maximality. This establishes the required kernel statement rather than a boundary Hausdorff assertion.

## 6. Every large-length limit

Write a_m=x^(m)/T_m and F_i^m=F_i(x^(m)). Positive homogeneity of H follows directly from its supremum definition. Dividing A's defect inequality by T_m gives

    delta_m:=H(a_m)-sum_i (a_m)_i F_i^m,
    0<delta_m<=kappa/T_m -> 0.                         (1)

Let U_i=H(e_i), so F_i^m<U_i. Then

    sum_i (a_m)_i (U_i-F_i^m)
       =sum_i (a_m)_i U_i-H(a_m)+delta_m               (2)

is bounded, by continuity of H. Every summand on the left is nonnegative. For j in J, eventually (a_m)_j>=a_j/2>0; equation (2) therefore bounds U_j-F_j^m above. Thus each positive-weight radius is bounded away from zero as well as above.

Apply Section 5 to an arbitrary subsequence and then select a simultaneous map-convergent subsequence. For j in J let its nonconstant limiting disk be Omega_j and put v_j=log R(Omega_j). The disks form an admissible J-system. On the other hand (1) and the upper bounds on all zero-weight coordinates give

    sum_{j in J} (a_m)_j F_j^m
       =H(a_m)-delta_m-sum_{i outside J}(a_m)_i F_i^m
       >=H(a_m)-delta_m-sum_{i outside J}(a_m)_i U_i.

Passing to the limit proves sum_{J} a_j v_j>=H(a). Section 3 gives the opposite inequality for this admissible J-system. Therefore equality holds. The extremal rigidity proved in Section 4 forces Omega_j=D_j^*, the characteristic disk of Q_a, for every j in J.

Now consider i in I\J. A nonconstant subsequential limiting map at i would have an open image disjoint from every D_j^*. Section 4 proves that their complement has empty interior. Such a map cannot exist. All map limits at i are therefore the constant p_i, and all their derivative limits are zero.

The normalized map onto a fixed pointed disk is unique: the residual disk automorphism fixes 0, and the positive first derivative in the prescribed frame fixes its rotation. Every subsequence consequently has a further subsequence with the same limiting maps: those normalized characteristic maps on J and constants elsewhere. Compactness then proves convergence of the whole original sequence. In particular

    D_j(x^(m)) -> D_j^* in pointed kernel sense,
    r_j(x^(m)) -> R_j(a)>0                    (j in J),
    r_i(x^(m)) -> 0                           (i in I\J).

No cancellation assumption for a vanishing weight was used. In fact (1), the established positive-coordinate limits and equality at H(a) subsequently imply

    sum_{i outside J}(a_m)_i (U_i-F_i^m) -> 0.

This is derived after identification of the extremizer, rather than assumed merely because (a_m)_i tends to zero. The support identity H(a)=sum_J a_j log R_j(a) was proved in Section 4.

## 7. The potential's recession formula

Let x(t)=x_0+t a, with x_0>0. For a=0, the claimed quotient is identically zero and H(0)=0. Now let a>=0 be nonzero. Put h(t)=Phi(x(t)). By A,

    h'(t)=a dot F(x(t))<H(a).

The defect bound also yields, for t>0,

    a dot F(x(t))
      >= H(a+x_0/t) - (x_0 dot F(x(t)))/t - kappa/t
      >= H(a+x_0/t) - (x_0 dot U+kappa)/t.

Continuity of H therefore squeezes h'(t) to H(a), including directions on faces of the nonnegative cone. Integrating h'(s) from 0 to t and taking its Cesàro limit gives

    lim_{t->infinity} [Phi(x_0+t a)-Phi(x_0)]/t = H(a).

This argument uses A alone and works for every nonnegative a, without normalizing its sum or requiring positive entries at every active mark. The additive constant in Phi cancels.

## 8. Adverse and low-topology checks

### 8.1 Exact three-mark formula and uniqueness

On marks 0,1,infinity the differential found in Section 4.2 must be

    Q = -[a_infinity z^2+(a_1-a_0-a_infinity)z+a_0]
           /[z^2(z-1)^2] dz^2.                       (3)

The double coefficients at 0,1,infinity are respectively -a_0,-a_1,-a_infinity. If a coefficient vanishes, the corresponding pole is at most simple. Uniqueness with these coefficients can also be checked without trajectories: the difference of two candidates has at most simple poles at those three marks. Its rational coefficient has the form b_0/z+b_1/(z-1), while at most a simple pole at infinity requires decay O(z^-3). Its z^-1 and z^-2 terms force b_1=b_0=0. Section 4.2 supplies the disk-only property for (3), which the coefficient calculation alone would not prove.

### 8.2 One positive weight, two zero weights

Take only a_infinity=a>0. Formula (3) becomes -a dz^2/[z(z-1)]. The critical segment is [0,1] and the filled positive disk is CP^1\[0,1]. The map

    z=(1+zeta)^2/(4 zeta)

maps D, with zeta=0 interpreted as infinity, onto this slit complement. For injectivity, the two roots corresponding to a value of z have product 1, so at most one lies inside D; the unit circle maps onto [0,1]. Its pullback differential is -a d zeta^2/zeta^2. In the frame w=1/z, the derivative at 0 is 4, so R_infinity=4 and H(e_infinity)=log 4. This tests a positive-radius limit with two zero-weight marked simple poles. For a single active cap, A gives the explicit bound 0<log4-F(x)<=1/x because kappa=1.

### 8.3 A zero-weight mark can be regular

Take a_0=a_infinity=a>0 and a_1=0. Formula (3) is -a dz^2/z^2. On the punctured surface the characteristic disks are |z|<1 and |z|>1 with their respective centers filled. The circle |z|=1 meets the removed mark 1 and is their separating critical trajectory. The extended differential is regular and nonzero at 1. Both radii are 1 in the frames z and 1/z, and the weighted extremal value is 0. Thus a proof requiring every zero-weight mark to be a pole or zero of the extended differential would fail this case. The present proof only requires it to lie outside the characteristic disk interiors.

### 8.4 The once-punctured torus

Here (g,n)=(1,1), kappa=1 and 3g+n-3=1>0, so Liu directly applies with one positive distinguished puncture. The universal cover in Section 5 is C; estimate (N) supplies compactness even though there are no other marked points to omit on the compact torus. With one active coordinate, A gives 0<H(1)-F(x)<=1/x. This checks both the source scope and the compactness step at the other smallest stable type.

### 8.5 Vanishing weights with growing lengths; weight convention

On three active marks take squared-length vectors (m^2,m,1). The second squared length tends to infinity, but its normalized weight tends to zero. The proof in Section 6 still forces its conformal radius to zero. The conclusion depends on normalized weights and extremality, not on whether a single coordinate tends to infinity.

If lengths have proportions (2,1), their squared-length weights have proportions (4,1), hence normalized weights (4/5,1/5), while direct length normalization gives (2/3,1/3). The pole coefficient is the square of circumference divided by 2pi, as checked in Section 2. The two weight assignments are unequal by direct arithmetic.

### 8.6 Executed exact controls

A fresh SymPy 1.14.0 calculation executed 14 checks, including two deliberately false alternatives. It verified the three coefficients of (3); evenness under t->-t of its t^2 pullback; coefficients -4a_0,-a_1,-a_1 at upstairs 0,1,-1; the one-positive and two-equal reductions; regularity at the zero-weight mark 1 in the equal case; the slit-map pullback identity and radius 4. The negative controls reject omitting the ramification-square factor and replacing squared-length weight 4/5 by length weight 2/3. All 14 checks passed. Output SHA-256: `e867ca3f1f379f8f8454f3b9403fcc227626e5505b9f84b0ac49148c18bcf52a`; its exact formulas are displayed above. These checks support finite algebraic identities; the convergence and extremality results are the proofs in Sections 3–7.

## 9. Scope at freeze

All assertions of B are proved from A and the specified classical inputs, with the disk-only condition included explicitly. The exceptional topology has a proved covering transfer, including the equality case of the extremal problem. No continuity theorem for varying Strebel differentials and no theorem about the large-grafting limit was assumed. No Hausdorff boundary convergence, rate of collapse for zero-weight caps, or regularity of H beyond A is asserted.

The remaining source limit is precise: Liu's printed statements and the listed pages were checked directly; the underlying Strebel monograph and all proofs elsewhere in Liu were not re-audited. Foundational complex-analysis tools used above are uniformization/universal covering, the Riemann mapping theorem, Schwarz's lemma, Koebe quarter, Hurwitz/Rouché, and elementary compactness; the particular compactness and kernel steps needed here were spelled out. The model/mode metadata does not claim an unavailable reasoning selector. No target-proof access occurred before this record and its hash receipt were frozen.
