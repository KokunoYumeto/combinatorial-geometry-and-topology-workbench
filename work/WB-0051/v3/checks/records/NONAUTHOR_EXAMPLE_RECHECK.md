# Nonauthor check of actual examples 7.1–7.6

Worker: `/root/trace_failures_blind`. Completed 2026-12-07T01:08:10.947489+00:00. This is a post-freeze actual-source check. No historical example program was read or used, and this record claims no additional numerical test run.

## Inputs and result

- Actual TeX: `/tmp/complexity_joint_inputs/PART_A/AUDIT/papers/02_2612.00008v2/source/canonical_caps_conformal_radii.tex`, SHA-256 `3f725add21a45660a10fe645033b0147f7500296a41f3607ed8bef52fef7078a`, examples at lines 1085–1274.
- Parent calculation record: `records/EXAMPLE_RECHECK.md`, 6407 bytes, SHA-256 `5fa040fdff74d76c70a36a57aa0413cc8c77725476e86c3f612aed3324946e50`.
- Primary marked-trajectory convention and the disk-only uniqueness correction are checked in the separate B comparison and correction precheck.

**Result:** the six example calculations, including the quantitative obstruction and the biholomorphism argument, pass this nonauthor check. Their applications of A, B, and C retain their declared dependencies. The corrected uniqueness predicate fits their explicitly displayed characteristic disk systems. This is not a certification of all preceding theorems.

## 1. Example 7.1: slit plane, coefficient, and exact radius range

For `z=4u/(1+u)²`,

\[
 z'=\frac{4(1-u)}{(1+u)^3},\qquad
 z-1=-\frac{(1-u)^2}{(1+u)^2}.
\]

It follows by cancellation that

\[
 \frac{(z')^2}{z^2(z-1)}=-\frac1{u^2}.
\]

The inverse is

\[
 u=\frac{1-\sqrt{1-z}}{1+\sqrt{1-z}},
\]

with the square-root branch taking value 1 at z=0. On `C\[1,∞)`, this square root has positive real part, and the displayed Cayley transform maps that half-plane to D. Conversely `(1-u)/(1+u)` has positive real part for `|u|<1`, and squaring it gives `1-z`; these identities prove the two maps are mutual biholomorphic inverses. The derivative at u=0 is exactly 4. The pulled-back differential has horizontal circles and circumference `2π`, and the omitted slit joins 1 to ∞.

Consequently the weighted extremal value is `H(a)=a log4`. The one-variable strict support domain is `{y:y<log4}`. A's bijection maps positive squared length to this whole interval, and its positive one-dimensional derivative makes it strictly increasing. Exponentiating gives exactly `0<r<4`, with one length for each radius. The explicit rational computation determines the extremal endpoint; A supplies the range and its uniqueness, as the parent record correctly separates.

## 2. Example 7.2: half-planes, zero-weight regularity, and individual ranges

For `z=u/(1+u)`,

\[
 z'=\frac1{(1+u)^2},\quad z-1=-\frac1{1+u},\quad
 -\frac{(z')^2}{z^2(z-1)^2}=-\frac1{u^2}.
\]

The inverse `u=z/(1-z)` satisfies

\[
 |u|<1\iff |z|^2<|1-z|^2\iff \operatorname{Re}z<\tfrac12.
\]

Reflection `z↦1-z` supplies the other half-plane. The derivative moduli at the marked centers in coordinates z and z−1 are both 1, so the weighted log sum for `(1,1,0)` is zero. Its equality with H follows from the extremal theorem applied to these full characteristic disks.

At ∞, `s=1/z` gives exactly

\[
 Q=-\frac{ds^2}{(1-s)^2},
\]

which is regular and nonzero at s=0. The separating line includes this removed marked point. The marked-surface trajectory convention stops the trajectory there, so it belongs to the graph boundary despite regular extension of Q. This source convention has now been verified; the parent's earlier note that its verification was pending is historical, not an unresolved numerical issue.

For finite canonical caps, the strict support inequality gives `log r_0+log r_1<0`, hence `r_0r_1<1`. Fix the other positive squared length and vary `x_i`. The diagonal derivative in A gives strict increase; the uniform collar-collapse bound gives limit 0 as `x_i↓0`; B in limiting direction `e_i` and the slit computation give limit 4 as `x_i→∞`. Continuity then gives the full individual range `(0,4)`. For a concrete joint comparison, each individual range contains 2, while the radius pair `(2,2)` violates the proved product bound. Thus the joint set cannot equal the product of those individual ranges.

## 3. Example 7.3: three domains, the characteristic coordinate, and radius

The quadratic polynomial `z²-z+1` has roots

\[
 \alpha=\tfrac12+\tfrac{\sqrt3}{2}i,
 \qquad \beta=\tfrac12-\tfrac{\sqrt3}{2}i,
 \qquad \alpha\beta=1.
\]

On the vertical segment `z=1/2+it`, its value is `3/4-t²`, while `z(z−1)=−(1/4+t²)` and `(dz/dt)²=−1`. Thus

\[
 Q(\partial_t,\partial_t)
 =\frac{3/4-t^2}{(1/4+t^2)^2}>0
 \quad\text{for }|t|<\sqrt3/2.
\]

On `z=e^{iθ}`, multiplication by `(iz)²` gives

\[
 Q(\partial_\theta,\partial_\theta)
 =\frac{z+z^{-1}-1}{z+z^{-1}-2}
 =\frac{1-2\cos\theta}{2(1-\cos\theta)}.
\]

It is positive on the left arc `π/3<θ<5π/3`. The substitution `z↦1-z` leaves the differential invariant and gives the right arc of `|z−1|=1`. The two zeros are the endpoints of all three arcs. They divide the sphere into

\[
 D_0=\{|z|<1,\ \operatorname{Re}z<1/2\},\qquad
 D_1=1-D_0,
\]

and the exterior of the two closed unit disks centered at 0 and 1, with ∞ filled. Each is a pointed disk. For example, on `Re z<1/2`, membership in `|z−1|<1` implies membership in `|z|<1`, by comparing squared distances; this identifies the exterior component exactly.

The characteristic-coordinate argument is valid. On `D_0\{0}`, choose the square root of Q with residue i. The function `z²Q(z)` has no zero on D_0, so that square root is single valued there after division by z. Its only period around 0 is `2πi·i=−2π`, so

\[
 w=\exp\left(-i\int\sqrt Q\right)
\]

is single valued and has a simple zero at 0. It has no other zero. Along a horizontal boundary arc, the integral of `√Q` changes by a real number; hence |w| is constant. The primitive extends continuously to each boundary zero, because its local singularity is an integrable square root. Thus the constants on the two arcs agree. After scaling them to 1, w is continuous on the compact closure, maps the interior into D by the maximum principle, and is proper because its boundary has modulus 1. Its degree is the multiplicity of its sole zero, namely 1, so it is biholomorphic. Off 0 its derivative is `−i√Q·w` and is nonzero; its derivative at 0 is nonzero by the simple-zero expansion. This proves the claimed characteristic domain directly.

For the explicit radius map, put `m=(z−α)/(z−β)`. On the vertical boundary segment, m is negative real. On the left unit-circle arc,

\[
 m(e^{i\theta})
 =e^{i\pi/3}
   \frac{\sin((\theta-\pi/3)/2)}
        {\sin((\theta+\pi/3)/2)},
\]

and the sine quotient is positive. Consequently `e^{-iπ/3}m` maps D_0 to the sector `0<arg<2π/3`; its value at 0 is `e^{iπ/3}`. The `3/2` power maps that sector biholomorphically to the upper half-plane and takes 0 to i. Then `U=(v−i)/(v+i)` is the asserted disk uniformizer. Direct differentiation gives

\[
 \frac{m'(0)}{m(0)}=\alpha-\beta=i\sqrt3,
 \quad v'(0)=-\frac{3\sqrt3}{2},
 \quad U'(0)=\frac{3i\sqrt3}{4}.
\]

Therefore `R(D_0)=1/|U'(0)|=4/(3√3)`.

The transformations `z↦1-z` and `z↦1/z` give the other radii with the actual stipulated frames. The first maps D_0 to D_1 and has target-frame derivative −1 at 0. The second maps D_0 to the exterior component: `|z|<1` becomes `|1/z|>1`, and `Re z<1/2` becomes `|1/z−1|>1`. In the target frame `1/Z` at ∞, its derivative at the original 0 is exactly 1. These exact coordinate conversions prove equality of all three radius values. B then gives the stated symmetric large-length limit.

## 4. Proposition 7.4: finite-length obstruction

Assume the asserted cap containment for the purpose of testing it. On that closed symmetric domain,

\[
 |z+\tfrac12|^2=|z|^2+\operatorname{Re}z+\tfrac14
 \le 1+\tfrac12+\tfrac14=\tfrac74<\tfrac{16}{9}.
\]

The strict difference is `16/9−7/4=1/36`. Thus the annulus `4/3<|z+1/2|<7/5` lies outside the cap, in the hyperbolic core. The point 1 has distance `3/2>7/5` from its center, with difference `1/10`, and ∞ is also outside. Its core curves encircle the cap at 0 and no other mark, so they lie in the relevant boundary free homotopy class.

The annulus has conformal modulus `(1/(2π))log(21/20)` and hence core-curve extremal length `2π/log(21/20)`. Restricting a core conformal metric to this annulus can only decrease its area, and the infimum over all core curves is no larger than the infimum over the annulus curves. This gives the printed upper bound on extremal length with the correct direction.

The hyperbolic metric has area `2πκ=2π`. Its shortest curve in the boundary class has length 32, so its metric quotient gives the lower bound `1024/(2π)`. The resulting necessary inequality would be `1024 log(21/20)≤4π²`. All inequalities reversing it are exact:

\[
 \log(21/20)>1/21,\qquad
 \frac{1024}{21}-4(22/7)^2=\frac{1360}{147}>0.
\]

The first follows by integrating `1/(1+s)>1/(1+t)` on `0≤s<t` with `t=1/20`. For the final π comparison, the parent's displayed polynomial identity is correct:

\[
 \frac{x^4(1-x)^4}{1+x^2}
 =x^6-4x^5+5x^4-4x^2+4-\frac4{1+x^2}.
\]

Its integral from 0 to 1 is `22/7−π`; the integrand is positive inside that interval, so `π<22/7`. This proves the strict contradiction without decimal approximations. The obstruction uses the core geometry and extremal length; it does not depend on unrestricted Jenkins–Strebel uniqueness.

## 5. Corollary 7.5: exact tensor intervals

For the separating edge, each one-active component has support `a log4`. Their sum is `a log16`; hence the graph strict support inequality is `log|q|<log16`, with no finite lower bound. The graph theorem therefore gives exactly `0<|q|<16`, all phases, and one common positive length for each modulus.

For the loop at the two marks of one component, the edge variable appears at both flags, so its support is `H(a,a,0)=a H(1,1,0)=0`. The strict support inequality is `log|q|<0`, giving `0<|q|<1` with the same phase and uniqueness conclusions. The incidence repeats the length variable at distinct flags; it does not introduce a second independent length.

These conclusions use the exact values established in Examples 7.1 and 7.2 and the graph image theorem. The corrected disk-system predicate leaves both values unchanged. As a direct endpoint check, the loop diagonal `x_0=x_1=x` has product tending to 1 as `x→∞` by B and to 0 as `x↓0` by uniform collapse; its log-product derivative is the positive quadratic form of DF on `(1,1)`. This is consistent with the whole interval and uniqueness.

## 6. Corollary 7.6: the explicit biholomorphism obstruction

Each tensor image is a punctured disk of finite positive outer radius, with fundamental group Z. A smooth connected finite-type complex algebraic curve has a smooth compactification by adding finitely many points. For a compact genus-g surface with k punctures and `k≥1`, its fundamental group is free of rank `2g+k−1`. Rank 1 therefore gives `g=0,k=2`. The case `k=0` does not yield Z: genus 0 has trivial fundamental group and positive genus has abelianization `Z^{2g}`. Thus the only possible algebraic analytification with this fundamental group is `P¹` minus two points, biholomorphic to `C*`.

A proposed biholomorphism `f:C*→{0<|q|<R}` would itself be a bounded, nonconstant holomorphic complex-valued function. It extends across 0 by removability; in the coordinate `s=1/z`, boundedness gives removability at ∞ as well. The extension to the compact sphere is constant, a contradiction. This checks the precise morphism used in the exclusion, rather than relying on a categorical label. The parent record's argument and the manuscript's argument agree on every step.

## Final scope

The parent record's rational derivatives, domains, branch choices, inequalities, and topological argument all pass. The sole related mathematical correction found in the actual paper is the general uniqueness predicate in the introduction and Proposition 5.1, checked separately with the fixed four-puncture annulus counterexample. Every differential used in these six examples has the required exhaustive characteristic-disk system. No further example correction is required by this check.
