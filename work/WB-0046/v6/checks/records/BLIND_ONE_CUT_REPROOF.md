# Independent reconstruction: the labelled one-cut cap

## 0. Scope, independence, and status

This reconstruction uses only the supplied statement/definition packet and independently retrieved primary background listed in §10. The packet was read in full. Its SHA-256 was checked as

`a350527068aae568f0edffbe2f449e393122b3c7c02de3653d5b3993f9b054fc`.

Before this record was frozen, I did not open the target manuscript, its source, its proof overview, earlier versions, earlier reviews, other audit records, or any result of a search for the target title or identifier. I did not use a Fırat formula. The geometric projective coordinate and its map to the specified cap are constructed below.

Both main assertions in the packet, including the assertion for every continuous strictly monotone positive function, are proved below. All branches, constants, coordinate transformations, and imported background used in the proof are explicit. There is no unresolved proof gap in this reconstruction. Standard background is identified rather than presented as a new proof of uniformization, the Schwarz lemma, the gamma identities, or length–twist duality. In particular, §7.2 verifies the precise arclength convention against the original length–twist source.

The checker is GPT-6 Astra Pro in ChatGPT Work. The exact effort selector is not exposed. No new mathematical helper or numerical test program was used. The checks in §9 are exact analytic checks. The accompanying JSON records the final SHA-256 and UTC freeze receipt; the frozen Markdown is not subsequently changed for source comparison.

## 1. Coordinates determined by the actual seam

Let \(P\) be the hyperbolic pair of pants with one geodesic boundary of length \(\ell>0\) and two individually labelled cusps. Let \(X\) be the sphere obtained by attaching the flat half-cylinder, filling its far puncture, and keeping the two original cusps marked. Put

\[
\lambda=\frac{\ell}{2\pi}>0,\qquad \xi=\frac{\lambda}{2}.
\]

The attached flat cylinder has a length coordinate \(t\geq0\) and a circumference coordinate \(s\bmod\ell\). A conformal disk coordinate is

\[
w=\exp\left(-\frac{2\pi t}{\ell}+\frac{2\pi i s}{\ell}\right).
\]

It fills the cap center at \(w=0\), and the seam is \(|w|=1\). Its flat metric is

\[
dt^2+ds^2=\lambda^2\frac{|dw|^2}{|w|^2}.
\tag{1.1}
\]

The sign of the circumference parameter can be chosen to agree with the oriented holomorphic coordinate; all subsequent signs are fixed by the displayed map. In a lift of the hyperbolic collar to the upper half-plane, take the boundary axis to be the positive imaginary axis and the point \(w=1\) to be \(i\). The developing coordinate on the collar and its projective continuation onto the punctured cap is

\[
f=i\exp(i\lambda\log w)=i w^{i\lambda}.
\tag{1.2}
\]

Here \(\log w\) is the coordinate on the universal cover of the punctured disk. The monodromy of a positive circuit of \(w\) is

\[
f\longmapsto e^{-2\pi\lambda}f=e^{-\ell}f.
\tag{1.3}
\]

The hyperbolic translation length of this real dilation is \(\ell\). Direct pullback of \(|df|^2/(\operatorname{Im} f)^2\) gives, on the collar side adjacent to the seam,

\[
ds_P^2=\frac{\lambda^2|dw|^2}
 {|w|^2\cos^2(\lambda\log|w|)}.
\tag{1.4}
\]

Thus \(|w|=1\) is the axis geodesic and has length \(2\pi\lambda=\ell\). The exterior side \(|w|>1\) lies in the upper half-plane for sufficiently small \(\log|w|>0\). Equations (1.1)–(1.4) prove the actual identification of the flat cap coordinate with normalized hyperbolic arclength. They also show that the hyperbolic developing coordinate and (1.2) agree analytically across the seam. The resulting complex projective structure is defined on \(X\setminus\{0,1,\infty\}\), with the cap center and cusps assigned those coordinates below.

Normalize the global coordinate \(z\) on \(X\) by sending the cap center, first cusp, and second cusp to \(0,1,\infty\), respectively. Rotate \(w\) to make

\[
z=r w+O(w^2),\qquad r>0.
\tag{1.5}
\]

The reflection of the hyperbolic pair of pants across its seam arcs extends over the attached disk. Its construction can be obtained by doubling either of the two congruent half-pants bounded by the perpendicular seam arcs. It fixes each labelled cusp and the cap center. In the normalized global coordinate it is therefore \(z\mapsto\bar z\). In the disk coordinate fixed by (1.5), it is \(w\mapsto\bar w\).

Consequently, the image of the real diameter of the disk is an interval \((x_-,x_+)\) with

\[
x_-<0<x_+<1.
\tag{1.6}
\]

For completeness: the cap map is injective, omits \(\infty\), is real on the real diameter, and has nonvanishing derivative. Its real derivative has the positive sign fixed at zero throughout that diameter. The positive endpoint cannot pass the omitted point \(1\). This proves (1.6), including the assignment \(w(x_+)=1\).

The real interval \((x_+,1)\) belongs to the pair of pants and is a reflection geodesic perpendicular to its boundary. Equation (1.2) maps its initial point to \(i\) and maps the initially outgoing direction to the left along the unit semicircle. Its developing image remains in the upper half-plane, with strictly increasing angle, and approaches the cusp endpoint \(-1\). It therefore traverses the arc

\[
f=i\quad\longrightarrow\quad f=-1,
\qquad \arg f:\frac\pi2\longrightarrow\pi.
\tag{1.7}
\]

The last argument is a real lifted argument on that particular arc. It is not an argument chosen modulo \(2\pi\). A local hyperbolic isometry maps this reflection geodesic to the indicated upper semicircle; its nonzero derivative prevents reversal, and completeness at the cusp gives its endpoint. This is the geometric information that will select the radius branch.

## 2. The Schwarzian and its solutions

Use the convention

\[
\mathcal S(f;z)=\frac{f'''}{f'}-\frac32\left(\frac{f''}{f'}\right)^2.
\]

For a power map, \(\mathcal S(w^p;w)=(1-p^2)/(2w^2)\). Hence (1.2), the chain rule, and (1.5) give at the cap center

\[
\mathcal S(f;z)=\frac{1+\lambda^2}{2z^2}+O(z^{-1}).
\]

At a complete cusp, a uniformizing local coordinate \(u\) has developing map equal, up to a Möbius map, to \(\log u\). Its Schwarzian is \(1/(2u^2)\). The projective structure has no other singularities, because its local developing maps are locally injective. At \(z=1\) and in \(v=1/z\) at infinity the double-pole coefficient is consequently \(1/2\).

Write the most general rational function with these pole orders as

\[
\frac{1+\lambda^2}{2z^2}+\frac1{2(z-1)^2}+
\frac{A}{z}+\frac{B}{z-1}.
\]

At infinity, the change \(v=1/z\) has zero Schwarzian, so the required expansion is \(1/(2z^2)+O(z^{-3})\). Equating the coefficients of \(z^{-1}\) and \(z^{-2}\) gives \(A+B=0\) and \(B=-(1+\lambda^2)/2\). Therefore

\[
\mathcal S(f;z)=
\frac{1+\lambda^2}{2z^2}+
\frac1{2(z-1)^2}-
\frac{1+\lambda^2}{2z(z-1)}.
\tag{2.1}
\]

This derives the differential equation from the specified capping construction. There is no free accessory parameter at three singularities.

Ratios of independent solutions of \(\psi''+\tfrac12\mathcal S(f;z)\psi=0\) have Schwarzian (2.1). Set

\[
a_\pm=\frac{1\pm i\lambda}{2},\qquad
F_\pm(z)={}_2F_1(a_\pm,a_\pm;2a_\pm;z),
\]

and use the branches of \(z^{a_\pm}\) and \((1-z)^{1/2}\) positive in their real parts of the exponents on \(0<z<1\). Independent solutions are

\[
\psi_\pm(z)=z^{a_\pm}(1-z)^{1/2}F_\pm(z).
\tag{2.2}
\]

Here is the substitution check. For \(a=a_+\) or \(a_-\), put \(\psi=z^a(1-z)^{1/2}F\). The double poles cancel because

\[
a(1-a)=\frac{1+\lambda^2}{4},\qquad
\frac12\left(\frac12-1\right)=-\frac14.
\]

The remaining equation is

\[
z(1-z)F''+[2a-(2a+1)z]F'-a^2F=0,
\tag{2.3}
\]

whose power-series solution with value one at zero is exactly \({}_2F_1(a,a;2a;z)\). This agrees with the differential equation and ordinary/Olver normalization explicitly checked in DLMF 15.10.1 and 15.1.2.

On \(0<x<1\), \(\psi_-(x)=\overline{\psi_+(x)}\). The constant Wronskian is

\[
\psi_+\psi_-' -\psi_+'\psi_-=-i\lambda.
\tag{2.4}
\]

Its value follows directly from the powers at zero. In particular, neither solution can vanish on this interval. If \(\beta_\lambda(x)\) is the continuous argument of \(\psi_+(x)\) determined by the series at zero, then

\[
\beta_\lambda(x)=\frac\lambda2\log x+operatorname{Im}\Log F_+(x),
\qquad
\beta_\lambda'(x)=\frac{\lambda}{2|\psi_+(x)|^2}>0.
\tag{2.5}
\]

The logarithm of \(F_+\) starts at zero at \(x=0\) and continues along the real interval. Equation (2.4) justifies that continuation, rather than assuming a zero-free hypergeometric function on a larger region.

The ratio \(R=\psi_+/\psi_-\) has monodromy \(R\mapsto e^{-2\pi\lambda}R\) around zero, exactly as (1.3). The actual developing map and this ratio differ by a Möbius transformation. A Möbius transformation commuting with the dilation by \(e^{-2\pi\lambda}\ne1\) is a multiplication by a nonzero constant: it fixes the two distinct fixed points individually, and the alternative interchange would conjugate the multiplier to its reciprocal. Comparing (1.2) and (1.5) at zero therefore gives the exact map

\[
f(z)=i r^{-i\lambda}
\frac{\psi_+(z)}{\psi_-(z)}.
\tag{2.6}
\]

Equivalently, the inverse cap coordinate is, initially near zero,

\[
w(z)=\frac zr
\exp\left(
\frac{\Log F_+(z)-\Log F_-(z)}{i\lambda}
\right).
\tag{2.7}
\]

The logarithms in (2.7) start at zero. The expression continues over the cap as the actual cap coordinate, because it agrees with that coordinate near zero and analytic continuation is unique. In particular its derivative at zero is \(1/r\). This explicitly relates the hypergeometric coordinate to the disk whose seam has unit radius.

## 3. Connection coefficient and the geometric phase branch

Define the nonzero connection coefficient

\[
C_\lambda=
\frac{\Gamma(1+i\lambda)}{
\Gamma((1+i\lambda)/2)^2},
\qquad
L_C(\lambda)=\log\Gamma(1+i\lambda)-2\log\Gamma((1+i\lambda)/2).
\tag{3.1}
\]

All gamma logarithms are analytic on the right half-plane and real on the positive real axis. The leading connection behavior is

\[
F_+(x)=C_\lambda
\left[-\log(1-x)+2\psi(1)-2\psi(a_+)
+O((1-x)|\log(1-x)|)\right]
\tag{3.2}
\]

as \(x\uparrow1\), uniformly for \(\lambda\) in a compact interval. It follows either from the Euler beta integral or from the \(m=0\), \(a=b=a_+\) case of the independently checked DLMF 15.8.10. DLMF uses \(\mathbf F=F/\Gamma(2a_+)\); multiplication by \(\Gamma(2a_+)\) gives exactly the coefficient in (3.1). The parameter condition is \(\operatorname{Re}a_+=1/2>0\), and \(x\in(0,1)\) satisfies its branch conditions.

It is essential to identify the lifted phase in (3.2), not only the quotient of exponentials. By (2.4), \(F_+(x)\ne0\) for \(\lambda>0\) and \(0<x<1\). At \(\lambda=0\), the Euler integral is strictly positive. Thus \(F_+\) has a continuous logarithm, starting with zero at \(x=0\), on the whole parameter rectangle \(\lambda\geq0,\ 0<x<1\). For \(x\) sufficiently close to one, uniformly on any compact \(\lambda\)-interval, the bracket in (3.2) has positive real part and argument tending to zero. The possible difference

\[
\lim_{x\uparrow1}\operatorname{Im}\Log F_+(x)
-\operatorname{Im}L_C(\lambda)
\]

is an integer multiple of \(2\pi\), continuous in \(\lambda\), and zero at \(\lambda=0\). It is therefore zero for every \(\lambda\geq0\). As \(\arg x^{a_+}\to0\), equation (2.5) yields

\[
\lim_{x\uparrow1}\beta_\lambda(x)
=\operatorname{Im}L_C(\lambda).
\tag{3.3}
\]

Now take the lifted argument of the actual developing map (2.6) along the positive real axis:

\[
\arg f(x)=\frac\pi2-\lambda\log r+2\beta_\lambda(x).
\tag{3.4}
\]

On the cap interval \(0<x\leq x_+\), (2.7) identifies this lift with \(\pi/2+\lambda\log w(x)\), where \(w(x)>0\). Thus at the seam its value is exactly \(\pi/2\). The geometric arc (1.7) then makes its value at the cusp exactly \(\pi\). Substituting (3.3) into (3.4) gives an equality in the real numbers:

\[
\lambda\log r=2\operatorname{Im}L_C(\lambda)-\frac\pi2.
\tag{3.5}
\]

This fixes the integer that would be left undetermined by merely setting the cusp value of (2.6) equal to \(-1\).

Gamma duplication, evaluated with the same analytic logarithms, gives

\[
C_\lambda=
\frac{2^{i\lambda}}{\sqrt\pi}
\frac{\Gamma(1+i\lambda/2)}{\Gamma(1/2+i\lambda/2)},
\qquad
\operatorname{Im}L_C(\lambda)=\lambda\log2+\phi(\lambda/2).
\tag{3.6}
\]

The logarithmic identity follows from the multiplicative identity and equality of the real constants at \(\lambda=0\), so it has no unrecorded \(2\pi i\) term. Equations (3.5)–(3.6) prove the exact radius:

\[
\boxed{r(\ell)=4\exp\left(\frac{\phi(\xi)-\pi/4}{\xi}\right),
\qquad \xi=\frac{\ell}{4\pi}.}
\tag{3.7}
\]

## 4. Phase bounds, strict monotonicity, and endpoints

The digamma integral on the right half-plane, with the two convergent terms subtracted, gives

\[
\psi(1+i\xi)-\psi(1/2+i\xi)
=\int_0^\infty k(t)e^{-i\xi t}\,dt,
\qquad
k(t)=\frac1{e^{t/2}+1}.
\tag{4.1}
\]

Therefore

\[
\phi'(\xi)=\int_0^\infty k(t)\cos(\xi t)\,dt,
\qquad
\phi(\xi)=\int_0^\infty k(t)\frac{\sin(\xi t)}t\,dt.
\tag{4.2}
\]

Both operations are justified by exponential decay and boundedness at zero; \(\phi(0)=0\). Compute

\[
k''(t)=\frac{e^{t/2}(e^{t/2}-1)}{4(e^{t/2}+1)^3}>0
\quad(t>0).
\]

The vanishing of \(k\) and \(k'\) at infinity gives

\[
k(t)=\int_t^\infty(s-t)k''(s)\,ds.
\]

Absolute integrability permits changing the order of integration in the first formula of (4.2). The inner elementary integral is

\[
\int_0^s(s-t)\cos(\xi t)\,dt
=\frac{1-\cos(\xi s)}{\xi^2}.
\]

Consequently

\[
\phi'(\xi)=\frac1{\xi^2}\int_0^\infty
k''(s)(1-\cos(\xi s))\,ds>0
\quad(\xi>0).
\tag{4.3}
\]

The strict sign follows because the positive density \(k''\) has positive measure away from the discrete zeros of \(1-\cos(\xi s)\).

To determine the phase limit without a Stirling-argument convention, subtract \(\tfrac12e^{-t}\) in the second integral of (4.2):

\[
\phi(\xi)=\frac12\arctan\xi+
\int_0^\infty\frac{k(t)-\frac12e^{-t}}t\sin(\xi t)\,dt.
\]

The latter integrand's coefficient belongs to \(L^1(0,\infty)\): its apparent singularity at zero is removable and it decays exponentially at infinity. The Riemann–Lebesgue lemma gives

\[
\lim_{\xi\to\infty}\phi(\xi)=\frac\pi4.
\]

Together with (4.3) and \(\phi(0)=0\), this proves

\[
0<\phi(\xi)<\frac\pi4\qquad(\xi>0).
\tag{4.4}
\]

In particular (3.7) gives \(0<r<4\). Differentiating its logarithm gives

\[
\frac{d}{d\xi}\log r
=\frac{\pi/4-\phi(\xi)+\xi\phi'(\xi)}{\xi^2}>0.
\tag{4.5}
\]

Since \(d\xi/d\ell=1/(4\pi)>0\), this proves \(r'(\ell)>0\). The gamma logarithms are analytic in a complex neighborhood of each point of the positive \(\xi\)-axis, so their restrictions and \(r\) are real analytic. The derivative is nonzero everywhere.

At zero, Taylor expansion in (4.2), with dominated remainder, gives

\[
\phi(\xi)=2\log2\,\xi-2\zeta(3)\xi^3+O(\xi^5).
\tag{4.6}
\]

Indeed \(\int_0^\infty k(t)dt=2\log2\). Also, after \(t=2u\), expanding \((e^u+1)^{-1}\) and integrating gives
\(\int_0^\infty t^2k(t)dt=12\zeta(3)\); absolute summability of the integrated terms justifies this expansion. Thus

\[
\log r=\log16-\frac{\pi^2}{\ell}
-\frac{\zeta(3)}{8\pi^2}\ell^2+O(\ell^4),
\tag{4.7}
\]

which proves the stated small-length endpoint with its prefactor \(16\). Equation (4.4) also gives \(r\to4\) as \(\ell\to\infty\).

An additional exact asymptotic check is available from (4.3): since \(\int k''=-k'(0)=1/8\) and its cosine transform tends to zero,
\(\phi'(\xi)\sim1/(8\xi^2)\). Integrating from \(\xi\) to infinity gives
\(\pi/4-\phi(\xi)\sim1/(8\xi)\), and hence

\[
r(\ell)=4\left(1-\frac{2\pi^2}{\ell^2}+o(\ell^{-2})\right).
\tag{4.8}
\]

The endpoint limits, strict increase, and local analytic inverse prove that
\(r:(0,\infty)\to(0,4)\) is a real-analytic diffeomorphism.

## 5. The tangent tensor, image, inverse, Jacobian, and fundamental group

The unit-disk cap coordinate supplies the tangent vector \(\partial/\partial w\) at its center. The defining derivative (1.5) gives the actual tangent-space map

\[
d z_0\left(\left.\frac\partial{\partial w}\right|_0\right)
=r\left.\frac\partial{\partial z}\right|_0.
\tag{5.1}
\]

For two caps, the relative normalized arclength twist rotates their unit tangent tensor by \(e^{i\theta}\), where \(\theta=2\pi\tau/\ell\pmod{2\pi}\) with the sign stipulated in the packet. Pushing this unit tensor forward by the two maps (5.1) gives

\[
e^{i\theta}\frac\partial{\partial w_+}\otimes
\frac\partial{\partial w_-}
\longmapsto
r^2e^{i\theta}\frac\partial{\partial z_+}\otimes
\frac\partial{\partial z_-}.
\tag{5.2}
\]

Thus

\[
Q(\ell,\theta)=r(\ell)^2e^{i\theta}.
\]

The coordinate transformation (5.1), rather than a reciprocal or a circumference-rescaled tangent vector, fixes the magnitude. For comparison, the pullback of the cotangent coordinate is \(dz=r\,dw\); solving for \(dw\) yields \(dw=r^{-1}dz\). This explicitly locates the reciprocal factor in the dual transformation.

Every nonzero \(q\) with \(|q|<16\) has exactly one inverse length and one inverse circle angle:

\[
\ell=r^{-1}(\sqrt{|q|}),\qquad
\theta=\arg q\pmod{2\pi}.
\tag{5.3}
\]

An equivalent exact inverse formula uses the strictly decreasing analytic bijection

\[
F(\xi)=\frac{\pi/4-\phi(\xi)}\xi:(0,\infty)\to(0,\infty):
\qquad
\ell=4\pi F^{-1}\left(\frac12\log\frac{16}{|q|}\right).
\tag{5.4}
\]

The derivative is negative by (4.3)–(4.4), and its endpoint limits follow from (4.6) and (4.4). Equations (5.3)–(5.4) specify the inverse even though no elementary closed form for \(F^{-1}\) is claimed. They prove the stated real-analytic diffeomorphism onto the punctured disk of radius sixteen.

Writing \(Q=r^2(\cos\theta+i\sin\theta)\), its two real derivative columns are

\[
2rr'(\cos\theta,\sin\theta)^T,
\qquad
r^2(-\sin\theta,\cos\theta)^T.
\]

Their determinant is exactly

\[
\det D_{(\ell,\theta)}Q=2r^3r'>0.
\tag{5.5}
\]

The cylinder retracts to any circle \(\ell=\ell_0\). On this circle the composite into \(\mathbb C^\times\) is \(\theta\mapsto r(\ell_0)^2e^{i\theta}\), whose winding number is one. Both fundamental groups are infinite cyclic, by the explicit circle retractions of the cylinder and \(\mathbb C^\times\). Thus the induced homomorphism sends the positive full twist to the positive generator and is an isomorphism.

The image is strictly bounded by \(16\) because \(r(\ell)<4\) at every finite positive length; the boundary is approached only as \(\ell\to\infty\). In particular \(q=17\) is not in the image.

For the quarter-theorem comparison, a cap map \(g:\mathbb D\to\mathbb C\), with \(g(0)=0\), \(g'(0)=r>0\), and \(1\notin g(\mathbb D)\), contains the open disk of radius \(r/4\) by Koebe's theorem. Hence \(r\leq4\). Applying this separately to two caps and using (5.2) gives \(|q|\leq16\). The exact result above strengthens the strictness and determines the full image and inverse. The normalized extremal map \(g(w)=4w/(1+w)^2\) has derivative four and image \(\mathbb C\setminus[1,\infty)\), which checks the normalization of the quarter bound.

## 6. The natural complex coordinate on the four-punctured Teichmüller space

Use the branched double cover of a sphere over its four labelled punctures. Its compactification is a torus, by Riemann–Hurwitz. A marking determines an oriented homology basis, and its conformal structure is

\[
E_t=\mathbb C/(\mathbb Z+t\mathbb Z),\qquad t=x+iy\in\mathbb H.
\tag{6.1}
\]

The four branch points are the images of
\(0,1/2,t/2,(1+t)/2\). Conversely, the quotient of \(E_t\) by \(v\mapsto-v\) is the marked four-punctured sphere after removing those four images. These constructions identify \(\mathcal T(S_{0,4})\) biholomorphically with \(\mathbb H\). To see the complex-coordinate assertion directly, normalize the four sphere points as \(0,1,\infty,\eta\), use the curve \(u^2=z(z-1)(z-\eta)\), and take the ratio of periods of \(dz/u\) in the marked basis. The periods vary holomorphically on the marking cover. The family of quotients of (6.1) provides the holomorphic inverse.

Choose the basis so that the two lifts of \(\alpha\) are horizontal primitive curves. The positive separating twist lifts to one twist about each of these two parallel curves. On marked periods its matrix adds twice the horizontal cycle to the vertical one. In the convention \(D_\alpha(\ell,\tau)=(\ell,\tau+\ell)\), take its corresponding action as

\[
D_\alpha:t\longmapsto t+2.
\tag{6.2}
\]

The pure mapping class group also contains the transformation

\[
B:t\longmapsto\frac{t}{2t+1},
\tag{6.3}
\]

or its inverse, obtained from the square twist in the other primitive direction. Its matrix is the identity modulo two, so all four branch labels are fixed. The sign of the lower-left entry has no effect on the argument below. An inverse convention for the overall marking action replaces (6.2) by \(t\mapsto t-2\); the sign check at the end of §7.4 covers that convention as well.

There is an explicit conformal annulus about \(\alpha\) for every \(t=x+iy\). In \(E_t\), take

\[
0<\operatorname{Im}v<y/2\quad\text{modulo }v\mapsto v+1.
\tag{6.4}
\]

The involution \(v\mapsto-v\) sends this strip to its disjoint complementary strip, so its projection to the punctured sphere is injective. Its two boundary lines contain the two pairs of branch points; its core represents \(\alpha\). Its modulus is \(y/2\). The map \(v\mapsto\exp(2\pi v/y)\) uniformizes its strip to the upper half-plane, with deck multiplier \(e^{2\pi/y}\). Thus the core geodesic length in the complete annulus metric is exactly \(2\pi/y\).

By Schwarz–Pick, inclusion of this annulus into the complete hyperbolic punctured sphere decreases its Poincaré metric. The sphere's geodesic minimizes length in the same free homotopy class. Therefore its actual hyperbolic length satisfies the uniform bound

\[
0<\ell_\alpha(x+iy)\leq\frac{2\pi}{y}.
\tag{6.5}
\]

This bound follows from an actual embedded annulus; no assumed dependence of \(\ell\) on \(y\) has been used.

## 7. Nonholomorphicity for every continuous strictly monotone radial function

### 7.1. A holomorphic radial map would give holomorphic normalized twists

Fix any continuous strictly monotone \(h:(0,\infty)\to(0,\infty)\), increasing or decreasing. The map

\[
H(\ell,\theta)=h(\ell)e^{i\theta}
\]

is a homeomorphism of the underlying cylinder onto its round open annulus
\(A_h=\{q:a<|q|<b\}\), where \((a,b)=h((0,\infty))\), with the endpoints ordered increasingly. Either endpoint may be zero or infinite when permitted by positivity.

Assume for contradiction that this specified map on the natural complex quotient \(\mathcal C\) is holomorphic. It is injective. An injective holomorphic map of Riemann surfaces has no critical point: a zero of order \(m-1\geq1\) in its derivative would give local degree \(m\) from its convergent power series. It therefore has a holomorphic inverse on its image. Conjugate target rotations through this inverse:

\[
S_s=H^{-1}\circ(q\mapsto e^{2\pi i s}q)\circ H.
\]

These are holomorphic automorphisms of \(\mathcal C\), and strict monotonicity identifies their exact real-coordinate formula as

\[
S_s(\ell,\theta)=(\ell,\theta+2\pi s).
\tag{7.1}
\]

Their lifts starting at the identity on Teichmüller space are

\[
T_s(\ell,\tau)=(\ell,\tau+s\ell),\qquad s\in\mathbb R.
\tag{7.2}
\]

These maps are holomorphic because the covering projection to \(\mathcal C\) is a holomorphic local isomorphism and (7.2) lifts (7.1). Their inverse is \(T_{-s}\). No derivative of \(h\) was used.

### 7.2. The exact Weil–Petersson normalization used

On harmonic Beltrami representatives, use the Weil–Petersson real metric

\[
g_{WP}(\mu,\nu)=2\operatorname{Re}\int_S\mu\overline\nu\,dA_{hyp},
\qquad
\omega_{WP}(X,Y)=g_{WP}(JX,Y).
\tag{7.3}
\]

Wolpert's arclength twist field is normalized to unit hyperbolic displacement. His original 1983 paper, p. 215, verifies this convention. Its length–twist duality is \(\omega_{WP}(\partial_\tau,\cdot)=-d\ell\), stated on p. 208 and proved through Lemma 2.3 on p. 216. The normalization also follows algebraically from the two formulas on pp. 213 and 215: with hyperbolic density \(\rho^2\) and the associated Petersson quadratic differential \(\Theta_\alpha\),

\[
d\ell(\mu)=\frac2\pi\operatorname{Re}\int\mu\Theta_\alpha\,dx\,dy,
\qquad
\partial_\tau=\frac i\pi\rho^{-2}\overline{\Theta_\alpha}.
\]

Substitution into (7.3) gives exactly \(\omega_{WP}(\partial_\tau,\mu)=-d\ell(\mu)\). In real dimension two, writing \(\omega_{WP}=A\,d\ell\wedge d\tau\) and contracting with \(\partial_\tau\) now proves

\[
\omega_{WP}=d\ell\wedge d\tau.
\tag{7.4}
\]

The metric is Hermitian for the natural Teichmüller complex structure and invariant under marking changes; the latter also follows by changing variables in its defining hyperbolic integral. A different constant convention for the metric multiplies both (7.3) and (7.4) by that same positive constant; the displayed convention fixes the constant used here.

### 7.3. Holomorphic normalized twists force the invariant metric to be Poincaré

The exact coordinate formula (7.2) preserves (7.4):

\[
d\ell\wedge d(\tau+s\ell)=d\ell\wedge d\tau.
\]

Under the contradictory holomorphicity assumption, it preserves \(J\) as well, hence preserves \(g_{WP}(X,Y)=\omega_{WP}(X,JY)\).

In the coordinate (6.1), each \(T_s\) is a holomorphic automorphism of \(\mathbb H\) commuting with \(D_\alpha=T_1\). Holomorphic automorphisms of \(\mathbb H\) are real Möbius maps, by the disk Schwarz lemma after a Cayley transform. Commutation with \(t\mapsto t+2\) forces such a map to fix infinity, hence to be \(t\mapsto at+b\); commutation then forces \(a=1\). The continuous group law and \(T_1(t)=t+2\) give

\[
T_s(t)=t+2s.
\tag{7.5}
\]

It follows that \(\ell(t)=f(y)\) for a positive smooth function \(f\), and that the WP metric has the form

\[
g_{WP}=G(y)(dx^2+dy^2),\qquad G(y)>0.
\tag{7.6}
\]

Apply invariance under the actual pure mapping class (6.3). Put

\[
y'=\frac{y}{|2t+1|^2}.
\]

Since \(|B'(t)|^2=|2t+1|^{-4}\), metric invariance gives

\[
y^2G(y)=(y')^2G(y').
\tag{7.7}
\]

For fixed \(y>0\), varying \(x\) makes \(y'\) range over \((0,1/(4y)]\). Any two positive values of \(y\) have a common positive number in both of their such intervals. Equation (7.7) therefore implies

\[
G(y)=\frac K{y^2}\quad\text{for one constant }K>0.
\tag{7.8}
\]

This deduction proves the required metric relation directly; it does not rely on an unproved assertion about its isometry group or its completion.

### 7.4. The explicit length contradiction

Let \(u=\tau/\ell\). Equations (7.2) and (7.5) imply

\[
u(x,y)=\frac x2+k(y)
\]

for a smooth real function \(k\). From (7.4),

\[
\omega_{WP}=\ell\,d\ell\wedge du
=-\frac{f(y)f'(y)}2\,dx\wedge dy.
\]

Equations (7.6)–(7.8) give \(\omega_{WP}=K y^{-2}dx\wedge dy\). Therefore

\[
(f^2)'(y)=-\frac{4K}{y^2},\qquad
f(y)^2=\frac{4K}{y}+C.
\tag{7.9}
\]

The bound (6.5) implies \(f(y)\to0\) as \(y\to\infty\), so \(C=0\). Applying the same bound to (7.9) yields

\[
\frac{4K}{y}=f(y)^2\leq\frac{4\pi^2}{y^2}
\quad\text{for every }y>0.
\]

This says \(Ky\leq\pi^2\) for every positive \(y\), which contradicts \(K>0\). It completes the proof that every specified continuous strictly monotone radial map is nonholomorphic.

Here is the promised sign check. An inverse marking-action convention has \(D_\alpha:t\mapsto t+c\) with \(c=-2\), instead of \(c=2\). The centralizer computation gives \(T_s:t\mapsto t+cs\), and \(u=x/c+k(y)\). The same calculation gives \(f^2=2cK/y+C\). The annulus bound gives \(C=0\). A negative \(c\) contradicts positivity immediately; a positive \(c\) contradicts the \(y^{-2}\) upper bound as above. Thus no unexamined sign convention can avoid the contradiction.

Taking \(h=r^2\), whose positivity, continuity, and strict increase were proved in §4, proves the nonholomorphicity of the canonical map \(Q\).

## 8. The local and algebraic conclusions with their actual maps

Equation (5.5) gives an invertible real differential at every point. The proof in §7 establishes that this particular map fails to be holomorphic for the natural complex structure. More precisely, the identity \(dQ\circ J=J_{\mathbb C}\circ dQ\) cannot hold at every point, since a \(C^1\) map of Riemann surfaces satisfying those Cauchy–Riemann identities everywhere is holomorphic. Hence \(Q\) is not a holomorphic local isomorphism throughout its domain.

For the claimed algebraic consequence, the relevant mathematical comparison is analytification. A complex-algebraic étale map has, locally, a regular-equation presentation with invertible Jacobian. Its regular functions are holomorphic after analytification, and the complex implicit-function theorem gives a holomorphic local isomorphism. Consequently, any algebraic étale realization whose analytifications are identified biholomorphically with the specified source and target would give a commuting equality

\[
Q=\iota_Y\circ f^{an}\circ\iota_X^{-1}.
\]

The right side is holomorphic, contradicting §7. This proves the claimed obstruction through the exact functor and coordinate identifications; it makes no assertion that real, complex-analytic, and algebraic structures lack relationships.

## 9. Self-checks, extreme cases, and false controls

| Check | Exact calculation or outcome |
|---|---|
| Circumference parameter | \(w=e^{i\vartheta}\) in (1.2) gives \(|df|/\operatorname{Im}f=\lambda|d\vartheta|\), so one seam has length \(2\pi\lambda=\ell\). |
| Cap derivative | Equation (2.7) gives \(w'(0)=1/r\), hence the requested forward derivative is \(z'(0)=r\). |
| ODE at all three points | (2.1) has exponent difference \(i\lambda\) at zero and repeated exponents at both cusps; its infinity coefficient was explicitly matched. |
| Solution substitution | The cancellations in (2.3) give \(a=b=(1\pm i\lambda)/2\), \(c=1\pm i\lambda\), including the factor of two. |
| Nonvanishing needed for phases | The Wronskian equals \(-i\lambda\); conjugate solutions cannot vanish at the same real point, so neither vanishes there. |
| Cusp phase | The actual right seam arc has lifted angle exactly \(\pi/2\to\pi\); (3.5) fixes the integer before solving for the radius. |
| Small-length known-answer limit | \(r e^{\pi^2/\ell}\to16\), from \(\phi'(0)=2\log2\). |
| Large-length extreme | \(r\uparrow4\), with (4.8), and \(|Q|\uparrow16\); neither boundary value occurs at finite length. |
| Strict signs | (4.3) proves \(\phi'>0\), (4.4) proves \(\pi/4-\phi>0\), and their explicit sum proves \(r'>0\). |
| Angle and topology | \(\theta=0\) gives \(Q=r^2>0\); \(\theta=\pi\) gives \(-r^2\); one full positive twist has winding one. |
| Target points | \(q=0\) is excluded, every \(0<|q|<16\) has (5.3), \(|q|=16\) is limiting, and \(q=17\) is excluded. |
| Annulus normalization | Strip height \(y/2\), width one, has deck multiplier \(e^{2\pi/y}\), hence length \(2\pi/y\). |
| Regularity of generalized claim | A merely continuous strictly monotone \(h\) supplies injectivity; holomorphicity assumed for contradiction supplies its analytic inverse. No derivative of \(h\) occurs. |

The following tempting replacements were explicitly rejected by their exact transformations.

1. **Using the reciprocal radius in the tangent tensor.** The pushforward in (5.1) multiplies tangent vectors by \(r\). The reciprocal occurs when expressing the dual coordinate \(dw\) in terms of \(dz\), as displayed after (5.2). It would yield a different tensor and violate the computed map and endpoints.

2. **Reading only the multiplier phase at the first cusp.** The equality \(i r^{-i\lambda}C_\lambda/\overline{C_\lambda}=-1\) by itself allows \(r\mapsto r e^{2\pi n/\lambda}\). Equation (1.7) and the lifted logarithm calculation remove this integer explicitly.

3. **Using a principal argument for the unreduced connection coefficient.** Its continuous phase is \(\lambda\log2+\phi(\lambda/2)\), which is unbounded. Replacing it by a principal argument changes it by \(2\pi n\) and changes the radius from (3.5) by \(e^{-4\pi n/\lambda}\). This is a genuine false branch control.

4. **Calling the reduced gamma quotient itself a winding counterexample.** That would be inaccurate. Equation (4.4) proves that the continuous phase of \(\Gamma(1+i\xi)/\Gamma(1/2+i\xi)\) always lies in \((0,\pi/4)\). Its principal argument therefore agrees with \(\phi\) after that range is established. The logarithm specification is an unambiguous definition and is necessary in the intermediate connection calculation; no disagreement of these two already-verified reduced phases is claimed.

5. **Inferring holomorphicity from the polar diffeomorphism.** The complete contradiction (7.1)–(7.9) uses the natural complex structure and the exact FN-to-period-coordinate relations; it applies despite the positive real Jacobian (5.5).

6. **Applying the result to constant or noninjective radial functions.** These lie outside the quantified statement. The proof uses strict monotonicity exactly to identify the inverse and the rotations (7.1); it makes no extrapolation to that larger class.

7. **Replacing normalized twist by a fixed arclength shift.** The actual lifted rotation is \(\tau\mapsto\tau+s\ell\), as (7.2) shows. This preserves \(d\ell\wedge d\tau\) and has time one equal to the specified Dehn twist. A shift \(\tau\mapsto\tau+s\) has a different time-one map and would not support the same centralizer argument.

No numerical output is used as a proof of a universal sign, branch selection, or nonholomorphicity claim.

## 10. Primary-background access record

### 10.1. Exact independent search queries

Only the following search-engine queries were issued before freezing this reconstruction:

1. `Wolpert symplectic geometry deformations hyperbolic surface Fenchel Nielsen coordinates symplectic form pdf`
2. `DLMF hypergeometric F a b a+b logarithmic continuation 15.8.10 gamma duplication digamma difference`

They were sent together to the routine search engine. No target title, target identifier, or target author formula was searched. The query result snippets were returned; substantive proof background was taken only from the primary material below. Direct URL openings followed those results. Searches were not used to obtain an existing proof of either target assertion.

### 10.2. NIST Digital Library of Mathematical Functions

The directly read homepage and section footers identify **version 1.2.8, released 2026-09-15**. URLs and actual passages read:

- `https://dlmf.nist.gov/` — version and release-date lines.
- `https://dlmf.nist.gov/15.1` — equations 15.1.1–15.1.2: ordinary Gauss function and \(\mathbf F=F/\Gamma(c)\). The latter normalization is used explicitly in (3.2).
- `https://dlmf.nist.gov/15.6` — equation 15.6.1 and its conditions \(\operatorname{Re}c>\operatorname{Re}b>0\), \(|\arg(1-z)|<\pi\). The displayed integral is for \(\mathbf F\), and multiplication by \(\Gamma(c)\) produces the ordinary Euler integral.
- `https://dlmf.nist.gov/15.10` — equation 15.10.1 and the regular-singularity/exponent paragraph; equations 15.10.2 were also returned and read. The substitution (2.3) was performed independently.
- `https://dlmf.nist.gov/15.8` — equation 15.8.10 with \(m=0\), its domain, and the ordinary/Olver distinction. Surrounding returned formulas 15.8.8–15.8.18 and annotations were visible; they were not used to infer a cap radius.
- `https://dlmf.nist.gov/5.5` — equation 5.5.5 and its condition, giving gamma duplication. Returned recurrence and reflection formulas were also visible; only duplication was needed here.
- `https://dlmf.nist.gov/5.9` — equation 5.9.12 with \(\operatorname{Re}z>0\), giving the digamma integral. The returned introductory gamma-integral material and the adjacent scaled-gamma formulas were visible but not used in this reconstruction.

The stable equation URLs are respectively `https://dlmf.nist.gov/15.1.E2`, `https://dlmf.nist.gov/15.6.E1`, `https://dlmf.nist.gov/15.10.E1`, `https://dlmf.nist.gov/15.8.E10`, `https://dlmf.nist.gov/5.5.E5`, and `https://dlmf.nist.gov/5.9.E12`.

### 10.3. Scott Wolpert, original length–twist source

Scott Wolpert, *On the symplectic geometry of deformations of a hyperbolic surface*, **Annals of Mathematics 117 (1983), 207–234**.

- Primary author-hosted PDF: `https://math.umd.edu/~swolpert/preprints/On_the_Symplectic.pdf`.
- Publisher bibliographic result returned by search: `https://annals.math.princeton.edu/1983/117-2/p01`.
- Download path outside the audit output: `/tmp/paper88_primary_sources/Wolpert_1983_On_the_Symplectic.pdf`.
- PDF SHA-256: `9eecdc08a3276a74977e99004157cc60586bf37450f3c3b8c2b65f97b6b3559c`.

The scanned PDF was rendered locally to read the actual pages; text extraction returned no text. Pages actually visually read were **207–209 and 212–218**. The used passages were: p. 207, WP Hermitian/Kähler and marking invariance; p. 208, the formula \(\omega(t_\alpha,\cdot)=-d\ell_\alpha\); p. 213, the \(2/\pi\) length differential; p. 215, unit-speed hyperbolic displacement and Definition 2.1; p. 216, Lemma 2.3 and its proof. The other rendered pages supplied surrounding definitions, which were read but not used for a target-specific conclusion. This background theorem was imported with its exact normalization; the nonholomorphicity argument itself was reconstructed in §§6–7.

### 10.4. Freeze protocol

At completion, the Markdown is closed, SHA-256 hashed, and paired with a UTC timestamp in `BLIND_ONE_CUT_REPROOF.json`. Only after that freeze is source comparison requested. No target-source reading is included in this file. Any later comparison or correction belongs in a separate record and must retain this frozen text and its hash.
