# Independent reproof of the two-cusp capping radius and four-puncture tensor

**Status:** independent statement-only reproof, 2 December 2026. Prepared by GPT-6 Astra Pro; a separate reasoning-setting value is not exposed. The worker received the proposed statements from the parent agent and did **not** open any supplied conformal manuscript or proof. Fırat's public primary sources and standard primary sources on Weil–Petersson geometry and special functions were permitted and consulted.

This note is separate from the frozen ring-paper preparation. Its location is temporary, within the worker's authorized output directory.

## 1. Normalizations and claims checked

Let \(P_\ell\) be the complete hyperbolic pair of pants with two cusps and one geodesic boundary of length \(\ell>0\). Attach a flat semi-infinite cylinder of circumference \(\ell\) to its boundary and fill the cylinder's puncture. Normalize the resulting three-marked sphere so that the added point is \(z=0\) and its two original cusps are \(z=1,\infty\). Choose the boundary-cylinder coordinate \(w\), \(|w|\leq1\), with \(w(0)=0\) and \(w'(0)>0\). Its mapping radius is

\[
r(\ell)=\frac{dz}{dw}(0)>0.
\]

Put

\[
\lambda=\frac{\ell}{2\pi},\qquad x=\frac{\lambda}{2}=\frac{\ell}{4\pi},
\]

and use the analytic logarithm of \(\Gamma\) on the right half-plane, real on the positive real axis, to define

\[
\phi(x)=\Im\{\log\Gamma(1+ix)-\log\Gamma(\tfrac12+ix)\}.
\]

In particular, \(\phi(0)=0\); no principal-value reduction modulo \(2\pi\) is made as \(x\) varies.

The checked formula is

\[
\boxed{r(\ell)=4\exp\!\left(\frac{\phi(x)-\pi/4}{x}\right).}
\tag{1}
\]

For two such components, use the tangent bases \(\partial_{z_+}\), \(\partial_{z_-}\) at their capped points. If the boundary identification has angular twist \(\theta\) in the convention \(w_+w_-=e^{i\theta}\), its first-order sewing tensor has coefficient

\[
\boxed{Q(\ell,\theta)=r(\ell)^2e^{i\theta}.}
\tag{2}
\]

The tensor interpretation in (2) matters: the equation specifies the product of the two first derivatives in the indicated tangent bases. It does not assert that the full nonlinear gluing maps satisfy \(z_+z_-=Q\).

I prove:

1. Formula (1), including its geometric branch, from the projective ODE.
2. Strict increase \(r:(0,\infty)\to(0,4)\), onto.
3. The sharper asymptotic
   \[
   r(\ell)=16\exp\!\left[
   -\frac{\pi^2}{\ell}
   -\frac{\zeta(3)}{8\pi^2}\ell^2
   +\frac{3\zeta(5)}{128\pi^4}\ell^4
   +O(\ell^6)\right].
   \tag{3}
   \]
4. The real-analytic diffeomorphism and Cartesian Jacobian
   \[
   Q:(0,\infty)\times S^1\xrightarrow{\sim}\{0<|q|<16\},
   \qquad
   \det D_{(\ell,\theta)}(\Re Q,\Im Q)=2r^3r'>0.
   \tag{4}
   \]
5. Nonholomorphicity on the natural complex quotient of \(\mathcal T_{0,4}\) by the cutting Dehn twist. This last result is proved independently using the Weil–Petersson symplectic form and the **Brock–Margalit** isometry theorem, which includes the four-punctured sphere.

## 2. Projective equation and hypergeometric solutions

The exponent differences are \(i\lambda,0,0\) at \(0,1,\infty\). A projective connection on the three-marked sphere with these three prescribed principal parts has no accessory parameter. Its coefficient in the equation \(y''+\tfrac12Ty=0\) is

\[
T(z)=\frac{1+\lambda^2}{2z^2}
     \frac{1}{2(z-1)^2}
     -\frac{1+\lambda^2}{2z(z-1)}.
\tag{5}
\]

Indeed, the first two double-pole coefficients prescribe the exponents at the finite points, and the coefficient at infinity is then \(1/2\), as required for a repeated exponent. This is the \((\lambda,0,0)\) specialization of Fırat (2021), equations (3.11)–(3.14a), pp. 14–15 of the arXiv PDF. The specialized equation itself is nonsingular as a function of the two zero boundary parameters; we do not use a singular formula for cusp-normalized bases.

Write

\[
a_\pm=\frac{1\pm i\lambda}{2},\qquad
F_\pm(z)={}_2F_1(a_\pm,a_\pm;2a_\pm;z).
\]

Substitution into (5) gives the two independent solutions

\[
y_\pm(z)=z^{(1\pm i\lambda)/2}(1-z)^{1/2}F_\pm(z).
\tag{6}
\]

The hypergeometric power series at zero has constant coefficient one. Thus

\[
y_-y_+'-y_+y_-'=i\lambda,
\tag{7}
\]

first by the leading terms and then everywhere on the chosen branch because the ODE has no \(y'\) term.

The developing ratio, with one real phase still to be fixed, is

\[
A(z)=e^{iv}\frac{y_+(z)}{y_-(z)}
=e^{iv}z^{i\lambda}\frac{F_+(z)}{F_-(z)}.
\tag{8}
\]

Its monodromy at zero is \(A\mapsto e^{-2\pi\lambda}A\), a hyperbolic isometry whose translation length is \(2\pi\lambda=\ell\). Its invariant geodesic in the lower half-plane is the negative imaginary axis.

### 2.1 The connection coefficient fixes the phase

The zero-balanced hypergeometric connection expansion is

\[
F_+(z)
=C_\lambda\{-\log(1-z)+D_\lambda\}
O((1-z)\log(1-z)),
\tag{9}
\]

where

\[
C_\lambda=\frac{\Gamma(1+i\lambda)}
                 {\Gamma((1+i\lambda)/2)^2},
\qquad
D_\lambda=2\psi(1)-2\psi((1+i\lambda)/2).
\tag{10}
\]

The corresponding minus expansion is the conjugate on \(0<z<1\). Equation (9) is the \(m=0\), \(a=b\) case of the limiting connection formula in NIST DLMF 15.8.10; it is also obtainable by taking \(c\to a+b\) in the usual two-term connection formula, cancelling the two simple poles and differentiating the gamma factors.

Choose the continuous argument of \(C_\lambda\), starting with \(\arg C_0=0\), and set

\[
v=-2\arg C_\lambda.
\tag{11}
\]

Then \(A(z)\to1\) at the cusp \(z=1\) along the real interval. This is a real projective normalization, not an arbitrary multiplication of a real-monodromy developing map by a nonreal constant.

For an explicit verification of real monodromy, set

\[
b=\Im D_\lambda=-\pi\tanh(\pi\lambda/2),
\qquad c=\frac{\pi}{b}=-\coth(\pi\lambda/2).
\]

The value of \(b\) follows directly from the digamma reflection formula. In the basis \(e^{iv/2}y_+,e^{-iv/2}y_-\), the logarithmic continuation of (9) around \(1\) gives the real parabolic matrix

\[
M_1=
\begin{pmatrix}
-1+c&-c\\
c&-1-c
\end{pmatrix}.
\tag{12}
\]

It has determinant one, trace \(-2\), and fixed point \(A=1\). At zero the matrix is

\[
M_0=
\begin{pmatrix}
-e^{-\pi\lambda}&0\\
0&-e^{\pi\lambda}
\end{pmatrix}.
\tag{13}
\]

Direct multiplication gives \(\operatorname{tr}(M_0M_1)=-2\); hence the third peripheral monodromy is also parabolic. These matrices verify the required two-parabolic, one-hyperbolic real character directly.

For completeness, this is the pants component of the real character variety: after conjugating the two distinct parabolic fixed points to \(0,\infty\), the generators can be written as

\[
\begin{pmatrix}1&u\\0&1\end{pmatrix},
\qquad
\begin{pmatrix}1&0\\-v_0&1\end{pmatrix},
\qquad
u,v_0>0,\quad uv_0=4\cosh^2(\ell/4)>4.
\]

The vertical sides \(\Re\zeta=\pm u/2\) and the two isometric semicircles of radius \(1/v_0\), centered at \(\pm1/v_0\), have disjoint interiors in the required configuration because \(uv_0>4\). The corresponding side pairings give a sphere with two cusps and one funnel. Its convex core is the pants with boundary length \(\ell\). This is also the elementary hyperbolic pants uniformization used in Fırat's construction. The choice of lower versus upper half-plane changes orientation, not the radius.

### 2.2 Resolve the geometric branch without a numerical integer choice

For real \(0<z<1\), the two solutions in (6) are conjugates. Neither is zero there, since otherwise both would vanish, contradicting (7). Thus the continuous argument

\[
t(z)=\arg A(z)
=v+\lambda\log z+2\arg F_+(z)
\]

is well defined. Equation (7) gives the exact derivative

\[
t'(z)=\frac{\lambda}{z(1-z)|F_+(z)|^2}>0.
\tag{14}
\]

At zero \(t(z)\to-\infty\). At one, (9)–(11) give \(t(z)\to0\). These are equalities for the continuous branch: continuity in \(\lambda\), beginning at \(\lambda=0\), fixes any possible integral multiple of \(2\pi\). Alternatively, the explicit logarithmic term in (9), with \(b<0\), identifies the terminal approach to the positive real developing axis from the lower half-plane.

The physical cusp component adjacent to \(z=1\) therefore has

\[
-\pi<t(z)<0.
\]

Its boundary holonomy is the scaling in (13). The unique axis of that hyperbolic transformation in this developing half-plane is \(t=-\pi/2\). This fixes the desired boundary geodesic, and excludes the other formal geodesic levels obtained by continuing the singular metric across its real developing locus.

Define the scaled ratio

\[
\rho(z)=A(z)^{1/(i\lambda)}
=e^{v/\lambda}z
\left(\frac{F_+(z)}{F_-(z)}\right)^{1/(i\lambda)},
\tag{15}
\]

with its holomorphic branch at zero. The expression in parentheses equals one at zero. Consequently

\[
\rho'(0)=e^{v/\lambda}>0.
\]

The pullback of the hyperbolic metric is

\[
\frac{|dA|^2}{(\Im A)^2}
=\frac{\lambda^2|d\rho|^2}
       {|\rho|^2\sin^2(\lambda\log|\rho|)}.
\tag{16}
\]

The boundary axis \(t=-\pi/2\) is precisely

\[
|\rho|=N,\qquad N=e^{-\pi/(2\lambda)}.
\tag{17}
\]

Its length in (16) is \(2\pi\lambda=\ell\). Filling it with the flat cylinder uses

\[
w=\rho/N.
\]

On \(|w|=1\) the cylinder metric is \(\lambda^2|dw|^2/|w|^2\), so its angle is exactly the normalized boundary-arclength angle. This is the coordinate normalization in Fırat (2021), equations (3.31)–(3.34), pp. 24–25. The mixed-cusp derivation above proves the choice \(N=e^{-\pi/(2\lambda)}\) without borrowing the numerical branch prescription for general three-boundary pants.

It follows that

\[
r(\ell)=\frac1{w'(0)}
=\exp\left(-\frac{\pi/2+v}{\lambda}\right).
\tag{18}
\]

Finally the duplication formula, NIST DLMF 5.5.5, gives

\[
C_\lambda
=\frac{2^{i\lambda}}{\sqrt\pi}
\frac{\Gamma(1+i\lambda/2)}
     {\Gamma(1/2+i\lambda/2)}.
\]

Thus, on the continuous branch,

\[
\arg C_\lambda=\lambda\log2+\phi(\lambda/2),
\qquad
v=-\lambda\log4-2\phi(\lambda/2).
\]

Substitution in (18), followed by \(x=\lambda/2\), proves (1).

## 3. Strict monotonicity of the gamma phase

The digamma integral, NIST DLMF 5.9.16, yields for \(x\geq0\)

\[
\begin{aligned}
\phi'(x)
&=\Re\{\psi(1+ix)-\psi(\tfrac12+ix)\}\\
&=\int_0^\infty \frac{\cos(xt)}{e^{t/2}+1}\,dt.
\end{aligned}
\tag{19}
\]

It is not sufficient merely to notice that the integrand's denominator is positive: the cosine changes sign. The following integration argument supplies the missing positivity.

Put \(f(t)=(e^{t/2}+1)^{-1}\). Then \(f,f'\) tend to zero at infinity, \(f'(0)=-1/8\), and

\[
f''(t)=\frac{e^{t/2}(e^{t/2}-1)}
             {4(e^{t/2}+1)^3}>0\quad(t>0).
\]

Twice integrating (19) by parts gives, for \(x>0\),

\[
\boxed{\phi'(x)=\frac1{x^2}
\int_0^\infty f''(t)(1-\cos(xt))\,dt>0.}
\tag{20}
\]

All boundary terms and integrals are legitimate because of exponential decay and smoothness at zero. Strictness follows because \(f''>0\) on \((0,\infty)\), while \(1-\cos(xt)\) vanishes only at a discrete set when \(x>0\).

To find the upper limit while retaining control of the argument branch, integrate (19) from zero to \(x\):

\[
\phi(x)=\int_0^\infty f(t)\frac{\sin(xt)}t\,dt.
\tag{21}
\]

This integral is absolutely integrable for each fixed \(x\), and the passage from (19) is justified by Fubini over a bounded \(x\)-interval. The function

\[
\frac{f(t)-\tfrac12e^{-t}}t
\]

belongs to \(L^1(0,\infty)\). The Riemann–Lebesgue lemma and
\(\int_0^\infty e^{-t}\sin(xt)/t\,dt=\arctan x\) now imply

\[
\lim_{x\to\infty}\phi(x)=\frac12\cdot\frac\pi2=\frac\pi4.
\tag{22}
\]

Together with \(\phi(0)=0\) and (20), this proves

\[
0<\phi(x)<\pi/4,\qquad \phi'(x)>0 \quad (x>0).
\tag{23}
\]

## 4. Radius, endpoints, asymptotics, and the tensor

Differentiating (1) with respect to \(x\) gives

\[
\frac{d}{dx}\log r
=\frac{x\phi'(x)+\pi/4-\phi(x)}{x^2}>0.
\tag{24}
\]

Hence \(r'(\ell)>0\), since \(dx/d\ell=1/(4\pi)>0\).

The gamma function has no zero or pole on the two vertical rays in question, so the chosen logarithms and \(\phi\) are real analytic. Thus \(r\) is real analytic. Equation (22) and boundedness of \(\phi\) give \(r(\ell)\to4\) as \(\ell\to\infty\), from below.

At zero, Taylor expansion of the analytic logarithms gives

\[
\phi(x)=2\log2\,x-2\zeta(3)x^3+6\zeta(5)x^5+O(x^7).
\tag{25}
\]

For example, the linear coefficient is \(\psi(1)-\psi(1/2)=2\log2\), and the higher coefficients follow from

\[
\psi^{(m)}(1)=(-1)^{m+1}m!\zeta(m+1),\qquad
\psi^{(m)}(1/2)=(-1)^{m+1}m!(2^{m+1}-1)\zeta(m+1),
\]

for \(m\geq1\), NIST DLMF 5.15.2–5.15.3. Substitution of (25) into (1) proves (3). In particular,

\[
r(\ell)=16\exp(-\pi^2/\ell+O(\ell^2))\longrightarrow0.
\]

Because \(r\) is strictly increasing with these endpoints, \(r^2\) is a real-analytic diffeomorphism \((0,\infty)\to(0,16)\); the inverse is real analytic by its nonzero derivative. Polar coordinates therefore prove the global diffeomorphism in (4). Direct differentiation gives

\[
D Q=
\begin{pmatrix}
2rr'\cos\theta&-r^2\sin\theta\\
2rr'\sin\theta&r^2\cos\theta
\end{pmatrix},
\]

whose determinant is \(2r^3r'\).

To verify (2), write \(z_\pm=r w_\pm+O(w_\pm^2)\). The tangent tensor induced by the angular sewing convention \(w_+w_-=e^{i\theta}\) has coefficient
\((dz_+/dw_+)(0)(dz_-/dw_-)(0)e^{i\theta}\), namely \(r^2e^{i\theta}\). Changes of the tangent bases produce exactly the ordinary tensor transformation law.

## 5. Independent proof that the tensor coordinate is not holomorphic

This argument proves a stronger obstruction independent of the particular gamma formula.

### Proposition

Let \(\alpha\) be an essential separating curve on the four-punctured sphere. In Fenchel–Nielsen coordinates \((\ell,\tau)\) on \(\mathcal T_{0,4}\), take the twist in length units, so a cutting Dehn twist acts by

\[
D_\alpha(\ell,\tau)=(\ell,\tau+\ell).
\]

Set \(\theta=2\pi\tau/\ell\bmod2\pi\). No real-analytic diffeomorphism of the form

\[
H(\ell,\theta)=h(\ell)e^{i\theta}
\]

from \(\mathcal T_{0,4}/\langle D_\alpha\rangle\) to a round annulus or punctured round disk can be holomorphic. Here \(h>0\) is any real-analytic function making \(H\) a diffeomorphism.

### Proof

Suppose \(H\) were holomorphic. Its real derivative is invertible, so it is biholomorphic. Conjugating rotations of the round target by \(H\) shows that the normalized twist-angle translations

\[
(\ell,\theta)\longmapsto(\ell,\theta+s)
\]

are holomorphic on the quotient for every \(s\in\mathbb R\). Lift this flow to Teichmüller space, choosing the lift equal to the identity at \(s=0\). In length-twist coordinates it is

\[
F_s(\ell,\tau)
=\left(\ell,\tau+\frac{s\ell}{2\pi}\right).
\tag{26}
\]

The lift is holomorphic because the covering projection is locally biholomorphic.

Wolpert's Fenchel–Nielsen formula is

\[
\omega_{\mathrm{WP}}=c\,d\ell\wedge d\tau,
\tag{27}
\]

where the nonzero constant \(c\) depends only on the convention for the WP form and twist parameter. Its value has no bearing on the argument. Equation (26) gives

\[
F_s^*\omega_{\mathrm{WP}}
=c\,d\ell\wedge\left(d\tau+\frac{s}{2\pi}d\ell\right)
=\omega_{\mathrm{WP}}.
\tag{28}
\]

The WP metric is Kähler. A holomorphic transformation preserving its Kähler form preserves the metric \(g_{\mathrm{WP}}(\cdot,\cdot)=\omega_{\mathrm{WP}}(\cdot,J\cdot)\), with the corresponding sign convention. Thus every \(F_s\) would be a global WP isometry.

By Brock and Margalit (2007), Main Theorem (arXiv version, p. 2), every WP isometry of \(\mathcal T_{0,4}\) is induced by an extended mapping class. Their theorem explicitly includes \(S_{0,4}\), with ineffective kernel \(\mathbb Z_2\oplus\mathbb Z_2\). The isometry group is therefore countable.

But the maps \(F_s\) in (26) are pairwise distinct for all real \(s\): at any point with \(\ell>0\), their \(\tau\)-coordinates are distinct. This gives an uncountable family of WP isometries, a contradiction. \(\square\)

Taking \(h=r^2\) proves the requested nonholomorphicity of \(Q\).

**Why the precise citations matter.** Masur–Wolf's original isometry theorem excluded the four-punctured sphere. Citing that theorem alone would leave a genuine gap here. Brock–Margalit supplies exactly the missing low-complexity case. Also, arbitrary holomorphic automorphisms of a one-dimensional Teichmüller space need not preserve its WP metric; equation (28), not holomorphicity alone, is what justifies the isometry step.

**Exact Wolpert locator.** The duality identity \(\omega_{\mathrm{WP}}(t_\alpha,\cdot)=-d\ell_\alpha\) is explicitly stated on p. 208 of Wolpert (1983), with its derivation assigned to §§3–4. In complex dimension one that identity immediately gives (27) in length-twist coordinates. The Kähler property is stated on p. 207. Both pages were inspected in the author's scanned primary PDF using OCR.

## 6. Source audit and scope

- **Fırat (2021):** projective ODE and hypergeometric basis, equations (3.11)–(3.14a), pp. 14–15; real-monodromy phase, equations (3.18)–(3.22), pp. 16–17; scaled ratio and metric, equations (3.23)–(3.25), pp. 17–19; cylinder coordinates and mapping radius, equations (3.31)–(3.34), pp. 24–25. The source's general three-positive-boundary branch discussion uses a numerical integer prescription. The two-cusp branch in §2.2 above is independently resolved.
- **Convention warning:** the downloaded Fırat source defines the abbreviated gamma quotient oppositely in the introduction and near equation (3.22). This derivation uses the explicit coefficient \(C_\lambda\), avoiding that abbreviated notation and its inconsistency.
- **Brock–Margalit:** the primary author PDF and arXiv PDF were inspected. Both state the needed Main Theorem on p. 2. The AMS publisher PDF was discoverable but returned HTTP 403 to local retrieval; no claim of reading that publisher PDF is made.
- **Wolpert:** the author's copy of the 1983 paper was retrieved. The classical WP Kähler and Fenchel–Nielsen symplectic statements are used as established input, not claimed as new proofs.
- **NIST DLMF:** the cited equations were checked on the primary NIST site. The positivity proof (20), the branch-controlled limit (21)–(22), and the specialization of the connection coefficient are this worker's derivations.
- No assertion of novelty is made for these reproofs. No third-party source files or text copies are included in this output note.

## 7. Numerical consistency evidence

The accompanying BLIND_CAPPING_CHECKS.py ran successfully with Python 3.12.16 and mpmath 1.3.0 at 85 decimal digits. The result is BLIND_CAPPING_CHECKS.json.

There are 122 numerical comparisons across \(\lambda=0.02,0.1,0.5,1,3,7,20\), plus two negative controls. They independently compare the hypergeometric functions with the projective ODE; verify the real parabolic matrices and third peripheral trace; compare the connection coefficient with the duplicated gamma quotient; verify the Wronskian formula for the argument derivative; compare the positive integral with the digamma derivative; and inspect the first omitted small-length term. The ODE relative residuals were below \(1.9\times10^{-86}\), and the independent integral comparison differed by less than \(2.4\times10^{-52}\) over the sampled parameters.

The negative controls deliberately replace the continuous argument of \(C_\lambda\) by its principal argument, and replace \(x=\ell/(4\pi)\) by \(x=\ell/(2\pi)\). Both were detected: at the selected parameters they change \(\log r\) by approximately \(1.7952\) and \(0.4254\), respectively.

These are floating-point consistency checks, not interval certificates or substitutes for the all-parameter arguments above.

## References

Brock, J., & Margalit, D. (2007). Weil–Petersson isometries via the pants complex. *Proceedings of the American Mathematical Society, 135*(3), 795–803. https://doi.org/10.1090/S0002-9939-06-08577-7. Primary preprint: https://arxiv.org/abs/math/0412499; primary author PDF: https://jeffbrock.netwp.pdf.

Fırat, A. H. (2021). Hyperbolic three-string vertex. *Journal of High Energy Physics, 2021*(8), Article 35. https://doi.org/10.1007/JHEP08(2021)035. Primary preprint: https://arxiv.org/abs/2102.03936.

National Institute of Standards and Technology. (n.d.). *Digital Library of Mathematical Functions*, §§5.5, 5.9, 5.15, 15.8. Retrieved December 2, 2026, from https://dlmf.nist.gov/. Exact equation locators: https://dlmf.nist.gov/5.5.E5; https://dlmf.nist.gov/5.9.E16; https://dlmf.nist.gov/5.15.E2; https://dlmf.nist.gov/5.15.E3; https://dlmf.nist.gov/15.8.E10.

Wolpert, S. (1983). On the symplectic geometry of deformations of a hyperbolic surface. *Annals of Mathematics, 117*(2), 207–234. https://doi.org/10.2307/2007075. Primary author PDF: https://math.umd.edu/~swolpert/preprints/On_the_Symplectic.pdf.
