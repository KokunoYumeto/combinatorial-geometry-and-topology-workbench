# Independent statement-only check: one full cap

Date: 30 November 2026. Worker: GPT-6 Astra (OpenAI), effort setting not exposed by runtime. This is a separate worker of the current run. No conformal draft, proof, or source proof has been opened. The only task input was the parent worker's theorem statement and the definition of the cap as the entire pointed punctured disk obtained by attaching an infinite flat cylinder to a geodesic boundary.

## Statement checked

Let the marked conformal type have negative Euler characteristic. For two hyperbolic cores whose infinite graftings give the same marked Riemann surface, suppose one positive canonical cap agrees as an entire pointed embedded disk. Then all boundary lengths agree, including zeros corresponding to cusps.

## Independent argument

Use the complex projective structure associated to infinite grafting. On the hyperbolic part its developing map is the hyperbolic developing map. Along a geodesic boundary of length L, choose a hyperbolic axis with endpoints 0 and infinity. The analytic continuation of a hyperbolic developing coordinate across the attached flat cylinder has the form

    f(w) = A w^{iL/(2π)},

up to a constant Möbius transformation and a nonzero constant A, where w is a pointed uniformizing coordinate of the full cap. The cylinder universal cover has coordinate log(w) with Re(log(w))<0. Its projective developing image is C* because the imaginary part of log(w) is unrestricted, and its real part ranges over a half-line, so the exponential winds through every nonzero complex value.

For the shared full cap, the two pointed uniformizers differ by a rotation. Absorb rotations and nonzero constants into the chosen Möbius normalizations. On a lift of that cap the two projective developing maps satisfy

    f_2 = f_1^α,    α = L_2/L_1 > 0.

More invariantly, the meromorphic differential identity

    df_2/f_2 = α df_1/f_1

holds there and hence everywhere on the connected universal cover of the punctured surface, by analytic continuation. No global choice of a logarithm is required for this identity.

The first hyperbolic holonomy group is non-elementary, since its complete core has finite type and negative Euler characteristic. Consequently some holonomy element h does not preserve the unordered pair {0,infinity}. A deck translate of the chosen cap has developing image h(C*)=P^1 minus {h(0),h(infinity)}. At least one of 0 and infinity therefore lies in that developing image. Thus f_1 has a zero or pole somewhere in the universal cover. Since a projective developing map is locally univalent, that zero or pole has order exactly one. The differential df_1/f_1 has residue +1 or −1 there. The displayed meromorphic identity implies that df_2/f_2 has residue +α or −α. A locally univalent meromorphic f_2 can have only residue 0, +1 or −1 in its logarithmic derivative. Since α>0, this forces α=1.

Then df_2/f_2=df_1/f_1 globally, so f_2 differs from f_1 by a constant multiplier, absorbed by normalization. The projective structures agree. Their holonomies are conjugate. For every peripheral loop, the associated hyperbolic translation length is therefore the same; parabolic peripheral holonomy is also preserved. These translation lengths are exactly the original geodesic boundary lengths, with parabolic holonomy corresponding to length zero.

## Exact scope and remaining input checks

This is a successful independent re-proof provided the standard projective structure of infinite grafting has the stated power-map model and non-elementary hyperbolic holonomy. Both are explicit geometric properties, not the theorem being proved. The local power map can be verified by analytically continuing the developing coordinate from the collar of a hyperbolic geodesic; it should be written out or cited at an opened exact source in the final paper. The argument works with one positive cap even if every other end is cuspidal. It uses a deck translate of the same cap, so it does not assume a second positive cap. Equality of only conformal radii is not used and would not be sufficient for this argument.

## Stronger radius-map statement

The proposed symmetric positive-definite Jacobian and exact convex image theorem have not yet been independently proved by this worker. The argument above establishes only full-cap rigidity. It neither proves nor refutes the radius-map theorem. A satisfactory independent proof would need a precise variational identity or a verified potential with Hessian equal to the proposed Jacobian, together with boundary properness and the support-function characterization. No such identity has been assumed silently.
