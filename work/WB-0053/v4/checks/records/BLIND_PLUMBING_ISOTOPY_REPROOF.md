# Paper 5: independent statement-only reconstruction of Theorems B and C

## Status and scope

Both statements are proved below. The proof uses the statement packet's definitions, the separately audited radius paper for the one-variable radius map, and the classical inputs identified in §8. The argument includes the actual holomorphic family, its normalized coordinate, the exclusion of every fourth and higher germ coefficient from the cubic answer, the canonical cap coefficient, and two isotopic cuts on one fixed labelled surface.

The target manuscript, its proof, prior reviews, other target records, and other agents' work have not been read. The only target input read before this document was frozen was `STATEMENT_ONLY_PACKET.tex`, lines 1–153. The first clock sample, taken immediately after that read, was **2026-12-07 03:03:15 UTC**. The first exposure precedes that sample; no more precise initial exposure time is asserted. The machine receipt records the exposure ledger, final replay, and hashes.

No assertion below is left contingent on an unproved plumbing expansion or on an implication from distinct surfaces to distinct tensors on a fixed surface.

## 1. Constructing the actual family and its holomorphic coordinate

Write the two marked spheres as \(Z=\mathbf P^1_z\) and \(W=\mathbf P^1_w\). Their node markings are 0 and their retained markings are 1 and \(\infty\). Let

\[
g_i(u)=u+\frac12u^2+\beta_i u^3+O(u^4),\qquad G_i=g_i^{-1}.
\]

Choose embedded coordinate disks on which \(x=g_1(z)\) and \(y=g_2(w)\) identify neighborhoods of 0 with \(|x|<R_1\) and \(|y|<R_2\). The four retained markings lie outside the closed coordinate disks after the radii are decreased. Choose \(0<a_i<R_i\). For \(|t|<a_1a_2\), insert the fixture

\[
N_t=\{(x,y):xy=t,\ |x|<R_1,\ |y|<R_2\}
\]

between the two exterior pieces. On the first overlap the map is

\[
z\longmapsto\left(g_1(z),\frac{t}{g_1(z)}\right);
\]

on the second it is

\[
w\longmapsto\left(\frac{t}{g_2(w)},g_2(w)\right).
\]

These are holomorphic maps depending holomorphically on \(t\). They are the standard plumbing construction of a proper flat analytic family [HK, §8.3, pp. 27–28]. The central fiber consists of the two spheres joined at 0. Every other fiber is a smooth compact surface of genus zero: the two complements of disks are joined by an annulus. The four markings are disjoint holomorphic sections. The local total space at the node has coordinates \((x,y)\), with projection \(t=xy\).

Here is the analytic normalization used for the calculation. Let \(P\) be the first infinity section and \(Q\) the second infinity section. On the total family put \(\mathscr L=\mathcal O(P)\). For a smooth fiber, \(\mathscr L\) has degree 1, hence \(h^0=2\) and \(h^1=0\). On the central fiber the normalization sequence is

\[
0\longrightarrow\mathscr L_0
\longrightarrow\mathcal O_Z(\infty)\oplus\mathcal O_W
\xrightarrow{(f,h)\mapsto f(0)-h(0)}\mathbf C_{\rm node}
\longrightarrow0.
\]

The displayed evaluation map is onto, and both component \(H^1\)'s vanish. Its long exact sequence therefore gives \(h^0(\mathscr L_0)=2\) and \(h^1(\mathscr L_0)=0\), as well. The family is flat, the base is reduced, and the line bundle is flat over the base. Grauert's constant-cohomology base-change theorem [G, §7, Satz 5, p. 64] applies. Thus the fiberwise two-dimensional spaces of sections form a holomorphic vector bundle, and sections extend holomorphically through the central fiber.

Two holomorphic linear functionals on that bundle are the coefficient of \(z\) at the first infinity and evaluation at \(Q\). They are independent on every fiber. On a smooth fiber a meromorphic function with at most a simple pole at \(P\), and zero pole coefficient there, is constant; its value at \(Q\) then determines it. On the central fiber the same assertion follows directly from the normalization sequence. Their inverse matrices therefore give one unique section \(F\) satisfying

\[
F|_Q=0,\qquad F(z,t)=z+O(1)\quad(z\to\infty\text{ on the first side}).
\]

The local sections agree on overlaps by uniqueness. On the central fiber,

\[
F_0|_Z=z,\qquad F_0|_W=0.
\]

For \(t\ne0\), \(F_t\) has exactly one simple pole and is a degree-one map to \(\mathbf P^1\). In particular it is a biholomorphism. If \(A\) is the first point 1 and \(B\) the second point 1, then

\[
\Lambda(t)=\frac{F_t(B)}{F_t(A)}.
\tag{1.1}
\]

The denominator equals 1 at \(t=0\). It never vanishes on a smooth fiber, because the degree-one map \(F_t\) already takes the value 0 at the distinct section \(Q\). Consequently (1.1) is holomorphic throughout the plumbing disk, including 0. It has exactly the three normalizations in the statement.

This establishes an actual holomorphic function before any coefficient calculation is made.

## 2. Pole bounds imposed by the node

On the two punctured component charts expand the holomorphic section in the parameter:

\[
\begin{aligned}
F_t^+(z)&=z+\sum_{k\ge1}t^k A_k(z),\\
F_t^-(w)&=\sum_{n\ge1}t^n B_n(w).
\end{aligned}
\tag{2.1}
\]

The expansion on every compact subset away from 0 converges for sufficiently small \(t\). Near the node \(F\) is a holomorphic function \(H(x,y)\), since its sole allowed pole section is elsewhere. Write its convergent two-variable Taylor series as \(\sum h_{pq}x^py^q\). Substitution \(y=t/x\) shows that the coefficient of \(t^k\) has at most a pole of order \(k\) at \(x=0\). Substitution \(x=t/y\) gives the corresponding bound on the second side. Coordinate changes \(z=G_1(x)\), \(w=G_2(y)\) preserve these pole orders.

The normalization at the first infinity removes the \(z\)-coefficient from every \(A_k\); the normalization at the second infinity removes the constant from every \(B_n\). Thus \(A_k\) is a polynomial in \(1/z\), with a possible constant, and \(B_n\) is a polynomial in \(1/w\) with no constant. The identity \(H(0,y)=0\), which is the restriction of \(F_0\) to the second component, says that all \(h_{0q}\) vanish. Consequently the coefficient of \(t^k\) on the first side has pole order at most \(k-1\), giving the sharper forms

\[
A_k(z)=\sum_{j=0}^{k-1}a_{kj}z^{-j},\qquad
B_n(w)=\sum_{j=1}^{n}b_{nj}w^{-j}.
\tag{2.2}
\]

To see precisely how the two expansions match, a term \(y^m\) in \(B_n(G_2(y))\), multiplied by \(t^n\), becomes \(t^{n+m}x^{-m}\). Therefore, for every \(k\ge0\), every \(n\ge1\), and \(A_0(G_1(x)):=G_1(x)\),

\[
[x^{n-k}]A_k(G_1(x))
=[y^{k-n}]B_n(G_2(y)).
\tag{2.3}
\]

The identity follows also by directly comparing the coefficients of the single holomorphic series \(H(x,y)\). It does not involve a choice of a second formal solution. Equation (2.3) applies to the actual section just constructed.

## 3. Complete calculation through cubic order

Series inversion and multiplication give

\[
\begin{aligned}
G_i(x)&=x-\tfrac12x^2+(\tfrac12-\beta_i)x^3+O(x^4),\\
G_i(x)^{-1}&=x^{-1}+\tfrac12+(\beta_i-\tfrac14)x+O(x^2),\\
G_i(x)^{-2}&=x^{-2}+x^{-1}+(2\beta_i-\tfrac14)+O(x),\\
G_i(x)^{-3}&=x^{-3}+\tfrac32x^{-2}+3\beta_i x^{-1}+O(1).
\end{aligned}
\tag{3.1}
\]

For legibility set \(c_i=\beta_i-\tfrac14\) and \(d_1=\tfrac12-\beta_1\). The nine coefficient equations (2.3) with \(0\le k\le2\) and \(1\le n\le3\) determine the nine coefficients required by (1.1). They are listed explicitly here:

| \((k,n)\) | Equality from (2.3) | Result |
|---|---|---|
| \((0,1)\) | \(1=b_{11}\) | \(b_{11}=1\) |
| \((0,2)\) | \(-\tfrac12=b_{22}\) | \(b_{22}=-\tfrac12\) |
| \((0,3)\) | \(d_1=b_{33}\) | \(b_{33}=d_1\) |
| \((1,1)\) | \(a_{10}=\tfrac12 b_{11}\) | \(a_{10}=\tfrac12\) |
| \((1,2)\) | \(0=b_{21}+b_{22}\) | \(b_{21}=\tfrac12\) |
| \((1,3)\) | \(0=b_{32}+\tfrac32b_{33}\) | \(b_{32}=-\tfrac32d_1\) |
| \((2,1)\) | \(a_{21}=c_2 b_{11}\) | \(a_{21}=c_2\) |
| \((2,2)\) | \(a_{20}+\tfrac12a_{21}=\tfrac12b_{21}+(2\beta_2-\tfrac14)b_{22}\) | \(a_{20}=\tfrac12-\tfrac32\beta_2\) |
| \((2,3)\) | \(a_{21}c_1=b_{31}+b_{32}+3\beta_2b_{33}\) | \(b_{31}=c_1c_2+(\tfrac32-3\beta_2)d_1\) |

In particular,

\[
\begin{aligned}
A_1(z)&=\tfrac12,\\
A_2(z)&=(\beta_2-\tfrac14)z^{-1}+\tfrac12-\tfrac32\beta_2,\\
B_1(w)&=w^{-1},\\
B_2(w)&=\tfrac12w^{-1}-\tfrac12w^{-2},\\
B_3(w)&=d_1w^{-3}-\tfrac32d_1w^{-2}
 +\big[c_1c_2+(\tfrac32-3\beta_2)d_1\big]w^{-1}.
\end{aligned}
\tag{3.2}
\]

Evaluating at the retained points gives

\[
\begin{aligned}
F_t^+(1)&=1+\tfrac12t+(\tfrac14-\tfrac12\beta_2)t^2+O(t^3),\\
F_t^-(1)&=t+
\big[\tfrac9{16}-\tfrac54\beta_1-\tfrac74\beta_2+4\beta_1\beta_2\big]t^3
+O(t^4).
\end{aligned}
\tag{3.3}
\]

The reciprocal of the first series through quadratic order is

\[
1-\tfrac12t+\tfrac12\beta_2t^2+O(t^3).
\]

Multiplying in (1.1) proves

\[
\boxed{\displaystyle
\Lambda(t)=t-\frac12t^2+
\left[\frac9{16}-\frac54(\beta_1+\beta_2)+4\beta_1\beta_2\right]t^3
+O(t^4).}
\tag{3.4}
\]

### Why every higher germ coefficient is absent

The numerator in (1.1) starts with \(t\), so its cubic quotient uses exactly \(B_1(1),B_2(1),B_3(1),A_1(1),A_2(1)\). Equation (2.2) leaves exactly the nine coefficients in the table for these quantities. Their complete determining system uses only the displayed terms of (3.1). Each displayed term is determined by the third jet of the relevant germ. Every coefficient of order at least four in either germ contributes only to terms beyond those accessed by the nine equations. Thus two pairs of convergent germs with the same third jets have the same cubic cross-ratio coefficient, regardless of all their remaining coefficients. This conclusion is about the holomorphic coordinate of the constructed family, because all nine equations were derived from that coordinate.

## 4. Canonical caps: deriving the germ coefficient

Fix a pair of pants with one geodesic boundary of length \(2\pi\lambda\), \(\lambda>0\), and two cusps. Infinite grafting and filling produce the three-marked sphere, with cap center 0 and cusps 1 and \(\infty\). Let \(w_c\) be the pointed unit-disk coordinate of the full cap, with positive derivative in the \(z\)-frame, and let its radius be \(r\). The derivative-one coordinate is

\[
g(z)=r\,w_c(z).
\tag{4.1}
\]

Use arclength \(u\) on the geodesic boundary, of period \(2\pi\lambda\), and the signed conformal normal coordinate \(v\), positive into the flat cap. On the hyperbolic side the collar metric is

\[
\frac{du^2+dv^2}{\cos^2 v}.
\]

The cap coordinate is \(w_c=\exp((iu-v)/\lambda)\). The map

\[
D=i\exp(u+iv)=i\,w_c^{-i\lambda}
\tag{4.2}
\]

develops this metric into the upper half-plane: direct differentiation gives \(|dD|^2/(\operatorname{Im}D)^2=(du^2+dv^2)/\cos^2v\). The expression (4.2) extends the developing projective connection across the seam to the punctured cap. Multiplying \(w_c\) by the nonzero constant \(r\) has no effect on the Schwarzian of its imaginary power, since it multiplies the developing map by a constant Möbius factor.

Write \(\mathcal S(f)=f'''/f'-\tfrac32(f''/f')^2\), and put \(A=(1+\lambda^2)/2\). The elementary chain rule for this expression gives

\[
\mathcal S(D)=\mathcal S(g)+A\left(\frac{g'}{g}\right)^2.
\tag{4.3}
\]

At a cusp the local developing map is, up to a Möbius transformation, the logarithm of a holomorphic cusp coordinate. Its Schwarzian has a double pole with coefficient \(1/2\). Formula (4.3) gives a double pole with coefficient \(A\) at 0. The developing map is locally univalent elsewhere on the core, and (4.2) continues the projective connection across its boundary. Hence the coefficient of this projective connection in the global \(z\)-coordinate is a rational function with no other poles. The conditions at 0, 1, and infinity determine it explicitly:

\[
R(z)=\frac{A}{z^2}+\frac{1}{2(z-1)^2}-\frac{A}{z(z-1)}.
\tag{4.4}
\]

For completeness, write the undetermined simple-pole terms as \(C/z+D_0/(z-1)\). The coefficient of \(z^{-1}\) at infinity is \(C+D_0\), so \(C+D_0=0\). The coefficient of \(z^{-2}\) there is \(A+1/2+D_0=1/2\), giving \(D_0=-A\) and \(C=A\). Their sum is precisely the last term of (4.4).

Write \(g=z+az^2+\beta z^3+O(z^4)\). Direct expansion gives

\[
\begin{aligned}
\left(\frac{g'}g\right)^2
&=z^{-2}+2az^{-1}+4\beta-a^2+O(z),\\
\mathcal S(g)&=6\beta-6a^2+O(z),\\
R(z)&=Az^{-2}+Az^{-1}+A+\tfrac12+O(z).
\end{aligned}
\]

Matching \(z^{-1}\) in (4.3)–(4.4) gives \(2Aa=A\). Since \(A>0\), \(a=1/2\). Matching constants then gives

\[
(4A+6)\beta-(A+6)/4=A+1/2.
\]

Solving this scalar equation proves

\[
\boxed{\displaystyle
\beta(\lambda)=\frac{5\lambda^2+21}{16(\lambda^2+4)}
=\frac5{16}+\frac{1}{16(\lambda^2+4)}.}
\tag{4.5}
\]

To substitute in (3.4), put \(u_i=1/(\lambda_i^2+4)\). Then \(\beta_i=(5+u_i)/16\). The constant term becomes \(11/64\), each linear \(u_i\)-term cancels, and the product term is \(u_1u_2/64\). Thus

\[
\boxed{\displaystyle
C(\lambda_1,\lambda_2)=\frac{11}{64}
+\frac{1}{64(\lambda_1^2+4)(\lambda_2^2+4)}.}
\tag{4.6}
\]

This completes every assertion of Theorem B.

## 5. Reaching full canonical sewing circles inside the holomorphic families

For the fixed three-marked sphere let \(r(\lambda)\) be the radius of the canonical cap with boundary length \(2\pi\lambda\). The separately audited radius theorem gives a real-analytic strictly increasing bijection from \(\lambda\in(0,\infty)\) to \(r\in(0,4)\) [R, Theorem A and the one-positive-weight example]. Only strict increase, continuity, and the lower limit 0 are needed for the construction below.

The full cap coordinate extends to an embedded disk beyond its full boundary. This follows directly from the collar coordinates in §4: allowing \(-\epsilon<v\le0\) on the core side extends the unit-disk coordinate from \(|w_c|<1\) to \(|w_c|<e^{\epsilon/\lambda}\). A sufficiently thin collar is embedded and contains no marked point. Consequently \(g=r(\lambda)w_c\) extends as an injective coordinate to a disk \(|g|<R\) with \(R>r(\lambda)\). This is also the full-cap enlargement used in [R, collar lemma, lines 680–715].

For a fixed canonical pair with lengths \(\lambda_1,\lambda_2\), choose the auxiliary radii in §1 satisfying \(r(\lambda_i)<a_i<R_i\). The analytic plumbing disk then contains the entire circle

\[
|t|=r(\lambda_1)r(\lambda_2).
\tag{5.1}
\]

On that circle, let \(t=c\,r(\lambda_1)r(\lambda_2)\), \(|c|=1\). The relation \(g_1g_2=t\), together with (4.1), becomes exactly

\[
w_{c,1}w_{c,2}=c.
\tag{5.2}
\]

The image of \(|g_1|=r(\lambda_1)\) is an analytic circle. Its two sides are precisely the images of the two canonical core surfaces. Indeed, \(|g_1g_2|=r(\lambda_1)r(\lambda_2)\), so the regions \(|g_1|\ge r(\lambda_1)\) and \(|g_2|\ge r(\lambda_2)\) cover the neck and meet exactly along their boundary circles. The maps of §1 identify the rest of each core with its exterior component chart. This explicitly identifies the plumbing fiber at (5.1) with toric sewing of the full cores, and it identifies the plumbing parameter \(t\) with the tensor in the fixed frames.

There is therefore no need to evaluate a local asymptotic series outside its established analytic family. The actual cross-ratio functions exist on an open disk containing the full circle (5.1); the Taylor coefficients distinguish those functions by the identity theorem.

## 6. An explicit unequal pair with the same tensor modulus

Fix

\[
\rho=r(1)^2>0,
\qquad
\alpha=r^{-1}\!\left(\frac{r(1)^2}{r(2)}\right).
\tag{6.1}
\]

Strict increase gives \(0<r(1)^2/r(2)<r(1)\), so \(0<\alpha<1\). The balanced pair \((1,1)\) and the unequal pair \((\alpha,2)\) have exactly the same radius product \(\rho\). Their cubic coefficients are strictly different:

\[
\begin{aligned}
C(1,1)&=\frac{69}{400},\\
C(1,1)-C(\alpha,2)
&=\frac{8\alpha^2+7}{12800(\alpha^2+4)}>0.
\end{aligned}
\tag{6.2}
\]

Equivalently, the second denominator factor product is \(8(\alpha^2+4)>32\), while the balanced one is 25.

Let \(\Lambda_{\rm bal}\) and \(\Lambda_{\rm uneq}\) be the actual normalized cross-ratio functions of these two fixed canonical plumbing families. By §5 they are both holomorphic on one common disk \(|t|<\sigma\) with \(\sigma>\rho\). Their difference

\[
H(t)=\Lambda_{\rm bal}(t)-\Lambda_{\rm uneq}(t)
\]

has the nonzero cubic coefficient (6.2). Hence \(H\) is not identically zero. Its zeros on the circle \(|t|=\rho\) are finite: an infinite set there would have a limit point inside its holomorphic domain and would force every Taylor coefficient to vanish.

One can specify the phase without any arbitrary choice. On the compact interval \([0,2\pi]\), the continuous function

\[
\theta\longmapsto |H(\rho e^{i\theta})|
\]

has a positive maximum. Let \(\theta_*\) be the least point of its nonempty closed maximum set. Define

\[
q_*:=\rho e^{i\theta_*},\qquad
X:=X_{\rm uneq}(q_*),\qquad
Y:=X_{\rm bal}(q_*).
\tag{6.3}
\]

These definitions specify a fixed pair of labelled four-punctured spheres and their canonical sewing seams. Their normalized second marked points differ, since \(H(q_*)\ne0\). A label-preserving biholomorphism would become a Möbius transformation fixing 0, 1, and \(\infty\) under the stated normalizations. Such a transformation is the identity and would equate those second marked points. Therefore no label-preserving biholomorphism \(X\to Y\) exists. Each sewing seam nevertheless has the same tensor \(q_*\), by the explicit identification (5.2).

## 7. Two isotopic cuts on the single surface \(X\)

Let \(C\subset X\) be the analytic sewing circle in (6.3). Cutting it recovers the two original conformal cores with boundary lengths \(2\pi\alpha\) and \(4\pi\). Their canonical cappings recover the original full canonical cap domains. The uniqueness involved here can also be checked by doubling: a hyperbolic metric with geodesic boundary reflects across that boundary, and the complete hyperbolic metric on the resulting punctured double is unique in its conformal class. Thus the prescribed core metrics are the intrinsic canonical metrics of the cut components. Equation (5.2) proves that the canonical pairing of \(C\) is toric, with tensor \(q_*\).

Equip \(X\) with its complete hyperbolic metric. The circle \(C\) separates two labelled punctures from the other two, so its free homotopy class is essential and nonperipheral. Its covering transformation is hyperbolic, and its invariant axis projects to the unique closed geodesic in that class. This geodesic is embedded: a lift of \(C\) and every distinct deck translate are disjoint proper lines with the corresponding ideal endpoints. Intersecting distinct translates of the invariant axis would have alternating ideal endpoints, forcing the original lifted lines to intersect. The simplicity of \(C\) excludes that possibility. The stabilizer is generated by the primitive class represented by \(C\). Denote the projected geodesic by \(C_{\rm geo}\).

The two embedded circles are freely homotopic. They lie on an orientable surface, are two-sided, and bound no disk there. Epstein's ambient isotopy theorem [E, Theorem 2.1, p. 86, with its Appendix] supplies an isotopy supported on a compact subset of the punctured surface. It extends by the identity at every labelled puncture. Hence \(C\) and \(C_{\rm geo}\) are isotopic with all labels fixed.

Cutting along \(C_{\rm geo}\) gives two pants with the same geodesic boundary length, say \(2\pi\mu\). The ambient hyperbolic metric restricts to their complete hyperbolic metrics with geodesic boundary; the double argument again gives the intrinsic canonical metrics. The boundary identification preserves arclength and reverses the induced boundary orientations. If \(u_+\) and \(u_-\) are oriented arclength parameters, it has the form

\[
u_-=-u_++u_0\pmod{2\pi\mu}.
\]

On the full caps \(w_\pm=e^{iu_\pm/\mu}\) at their boundaries, up to the fixed normalizing phases. Thus \(w_+w_-\) is constant of modulus 1. This proves directly that the canonical pairing of \(C_{\rm geo}\) is toric. Its tensor, in the two labelled capped normalizations, has the form

\[
q_{\rm geo}=c_{\rm geo}\,r(\mu)^2,
\qquad |c_{\rm geo}|=1.
\tag{7.1}
\]

It remains to compare this tensor with \(q_*\) on this same surface \(X\). Suppose for contradiction that \(q_{\rm geo}=q_*\). Taking moduli in (7.1) gives

\[
r(\mu)^2=\rho=r(1)^2.
\]

The radii are positive and \(r\) is injective; hence \(\mu=1\). Equality of the complex tensors now gives \(c_{\rm geo}=q_*/\rho\).

The contradiction can be expressed by an explicit descended map. Normalize each canonically capped component of \(X\setminus C_{\rm geo}\) by its cap center at 0 and its two labelled cusps at 1 and \(\infty\). Each is the fixed three-marked sphere. Each has boundary length \(2\pi\), so uniqueness of inverse infinite grafting identifies its full cap and its complementary core with the canonical cap and core of length \(2\pi\) used in the balanced family. These identifications are biholomorphic on the cores and preserve the pointed disk coordinates normalized in the fixed frames. On their boundary circles the gluing equations on both surfaces are the very same equation

\[
w_+w_-=q_*/\rho.
\]

The two core identifications therefore descend through the boundary quotient to a biholomorphism

\[
\Phi:X\longrightarrow X_{\rm bal}(q_*)=Y
\]

preserving all four labels. Analytic collar charts show that this descended map is holomorphic across the seam; its inverse is obtained by descending the inverse core maps. Section 6 proved that no such labelled biholomorphism exists. This contradiction proves

\[
\boxed{q(C)=q_*\ne q(C_{\rm geo}).}
\]

The final two curves both lie on the one fixed surface \(X\) defined in (6.3), their isotopy fixes the puncture labels, and both pairings are toric. The proof has therefore completed the fixed-surface assertion of Theorem C.

## 8. Exact dependencies and exposure ledger

### Mathematical inputs

**[R] Separately audited paper 2.**

`COMPLEXITY_JOINT/PART_A/AUDIT/papers/02_2612.00008v2/next_version/canonical_caps_conformal_radii.tex`.

The material read was: a keyword-location scan of that file; lines 83–145 (definitions and Theorem A); lines 680–715 (collar enlargement and collapse); lines 1110–1133 (the single-cap three-puncture example). The numerical cubic coefficient and all calculations in §§2–4 were independently derived here. The exact radius dependencies are: canonical core existence and uniqueness for each positive boundary length; strict increase and continuity of the one-active-cap radius; its limit 0 at vanishing length. The range upper endpoint 4 is stated for identification but is not needed to choose \(\alpha\). The analytic collar extension is proved directly in §5 and is also supported by the read collar result. No proof of the target paper was used from this source.

**[HK] John H. Hubbard and Sarah Koch, _An analytic construction of the Deligne–Mumford compactification of the moduli space of curves_, §8.3, pp. 27–28.**

Primary author PDF: <https://people.math.harvard.edu/~kochs/DMC.pdf>.

Used for the proper flat holomorphic plumbing family with its explicit fixture gluing. The family, line bundle, cohomology dimensions, normalizing functionals, and jet computation specific to the present problem are supplied above.

**[G] Hans Grauert, _Ein Theorem der analytischen Garbentheorie und die Modulräume komplexer Strukturen_, Publications Mathématiques de l'IHÉS 5 (1960), 5–64, §7, Satz 5, p. 64.**

Primary paper: <https://www.numdam.org/item/PMIHES_1960__5__5_0.pdf>; DOI <https://doi.org/10.1007/BF02684746>.

Used for local freeness and base change in degree zero for the proper flat family and \(\mathcal O(P)\), whose constant fiber cohomology was checked explicitly. The source's reduced-base and flatness requirements are satisfied by the disk base and this line bundle on the plumbing family.

**[E] D. B. A. Epstein, _Curves on 2-manifolds and isotopies_, Acta Mathematica 115 (1966), 83–107, Theorem 2.1, p. 86, and its Appendix.**

Primary paper PDF indexed by the research archive: <https://archive.ymsc.tsinghua.edu.cn/pacm_download/117/6005-11511_2006_Article_BF02392203.pdf>; DOI <https://doi.org/10.1007/BF02392203>.

The direct open returned an access error. The web service returned the primary PDF's complete statement of Theorem 2.1 and its proof's Appendix reference as indexed source excerpts. Only that theorem is relied on, for the compactly supported ambient isotopy. The geodesic axis and nonintersection argument is given in §7.

Standard background used explicitly: uniformization of the stable punctured surfaces and their doubles, the classification of orientation-preserving hyperbolic isometries, the genus-zero Riemann–Roch computation, the normalization exact sequence, uniqueness of a Möbius map fixed at three points, and the identity theorem for holomorphic functions. The Schwarzian chain rule and the relevant expansions are established by the displayed formulas.

### Exposure chronology

1. The target packet alone, lines 1–153, was read initially. A subsequent clock sample was 2026-12-07 03:03:15 UTC.
2. The permitted background radius source was searched only for theorem and radius/collar locations; the exact ranges stated under [R] were then read.
3. Background web searches concerned Hubbard–Koch plumbing, Grauert direct images/base change, and Epstein's isotopy theorem. The search queries and returned source identifiers are recorded in the machine receipt. Search result snippets included unrelated background pages; none was a target-paper proof or a search for the target claim. Only the primary sources listed above support external claims.
4. Before producing this document, the Laurent and Schwarzian calculations were developed independently in the standalone program described below. An initial development run stopped because the adverse control for quartic sensitivity had an accidentally reversed assertion. The actual output already showed nonzero quartic sensitivity. The assertion was corrected to require nonzero sensitivity, and the complete program then passed. This was an audit-program assertion error, with no change to the reconstructed cubic formula.
5. No target manuscript or prior target proof was opened before the freeze. No other agent's reconstruction was received or read. The outbound progress messages to the parent communicated the present reconstruction's own findings.

## 9. Machine-checkable algebra and adverse controls

The complete standalone program is `BLIND_PLUMBING_ISOTOPY_CHECK.py`. It imports Python's standard library and SymPy, reads no input file, and has no network operations. It derives inverse jets by coefficient equations, creates and exactly solves the 16 Laurent matching equations for \(0\le k\le3\), \(1\le n\le4\), and then divides the resulting marked-point series. It also derives the cap coefficient from the Schwarzian equation. Its exact stdout is stored in `BLIND_PLUMBING_ISOTOPY_CHECK.stdout.txt`.

The controls test distinct possible errors:

- **An actual solvable family.** For \(g_1(z)=g_2(z)=z/(1-z/2)\), all four markings can be located in the single coordinate \(x=g_1(z)\): they are \(-2,2,-t/2,t/2\). The normalized Möbius map gives exactly \(\Lambda=16t/(4+t)^2\). Its cubic coefficient is \(3/16\), agreeing with (3.4) at \(\beta_1=\beta_2=1/4\). The check is performed through quartic order.
- **A deliberate incorrect cubic.** Removing \(4\beta_1\beta_2\) produces residual \(-1/4\) in that solvable family; the program requires this residual to be nonzero.
- **Higher-jet sensitivity.** The cubic has zero derivative with respect to the fourth and fifth germ symbols. At quartic order the exact derivatives with respect to the fourth coefficients are nonzero polynomials, as printed in stdout. The computation therefore does not erase every higher germ coefficient by construction.
- **Canonical substitution.** The Schwarzian equations recover both \(a=1/2\) and (4.5); substitution in the independently solved sewing cubic yields (4.6).
- **A strict gap on one tensor modulus.** The program returns the exact positive rational expression (6.2), so the phase selection is justified by a verified nonzero Taylor coefficient.
- **The analytic continuation gap.** Section 5 establishes a common open disk beyond the full tensor circle before applying the identity theorem there.
- **The fixed-surface gap.** Section 7 constructs and contradicts the actual descended labelled biholomorphism that tensor equality on the fixed surface would produce. This is the step that transfers the explicit unequal-versus-balanced comparison to the two cuts on \(X\).

After the final source edit, the program is replayed from a newly created empty directory with only that source copied in. The receipt records the directory's initial emptiness, copied source hash, command, Python and SymPy versions, exit status, exact stdout hash, and freeze time. The frozen proof and computation are ready for a subsequent comparison with the target manuscript; this document itself contains no such comparison.
