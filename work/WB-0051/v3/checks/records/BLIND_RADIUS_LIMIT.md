# Completed independent check of Theorem B: large-length radius limits

**Status: completed before any full manuscript proof or prior review was opened.** The argument verifies the deductions of Theorem B from the stated Theorem A and the weighted extremal result checked in primary sources below. This worker has not independently verified Theorem A. No false assertion in B was found. All nonnegative limiting directions, zero-weight collapse, the three-puncture exception, pointed conformal kernels, and potential recession are accounted for.

This record has a precise independence boundary. The original reconstruction preceded an incidental search-result excerpt from the target paper. The subsequent primary-source verification and covering construction are source-aware work, independently developed without opening the target proof. The frozen checkpoint text follows unchanged; its open-task language is historical and is resolved by the completion sections after it.

- Completion time: 2026-12-07T00:57:25.107928+00:00.
- Frozen checkpoint written at `2026-12-07T00:47:46.280992+00:00`; 10,878 bytes; SHA-256 `0187132827ddc3f9d91884ea2bbcdfbbeedfb043889b6e35f0bab8227a33d4fc`.
- Assigned statement packet identifies manuscript SHA-256 `3f725add21a45660a10fe645033b0147f7500296a41f3607ed8bef52fef7078a`.
- Scope: paper 2, hexagon `2612.00008v2`, Theorem B only. Theorem A is a declared dependency. No conclusions about later papers.

## Exact exposure receipt and chronology

The broad web search used the queries `Jenkins Strebel theorem nonnegative weights zero simple poles extremal conformal radii` and `Strebel differential zero perimeters marked points critical graph existence uniqueness three punctures`. One unsolicited result was `https://hexagonmath.org/pdf/2612.00008v2#page=11` (tool reference `turn812088360search3`). The result was not opened. The exact UTC instant of the search call was not separately recorded; it preceded the checkpoint write above and the subsequent primary PDF retrieval at 00:49:00 UTC. No more precise search time is asserted.

The retained exact proof sentence in that result was:

> When \(3g+n-3>0\), the existence and uniqueness are [6, Theorem 3.4, p. 226], with only the positive-weight marks distinguished and no characteristic annuli prescribed.

The same result exposed the target's Section 5 heading and Proposition 5.1: its weighted-extremum statement asserted a unique differential with the specified double poles and at-most-simple remaining marked poles, an empty-interior complement, and unique maximization of the weighted log-radius sum with value H(a). An adjacent preceding sentence concerned an increase in nonzero weighted radius sums. Those exposed statements and that one proof sentence are the actual target-proof exposure. The target's large-length limiting proof was not exposed. The exact complete search payload was not separately archived, so its remaining wording is not reconstructed as a verbatim quotation.

Before that result appeared, the following derivation steps had already been obtained: the normalized defect identity; positive-weight lower bounds; convergence of the positive-weight objective; the genus-by-genus normal-family construction; identification of limits through an extremal uniqueness input; zero-weight collapse through empty interior; the potential-recession calculation; the explicit one-active three-puncture differential and radius 4; and the balanced two-active regular-mark convention test. These steps are preserved in the checkpoint text. The parent was notified of the exposure immediately. Subsequent searches excluded the target domain and were restricted to primary-source hosts. The two-sheeted covering construction in Completion C below was developed after the exposure and is labeled accordingly.

---

# Frozen checkpoint text

# Paper 2: statement-packet reconstruction of Theorem B

## Checkpoint status

**WORK IN PROGRESS at checkpoint 02.** The derivations below use the statement packet's Theorem A as an explicit preceding dependency; this worker has not verified A. The remaining substantive source task is the weighted extremal Jenkins–Strebel theorem with zero-weight marks, its uniqueness and its graph convention. No full manuscript, manuscript proof file, or prior review has been opened.

The assigned input is `records/STATEMENT_ONLY_PACKET.md`, identifying original source SHA-256 `3f725add21a45660a10fe645033b0147f7500296a41f3607ed8bef52fef7078a`. This record concerns only paper 2, hexagon2612.00008v2.

## Independence boundary and incidental search exposure

Before searching external sources, I derived the asymptotic maximizing identity from A, the lower bounds for positive-weight radii, the normal-family argument by genus, zero-radius collapse from an empty-interior extremal complement, the potential-recession route, and the explicit one-active three-puncture differential below. These are the pre-exposure reconstruction.

A primary-source search for Jenkins–Strebel zero-weight existence unexpectedly returned a target-manuscript search result, linking its Section 5. I did not open that result. The excerpt included the weighted-extremum statement and the first sentence of its proof, pointing to another work's Theorem 3.4, p.226, with positive-weight marks distinguished and no characteristic annuli. It also exposed the condition `3g+n-3>0` in that sentence. The parent was notified immediately. Subsequent searches will exclude the target domain. The exact incidental content and access time will be logged below after the checkpoint; later source-aware work will be separately identified.

## 1. What follows directly from the stated Theorem A

Write \(b_m=x^{(m)}/T_m\), \(y_m=F(x^{(m)})\), and \(M_i=H(e_i)\). The definition of K gives
\[
y_{m,i}<M_i.
\]
Positive homogeneity of H follows directly from its supremum definition. Dividing A's defect estimate by \(T_m\) gives
\[
0<H(b_m)-b_m\cdot y_m\le\kappa/T_m.
\tag{1}
\]
In particular, \(b_m\cdot y_m\to H(a)\), using A's asserted continuity of H on the closed cone.

Let \(J=\{i:a_i>0\}\). For each \(i\in J\), \(b_{m,i}\ge a_i/2\) eventually. The estimate
\[
b_{m,i}y_{m,i}
\ge H(b_m)-\kappa/T_m-\sum_{k\ne i}b_{m,k}M_k
\]
therefore supplies a finite uniform lower bound for \(y_{m,i}\). Together with \(y_{m,i}<M_i\), this bounds the positive-weight radii above and away from zero.

For the zero-weight coordinates, use only their upper bounds:
\[
\sum_{i\in J}b_{m,i}y_{m,i}
\ge H(b_m)-\kappa/T_m-\sum_{i\notin J}b_{m,i}M_i.
\]
The last sum tends to zero. The boundedness of \(y_{m,i}\) for \(i\in J\) permits replacing \(b_{m,i}\) by \(a_i\) there. Conversely, \(y_m\in K\) gives \(\sum_{i\in J}a_i y_{m,i}<H(a)\). Thus
\[
\boxed{\sum_{i\in J}a_i\log r_i(x^{(m)})\longrightarrow H(a).}
\tag{2}
\]
This establishes weighted extremality of every nondegenerate pointed-domain limit. It does not divide by zero weights and does not require the zero-weight lengths themselves to stay bounded.

Equation (1) and (2) also imply
\[
\sum_{i\notin J}b_{m,i}y_{m,i}\longrightarrow0.
\tag{3}
\]
This alone does not prove that the zero-weight radii vanish; geometric exhaustion is needed for that conclusion.

## 2. Normality of normalized embedded disk maps

Let \(f_{m,i}:\mathbb D\to X\) be the pointed normalized univalent map onto \(D_i(x^{(m)})\). Its derivative in the prescribed tangent frame is \(r_i(x^{(m)})>0\), and A gives the upper bound \(r_i<e^{M_i}\).

The low-complexity cases cannot be handled by simply asserting that \(X\setminus(P\setminus\{p_i\})\) is hyperbolic: the thrice-marked sphere and the once-marked torus give parabolic targets. The following genus-by-genus argument avoids that failed shortcut.

- **Genus zero.** Choose another marked point as infinity in a fixed global coordinate; stability provides such a point. Every map then has values in the complex plane and is univalent. The derivative upper bound and the schlicht distortion estimate give locally uniform bounds. This includes the thrice-marked sphere with only one active end.
- **Genus one.** Lift each map to the universal cover \(\mathbb C\), fixing the lift of its center. The lifts are univalent and their derivatives have the same fixed-factor upper bound. The schlicht distortion estimate again gives normality, including the once-marked torus.
- **Genus at least two.** Lift each map to the disk universal cover, fixing its center. The lifted maps form a normal family. A fixed interior base point excludes a boundary-valued limit.

Limits of these univalent pointed maps are constant or univalent. One can verify the assertion on a covering space using Hurwitz: an equality between two distinct limit image points, after a fixed deck transformation, would force an equality for nearby approximating maps. For \(i\in J\), the derivative lower bound in Section 1 excludes a constant limit.

Every nonconstant limit avoids the other marked points by Hurwitz. Distinct nonconstant limit images are disjoint: compact subdisks of each limit image are eventually contained in the corresponding approximating domains, so an open overlap would contradict disjointness. The normalized limit maps give the pointed conformal kernels, and their derivatives give the limiting conformal radii.

## 3. The unresolved weighted extremal input and the zero-coordinate argument

The packet identifies the proposed limiting system as a Jenkins–Strebel system. To finish its identification, the external theorem to verify is the extremal assertion for disks at the positive-weight marks, required to avoid **all** other marks: attainment and uniqueness of the maximum of \(\sum_{i\in J}a_i\log R_i\), and an empty-interior complement for the resulting disk system. This is a source-verification task still open at this checkpoint.

There is an elementary equality between the support value in the packet and the supremum for the positive-weight subfamily. Dropping the zero-weight disks gives one inequality. For the other, shrink finitely many candidate positive-weight disk maps to \(f_i(\rho\mathbb D)\), \(\rho<1\). Their closures are compact, mutually disjoint, and avoid the zero-weight marks. Small disks around those marks complete the system, while the objective changes by \((\sum_{i\in J}a_i)\log\rho\to0\). Thus no zero-weight disk is required to remain nondegenerate at an extremum.

The pre-exposure geometric deduction is as follows. A subsequential nonconstant positive-weight limit achieves (2). Uniqueness of the actual weighted extremal disk system identifies its maps, so every subsequence has that same limit. A positive lower bound for any zero-weight radius along a subsequence would, by Section 2, create another nonempty open limit disk disjoint from all the extremal positive-weight disks. Their empty-interior complement excludes that disk. Thus the vanishing conclusion is obtained from the extremal exhaustion, rather than from (3) alone.

Once the zero-weight radii vanish, every normal disk-map limit has derivative zero. A nonconstant univalent limit has nonzero derivative, so the limit must be the constant map at the fixed marked center.

## 4. Explicit thrice-marked-sphere, one-active-end calculation

Place the active point at infinity and the other marks at 0 and 1; take coordinate \(w=1/z\) as the frame at infinity. For weight \(a>0\), the differential
\[
Q=-\frac{a\,dz^2}{z(z-1)}
\]
has double-pole coefficient \(-a\) at infinity and simple poles at the other two marks. The map
\[
z(u)=\frac{(1+u)^2}{4u},\qquad |u|<1,
\]
maps the pointed disk to \(\mathbb P^1\setminus[0,1]\), with center infinity. Direct differentiation gives
\[
\frac{dz^2}{z(z-1)}=\frac{du^2}{u^2},\qquad
Q=-a\frac{du^2}{u^2}.
\]
Its horizontal circles have circumference \(2\pi\sqrt a\). Also
\[
w(u)=\frac{4u}{(1+u)^2},\qquad R=4.
\]
The Koebe quarter estimate bounds by 4 the conformal radius of a univalent pointed disk in the w-plane omitting the other finite mark 1. The displayed map attains that value. Its extremal complement is the segment \([0,1]\), which contains both zero-weight marks and has empty interior. The equality characterization of the schlicht estimate supplies uniqueness in this exceptional configuration; the precise external locator remains to be recorded.

## 5. Adverse definition check: two positive weights and one zero mark

On \(\mathbb P^1\) with positive equal weights at 0 and infinity and zero weight at 1,
\[
Q=-a\frac{dz^2}{z^2}.
\]
The disk system avoiding the zero mark is \(|z|<1\) together with \(|z|>1\) and infinity. Its boundary is the unit circle through the zero-weight marked point, where Q is regular. Under a critical-graph convention using only zeros and poles of the meromorphic differential, this circle is not a critical trajectory. Under the marked-surface convention, the removed zero-weight mark divides that trajectory and is a valence-two graph vertex.

The theorem's wording needs the latter convention, or an equivalent explicit marked-trajectory convention. This is currently a definition audit point, not a proved counterexample to the numerical or kernel-limit assertions. A source permitting marked regular points on the graph must be checked before declaring this part fully verified.

## 6. Potential recession from A and the weighted maximizing identity

For \(a=0\), the expression in the theorem is identically zero, equal to \(H(0)\). For nonzero \(a\ge0\), let \(\sigma=\sum_i a_i\) and consider \(x(t)=x_0+ta\). Its normalized direction tends to \(a/\sigma\). Applying the argument of Section 1 along this ray gives
\[
a\cdot F(x_0+ta)\longrightarrow H(a),
\]
using positive homogeneity \(H(a)=\sigma H(a/\sigma)\). The potential identity from A gives
\[
\frac{\Phi(x_0+ta)-\Phi(x_0)}t
=\frac1t\int_0^t a\cdot F(x_0+sa)\,ds.
\]
The average of a convergent real-valued function tends to its limit, proving the stated recession formula. This deduction uses A's potential, defect, and closed-cone continuity; it does not need the identification of the extremal disks with quadratic differentials.

## 7. Remaining work after checkpoint

1. Verify the precise primary-source extremal Jenkins–Strebel theorem with zero-weight marked points and its equality statement.
2. Resolve and record the marked regular-point graph convention exposed by the equal two-positive-weight sphere.
3. Give complete normal-family/kernel details and exact external locators for the classical univalence facts used above.
4. Record the incidental target-search excerpt exactly, with timing and its effect on the independence label.
5. Notify the parent when this independent/source-aware record is complete before opening any full manuscript proof or prior review.


---

# Completion: primary-source verification and full remaining details

The following sections were written after the incidental excerpt. They complete the checkpoint's outstanding tasks without opening the target manuscript proof.

## A. Primary-source receipts, exact scope, and coordinate conversion

### A.1. Liu's existence and extremal statements

Jinsong Liu, *Jenkins–Strebel differentials with poles*, Commentarii Mathematici Helvetici 83 (2008), 211–240, DOI [10.4171/CMH/123](https://doi.org/10.4171/CMH/123).

Primary publisher PDF: <https://ems.press/content/serial-article-files/43156>.

Receipt: HTTP 200, `application/pdf`, retrieved `2026-12-07T00:49:00.954210+00:00`, 241,118 bytes, 30 PDF pages, SHA-256 `1198aee06fa702b6cc26def3192764d537af96dbb7c4bab6e42ea281d77bf99a`. The downloaded input is `/tmp/paper2-radius-primary-akxloxri/Liu2008.pdf`; extraction, receipt JSON, and page renders remain in that temporary directory. No full source text or page image is included in this deliverable.

Freshly checked loci:

| Printed page / PDF page | Locus | Role in this proof |
|---|---|---|
| 212 / 2 | Standing surface hypothesis | Liu assumes `3g+n−3>0`; this leaves the stable three-punctured sphere to be treated separately. |
| 215 / 5 | Definition 1.1 and Lemma 1.2 | The reduced modulus in a fixed local coordinate is `(1/(2π)) log R`. |
| 218–219 / 8–9 | Lemma 1.7 | Weighted reduced-modulus maximum, with equality precisely when every competing characteristic region agrees. |
| 218 / 8 | Definition of Jenkins–Strebel differential | The nonclosed trajectories form a set of area zero. |
| 221 / 11 | The zero-circumference pants case | A remaining puncture can be a removable pole, rather than a genuine pole. |
| 226 / 16 | Theorem 3.4 | Prescribed positive circumferences at selected punctures give a unique system with exactly those characteristic punctured disks and no annuli. |

Pages 215, 218, 219, 221, and 226 were also visually checked from rendered pages. This prevents relying on extraction for the direction of the extremal inequality or its equality statement.

Here is the exact conversion into this packet's variables. A normalized map `f:D→Ω` with `(z_i∘f)'(0)=R>0` gives `h=R f^{-1}` from the punctured Ω to the punctured disk of radius R; in the coordinate z_i, `h'(p_i)=1`. Thus Liu's mapping radius is exactly the packet's R. If the prescribed circumference is `c_i=2π√a_i`, the double-pole coefficient is `−(c_i/(2π))²=−a_i`, and

\[
 \sum_i c_i^2 M_i
 =\sum_i (4\pi^2 a_i)\frac{\log R_i}{2\pi}
 =2\pi\sum_i a_i\log R_i.
 \tag{A1}
\]

Liu's inequality and equality criterion therefore apply to the exact weighted objective in the packet, with the positive factor `2π` displayed. Every competitor is a punctured embedded disk around its prescribed puncture, with the other marked points deleted from the surface, and hence is in the required peripheral homotopy class. No homotopy class is changed in this conversion.

For `J={i:a_i>0}`, apply Theorem 3.4 to precisely the punctures in J. All points of `P\J`, including points outside the active set I, remain punctures of the surface and are avoided by the disk domains. The characteristic disks have positive finite radii. Finiteness also follows directly from A's bound `H(e_i)`: shrink any such candidate disk and add sufficiently small disks at the remaining active points to obtain admissible competitors for `H(e_i)`, then let the shrinking factor tend to one. Thus the finite reduced norm required by Lemma 1.7 holds.

The characteristic disks fill the surface except for the nonclosed trajectories and finitely many marked points; this complement has empty interior by the area-zero assertion. Lemma 1.7 gives uniqueness of the maximizing domains, not merely uniqueness of their radius tuple. Combined with the exact positive-subfamily supremum equality in checkpoint Section 3, it gives

\[
 H(a)=\sum_{i\in J} a_i\log R_i(a)
 \tag{A2}
\]

and unique attainment by that positive-weight disk family. The construction in Completion C supplies the exceptional three-puncture case under the same radius convention.

### A.2. Marked regular points are included in the trajectory convention

Enrico Arbarello and Maurizio Cornalba, *Jenkins–Strebel differentials*, Rendiconti Lincei, Matematica e Applicazioni 21 (2010), 115–157, DOI [10.4171/RLM/564](https://doi.org/10.4171/RLM/564).

Primary publisher PDF: <https://ems.press/content/serial-article-files/39689?nt=1>.

Receipt: HTTP 200, `application/pdf`, retrieved `2026-12-07T00:49:38.157991+00:00`, 717,081 bytes, 44 PDF pages, SHA-256 `49b1df4cee2b128448dd9b2f022c256b5d0f75fa2f17133eedaa4885ddcc3469`. Temporary input: `/tmp/paper2-radius-primary-akxloxri/ArbarelloCornalba2010.pdf`.

Printed p. 130 / PDF p. 16, read in extracted text and visually, defines critical points to include the surface's punctures, and makes trajectories maximal subject to not passing through critical points. Thus a removed marked point at which the differential extends regularly still stops a trajectory. This is the convention needed in checkpoint Section 5. Liu's removable-pole example at p. 221 independently confirms that regularity at a remaining puncture is permitted.

The numbering in this particular publisher PDF is Definition 31 on p. 149, Definition 32 and Theorem 33 on p. 150. A secondary search reference to a theorem numbered 32 was not used. Pages 149–150 were inspected, but this record uses p. 130 for the convention and Liu plus the explicit covering construction for existence and uniqueness. In particular it does not rely on the inconsistent printed signs in the residue and valency formulas on p. 150.

### A.3. Access and dependency limits

Both primary PDFs were retrieved successfully, and the mathematical loci above were actually read. The sources prove the particular Jenkins–Strebel input used here; this record does not claim to reprove their complete theory. The additional classical tools in Completion B are the uniformization theorem for compact Riemann surfaces, the growth estimate for schlicht functions, Montel compactness, and Rouché's theorem. The needed normality, injectivity, and kernel consequences are proved explicitly below, rather than inferred from a blanket assertion that every relevant punctured target is hyperbolic.

## B. Complete normal-family, injectivity, and kernel argument

Write `f_m=f_{m,i}` for one fixed index, normalized by `f_m(0)=p_i` and `(z_i∘f_m)'(0)=r_{m,i}>0`. The bound from A is `r_{m,i}<exp H(e_i)`.

For a univalent plane map `u:D→C` with `u(0)=c`, the schlicht growth bound is

\[
 |u(z)-c|\le |u'(0)|\frac{|z|}{(1-|z|)^2}.
 \tag{B1}
\]

Its use in each genus is precise:

1. When `g=0`, stability implies `n≥3`. Choose one mark different from `p_i` as the point at infinity in a fixed global coordinate Z. Since every cap avoids that mark, `Z∘f_m` is a univalent plane map. Its center is fixed and its derivative is a fixed nonzero coordinate-conversion factor times `r_{m,i}`. Equation (B1) gives local uniform bounds and Montel gives a locally uniform convergent subsequence.
2. When `g=1`, use the fixed universal covering `π:C→X`. Lift each `f_m` uniquely with its center equal to one chosen lift of `p_i`. The lifts are univalent: an equality between two lifted values would give an equality between their projected values. Their derivatives are again a fixed factor times `r_{m,i}`. Equation (B1) gives a convergent subsequence of lifts; projection gives locally uniform convergence on X. This applies when there is only one mark.
3. When `g≥2`, lift to `π:D→X`, fixing one lift of the center. Montel gives a holomorphic limit into the closed disk. The fixed interior center and the maximum principle put its entire image inside D. Projection gives the required locally uniform limit on X.

For a nonconstant limit `f`, injectivity follows from a local argument that also handles the covering projections. Suppose two distinct points `u,v∈D` have `f(u)=f(v)=q`. Choose disjoint small closed source disks around u and v, with images in one coordinate chart about q and with no boundary point mapping to q. Rouché's theorem forces every sufficiently late `f_m` to take the value q in both disks, contradicting injectivity. Thus f is injective. The same argument at a proposed value `p_k`, `k≠i`, proves omission of every other marked point. Consequently every nonconstant limit is an admissible pointed embedded disk map. Its derivative never vanishes.

For `i∈J`, the lower bound in checkpoint Section 1 implies that a limit has nonzero derivative at zero, so it is nonconstant. Simultaneous subsequential convergence for all indices is available because I is finite. Derivatives converge in the fixed center coordinate, and thus the radii converge along each such subsequence.

Here are the image and kernel details. For each compact `C⊂f(D)`, Rouché applied on finitely many small inverse neighborhoods shows that `C⊂f_m(D)` for every sufficiently large m. Hence compact subsets of the limit image persist. This also proves disjointness of distinct nonconstant limiting domains: a point in an alleged open overlap would persist in both approximating domains, contrary to their disjointness.

For maximality of the kernel, take any connected open neighborhood V of the center whose compact subsets are eventually contained in `f_m(D)`. On any compact exhaustion of V, the inverse maps `g_m=f_m^{-1}` are eventually defined and have values in D. Diagonal Montel compactness produces `g:V→\overline D`, with `g(p_i)=0`. The maximum principle yields `g(V)⊂D`. Near the center, `g_m'(p_i)=1/r_{m,i}` in the normalized coordinates, so the positive limiting radius also gives the expected nonzero inverse derivative. For every q in V,

\[
 q=f_m(g_m(q))\longrightarrow f(g(q)),
\]

because `g(q)` lies in the interior of D. Thus `V⊂f(D)`. This is the maximality defining the pointed conformal kernel. The argument applies to every subsequence of a locally uniformly convergent normalized map sequence, giving kernel convergence in the usual subsequence-stable sense.

This proof uses convergence on compact subsets inside the domains. It does not infer a boundary convergence statement from those estimates.

## C. Exact transfer of every three-puncture weight pattern

This covering construction is a source-aware independent derivation made after the incidental excerpt. It treats all nonzero nonnegative triples, including exactly one positive weight, without adding a hypothesis to B.

Use a Möbius map to send the three marked points to `0,1,∞`, transporting the already prescribed tangent frames by its derivative. Let

\[
 \pi:\widehat X=\mathbb P^1_w\longrightarrow X=\mathbb P^1_z,
 \qquad \pi(w)=w^2.
\]

The marked preimage is `\widehat P={0,1,−1,∞}`. The ramification indices are 2 at 0 and ∞ and 1 at ±1. The punctured cover has `3\widehat g+\widehat n−3=1>0`, so Liu's theorem applies. For every preimage q of a marked point `p_i`, assign

\[
 \widehat a_q=e_q^2a_i.
 \tag{C1}
\]

Keep only the positive-weight preimages distinguished, and leave all other preimages as ordinary punctures. Choose a local coordinate `\zeta_q` upstairs satisfying `z_i∘π=\zeta_q^{e_q}`. Such a coordinate exists by taking an analytic `e_q`th root of the local function, whose zero has exactly order `e_q`. The choice of root changes only a phase and has no effect on a conformal radius.

Liu supplies a unique upstairs differential `\widehat Q` with these weights and only characteristic punctured disks. The involution `τ(w)=−w` preserves the assigned leading coefficients and the distinguished punctures. Hence uniqueness gives `τ^*\widehat Q=\widehat Q`. It descends on the unramified locus. At a branch point, write `\widehat Q=h(w)dw²`; invariance makes h even. At an inactive branch point, its order is at least −1 and even, so at least 0. Division by `(dz/dw)²=4w²` then gives a downstairs order at least −1. At an active branch point the coefficient `−4a_i` divides by 4, yielding the prescribed coefficient `−a_i`. At unramified points the same coefficient is unchanged. Thus the descended Q has exactly the required marked singularity behavior.

The upstairs characteristic disks also descend as disks. At an unramified active center the two disks in its deck orbit are disjoint, and π restricts injectively to either. At a ramified active center the characteristic disk is τ-invariant. A normalized disk parametrization conjugates τ to `u↦−u`, so its quotient is parametrized by `u²`; this produces an injective pointed disk downstairs. To check injectivity explicitly, equality of two projected values implies equality of their upstairs values up to τ; the corresponding disk parameters therefore differ by sign and have the same square. Distinct orbits of disks give disjoint downstairs disks. The downstairs complement has empty interior: an open subset in it would lift to a nonempty open subset of the upstairs complement.

Any other downstairs Jenkins–Strebel system with the prescribed weights pulls back to an upstairs system with the coefficients (C1). The uniqueness upstairs therefore gives uniqueness downstairs. The pullback also preserves the property that the only characteristic regions are the punctured disks, because the covering is unramified away from the deleted marked points.

The radius and extremal comparisons are exact. A base pointed competitor disk avoids all other marks, so its preimage consists of disks of the appropriate ramification degrees. At an unramified preimage the local coordinate is `z_i∘π` and the radius is unchanged. At a ramified center, a normalized parameterization factors under π through `u²`, giving

\[
 \widehat R_q^{,e_q}=R_i,
 \qquad
 \log\widehat R_q=\frac{1}{e_q}\log R_i.
 \tag{C2}
\]

This can also be constructed directly: at the branch value 0 a map f of the base disk has `f(u²)` with a double zero and no other zero, so it has a holomorphic square root on D. The root is injective by the equality argument just used. At ∞ use reciprocal coordinates. The chosen root coordinates give (C2) for the original tangent frames as well.

For each marked point the sum of ramification indices over its preimages is 2. Hence every lifted competitor satisfies

\[
 \sum_{q\in\pi^{-1}(J)}\widehat a_q\log\widehat R_q
 =\sum_{i\in J}\sum_{q\mapsto p_i}e_q a_i\log R_i
 =2\sum_{i\in J}a_i\log R_i.
 \tag{C3}
\]

The same identity holds for the characteristic disks. Liu's weighted inequality upstairs, divided by 2, is precisely the required inequality downstairs. Equality upstairs identifies every lifted disk, so equality downstairs identifies every base disk. This proves attainment and unique maximization for every exceptional triple, in the exact framed coordinates used by H.

For an additional algebraic check, on this three-pointed sphere the differential must be

\[
 Q=-\frac{a_\infty z^2+(a_1-a_0-a_\infty)z+a_0}
             {z^2(z-1)^2}\,dz^2.
 \tag{C4}
\]

The coefficients at 0, 1, and ∞ are respectively `−a_0`, `−a_1`, and `−a_∞`; a vanishing weight cancels the corresponding quadratic principal part, leaving at most a simple pole. Subtracting two differentials with the same principal coefficients would give a quadratic differential on the sphere with at most simple poles at three points. Its divisor would have degree at least −3, whereas the canonical-square degree is −4; hence that difference is zero. Thus (C4) is also the unique algebraic candidate, and the covering argument establishes its required trajectory behavior for all the nonnegative triples.

## D. Endpoint checks and explicit adverse cases

### D.1. One active point on the three-punctured sphere

The checkpoint's map can be checked without an unstated equality case of Koebe's theorem. For

\[
 z(u)=\frac{(1+u)^2}{4u}=\frac12+\frac14(u+u^{-1}),
\]

equality of values at nonzero `u,v∈D` implies `(u−v)(1−1/(uv))=0`. Since `|uv|<1`, it implies `u=v`; zero is the unique preimage of ∞. For `z∉[0,1]`, the equation `u²+(2−4z)u+1=0` has no root on the unit circle, and its roots have product 1, so exactly one root lies in D. For `z∈[0,1]`, both roots lie on the unit circle. This proves the claimed image exactly.

Direct differentiation gives the pullback and the radius already displayed in checkpoint Section 4. The horizontal circle `u=re^{it}` has Q-length element `√a dt`, giving circumference `2π√a`. The Koebe quarter estimate gives `R≤4` for every competing disk in the reciprocal coordinate, because it omits the point 1; the exhibited disk has `R=4`. Its uniqueness follows from Completion C's equality argument. Accordingly the checkpoint's unverified appeal to the equality characterization of the schlicht estimate is no longer needed. For the normalized direction with only this active coordinate, B gives the exact limit `r→4` and `H=log4` in the frame `1/z`.

### D.2. Two equal positive weights and one zero-weight regular mark

In (C4), set `a_0=a_∞=a>0` and `a_1=0`. It reduces exactly to

\[
 Q=-a\,dz^2/z^2.
\]

The horizontal trajectories are circles centered at zero. On the marked punctured surface, the circle of radius 1 encounters the removed point 1 and is a critical trajectory with that point as a valence-two vertex. All circles of radii less than 1 lie in the pointed disk at 0; all circles of radii greater than 1 lie in the pointed disk at ∞. The full disk domains are thus `|z|<1` and `|z|>1` with ∞ filled. Their radii are both 1 in the frames z and `1/z`, their weighted sum is 0, and their complement is exactly the unit circle containing the zero-weight mark. Equation (C3) and Liu's equality criterion identify this as the unique maximum. The regularity of Q at 1 therefore does not contradict the packet's graph clause under the explicit marked-surface convention verified in A.2.

### D.3. What the weighted scalar estimate alone does and does not give

The estimate `Σ_{i∉J}b_{m,i}log r_{m,i}→0` cannot by itself force radius collapse. For example, take `b_m=(1−1/m,1/m)` and `r_{m,2}=1`; the zero-coordinate contribution is identically zero while that radius stays 1. This numerical example tests that single inference, not the combined hypotheses of A. The empty-interior argument in Completion E supplies the missing geometric constraint.

No bound on an individual zero-direction squared length is used. For example, directions of `(m²,m)` tend to `(1,0)` even though both lengths grow. The inequalities in checkpoint Section 1 use only normalized weights and their limiting positive support, so this path and paths with a bounded or decreasing second coordinate are covered by the same calculation.

### D.4. The zero vector and change of scale

The disk-system part of B uses `Σa_i=1` and hence never asks for a differential at `a=0`. In the recession assertion the zero vector gives the constant ray `x_0+t0=x_0`, so its quotient and `H(0)` are both exactly zero.

For `σ>0`, multiplication of Q_a by σ multiplies each double-pole coefficient by σ and each circumference by `√σ`; it leaves its horizontal trajectories unchanged. Uniqueness gives `Q_{σa}=σQ_a` and the same disk domains. Independently, the support definition gives `H(σa)=σH(a)`. This supplies the exact scale relation used in the ray argument.

If lengths are normalized by their sum, write `p_i^{(m)}=ℓ_i^{(m)}/Σ_jℓ_j^{(m)}`. The squared-length variables obey the exact identity

\[
 \frac{x_i^{(m)}}{\sum_jx_j^{(m)}}
 =\frac{(\ell_i^{(m)})^2}{\sum_j(\ell_j^{(m)})^2}
 =\frac{(p_i^{(m)})^2}{\sum_j(p_j^{(m)})^2}.
 \tag{D1}
\]

Thus a limiting length direction p gives weight direction `p_i²/Σ_jp_j²`, with its zero coordinates unchanged. This is an explicit conversion, including on the faces of the nonnegative cone.

## E. Completion of every assertion of B

Take an arbitrary sequence in the statement. Checkpoint Section 1 proves

\[
 \sum_{i\in J}a_i\log r_i(x^{(m)})\longrightarrow H(a)
\]

and gives upper and positive lower bounds for every positive-weight radius. By Completion B, every subsequence has a further subsequence on which the positive-weight normalized disk maps converge to nonconstant, mutually disjoint, admissible disk maps. Their radii converge by derivative convergence. The displayed weighted identity makes that limiting positive-weight family a maximizer for H(a). Completion A, including Completion C in the three-puncture case, identifies it uniquely with the Jenkins–Strebel characteristic disk family. Its normalization in the fixed tangent frame identifies each map uniquely as well. Every subsequence therefore has the same further limit. This proves convergence of the full sequence of maps, of their positive radii, and, by the explicit kernel argument, of their pointed conformal kernels.

Fix `k∈I\J`. Suppose its radii fail to tend to zero. A subsequence then has a fixed positive lower bound for them. Extract simultaneous normalized-map limits for k and the positive-weight indices. The limit at k is nonconstant by its derivative lower bound, and its open image is disjoint from all the limiting Jenkins–Strebel disks, by Completion B. It would be a nonempty open subset of their empty-interior complement. This contradiction proves `r_k→0`. Every normalized map limit at k has derivative zero. The nonconstant/injective limit alternative proved in Completion B forces it to be the constant map at `p_k`. Normality actually also implies locally uniform convergence of the entire normalized map sequence to that constant. Points outside I have no radius variables in the packet, and no new variables are assigned to them here.

Equation (A2) proves the stated support identity. Finally, the potential-recession proof in checkpoint Section 6 is independent of the quadratic-differential identification: it uses the positive-weight maximizing calculation directly on `x(t)=x_0+ta`. For completeness, with `σ=Σa_i>0`, the normalized limit is `a/σ`, and that calculation yields

\[
 a\cdot F(x_0+ta)\longrightarrow \sigma H(a/\sigma)=H(a).
\]

The potential identity `F=∇Φ` gives

\[
 \frac{\Phi(x_0+ta)-\Phi(x_0)}{t}
 -H(a)
 =\frac1t\int_0^t\bigl(a\cdot F(x_0+sa)-H(a)\bigr)\,ds.
\]

Given ε>0, the integrand has absolute value at most ε after some S. Its integral on `[0,S]` is finite by continuity of F on that compact ray segment. The absolute value of the displayed expression is at most that fixed finite integral divided by t, plus ε. It tends to zero. This also checks the integration at the finite starting point and the zero-coordinate case in the direction a.

## F. Adverse-attempt disposition and audit result

| Attempt or possible gap | Exact check and disposition |
|---|---|
| Divide by all limiting weights | No division is made at a zero coordinate; the positive coordinates alone have the lower bounds, while all other coordinates are controlled from above. |
| Deduce zero radii from vanishing weighted contribution | The scalar counterexample in D.3 refutes that inference; geometric exhaustion proves the actual conclusion. |
| Invoke hyperbolicity of the punctured target without checking small cases | The twice-punctured sphere target and compact once-marked torus invalidate that shortcut; the plane/universal-cover proof in B covers them directly. |
| Apply Liu's standing complexity assumption to the three-punctured sphere | The hypothesis is checked literally; the explicit degree-two cover in C proves the missing case and transfers the objective by the exact factor 2. |
| Treat every zero-weight mark as a genuine pole | The balanced example is regular at the zero mark, and Liu p. 221 permits precisely this behavior. The marked-surface trajectory convention includes that point. |
| Change from circumference to squared weights without tracking constants | Equation (A1) gives the exact `2π` factor, and (D1) gives the exact normalized-length conversion. |
| Replace weighted equality by uniqueness of a radius tuple alone | Liu's equality criterion identifies the domains individually; normalized maps are then fixed by the tangent-frame normalization. |
| Extract one convergent subsequence and claim a full limit | Every subsequence has a further limit and extremal uniqueness identifies every such limit; this proves the full convergence. |
| Include the zero vector in the nonzero differential assertion | The normalized large-length part excludes it; the recession formula handles it by direct evaluation. |

**Audit result:** the complete limit proof follows from the explicitly declared preceding A and the freshly checked primary weighted-extremal input, with the exceptional sphere handled by the exact covering argument. The marked-surface convention is necessary to read the graph phrase accurately and is supported by the primary definition. No false-theorem finding follows from the tested zero-weight or low-complexity cases. The full target manuscript remains unread by this worker at completion; comparison with it requires a subsequent separately labeled stage.
