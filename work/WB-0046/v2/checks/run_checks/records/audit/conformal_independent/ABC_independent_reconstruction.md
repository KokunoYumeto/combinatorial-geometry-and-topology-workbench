# Independent reconstruction of the conformal-radius and graph claims

**Authoring/checking instance:** GPT-6 Astra Pro. A separate reasoning-effort setting is not exposed. No human check, proof assistant, or formal verification is represented here.

**Date:** 2 December 2026. **Task:** reconstruct Claims A–C from statements supplied by the parent agent, without reading the working manuscripts, their proofs, or previous audit files.

## 0. Independence, status, and exact limits

I did not read any working manuscript or other agent's proof. Early public web searches unexpectedly exposed indexed snippets of the manuscript at `hexagonmath.org/2612.00008v1`: its abstract and part of Proposition 5.1, including its use of Liu's weighted-extremum theorem and a double-cover treatment of the three-punctured sphere. I immediately disclosed that exposure to the parent, did not open the manuscript, and excluded that domain and the workbench repository from subsequent searches. Consequently, the weighted Jenkins–Strebel attribution/coverage check is **not a blind reproof**. The subsequent proofs below were reconstructed from the supplied statements and published sources. In particular the energy identity, area comparison, finite-face estimate, global properness argument, graph argument, and additional cap-germ argument were independently derived.

**Finding:** I found no counterexample to A–C under the natural meanings of full canonical cap, pointed conformal radius, and labelled graph. There is a detailed reconstruction of A and C, conditional on the standard analytic-family regularity of the cap coordinates associated to Mondello's analytic inverse grafting. The local energy computation below identifies exactly what this regularity must provide; it does not hide an unproved positivity assertion. Claim B follows from a classical Jenkins–Strebel existence theorem plus its trajectory-length extremality and normal-family compactness. Its zero-weight conclusion requires the compactness argument below; it does not follow merely by deleting zero summands.

The remaining presentation gate is to state/prove the analytic-family lemma explicitly: locally in the positive length stratum, the flat/hyperbolic metric and normalized embedded cap maps vary differentiably (indeed analytically), in the fixed complex surface, with the transmission regularity used in §3. Mondello's Theorem 5.4 gives an analytic inverse on finite strata, and his Remark 5.7/§5.5 supplies the relevant grafted-metric regularity framework. I regard the lemma as standard but have not written a Banach-space proof of the analytic dependence of the normalized Riemann maps here. Thus this document is a substantive reconstruction, not a claim that every analytic-regularity detail has been independently rebuilt from first principles.

## 1. Conventions

Let \(X\) be connected and compact, of genus \(g\), with distinct marked points \(P\), and let \(\kappa=2g-2+n>0\). Fix a nonempty active set \(I\). Set \(\ell_i=2\pi\sqrt{x_i}\), \(x_i>0\). The infinitely grafted metric has curvature \(-1\) on its core \(C_x\), curvature zero on its semi-infinite cylindrical caps, and a \(C^{1,1}\) conformal factor across each seam. Gauss–Bonnet gives

\[
\operatorname{area}(C_x)=2\pi\kappa.
\]

For a framed coordinate \(z\) centered at \(p_i\), the inverse cap map has form \(z=f_i(w)=r_iw+O(w^2)\), with \(r_i>0\), and \(F_i=\log r_i\). The phase can be normalized using the tangent frame; only the modulus is relevant to A–C.

Define \(H(a)\), \(a\ge0\), as the supremum of \(\sum_i a_i\log R_i\) over disjoint embedded pointed open disks avoiding all other marks. Zero weights contribute zero. Define

\[
K=\{y\in\mathbb R^I:a\cdot y<H(a)\text{ for every }a\in\mathbb R^I_{\ge0}\setminus\{0\}\}.
\]

## 2. Radius bounds and the elementary support geometry

### 2.1 Uniform coordinatewise radius bounds in every stable genus

For \(g=0\), choose a Möbius coordinate taking the chosen mark to zero and two other marks to \(1\) and \(\infty\). This is possible because stability gives \(n\ge3\). Every admissible disk is a schlicht planar domain containing zero and omitting one. Koebe's quarter theorem gives \(R\le4\) in this coordinate. A fixed frame only changes the bound by a fixed positive factor.

For \(g\ge1\), choose a holomorphic one-form \(\omega\) nonzero at the chosen mark. The canonical linear system is base-point-free (for genus one use the nonzero invariant form). If \(f:\mathbb D\to\Omega\subset X\), \(f(0)=p\), has framed derivative \(R\), write \(\omega=c\,dz+O(z)dz\) near \(p\), \(c\ne0\). The constant coefficient of \(f^*\omega\) is \(cR\), so the area mean inequality gives

\[
\pi |c|^2R^2\le\int_{\mathbb D}|f^*\omega|^2
=\int_\Omega|\omega|^2\le\int_X|\omega|^2.
\]

Hence there are finite numbers \(M_i\) with \(\log R_i\le M_i\) for every admissible disk at \(p_i\). No uniformization degenerations are involved: \(X,P\), and the frames are fixed.

### 2.2 Finiteness and continuity of \(H\), including zero weights

Choose one system of small disjoint pointed disks, with log-radius vector \(b\). Then

\[
a\cdot b\le H(a)\le a\cdot M\qquad(a\ge0).
\]

Thus \(H\) is finite and positively homogeneous. It is convex as a supremum of linear functions. Lower semicontinuity follows from that same representation.

For upper semicontinuity at a boundary point, shift all logs by \(M\): \(J(a)=H(a)-a\cdot M\le0\). If \(a^{(m)}\to a\ne0\), then for every \(\epsilon>0\) and sufficiently large \(m\), \(a_i^{(m)}\ge(1-\epsilon)a_i\) whenever \(a_i>0\). Because every shifted radius coordinate is nonpositive, including the coordinates with \(a_i=0\),

\[
J(a^{(m)})\le(1-\epsilon)J(a).
\]

First take the upper limit, then \(\epsilon\downarrow0\). At zero the two linear bounds suffice. Therefore \(H\) is continuous on the entire closed cone.

### 2.3 \(K\) is nonempty, open, convex, and downward closed

Convexity and downward closure follow directly from the inequalities and nonnegative normals. For nonemptiness, use \(y=b-\epsilon\mathbf1\); then

\[
H(a)-a\cdot y\ge\epsilon\sum_i a_i>0.
\]

An arbitrary intersection of strict half-spaces need not be open, so openness needs an argument. Normalize normals by \(\sum a_i=1\). For a point \(y\in K\), the continuous positive function \(H(a)-a\cdot y\) has a positive minimum on that compact simplex. The resulting uniform gap gives a neighborhood of \(y\) in \(K\).

### 2.4 Analytic closed disks lie strictly inside the support domain

A finite family of disjoint embedded closed analytic disks can be enlarged slightly, simultaneously, because each boundary has a holomorphic collar and the family is disjoint with positive separation. In their normalized disk coordinates this multiplies all radii by factors greater than one. Thus every such log-radius vector lies in \(K\). The canonical full caps have exactly these properties, so \(F(x)\in K\) for every positive \(x\).

This establishes image containment, without using any differentiability, convexity of the actual disk-radius region, or Strebel theorem.

## 3. Independent local energy computation

This section gives the decisive positivity and symmetry calculation. Its assumptions are only the differentiability/regularity of the canonical metric and cap coordinate families described in §0.

Fix \(x\), a variation \(x(t)=x+th\), and a base cap coordinate

\[
s=\sigma+i\theta=\log w_i,\qquad \sigma\le0,\quad\theta\in\mathbb R/(2\pi\mathbb Z).
\]

At \(t=0\), the cap metric is \(x_i|ds|^2\). Continue \(s\) a little into the core using its analytic seam. Write the varying metric as \(e^{2u_t}|ds|^2\), and put \(v_h=\dot u\). If \(w_{i,t}\) denotes the normalized cap coordinate for the varying cap, define

\[
\alpha_{i,h}=\left.\frac{d}{dt}\right|_0\log w_{i,t},
\qquad A_{i,h}=\Re\alpha_{i,h},
\qquad c_{i,h}=\frac{h_i}{2x_i}.
\]

The variation is taken at a fixed point of \(X\), using the base coordinate \(s\). The holomorphic quotient \(w_{i,t}/w_i\) extends nonvanishingly to the marked point. Consequently \(A_{i,h}\) is bounded harmonic on the half-cylinder and

\[
\lim_{\sigma\to-\infty}A_{i,h}=-\dot F_i(h),
\qquad
\frac1{2\pi}\int_0^{2\pi}A_{i,h}(0,\theta)\,d\theta=-\dot F_i(h).
\]

The varying flat metric is

\[
x_i(t)\left|\frac{d\log w_{i,t}}{ds}\right|^2|ds|^2,
\]

so on the cap

\[
v_h=c_{i,h}+\partial_\sigma A_{i,h}.
\tag{3.1}
\]

Let \(\Lambda=|D_\theta|\) be the Fourier multiplier \(|k|\) on the circle. Bounded harmonicity on \(\sigma\le0\) gives

\[
\partial_\sigma A_{i,h}|_{\sigma=0}=\Lambda A_{i,h}.
\tag{3.2}
\]

### 3.1 Transmission sign and coefficient

In the base coordinate, the exact hyperbolic collar metric is

\[
g=x_i\sec^2(\sqrt{x_i}\sigma)|ds|^2\quad(\sigma\ge0),
\]

whereas on the cap \(g=x_i|ds|^2\). Thus \(u\) and its first derivatives match, while

\[
u_{\sigma\sigma}^{\rm core}(0)-u_{\sigma\sigma}^{\rm cap}(0)=x_i.
\]

The moving seam is characterized by \(\Re\log w_{i,t}=0\), hence its first normal-coordinate displacement is \(\dot\sigma=-A_{i,h}\). Differentiating first-derivative matching at that moving seam gives

\[
\partial_\sigma v_h^{\rm core}-\partial_\sigma v_h^{\rm cap}=x_i A_{i,h}.
\]

Since \(\partial_\sigma v_h^{\rm cap}=\partial_\sigma^2A_{i,h}=-\partial_\theta^2A_{i,h}\), the complete boundary conditions are

\[
v_h|_{\partial_i C_x}=c_{i,h}+\Lambda A_{i,h},
\qquad
\partial_\sigma v_h^{\rm core}=(-\partial_\theta^2+x_i)A_{i,h}.
\tag{3.3}
\]

The sign in the second formula is essential: the core outward normal points toward decreasing \(\sigma\).

### 3.2 Green identity and symmetry

Differentiating \(\Delta u=e^{2u}\) on the core gives

\[
(\Delta_g-2)v_h=0.
\]

For two variations \(h,k\), Green's identity, including the core-outward-normal sign, gives

\[
\int_{C_x}(\langle\nabla v_h,\nabla v_k\rangle_g+2v_hv_k)\,dA_g
=-\sum_i\int_0^{2\pi}v_h\,\partial_\sigma v_k\,d\theta.
\]

Insert (3.3). The constant term is

\[
-c_{i,h}x_i\int A_{i,k}\,d\theta
=\pi h_i\dot F_i(k),
\]

while the remaining boundary term is symmetric because the Fourier multipliers commute. Therefore

\[
\boxed{\begin{aligned}
\pi h^TDF(x)k
={}&\int_{C_x}\bigl(\langle\nabla v_h,\nabla v_k\rangle_g+2v_hv_k\bigr)\,dA_g\\
&+\sum_i\int_0^{2\pi}A_{i,h}\,\Lambda(-\partial_\theta^2+x_i)A_{i,k}\,d\theta.
\end{aligned}}
\tag{3.4}
\]

Every term on the right is symmetric in \(h,k\). On a Fourier mode \(e^{ik\theta}\), the boundary operator has eigenvalue \(|k|(k^2+x_i)\ge0\). For \(h=k\), the core term is nonnegative and vanishes only if \(v_h\equiv0\). But the boundary mean of \(v_h\) is \(c_{i,h}\), so \(v_h\equiv0\) implies \(h_i=0\) for all \(i\). This proves strict positive definiteness.

### 3.3 Inactive cusp terms

At an inactive cusp choose a fixed local coordinate \(z\), and put \(L=-\log|z|\). A varying complete cusp metric is written using a holomorphic cusp coordinate \(q_t(z)=b_tz+O(z^2)\). Its infinitesimal conformal-factor variation satisfies

\[
v_h=O(L^{-1}),\qquad |z|\partial_{|z|}v_h=O(L^{-2}).
\]

Hence the truncated boundary pairing is \(O(L^{-3})\to0\), and both the Dirichlet term and the \(v_h^2\) core term are integrable. Thus the inactive cusps do not add an omitted boundary term to (3.4).

### 3.4 Consequences and what positivity does not by itself prove

The symmetric Jacobian makes \(\sum_iF_i\,dx_i\) closed. Since the positive orthant is convex, it has a global potential \(\Phi\), unique up to an additive constant. The potential is strictly convex. Integrating \((x-y)^TDF(y+t(x-y))(x-y)>0\) proves injectivity of \(F\).

Strict convexity and injectivity alone do **not** prove surjectivity onto the stated support domain. That is the separate global argument in §§4–6.

## 4. Independent renormalized-area estimate

### 4.1 Peripheral loop lower bound

The cylinder-to-seam collapse and the identity on the core form a length-nonincreasing retraction from the grafted punctured surface onto its hyperbolic core. Any loop freely homotopic to the \(i\)-th boundary retracts to that peripheral homotopy class. A hyperbolic geodesic boundary minimizes length in its class (equivalently, double the core and use geodesic minimality). Hence every such loop in the grafted metric has length at least \(\ell_i\).

### 4.2 Competitor disk area

Let \(f:\mathbb D\to\Omega_i\) be the normalized conformal map of an arbitrary competitor disk. Pull back the grafted length density to \(\rho(w)|dw|\). Each circle \(|w|=r\) has length at least \(\ell_i\). Cauchy–Schwarz gives

\[
\int_0^{2\pi}\rho(re^{i\theta})^2r^2\,d\theta\ge\frac{\ell_i^2}{2\pi}.
\]

Integrating \(dr/r\) shows that the area of its punctured annulus is at least \(\ell_i^2(2\pi)^{-1}\log(1/\epsilon)\). If a common fixed-coordinate cutoff is \(|z|=\delta\), then \(f(w)=R_iw+O(w^2)\) and the preimage cutoff lies between circles of radii \(\delta/R_i+O(\delta^2)\). Thus

\[
\operatorname{area}_g\bigl(\Omega_i\setminus\{|z|\le\delta\}\bigr)
\ge2\pi x_i\log(R_i/\delta)+o(1).
\tag{4.1}
\]

### 4.3 Total area and the exact constant

The truncated canonical flat cap has area

\[
2\pi x_i\log(r_i/\delta)+o(1).
\]

The whole truncated surface therefore has area

\[
2\pi\kappa+2\pi\sum_i x_i\log(r_i/\delta)+o(1).
\]

The competitor disks are disjoint, so summing (4.1), comparing with total area, and letting \(\delta\to0\) yields

\[
\sum_i x_i\log R_i-\sum_i x_iF_i(x)\le\kappa.
\]

Take the supremum over competitors. Strict positivity of the defect follows by slightly enlarging all the canonical closed analytic caps as in §2.4. Consequently

\[
\boxed{0<H(x)-x\cdot F(x)\le\kappa.}
\tag{4.2}
\]

This proof uses the hyperbolic core's area and peripheral length minimality. It does not import the Jenkins–Strebel boundary theorem or presume the desired convex radius domain.

After the weighted JS maximum in §7 is available, the upper inequality can in fact be made strict at every finite positive vector: if equality held for the extremal JS disks, all their circlewise Cauchy–Schwarz and minimum-length defects would vanish. The grafted metric would then be flat on each such disk. Their union has graph complement, so it meets and covers almost all of the open hyperbolic core, which has curvature \(-1\), a contradiction. This optional sharpening is not used in the global proof.

## 5. Boundary escape at small lengths

The inward geodesic half-collar of a boundary of length \(\ell\) has metric

\[
dr^2+\ell^2\cosh^2(r)\,d\theta^2,
\quad 0\le r<w(\ell),\quad\theta\in\mathbb R/\mathbb Z,
\]

where \(w(\ell)=\operatorname{arsinh}(1/\sinh(\ell/2))\). The usual collar lemma applies after doubling the core. For any width strictly smaller than \(w(\ell)\), the collar is embedded and avoids all other marks and boundary components. Its conformal modulus tends to

\[
m(\ell)=\frac1\ell\int_0^{w(\ell)}\operatorname{sech}r\,dr.
\]

The cap plus that collar is a larger pointed disk, with radius \(r_i e^{2\pi m(\ell_i)}\) in the limit of widths. The global radius bound therefore implies

\[
F_i(x)\le M_i-\frac{2\pi}{\ell_i}\int_0^{w(\ell_i)}\operatorname{sech}r\,dr.
\tag{5.1}
\]

The integral tends to \(\pi/2\) as \(\ell_i\downarrow0\). Hence \(F_i\to-\infty\) whenever \(x_i\to0\), **even if other lengths are unbounded**. Boundedness of the remaining parameters is not needed for this particular estimate.

## 6. Global image and analytic diffeomorphism

By §3, \(F\) is a local diffeomorphism and globally injective; by §2.4 its image lies in \(K\). To prove relative properness, suppose \(F(x^{(m)})\to y\in K\).

If \(T_m=\sum_i x_i^{(m)}\to\infty\), pass to a subsequence with \(a^{(m)}=x^{(m)}/T_m\to a\) on the closed simplex. Divide (4.2) by \(T_m\):

\[
0<H(a^{(m)})-a^{(m)}\cdot F(x^{(m)})\le\kappa/T_m.
\]

Continuity of \(H\) implies \(H(a)=a\cdot y\), contradicting \(y\in K\). Thus \(x^{(m)}\) is bounded. If any coordinate tends to zero, (5.1) contradicts the finite limit of the corresponding output coordinate. Therefore \(x^{(m)}\) has a subsequence converging in the positive orthant.

It follows that the image is closed relative to \(K\). It is nonempty and open there by local invertibility. Since \(K\) is convex and connected, the image is all of \(K\). The analytic inverse-function theorem gives the analytic inverse locally, and injectivity patches those local inverses globally.

Every \(y\in K\) is therefore realized by canonical full caps, which are disjoint closed analytic disks. Conversely §2.4 put every such analytic disk vector in \(K\). This proves the claimed exact analytic-disk interpretation. It does not assert that every disk system with the same radius vector is canonical.

## 7. The Jenkins–Strebel boundary and zero weights

### 7.1 Literature input with all stable types covered

When some active weights vanish, the supremum defining \(H\) still asks for disks at those active marks. This does not change its value from the positive-mark-only supremum: shrink each positive disk slightly in its normalized disk coordinate so that its closure is a compact analytic disk, then insert sufficiently small disjoint disks at the zero-weight marks. The weighted loss tends to zero as the shrink factors tend to one. The full positive JS disks themselves need not admit additional zero-weight disks in their complement; only the supremum values are being identified here.

Extend \(a\) by zero at every inactive mark. Arbarello and Cornalba (2010), Theorem 33, applies to a finite-type surface \(S=X\setminus\{p_j:a_j=0\}\), with the positive-weight marks retained as distinguished points in \(S\), under the sole stability condition \(\chi(X\setminus P)<0\). It gives the unique meromorphic Jenkins–Strebel differential whose positive-mark circumferences are \(2\pi\sqrt{a_i}\), with at most simple poles at the omitted marks, and whose characteristic disk complement is the critical graph. Thus it covers \((g,n)=(0,3)\) directly. No branched-cover patch is needed for existence.

Liu (2008), Lemma 1.7 and Lemma 1.2, identifies the weighted reduced-modulus extremum and its strict equality case: circumference squared times reduced modulus equals \(2\pi a_i\log R_i\) in these conventions. His standing condition \(3g+n-3>0\) should not be silently substituted for stability. An alternative all-type derivation uses the trajectory-length minimality proved geometrically in Arbarello–Cornalba, Lemma 26 (the same annular-cover argument works with double poles removed), followed by the renormalized-area argument of §4 with the JS flat metric and core area zero. That proof gives

\[
H(a)=\sum_{a_i>0}a_i\log R_i(a).
\tag{7.1}
\]

For strict equality, every Cauchy–Schwarz area defect must vanish, and every circle must have the minimum peripheral length. On a maximizing competitor disk the pulled-back metric is therefore \(a_i|dw/w|^2\). Its horizontal circles are JS trajectories, so the disk lies in the corresponding characteristic disk. Equality of the weighted log sum, with all retained weights positive, forces the full characteristic disk at every retained mark. This reconstructs the equality characterization rather than merely asserting that a maximum exists.

**Independence qualification:** The use of Liu and the issue of the exceptional three-marked sphere were exposed by the unsolicited manuscript search snippet. The all-stable Arbarello–Cornalba route and the area/equality reasoning above were found afterwards. This subsection must not be reported as a completely blind reconstruction.

### 7.2 Asymptotic optimality from the area defect

Let \(T_m\to\infty\), \(a^{(m)}=x^{(m)}/T_m\to a\), \(\sum_i a_i=1\), and \(J=\{i:a_i>0\}\). The normalized defect gives

\[
\sum_i a_i^{(m)}F_i(x^{(m)})=H(a^{(m)})+o(1).
\tag{7.2}
\]

All \(F_i\) are bounded above. Equation (7.2) implies a lower bound for each \(F_i\), \(i\in J\), because its coefficient stays positive. For zero-weight indices, use the upper bound rather than assuming their contributions vanish. Specifically,

\[
\sum_i a_i^{(m)}F_i
\le\sum_{i\in J}a_i^{(m)}F_i+\sum_{i\notin J}a_i^{(m)}M_i.
\]

Taking limits and using feasibility of the positive caps gives

\[
\sum_{i\in J}a_iF_i(x^{(m)})\longrightarrow H(a).
\tag{7.3}
\]

Thus the positive-weight disks are an extremizing sequence for the fixed weight vector \(a\). In particular one need not assume any rate of decay for the zero-weight radii in order to prove this step.

### 7.3 Normal families and kernel convergence

Normalize the disk maps at each retained mark. Their derivatives have positive lower and finite upper bounds. Normal-family compactness follows by uniformizing: in genus zero use the normalized schlicht family in a coordinate omitting another marked point; in genus one lift to the plane and use schlicht compactness; in genus at least two lift to the disk and use Schwarz–Pick compactness. A nondegenerate limit remains injective, avoids all other marked points, and disjointness of different images persists. The limits of the radii are the derivatives of the limiting maps, and their images are the pointed kernels.

By (7.3), every subsequential limit is a maximizing disk system. The strict equality characterization identifies it with the unique characteristic disks of \(q_a\). Therefore the whole positive-weight sequence converges in pointed kernel sense.

If a zero-weight cap had radius bounded away from zero on a subsequence, its normalized disk maps would also have a nondegenerate subsequential limit. That limit would be a nonempty open disk disjoint from all the positive-weight JS disks. Their complement is the critical graph and has empty interior, a contradiction. Hence every zero-weight cap radius tends to zero. This argument allows its unnormalized \(x_i^{(m)}\), or its length, to tend to infinity.

### 7.4 Recession slope

For \(a\ge0\), \(a\ne0\), apply the preceding asymptotic argument to \(x_0+ta\). It gives

\[
a\cdot F(x_0+ta)\to H(a).
\]

Since \(\nabla\Phi=F\), integration and the elementary Cesàro limit imply

\[
\lim_{t\to\infty}\frac{\Phi(x_0+ta)-\Phi(x_0)}t=H(a).
\]

There is also a convex-analytic proof once A is known: the upper bound follows from \(F\in K\); the tangent-plane inequality at an arbitrary point with gradient \(y\in K\) gives the lower bound \(a\cdot y\); and \(\sup_{y\in K}a\cdot y=H(a)\), because analytic inner approximations of arbitrary competitor disks recover the same supremum.

## 8. Stable graph assembly

If the global active set is empty, both radial spaces are zero-dimensional and the assertion is the identity of a point; the strict positive defect below is then omitted. Assume the global active set is nonempty for the rest of this section.

Let the active global variables be the edges and active external legs. At each vertex \(v\), \(B_v\) duplicates an edge variable into its incident half-edge slot and copies external variables into their slots. A loop edge has two distinct slots at its vertex. Each global variable occurs in at least one slot, so the combined map \(B=(B_v)_v\) is injective.

Define

\[
\Psi(x)=\sum_v\Phi_v(B_vx),\quad
G(x)=\nabla\Psi(x)=\sum_vB_v^TF_v(B_vx),
\quad H_\Gamma(a)=\sum_vH_v(B_va).
\]

Vertices with no active slots contribute zero and require a harmless zero-dimensional convention; one must not invoke A's nonempty-active-set statement on them literally.

The Hessian is

\[
D G(x)=\sum_vB_v^TDF_v(B_vx)B_v.
\]

For nonzero \(h\), some \(B_vh\ne0\); that vertex contributes a strictly positive quadratic form and all others contribute nonnegative forms. Thus the Hessian is symmetric positive definite, including at loop edges and multiple edges.

The support function \(H_\Gamma\) is finite and continuous on the closed cone. Its strict support region \(K_\Gamma\) is nonempty, open, convex, and downward closed by the same arguments as for \(K\). The image lies in it: for a nonzero normal \(a\), at least one \(B_va\ne0\), and the corresponding vertex support inequality is strict.

The graph defect is

\[
0<H_\Gamma(x)-x\cdot G(x)
=\sum_v\bigl[H_v(B_vx)-(B_vx)\cdot F_v(B_vx)\bigr]
\le\sum_{v\text{ with active slots}}\kappa_v.
\tag{8.1}
\]

For a connected stable graph, summing over all vertices gives the familiar \(2g_\Gamma-2+n\); the sharper restricted sum in (8.1) is enough.

The proof of properness repeats §6. Escape to infinity forces a support equality by (8.1). If a bounded parameter sequence has \(x_j\to0\), every incident cap radius tends to zero by the collar bound, and every other incident contribution is bounded above, so \(G_j\to-\infty\). Hence \(G\) is proper into \(K_\Gamma\), locally invertible, injective, and onto. Its inverse is real analytic.

### 8.1 Sewing coordinates

At an edge, an orientation-reversing circle isometry between equal-circumference boundaries has a free phase. In the two normalized unit cap coordinates it is expressed as \(w_hw_{h'}=e^{i\vartheta_e}\). The framed tangent tensor therefore has modulus \(r_hr_{h'}\), so

\[
\log|q_e|=F_h+F_{h'}=G_e.
\]

An external active leg has \(\log r_l=G_l\). All edge phases can be chosen independently. Thus the claimed image is precisely \(K_\Gamma\times(S^1)^E\) after taking radial logarithms.

### 8.2 Homotopy equivalence, and a useful negative control

The unrestricted nonzero tensor/radius fiber is \(\mathbb R^A\times(S^1)^E\) in logarithmic polar coordinates. Fix \(y_0\in K_\Gamma\). The map \((y,\theta)\mapsto(y_0,\theta)\) is a homotopy inverse to the inclusion; the required homotopies linearly contract the radial coordinates to \(y_0\), and convexity keeps the image-side contraction in \(K_\Gamma\).

This is a homotopy equivalence, **not** a deformation retraction of the full fiber onto the open proper image. A retract of a Hausdorff space is closed, so that stronger assertion would fail. In addition, the map to the unrestricted fiber is not proper: taking all global squared lengths to infinity on a positive ray gives finite positive limiting JS radii and tensor moduli, on the finite support boundary.

## 9. Negative controls and assumptions worth keeping separate

1. **Squared lengths are the natural variables.** In raw lengths, \(\partial F_i/\partial\ell_j=(\ell_j/2\pi^2)\partial F_i/\partial x_j\). Symmetry in \(x\) does not imply symmetry in unequal raw lengths.
2. **Support openness needs compact normalization.** Merely calling \(K\) an intersection of open half-spaces is insufficient.
3. **Positive Hessian is not global surjectivity.** The area defect and small-length escape are the independent global ingredients.
4. **No zero-weight contribution may be discarded before it is controlled.** Equation (7.3) uses uniform upper bounds and fixed positive coefficients; it does not assume \(a_i^{(m)}F_i^{(m)}\to0\) at zero-limit weights.
5. **Open extremal disks and closed analytic disks have different roles.** The support supremum may be attained by JS domains, but a closed analytic disk system can always be enlarged and therefore cannot attain any nonzero support functional.
6. **Stability is substantive.** On the sphere with only two marks, one can take arbitrarily large planar pointed disks omitting the other mark, so the relevant radius bound fails; the hyperbolic core also does not exist in the stated form.
7. **Connectedness of the graph is unnecessary for the map theorem.** Products of stable connected components work identically. Connectedness is needed only for a single global genus formula. Connectedness of each marked surface is used in the classical setup.
8. **Frames at inactive marks are unnecessary for A–C.** Only active radii and tensor legs need their numerical normalization. A change of active frame translates the output log domain and adds a linear term to the potential; Hessian positivity is unchanged.
9. **No trivalence or genericity is used.** The graph argument permits loops and multiple edges; the JS compactness argument does not require simple zeros or a fixed ribbon-graph cell.
10. **The bound \(\kappa\) has a checked normalization.** It is \(\operatorname{area}(C)/(2\pi)\), and the use of \(\ell_i=2\pi\sqrt{x_i}\) is exactly what produces it.

## 10. Primary references and exact checked roles

- Arbarello, E., & Cornalba, M. (2010). Jenkins–Strebel differentials. *Rendiconti Lincei—Matematica e Applicazioni, 21*(2), 115–157. https://doi.org/10.4171/RLM/564 . Author PDF: https://mate.unipv.it/cornalba/papers/RLM_10.pdf . Checked Theorem 33 (all stable types, positive distinguished marks and other punctures), Lemma 26 (trajectory length minimality), and the reduced-modulus conventions.
- Liu, J. (2008). Jenkins–Strebel differentials with poles. *Commentarii Mathematici Helvetici, 83*(1), 211–240. https://doi.org/10.4171/CMH/123 . Publisher PDF: https://ems.press/content/serial-article-files/43156 . Checked Lemma 1.2, Lemma 1.7, Theorem 3.4, and the standing complexity hypothesis on p. 212.
- Mondello, G. (2011). Riemann surfaces with boundary and natural triangulations of the Teichmüller space. *Journal of the European Mathematical Society, 13*(3), 635–684. https://doi.org/10.4171/JEMS/263 . Publisher PDF: https://ems.press/content/serial-article-files/31778 . Preprint: https://arxiv.org/abs/0804.0605 . Checked Theorems 5.2, 5.4, 5.12 and the analytic/metric regularity discussion in Remark 5.7 and §5.5. Theorem 5.12 is consistent with the squared-length weights after translating circumference normalization; it is not itself a proof of the full radius-domain statement.
- Fırat, A. H. (2023). Bootstrapping closed string field theory. *Journal of High Energy Physics, 2023*(5), Article 186. https://doi.org/10.1007/JHEP05(2023)186 . https://arxiv.org/abs/2302.12843 . Checked its Schwarzian/Fuchsian normalization and its radius/Liouville variational context; no all-genus positive-Hessian theorem was imported from it.

All detailed reasoning above is original audit derivation apart from the stated published inputs. The citations do not make those inputs, their applications, or this reconstruction formally verified.
