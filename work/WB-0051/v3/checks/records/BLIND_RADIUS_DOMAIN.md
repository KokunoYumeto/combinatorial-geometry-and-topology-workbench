# Blind Theorem A derivation — completed independent record

**Final blind status, 7 December 2026:** the complete derivation below proves every assertion of Theorem A from the stated infinite-grafting input and the classical analytic-dependence and collar facts identified below. No target manuscript proof/source or prior review has been opened. The initial checkpoint is preserved first, followed by the complete proof, the precise source-access record, and the adverse checks. The completed proof supersedes the pending items and the preliminary collar constant in the checkpoint.

Reviewer: GPT-6 Astra Pro, /root/trace_foundations_reproof, separate same-model instance; exact effort setting not exposed. Only STATEMENT_ONLY_PACKET.md has been read from paper 2. No manuscript proof or prior review has been opened. Original source identity supplied by the packet: SHA-256 3f725add21a45660a10fe645033b0147f7500296a41f3607ed8bef52fef7078a.

This checkpoint is being written before the requested 00:47:10 UTC snapshot on 7 December 2026. The derivation below is independent and still requires the source/regularity checks identified at the end. It is not yet a completed blind-proof verdict.

## What has been derived

### 1. Uniform upper bounds for individual radii

For genus at least two, a hyperbolic metric on the compact surface and Schwarz–Pick bound the derivative of every disk map at a fixed center. For genus one, lift the embedded disk map to the plane covering a flat torus: its area is at most the torus area, while the mean-value inequality bounds the square of its derivative at zero by that area divided by pi. For genus zero, stability supplies two other marked points. Put one at infinity; the other is omitted by the univalent disk map into the plane, so the Koebe quarter estimate bounds its derivative. Fixed tangent frames merely multiply these finite bounds by fixed positive numbers.

Thus there are finite constants U_i bounding every log radius from above. A fixed collection of small disjoint coordinate disks gives simultaneous finite lower comparison values L_i. Consequently
\[
a\cdot L\leq H(a)\leq a\cdot U\qquad(a\geq0).
\]

### 2. Continuity of H, including zero weights

Let S be the set of attainable open-disk log-radius vectors and define
\[
h(a)=a\cdot U-H(a)=\inf_{s\in S}a\cdot(U-s).
\]
All coordinates of U−s are nonnegative. The infimum of continuous linear functions is upper semicontinuous. If a_m tends to a and J is the positive support of a, put c_m=min_{j in J}(a_m)_j/a_j. Then c_m tends to 1 and a_m·(U−s) is at least c_m a·(U−s). Hence h(a_m) is at least c_m h(a), proving lower semicontinuity at every nonzero boundary weight. At zero, the displayed linear bounds suffice. This proves the claimed finite continuous support function.

### 3. Elementary properties of K

Restrict the support inequalities to the compact simplex sum a_i=1. Continuity of H makes their minimum slack positive at every y satisfying them, proving openness. Convexity and coordinatewise downward closure follow directly. The point L−(1,...,1) lies in K. The coordinate inequalities y_i<H(e_i) give finite upper bounds.

Every disjoint closed analytic disk system has its log-radius vector in K: each conformal disk map extends univalently slightly beyond the closed unit disk, and compactness/disjointness permit simultaneous small enlargements avoiding all marks. Each radius strictly increases, giving every nonzero nonnegative support inequality.

### 4. The defect estimate from area and peripheral length

The grafted metric has curvature −1 on the core and zero on each full cylinder, and core area 2 pi kappa by Gauss–Bonnet. Every loop in the peripheral class of boundary i has length at least ell_i=2 pi sqrt(x_i). A complete nonpositively curved universal-cover argument is intended to justify this last assertion precisely.

For any competing pointed disk Omega_i, pull the grafted metric back to its unit disk. Cauchy–Schwarz on every concentric circle gives annular area at least 2 pi x_i times its logarithmic radial width. Removing tiny coordinate circles at the marked points and summing over disjoint disks therefore gives
\[
\sum_i x_i\log R(\Omega_i)\leq
\kappa+\sum_i x_i\log r_i(x).
\]
Indeed, the renormalized cylinder area is 2 pi x_i log r_i and the divergent term is −2 pi x_i log epsilon, for the same fixed coordinate cutoff on both sides. Taking the supremum yields the upper defect bound. Simultaneous enlargement of the canonical closed analytic caps yields F(x) in K and strictly positive defect.

### 5. Independent seam variation and the positive energy

Fix x, set lambda_i=sqrt(x_i), and use the canonical cap coordinate w_i. Put t=log|w_i| and theta=arg w_i. The seam is t=0. In this conformal cylinder coordinate the base metric is
\[
\lambda_i^2(dt^2+d\theta^2)\quad(t<0),\qquad
\lambda_i^2\sec^2(\lambda_i t)(dt^2+d\theta^2)\quad(t>0)
\]
near the geodesic seam. Let a length variation have v=dx. Write U for the variation of the logarithm of metric density on the fixed conformal surface. The linearized core equation is Delta U=2 rho^2 U.

Write the varying normalized cap coordinate as w_s=w+s h(w)+o(s), with h(0)=0, and k=h/w. Its derivative at zero gives Re k(0)=−dF_i(v). The real normal seam displacement in the t coordinate is f_i=−Re k on the circle, so its mean is dF_i(v).

Let N=|D_theta|, the disk Dirichlet-to-Neumann operator. On the flat side,
\[
U_b=\frac{v_i}{2x_i}-Nf_i,\qquad
\partial_t U_{\rm cap}=-N^2 f_i.
\]
The base logarithmic density is C1 across the seam, but its second normal derivative jumps by x_i. Differentiating first-normal-derivative matching at the moving seam gives
\[
\partial_tU_{\rm core}-\partial_tU_{\rm cap}=-x_i f_i.
\]
The core outward normal points toward negative t. Thus, in the conformal-coordinate Green boundary expression,
\[
\partial_\nu U_{\rm core}=(N^2+x_i)f_i.
\]

Green's formula consequently gives
\[
\pi\,v\cdot DF(x)v
=\int_{\rm core}(|\nabla U|^2+2\rho^2U^2)
+\sum_i\int_{S^1}(Nf_i)(N^2+x_i)f_i\,d\theta.
\]
The second term is
\[
\sum_i\bigl(\|N^{3/2}f_i\|_2^2+x_i\|N^{1/2}f_i\|_2^2\bigr).
\]
Polarization gives the same symmetric bilinear expression for pi v·DF(x)w, and hence symmetry. Zero energy forces U=0, Nf_i=0, and then the boundary value equation gives v_i=0. The quadratic form is therefore positive definite.

This is a substantial seam term, not merely a core integral. The parent was notified of the exact term before any manuscript-proof access. The argument still needs a precise check of the differentiability of the varying cap maps and the cusp boundary terms.

### 6. Properness and global image once the variation is justified

The positive definite symmetric Jacobian gives a strictly convex potential on the positive orthant, and integration on a line segment gives strict monotonicity and injectivity of F.

A standard embedded hyperbolic collar of a boundary of length ell_i has inward width w_i satisfying sinh(w_i)sinh(ell_i/2)=1. Adjoining this collar to its cap gives a larger pointed disk whose radius is
\[
r_i(x)\exp\left(\int_0^{w_i}
\frac{ds}{\lambda_i\cosh s}\right).
\]
The upper individual-radius bound then implies F_i(x) tends to negative infinity whenever x_i tends to zero, uniformly in the other lengths. A slightly smaller collar can be used to avoid endpoint conventions.

Suppose F(x_m) tends to a point y in K. If sum x_m tends to infinity, normalize a_m=x_m/(sum x_m), pass to a simplex subsequence, and divide the defect estimate by sum x_m. Continuity of H gives H(a)=a·y for a nonzero a, contradicting y in K. Thus x_m stays bounded. The collar estimate excludes any zero coordinate in a limiting x. Therefore F is proper into K.

A local diffeomorphism has open image; properness gives closed image in the connected K. Hence the image is all of K, and injectivity gives the global diffeomorphism. Its canonical closed analytic cap systems then prove the converse disk-realization assertion.

## Source and regularity checks remaining at this checkpoint

1. Read Mondello's actual Theorem 5.4 and surrounding analytic-variation hypotheses, including zero-length cuspidal ends.
2. Verify that the normalized cap coordinates admit the differentiable analytic-collar variation used above on the fixed X.
3. Give the complete CAT(0)/peripheral-axis justification of the length lower bound and the cutoff-area estimate for arbitrary competing disks.
4. Verify cusp decay so the Green boundary terms vanish at inactive cusps.
5. Check every collar constant and finish the closed-disk realization argument with actual domain regularity.

Primary source identified by search: Gabriele Mondello, “Riemann surfaces with boundary and natural triangulations of the Teichmüller space,” JEMS 13 (2011), 635–684, DOI 10.4171/JEMS/263, arXiv:0804.0605. The publisher PDF and arXiv source have not yet been read at this checkpoint.

Provenance note: the initial unfiltered web search for Mondello returned unsolicited abstract/statement snippets for this paper and another surgery paper. Neither was opened, and no proof text was read or used. Subsequent source work is restricted to the identified primary Mondello source. The derivation above was made from the packet and the geometric definitions, not a manuscript proof.

---

## Completed independent derivation

The statement packet was freshly reread and hashed at 00:55:26 UTC. Its SHA-256 is `784723d096e1e57b21eb3269228a24ef4668d981cd8833160ff41a6834240440`. The target-source hash above is the parent's supplied identity, not a claim that this blind reviewer opened or hashed the target TeX. The supplied theorem is proved here with its actual active set and inactive cusps; no enlarged or altered domain is substituted.

### A. Geometric input and the regularity actually needed

Fix a positive active length vector. The finite topological stratum in Mondello's Theorem 5.4 permits zero boundary lengths precisely at the inactive ends. The inverse of the pair consisting of the grafting conformal structure and the length data is real analytic on this stratum. Prescribing the marked conformal surface and varying the positive lengths therefore gives a real-analytic family of marked hyperbolic cores. The passage from positive lengths to the variables (x_i=(\ell_i/(2\pi))^2) is a real-analytic coordinate change with real-analytic inverse on the positive orthant.

Here is the additional local construction that passes from this abstract family to the cap coordinates used in the variation. It makes the required map explicit. Near a geodesic boundary of length (2\pi\lambda), use its arclength parameter (\lambda\theta), geodesic distance (s\geq0) into the core, and
\[
 t=\frac1\lambda\int_0^s\operatorname{sech}u\,du,
 \qquad w=\exp(t+i\theta).
\]
The metric becomes (\lambda^2\sec^2(\lambda t)|dt+i,d\theta|^2). The cylinder uses the same (w) coordinate with (t\leq0), metric (\lambda^2|dt+i,d\theta|^2), and its filled end is (w=0). Thus the complex coordinate itself extends across the seam; no differentiability of a coordinate constructed from a discontinuous curvature function is being presumed.

On a sufficiently small parameter neighborhood, the positive lengths stay bounded away from zero and one can choose a common positive collar width. In the usual local representatives of the analytic family of hyperbolic cores, identify these collars by their displayed (w) coordinates and the cusps by standard cusp coordinates. Extend those identifications over the remaining compact part by a smooth marking. This gives a fixed differentiable reference surface with complex structures that depend real analytically on the parameters in local Beltrami coefficients and agree with fixed holomorphic coordinates on the chosen caps, collars, and cusp ends. This construction can also be made in Fenchel–Nielsen charts: the boundary collar formula is analytic in the positive boundary lengths, while the finitely many compact transition regions are glued using a fixed smooth partition of unity. Only analyticity in the finite-dimensional parameters is asserted for that partition construction.

The normalized solutions of the Beltrami equation depend real analytically on these coefficients. Since the resulting marked conformal structure is the fixed point ((X,P)), these solutions provide the corresponding conformal identifications with (X). The identification in the identity marking is locally unique: a conformal automorphism isotopic to the identity relative to the stable marked set is the identity. This also follows directly by lifting to the hyperbolic universal cover of (X\setminus P) and fixing the marking. Consequently the cap embeddings
\[
 \varphi_{i,x}:\{|w|<1+\eta\}\longrightarrow X
\]
can be chosen real analytically in (x), on a common slightly enlarged disk near any fixed (x). They are holomorphic in (w). Real-analytic dependence in a uniform norm, followed by Cauchy's integral formula on smaller disks, gives real-analytic dependence of every spatial derivative needed below. A real-analytic rotation of (w) makes the first derivative positive in the fixed tangent frame. The derivative remains nonzero. Hence (r_i(x)) and (F_i(x)=\log r_i(x)) are real analytic. The inverse coordinates (w_{i,x}) have the same local parameter regularity.

The cited analytic-dependence input here is Ahlfors–Bers, Theorem 10 and Theorem 11 with its real-parameter corollary, pp. 402–404. It is not an assertion that the bare existence of a continuous inverse grafting map already supplies differentiated cap embeddings. The explicit collar construction and the normalized Beltrami map are the connecting maps. The primary-source access limitation for Ahlfors–Bers is recorded below. The parent additionally reported a separate fresh verification of El Emam–Sagman's smooth local dependence theorem; that report is corroboration and is not represented as a source independently opened by this reviewer.

For each fixed (x), the filled cap is a closed analytic disk: its map extends across the seam by the displayed holomorphic collar coordinate. Distinct cap closures are disjoint, and the collars avoid all other marked points. The core has curvature (-1), geodesic boundary, and only the specified cusps. Gauss–Bonnet gives its area (2\pi\kappa).

### B. Finite support values and continuity on every face

For completeness, individual radius bounds hold in all the stable topological cases, including the cases where a compact hyperbolic metric on (X) is unavailable.

* For (g\geq2), equip (X) with its compact hyperbolic metric. Schwarz–Pick bounds the derivative at zero of every disk map to (X), hence its conformal radius in the chosen frame.
* For (g=1), equip (X) with a flat metric of total area (A). An embedded disk map lifts to the plane. Its pulled-back area is at most (A). The mean-value inequality for the holomorphic derivative gives (\pi|f'(0)|^2\leq\int_{\mathbb D}|f'|^2\leq A), after expressing the frame in that flat coordinate.
* For (g=0), stability gives at least two marked points other than the chosen center. Send one of them to infinity by a fixed Möbius map. The resulting univalent planar disk map omits the other marked point (q). Koebe's quarter theorem gives (|f'(0)|\leq4|f(0)-q|). The conversion to the prescribed frame is a fixed nonzero derivative.

Choose finite upper bounds (U_i) for the logarithmic radii. Let (S\subset\mathbb R^I) be the set of logarithmic radius vectors of all competing open-disk systems. Fixed small disjoint coordinate disks give one vector (L\in S). Thus
\[
 a\cdot L\leq H(a)\leq a\cdot U\quad(a\geq0),
 \qquad s_i\leq U_i\quad(s\in S).
\]
In particular (H) is finite. It is positively homogeneous directly from the definition, including (H(0)=0).

To check continuity at weights with zero coordinates, put
\[
 h(a)=a\cdot U-H(a)=\inf_{s\in S}a\cdot(U-s)\geq0.
\]
The infimum of continuous linear functions is upper semicontinuous. Given (a_m\to a\neq0), let (J=\{i:a_i>0\}) and (c_m=\min_{j\in J}(a_m)_j/a_j\to1). Nonnegativity of every coordinate of (U-s) gives
\[
 a_m\cdot(U-s)\geq c_m a\cdot(U-s),\qquad
 h(a_m)\geq c_m h(a).
\]
This gives lower semicontinuity at (a). At zero the two displayed linear bounds for (H) imply continuity. Thus (H) is continuous on the entire closed nonnegative cone. This argument explicitly retains the zero-weight faces; it does not replace them by a positive-weight-only definition.

Let (\Sigma=\{a\geq0:\sum a_i=1\}). For every (y\in K), continuity on the compact simplex gives
\[
 \delta(y)=\min_{a\in\Sigma}\{H(a)-a\cdot y\}>0.
\]
This proves openness of (K). Convexity and closure under coordinatewise decreases follow from its linear strict inequalities. The vector (L-\mathbf1) belongs to (K), so (K) is nonempty. The weights (e_i) also give (y_i<H(e_i)\leq U_i).

### C. Closed analytic disk systems give points of K

Let the closed analytic disks be pairwise disjoint and avoid the other marked points. Analytic-boundary reflection extends each normalized disk map univalently across its boundary. To see the required injectivity on a slightly enlarged disk, combine local injectivity near the compact boundary with injectivity on the original closure; any hypothetical collisions on every enlargement would have a convergent pair of preimages in that closure, contradicting one of these two facts. Compactness, pairwise separation, and avoidance of the finite marked set permit a common enlargement factor (1+\varepsilon>1) for all disks, still with disjoint closures and no additional marks.

Each conformal radius is multiplied by (1+\varepsilon). If (y) is the original log-radius vector, the enlarged open disks therefore give, for every (0\neq a\geq0),
\[
 H(a)\geq a\cdot y+\log(1+\varepsilon)\sum_i a_i>a\cdot y.
\]
Hence (y\in K). Applied to the canonical caps, this proves (F(x)\in K) and the strict lower defect inequality (H(x)>x\cdot F(x)) before any limiting argument.

### D. The peripheral length bound and the uniform defect

Work on the punctured grafted surface with its complete metric. Collapse each attached cylinder radially onto its seam and leave the core fixed. In coordinates the map on a cylinder is ((t,\theta)\mapsto(0,\theta)), which preserves the angular length (\lambda_i|d\theta|) and removes the normal component. It is continuous across the seam and is 1-Lipschitz for lengths of curves, piece by piece and hence for all rectifiable curves by approximation. It is also a deformation retraction onto the core.

The image of a curve freely homotopic to the (i)-th peripheral circle is freely homotopic to the core boundary of length (\ell_i). Double the core across its geodesic boundaries. The double is a complete hyperbolic surface, with the old cusps still complete. A lift of that boundary is the axis of its hyperbolic deck transformation. Any representative of the free homotopy class lifts to a path joining (q) to (\gamma q), whose length is at least the translation length (\ell_i). Consequently every such peripheral curve on the grafted surface has length at least (\ell_i). This supplies the explicit length-preserving comparison map missing from a bare appeal to nonpositive curvature.

Take a competing system (\Omega_i), and let (f_i:\mathbb D\to\Omega_i) be its normalized embedding, with radius (R_i). Every circle (f_i(rS^1)), (0<r<1), represents the peripheral class of (p_i) on (X\setminus P). Write the pulled-back grafted metric as (\sigma_i(r,\theta)|dw|). Cauchy–Schwarz and the preceding length bound give
\[
 \int_0^{2\pi}\sigma_i(r,\theta)^2r\,d\theta
 \geq \frac1{2\pi r}\left(\int_0^{2\pi}\sigma_i(r,\theta)r\,d\theta\right)^2
 \geq\frac{2\pi x_i}{r}.
\]
Integrating yields
\[
 \operatorname{Area}(f_i\{\delta<|w|<s\})
 \geq2\pi x_i\log(s/\delta),\quad0<\delta<s<1.
\]

Use the fixed frame coordinate (z_i) at each active point and delete (|z_i|<\epsilon). For all sufficiently small (epsilon), these deleted disks lie in their own competing disks and their own canonical caps. They therefore meet none of the other competing disks. From (z_i(f_i(w))=R_iw+O(w^2)), the preimage of (|z_i|<\epsilon) is contained in the disk
\[
 |w|<\delta_{i,\epsilon},\qquad
 \delta_{i,\epsilon}=\frac\epsilon{R_i}(1+O(\epsilon)).
\]
First applying the preceding annular inequality and then letting (s\uparrow1) proves
\[
 \operatorname{Area}\bigl(\Omega_i\setminus\{|z_i|<\epsilon\}\bigr)
 \geq2\pi x_i(\log R_i-\log\epsilon)+o(1).
\]
All these areas are finite after the active-end deletions; remaining cusps have finite area. This argument applies to arbitrary competing open disks without assuming boundary smoothness.

The total area of the grafted surface with the same deletions is
\[
 2\pi\kappa+2\pi\sum_i x_i\bigl(F_i(x)-\log\epsilon\bigr)+o(1).
\]
Indeed, in its canonical coordinate a cap has metric (x_i|dw|^2/|w|^2) and (w=z_i/r_i+O(z_i^2)). The small fixed-coordinate cutoff changes its circular logarithmic area by (o(1)). Summing the disjoint competing areas, comparing to this total, and cancelling the identical divergent terms gives
\[
 \sum_i x_i\log R_i\leq\kappa+x\cdot F(x).
\]
Taking the supremum over all competing systems proves
\[
 0<H(x)-x\cdot F(x)\leq\kappa.
\]
The renormalization is effected by the explicit common cutoff and this cancellation. No subtraction of two unspecified infinite areas is used.

### E. The full seam variation

Fix a base (x), and let (v\in\mathbb R^I) be a parameter tangent vector. The variation is along (x+sv), for small real (s). On the fixed conformal surface, let (U_v) denote the derivative of the logarithm of metric density. On the core interior, curvature (-1) gives, in each conformal coordinate,
\[
 \Delta U_v=2\rho^2 U_v. \tag{E1}
\]
The Dirichlet form (\int|\nabla U|^2) and the term (\int\rho^2U^2) are independent of the chosen conformal coordinates.

At cap (i), use the base coordinate (w=e^{t+i\theta}), with the cap on (t<0) and the core on (t>0). The logarithmic density relative to (|dt+i,d\theta|) is
\[
 L_0(t,\theta)=
 \begin{cases}
 \log\lambda_i,&t\leq0,\\
 \log\lambda_i-\log\cos(\lambda_i t),&t\geq0
 \end{cases} \tag{E2}
\]
near the seam. It is (C^1), while its second (t)-derivative jumps from zero to (x_i).

The normalized varying cap coordinate is, on a neighborhood of the base closed cap,
\[
 w_s=w+s h_{i,v}(w)+O(s^2),\qquad h_{i,v}(0)=0.
\]
The quotient (k_{i,v}(w)=h_{i,v}(w)/w) extends holomorphically to zero and beyond (|w|=1). Its value at zero satisfies
\[
 \operatorname{Re}k_{i,v}(0)=-DF_i(x)v,
\]
because the derivative of the inverse cap chart in the fixed frame is (1/r_i(x+sv)). Define the real harmonic function
\[
 f_{i,v}(w)=-\operatorname{Re}k_{i,v}(w).
\]
Its boundary restriction is exactly the first normal displacement of the seam in the (t) coordinate: the equation (|w_s|=1) gives (t=s f_{i,v}(e^{i\theta})+O(s^2)). Its boundary mean is
\[
 \frac1{2\pi}\int_0^{2\pi}f_{i,v}\,d\theta=DF_i(x)v. \tag{E3}
\]

Let (N=|D_\theta|), defined by (Ne^{im\theta}=|m|e^{im\theta}). Harmonic extension to the disk has (m)-th mode proportional to (e^{|m|t}), so its boundary (t)-derivative is (N). On the cap,
\[
 U_v=\frac{v_i}{2x_i}+\operatorname{Re}\left(h'_{i,v}-\frac{h_{i,v}}w\right)
 =\frac{v_i}{2x_i}-\partial_t f_{i,v}.
\]
In particular
\[
 U_{v,b}=\frac{v_i}{2x_i}-Nf_{i,v},\qquad
 \partial_tU_{v,\mathrm{cap}}=-N^2f_{i,v}. \tag{E4}
\]
The density and its first spatial derivatives match across the actual moving seam. Differentiate the matching of (partial_tL_s) at that seam, and use (E2). Tangential displacement contributes zero because the base gradient and the mixed tangential-normal derivative vanish there. The second-normal-derivative jump supplies precisely the term (x_i f_{i,v}). Hence
\[
 \partial_tU_{v,\mathrm{core}}-\partial_tU_{v,\mathrm{cap}}
 =-x_if_{i,v}.
\]
The outward normal of the core points in the negative (t) direction. In the conformal-coordinate boundary term of Green's formula this gives
\[
 \partial_\nu U_v=(N^2+x_i)f_{i,v}. \tag{E5}
\]
Here (partial_\nu U,d\sigma=-\partial_tU,d\theta) at this boundary; the conformal factors cancel. This fixes the orientation and the factor of (x_i) explicitly.

### F. Inactive cusp terms vanish

At an inactive marked point choose a fixed local coordinate (z) and put (R=-\log|z|). A standard hyperbolic cusp coordinate for the parameterized core has an expansion
\[
 q_s(z)=a_s z+O(z^2),\qquad a_s\neq0,
\]
with parameter derivatives of the same regularity as above. The cusp metric is
\[
 \frac{|dq_s|^2}{|q_s|^2(\log|q_s|)^2}.
\]
Relative to the fixed cylindrical coordinate (R+i\arg z), its density is
\[
 \rho_s=\frac{1+O(e^{-R})}{R-\log|a_s|+O(e^{-R})}.
\]
The expansions and their derivatives are uniform in a small parameter neighborhood. Thus
\[
 U_v=O(R^{-1}),\quad \partial_RU_v=O(R^{-2}),\quad
 \partial_\theta U_v=O(e^{-R}).
\]
Consequently the Dirichlet and potential integrals on each far cusp are bounded by a constant times (int^{\infty}R^{-4},dR). For two variations the omitted Green boundary term on (R=M) is (O(M^{-3})). It tends to zero. This proves that Green's formula on truncated cores passes to the complete core without a residual cusp contribution.

### G. Symmetry and positive definiteness

For variations (v,w), multiply (E1) for (U_w) by (U_v), integrate by parts, use the cusp estimate, and substitute (E4)–(E5). The result is
\[
 E_{\mathrm{core}}(v,w)
 =\sum_i\int_0^{2\pi}
 \left(\frac{v_i}{2x_i}-Nf_{i,v}\right)
 (N^2+x_i)f_{i,w},d\theta,
\]
where
\[
 E_{\mathrm{core}}(v,w)=
 \int_{\mathrm{core}}\bigl(\nabla U_v\cdot\nabla U_w+2\rho^2U_vU_w\bigr).
\]
Since (N) kills constants, (E3) evaluates the constant part of the boundary integral. Therefore the exact identity is
\[
 \boxed{\displaystyle
 \pi,v\cdot DF(x)w
 =E_{\mathrm{core}}(v,w)
 +\sum_i\int_0^{2\pi}(Nf_{i,v})(N^2+x_i)f_{i,w},d\theta.}
 \tag{E6}
\]
The last integral equals
\[
 \langle N^{3/2}f_{i,v},N^{3/2}f_{i,w}\rangle
 +x_i\langle N^{1/2}f_{i,v},N^{1/2}f_{i,w}\rangle.
\]
Thus the right side is a symmetric bilinear form. This proves symmetry of (DF), not merely positivity of its symmetric part. On setting (w=v), every term is nonnegative. If the total is zero, the core term gives (U_v=0), and the boundary terms give (Nf_{i,v}=0). The boundary value equation (E4) then gives (v_i=0) for every (i). Hence (DF(x)) is positive definite.

There is a useful exact rewriting of the first part of the seam term. On a cap, (U_v=v_i/(2x_i)-\partial_t f_{i,v}) is harmonic and its boundary nonconstant part is (-Nf_{i,v}). Its Dirichlet pairing is therefore (\langle N^{3/2}f_{i,v},N^{3/2}f_{i,w}\rangle). The remaining term is (x_i) times the Dirichlet pairing of the harmonic seam displacement functions (f_{i,v}) and (f_{i,w}) on the disk. This expresses (E6) as a whole-surface energy plus a further positive shape term. It also shows precisely which terms would have to be accounted for in any different energy formula.

The derivation does not assume that the seam displacement is constant. A calculation that retains only (E_{\mathrm{core}}) cannot be justified by this argument unless it separately identifies and accounts for both displayed boundary terms. This is a mathematical warning about an omitted term, not a claim about the target proof, which remains unread at this stage.

Because the orthant is convex and (DF) is symmetric, the one-form (\sum_i F_i,dx_i) is exact. Integrating it along straight segments from a fixed base point constructs a real-analytic potential (Phi). Its Hessian is (DF>0), so (Phi) is strictly convex, and any two such potentials differ by a constant. For (x\neq x'),
\[
 (F(x')-F(x))\cdot(x'-x)
 =\int_0^1 (x'-x)^{\mathsf T}
 DF(x+t(x'-x))(x'-x),dt>0.
\]
Thus (F) is injective and, by its invertible Jacobian, a local real-analytic diffeomorphism.

### H. A uniform small-length estimate

Mondello's actual Lemma A.1, p. 668, supplies an embedded one-sided hypercycle annulus of area (ell/(2\sinh(ell/2))). In geodesic-normal coordinates its area is (ell\sinh d). Accordingly one may use
\[
 d(\ell)=\operatorname{arsinh}\frac1{2\sinh(\ell/2)}.
\]
When applying the result to a boundary of the core, double across the geodesic boundary. The collar on the prescribed core side is embedded. The disjointness part of the collar lemma excludes another boundary, and the annulus lies away from all cusp points. Taking half this width avoids endpoint conventions and retains a compact annulus with an outer analytic boundary.

Adjoin that annulus to cap (i). It is an embedded pointed disk avoiding every other marked point, with radius
\[
 r_i(x)\exp m(\lambda_i),\qquad
 m(\lambda)=\frac1\lambda\int_0^{d(2\pi\lambda)/2}\operatorname{sech}s\,ds.
\]
The exact radius factor follows from the same holomorphic cylinder coordinate (w=e^{t+i\theta}): the enlarged boundary is (|w|=e^m), so rescaling the unit disk multiplies the derivative at zero by (e^m).

As (lambda\downarrow0), (d(2\pi\lambda)/2\to\infty), and (int_0^\infty\operatorname{sech}s,ds=\pi/2). Hence (m(\lambda)\to\infty), indeed (lambda m(\lambda)\to\pi/2). The individual radius bound in B gives
\[
 F_i(x)\leq U_i-m(\sqrt{x_i}). \tag{H1}
\]
This tends to (-\infty) whenever (x_i\downarrow0), uniformly in every other length. The preliminary checkpoint used a larger familiar collar width. This completed proof uses only the explicitly source-checked narrower collar and does not rely on that preliminary constant.

### I. Properness, surjectivity, and the exact domain

Let (Q\subset K) be compact. Continuity of (H) and compactness give
\[
 \delta_Q=\min_{y\in Q,\ a\in\Sigma}\{H(a)-a\cdot y\}>0.
\]
For (F(x)\in Q), put (T=\sum_i x_i) and (a=x/T\in\Sigma). Homogeneity and the defect estimate yield
\[
 T\delta_Q\leq T(H(a)-a\cdot F(x))
 =H(x)-x\cdot F(x)\leq\kappa.
\]
Thus (T\leq\kappa/\delta_Q). The coordinates of (F(x)\in Q) have a common finite lower bound; (H1) therefore supplies positive lower bounds for every (x_i). The preimage (F^{-1}(Q)) is closed and lies in a compact rectangle strictly inside the positive orthant. It is compact. This proves properness into (K), including all possible mixtures of vanishing and diverging parameter coordinates.

The image of (F) is open by the local inverse theorem. It is closed in (K): for a convergent sequence (F(x_m)\to y\in K), properness applied to the compact set consisting of that sequence and its limit gives a convergent subsequence of (x_m), whose image is (y). The nonempty convex set (K) is connected. The nonempty image is therefore all of (K). The injective local real-analytic inverses fit together to give the global real-analytic inverse.

Every (y\in K) is consequently the log-radius vector of the closed analytic canonical caps for the unique (x=F^{-1}(y)). Section C proves the converse for every pairwise disjoint closed analytic disk system. This proves the claimed exact radius domain. Uniqueness refers to the canonical system supplied by the unique length vector and the unique marked inverse grafting construction. No uniqueness for arbitrary analytic disk domains is inferred from equality of their radii.

This completes the proof of all the assertions of Theorem A. No Jenkins–Strebel limit, no unproved normal-family identification, and no assertion from Theorem B has been used.

## Adverse checks and approaches not used

1. **One active end:** the same argument gives a strictly increasing scalar (F). The zero-length estimate is (-\infty), and the defect/properness argument identifies the upper endpoint with (H(1)). No mixed-derivative assumption enters.
2. **Zero weights:** the support continuity proof works at every face, including a face supported on one coordinate. The strict definition of (K) is retained on those faces. The origin is handled by the linear bounds and (H(0)=0).
3. **Small topologies:** the sphere with three marked points and a torus with one marked point are covered by the separate Koebe and flat-area estimates. Compact hyperbolic uniformization was used only when (g\geq2).
4. **Inactive cusps:** no cylinders are attached there. Their original finite area enters Gauss–Bonnet; their differentiated Green terms were explicitly estimated in F.
5. **Arbitrary competing disks:** their boundaries need not be regular. The area comparison uses interior circles, monotone exhaustion, and fixed point-coordinate cutoffs only.
6. **Infinite area:** taking total cylinder areas separately would give divergent expressions. The proof uses the same cutoffs in the canonical and competing disks and cancels known logarithmic terms.
7. **Seam displacement:** nonconstant Fourier modes are allowed. They produce both positive boundary terms in (E6). Dropping them was not used as a proof step.
8. **Packing realization:** a support-function description by itself only describes the corresponding convex intersection. The proof establishes actual realization by proving surjectivity of the canonical map; it does not assume that an arbitrary support hull is already a disk-packing domain.
9. **Length degeneration:** (H1) is uniform in the other parameters. At infinity the quantitative compact-slack estimate bounds the total squared length. No separate compactness theorem for disk systems is needed for Theorem A.
10. **Peripheral geometry:** an initial possible CAT(0) route was replaced by the explicit 1-Lipschitz cylinder collapse and the hyperbolic deck-axis length inequality. This avoids an unnecessary regularity claim about the universal cover of the grafted (C^{1,1}) metric.
11. **Markings and phases:** normalized tangent frames determine the phase of each disk chart. They do not add a free parameter to the radius map. The identity marking removes the local conformal-automorphism ambiguity on a stable marked surface.

No counterexample to the stated Theorem A was found. The exact seam identity above is the main adverse-check output to compare with the manuscript only after closing this blind record.

## Fresh source evidence and access limits

### Mondello

Gabriele Mondello, *Riemann surfaces with boundary and natural triangulations of the Teichmüller space*, J. Eur. Math. Soc. **13** (2011), 635–684, DOI `10.4171/JEMS/263`.

Publisher PDF: `https://ems.press/content/serial-article-files/31778`.

* Retrieval succeeded, HTTP 200, `application/pdf`, 737,488 bytes, 50 pages.
* Local evidence: `/tmp/radius_blind_mondello_0v1fxjjc/mondello-publisher.pdf`.
* SHA-256: `422704aaf610ea6838ef51588ead7640df9b150c8b18bad6316157acd07cd33f`.
* Printed page (p) has zero-based PDF index (p-635). Theorem 5.4 is printed p. 660 / index 25. This page was also rendered and visually inspected. Pages 659, 661–663 and 668 were read through extracted PDF text.
* Exact used loci: §5.4 p. 659 (grafting and cusps), Theorem 5.4 p. 660 (full pair and analytic finite strata), §5.5 p. 661 (fixed zero-length cusp flags), Remark 5.8 p. 662 (geodesic collar), Lemma A.1 p. 668 (embedded collars and their disjointness). The source's surrounding analytic-deformation discussion was read; it is a classical primary source, not the target manuscript.

Machine-readable predecessor: `https://arxiv.org/src/0804.0605` was retrieved successfully as an archive, corresponding to the available v2 of 6 June 2008.

* Archive: `/tmp/radius_blind_mondello_0v1fxjjc/mondello-src.download`, 99,839 bytes, SHA-256 `2903d7d47dda0264320d26f90ba6f8acb4fb422e21e3e68dc5d2c36fe9628154`.
* Extracted TeX: `/tmp/radius_blind_mondello_0v1fxjjc/Triang-submitted.tex`, SHA-256 `ce1aa16781b87241b736a7dfc6e2e8b88d864a6fc548c4112f068630ce785aee`.
* The earlier TeX numbering is not substituted for the published locators above. Selected collar, grafting, and zero-end passages were read. Retrieval metadata are in `/tmp/radius_blind_mondello_0v1fxjjc/retrieval.json`.

### Ahlfors–Bers

Lars Ahlfors and Lipman Bers, *Riemann's Mapping Theorem for Variable Metrics*, Ann. of Math. (2) **72** (1960), 385–404, DOI `10.2307/1970141`.

Primary scan URL: `https://www.cimat.mx/~mmoreno/teaching/fall10/AhlforsBers.pdf`.

The primary scan's cached text was opened and read through the web source, including §5.7 Theorem 10 on pp. 402–403, Theorem 11 on p. 403, and its real-parameter corollary on p. 404. These give differentiable and analytic parameter dependence of normalized Beltrami solutions in the specified local Banach norms. Direct executor retrieval returned HTTP 403, so no local PDF hash or visual-inspection claim is made for this source. Some formulas in the cached OCR have misplaced bars; the present proof uses the stated analytic-dependence results, not those OCR-transcribed derivative formulas. Fresh web locators available to the parent are `turn248416263view0` and `turn825795813view0`.

The standard Schwarz–Pick, Koebe quarter, hyperbolic-axis, and Gauss–Bonnet facts were used as classical background. No additional target-paper literature search or novelty assessment was attempted in this blind assignment.

## Final proof-status wording

**Completed statement-only independent derivation of Theorem A by a separate same-model agent, using the supplied statement packet and identified classical inputs.** Exact model effort was not exposed. The complete proof includes moving-seam terms, inactive-cusp decay, zero-weight support faces, the uniform defect, both parameter-boundary estimates, and actual disk realization. No target manuscript proof/source or prior review was opened during this derivation. Unsolicited abstract/statement search snippets were encountered and ignored as disclosed above. This is not a formal proof-assistant verification, human review, different-model check, or completed review of the entire paper.
