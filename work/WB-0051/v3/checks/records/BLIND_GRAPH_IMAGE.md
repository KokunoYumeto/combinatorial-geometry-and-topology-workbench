# Statement-only reconstruction of Theorem C

Worker: /root, GPT-6 Astra Pro, ChatGPT Work; exact effort selector not exposed. Date: 7 December 2026, Europe/Berlin. This argument was constructed after reading the setting and Theorems A–C through source line245, before reading any manuscript proof or prior-review argument for this paper. The exact statement packet is recorded alongside this file. This record supplies a derivation and identifies its inputs; it does not certify the still-active audit of Theorem A.

## Inputs and outstanding source check

Theorem A supplies each local real-analytic map F_v, its symmetric positive definite Jacobian, its support inequalities, finite continuous homogeneous H_v, and its defect estimate. Those local assertions are being independently checked by another worker. The only additional geometric input used below is the standard embedded one-sided hyperbolic collar of a geodesic boundary of length ell, with width w(ell)=arcsinh(1/sinh(ell/2)). Its exact primary locator and applicability to the grafted cap remain to be checked. The derivation below explicitly shows how that collar bounds the full cap radius. No manuscript energy or graph proof was used.

## 1. Uniform small-length radius bound

Write the collar metric as

\[
dt^2+(\ell/2\pi)^2\cosh^2(t)\,d\theta^2,
\quad 0\leq t<w(\ell),\quad\theta\in\mathbb R/2\pi\mathbb Z.
\]

The radial conformal coordinate extends the cap coordinate by the factor

\[
\exp u(t),\qquad
u(t)=\frac{2\pi}{\ell}\int_0^t\operatorname{sech}s\,ds.
\]

The identification on the common boundary is the arclength angular coordinate used in infinite grafting. The cap together with any smaller collar is therefore an embedded pointed disk avoiding the other marked points. Its conformal radius is exp(u(t)) r_i. The definition of H_v(e_i) gives

\[
F_i\leq H_v(e_i)-\frac{2\pi}{\ell_i}
\int_0^t\operatorname{sech}s\,ds.
\]

Choose a fixed 0<t_0<w(1). For every 0<ell_i<=1 this yields F_i<=H_v(e_i)-c/ell_i, with c=2pi integral_0^t0 sech(s) ds>0. Thus a vanishing boundary length forces its full cap radius to zero, uniformly in the other boundary lengths. This uses the full cap and its attached collar, with no arbitrary truncation in the definition of r_i.

## 2. Differential, image and injectivity

Each variable in A occurs in at least one flag. Hence the combined incidence map eta->(B_v eta)_v is injective, including for loop edges, whose two flags are distinct rows. For eta nonzero,

\[
\eta^T DG(x)\eta
=\sum_v(B_v\eta)^T DF_v(B_vx)(B_v\eta)>0.
\]

The derivative is symmetric. The sum of the local potentials has gradient G. Integrating the positive quadratic form along the segment joining distinct x,x' proves

\[
(G(x')-G(x))\cdot(x'-x)>0,
\]

so G is injective and a real-analytic local diffeomorphism. For nonzero a>=0, at least one B_v a is nonzero. The local strict support inequalities, summed, give a.G(x)<H_Gamma(a). Thus G maps into K_Gamma.

The function H_Gamma is finite, continuous and homogeneous on the nonnegative cone. Restrict its strict inequalities to the compact simplex sum a_i=1. At any point of K_Gamma the continuous gap has a positive minimum, proving openness. Convexity and closure under coordinatewise decrease follow directly from the defining inequalities. The point G(1) proves nonemptiness.

## 3. Properness into K_Gamma and surjectivity

The exact summed defect is

\[
0<H_\Gamma(x)-x\cdot G(x)
=\sum_{v\text{ active}}\bigl(H_v(B_vx)-(B_vx)\cdot F_v(B_vx)\bigr)
\leq K_0:=\sum_{v\text{ active}}\kappa_v.
\]

Consider a sequence x_m whose image lies in a fixed compact subset of K_Gamma. After extracting a subsequence its image tends to y in K_Gamma. Unbounded T_m=sum x_m permits a further subsequence a_m=x_m/T_m->a in the closed simplex. Dividing the defect by T_m and using continuity gives H_Gamma(a)=a.y, contradicting y in K_Gamma. Thus x_m is bounded.

A bounded sequence approaching a boundary face has some x_j->0. For an external leg, Section1 gives G_j=F_j->-infinity. For an edge both incident lengths vanish, and the same bound applies at its two flags, so their sum tends to -infinity. More generally the finite coordinate support bounds prevent compensation by a positive divergence. This contradicts compactness of the image. Every such sequence therefore has a subsequence converging in the positive orthant. The map is proper into K_Gamma.

A proper local diffeomorphism has closed as well as open image here. Its image is nonempty and K_Gamma is connected, so the image is all of K_Gamma. Injectivity proves the claimed real-analytic diffeomorphism. This derivation uses the local defect of A and the collar bound; it does not use the asserted large-length convergence theorem B.

## 4. Phases and the exact fiber map

For x and phases c_e, the displayed equation q_e=c_e r_h r_h' gives

\[
(x,(c_e))\longmapsto
\bigl((\exp G_e(x)c_e)_{e\in E},
      (\exp G_l(x))_{l\in L}\bigr).
\]

The inverse reads log moduli/external radii, applies G^{-1}, and takes q_e/|q_e|. It is an explicit real-analytic fiber diffeomorphism. It proves phase uniqueness and properness to the image. Both phase circles and the source are quotiented by integral real twists exactly as specified in the statement; no extra unquotiented twist parameter is silently removed.

Each coordinate obeys y_j<H_Gamma(e_j), with a finite right side. Hence the image is a proper subset of the full logarithmic fiber R^A times the phase torus. This exhibits excluded points rather than inferring properness from dimension.

## 5. Natural equivariant homotopy equivalence

Take x_0=(1,...,1) and y_0=G(x_0), and retain all phases. The map (y,c)->(y_0,c) is a homotopy inverse for the inclusion K_Gamma times T^E into R^A times T^E. In each space the homotopy is (y,c,t)->((1-t)y+t y_0,c); convexity keeps the restricted homotopy inside K_Gamma.

Changing a tangent frame by c_h in C^* changes each local log radius by -log|c_h|. An edge coordinate changes by the sum of the two translations, and its phase multiplies by the corresponding inverse unit phases. External radii undergo the single translation. The same changes apply to y_0, so the affine homotopy commutes with them. A finite automorphism permutes flags and the length variables; x_0 is invariant and the construction of G is natural. Thus the homotopies are equivariant. They descend even when a finite action has fixed points; no freeness assumption is introduced. Their continuous fiberwise dependence uses the parameter dependence of inverse grafting, another exact source point to be checked.

The positive orthant and K_Gamma are contractible. The fixed labelled source and full target consequently have the fundamental group of the edge phase torus, Z^E. No such lattice description is asserted for a finite quotient; the equivariant homotopy supplies the induced isomorphism there.

## 6. Failure of properness to the unrestricted fiber

Use x=t1 and fixed phases. The defect gives

\[
H_\Gamma(1)-K_0/t\leq\sum_jG_j(t1)<H_\Gamma(1).
\]

The coordinate upper bounds G_j(t1)<H_Gamma(e_j) and this lower bound on the sum give finite uniform lower bounds for every coordinate when t>=1. Along an unbounded sequence t_m, extract a subsequence with G(t_m1)->y_*. It satisfies sum y_*j=H_Gamma(1), so it lies outside K_Gamma, while all exp(y_*j) are positive and finite. The image sequence converges in the full nonzero tensor/radius fiber. The sequence together with that limit is compact there, but its preimage contains the escaping x_m=t_m1. This proves failure of properness to that target. The argument again uses A's uniform defect and finite support values, without relying on B.

## Current disposition

The graph conclusion has the explicit reconstruction above. Its remaining audit dependencies are the local assertions of Theorem A, the precise collar input and the stated parameter naturality of inverse grafting. The next stage is to compare this reconstruction with the actual manuscript proof and check these source inputs. No source-proof comparison or completed paper-level verdict is claimed by this record.
