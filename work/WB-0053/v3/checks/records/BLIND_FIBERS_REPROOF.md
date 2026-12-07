# Independent reconstruction of Theorem A: all toric fibers

## Status and source boundary

This document proves every assertion of Theorem A in `STATEMENT_ONLY_PACKET.tex` for the data specified there. The proof was written before consulting the target manuscript's proof. Its only mathematical source beyond that statement packet is the separately audited canonical-radius paper:

`COMPLEXITY_JOINT/PART_A/AUDIT/papers/02_2612.00008v2/next_version/canonical_caps_conformal_radii.tex`.

That source is denoted **R2** below. The source hashes, ordered exposure log, recorded times, and the final immutable SHA-256 of this document are in `BLIND_FIBERS_REPROOF_RECEIPT.json`. No target-paper proof, earlier target-paper review, other target record, or other agent's proof was read before this document was frozen. The background file was read broadly, including its graph discussion; the graph theorem of R2 is not used as a premise below. The new existence argument treats every prescribed signed difference, including nonzero differences.

## 1. Exact background inputs

For every vertex with at least one active flag, write

\[
\mathcal O_v=(0,\infty)^{\mathcal H_v},\qquad
F_v(s_v)=(\log r_h(s_v))_{h\in\mathcal H_v},\qquad
\kappa_v=2g_v-2+n_v>0.
\]

The following established statements from R2 are used.

1. **R2, Theorem A, `thm-radius-domain`.** Its exact assertions used here are: “\(H\) is finite and continuous on the closed nonnegative cone”; “The set \(K\) is nonempty, open, convex, and closed under decreasing any coordinate”; “\(F:(0,\infty)^I\longrightarrow K\) is a real-analytic diffeomorphism”; and “Its Jacobian is symmetric positive definite, so \(F=\operatorname{grad}\Phi\) for a strictly convex real-analytic potential \(\Phi\), unique up to a constant.” We also use its assertion that \(K\) is exactly the logarithmic radius set of systems of pairwise disjoint closed analytic disks avoiding the other marked points. The active set and the inactive cusps in this theorem are exactly those at the vertex under consideration.

2. **R2, `lem-radius-support-continuity`.** The support function \(H_v\) is positively homogeneous, convex, and continuous on the entire closed nonnegative cone, including all zero-weight faces, with \(H_v(0)=0\).

3. **R2, `lem-radius-cover` and `lem-radius-collar`.** There are finite constants \(U_h=\log C_h\), depending on the fixed framed marked surface, such that every admissible radius at flag \(h\) is at most \(C_h\), and

   \[
   F_h(s)\le U_h-
   \frac{\arctan(\operatorname{csch}(\pi\sqrt{s_h}))}
        {\sqrt{s_h}}.
   \tag{1.1}
   \]

   In particular, \(F_h(s)\to-\infty\) as \(s_h\to0\), uniformly in every other squared length. The numerator in (1.1) tends to \(\pi/2\), which proves the stated divergence directly from the estimate.

4. **R2, Theorem A and `prop-radius-defect`.** For every positive vertex length vector,

   \[
   0<H_v(s_v)-s_v\cdot F_v(s_v)\le\kappa_v.
   \tag{1.2}
   \]

5. **R2, `lem-radius-regularity` and its marked-parameter extension in the graph proof.** The cap coordinates, cap radii, and analytic boundary curves vary real analytically on the fixed active stratum. The parameter extension is stated there as: “If the marked conformal components vary, the local analytic construction in Lemma [analytic variation and seam regularity] varies with their Teichmüller parameters as well.” We use the resulting joint real analyticity of \(F_v(t,s_v)\) in local marked normalization parameters \(t\) and positive squared lengths \(s_v\). No differentiability of the support function with respect to \(t\) is assumed.

The definition and uniqueness of the canonical full caps in the statement packet also imply their naturality under a biholomorphism carrying the marked data and the tangent frames to the corresponding marked data and frames. Applying such a biholomorphism to a core and its cylinders gives the same prescribed infinite-grafting problem; uniqueness identifies the resulting caps.

The proof below uses no Jenkins–Strebel uniqueness statement. In particular, it does not enlarge R2's corrected uniqueness scope beyond differentials whose characteristic domains are exactly the prescribed punctured disks.

## 2. Linear algebra, including every indexing case

Put

\[
k=|E|,\qquad l=|L|,\qquad m=k+l,\qquad n=|\mathcal H|=2k+l.
\]

All vector spaces in what follows carry their flag, edge, or leg coordinates and the ordinary Euclidean scalar product. Each loop has two distinct flag coordinates, even though its two flags belong to the same vertex. Thus every flag appears in precisely one row of \(P\), and every internal flag appears in precisely one row of \(D\).

When \(n=0\), necessarily \(k=l=0\). The source, \(V_{\rm rad}\), the phase torus, and the difference space are all one-point zero-dimensional spaces. There are no nonzero weights in the definition of \(V_{\rm rad}\). The theorem is the unique map between these points, its deformation is the identity, and its parameter-dependent form is the identity on the normalization chart. This settles the completely empty case. In the rest of the proof take \(n>0\).

The matrices determined by the definitions satisfy

\[
PP^{\mathsf T}=A,
\qquad A=\operatorname{diag}(2I_E,I_L),
\qquad DD^{\mathsf T}=2I_E,
\qquad PD^{\mathsf T}=DP^{\mathsf T}=0.
\tag{2.1}
\]

Indeed, an edge row of \(P\) has its two entries equal to one, a leg row has one such entry, and their supports are disjoint. A row of \(D\) has one entry \(+1\), one entry \(-1\), and is orthogonal to the corresponding row of \(P\). This computation applies without change to loop rows.

Consequently \(P\) has rank \(m\), \(D\) has rank \(k\), and

\[
\ker D=\operatorname{im}P^{\mathsf T},
\qquad
\ker P=\operatorname{im}D^{\mathsf T}.
\tag{2.2}
\]

Define

\[
Q=\tfrac12D^{\mathsf T},\qquad J=P^{\mathsf T}A^{-1}.
\]

Every \(s\in\mathbb R^{\mathcal H}\) has the unique decomposition

\[
s=P^{\mathsf T}x+Qd,
\qquad x=A^{-1}Ps,
\qquad d=Ds.
\tag{2.3}
\]

At an edge this says \(s_{e,+}=x_e+d_e/2\) and \(s_{e,-}=x_e-d_e/2\); at an external leg it says \(s_l=x_l\). The positive slice with prescribed \(d\in\mathbb R^E\) is therefore parametrized by the nonempty open convex set

\[
U_d=\left\{x\in\mathbb R^{E\sqcup L}:
x_e>|d_e|/2\ (e\in E),\quad x_l>0\ (l\in L)\right\}.
\tag{2.4}
\]

For example, \(x_e=|d_e|/2+1\) and \(x_l=1\) belong to \(U_d\). No bound on \(d\) is imposed. The equivalent joint domain in \((x,d)\) is given by the strict linear inequalities \(x_e\pm d_e/2>0\) and \(x_l>0\); the absolute value in (2.4) creates no loss of joint analyticity.

A vertex without active flags contributes the point \(\mathbb R^0\), the zero support function, and the constant zero potential. The definitions and all sums below use these conventions. When \(E=\varnothing\), the difference space is a point, \(P\) is the identity on the active legs, and the formulas reduce to the component-radius product. When \(L=\varnothing\), all rows of \(A\) are equal to two and no external coordinate occurs.

## 3. Product radius geometry and its exact projection

Write

\[
\mathcal O=(0,\infty)^{\mathcal H},\qquad
K=\prod_vK_v,\qquad
F=\prod_vF_v,
\]

and define, for \(b\in[0,\infty)^{\mathcal H}\),

\[
\mathscr H(b)=\sum_vH_v(b|_v).
\]

The product of the component diffeomorphisms gives a real-analytic diffeomorphism \(F:\mathcal O\to K\). With

\[
S(s)=\sum_v S_v(s|_v),
\]

we have \(F=\nabla S\). Its derivative \(M(s)=DF(s)=D^2S(s)\) is symmetric positive definite: for every nonzero vector, at least one vertex block is nonzero and the quadratic form on that block is positive.

The finite continuous homogeneous function \(\mathscr H\) satisfies

\[
H_\Gamma(a)=\mathscr H(P^{\mathsf T}a),\qquad a\ge0.
\tag{3.1}
\]

For completeness, its relation to the support of \(K\) is exact. For a vertex and \(b\ge0\), the defining inequalities give

\[
\sup_{z_v\in K_v}b\cdot z_v\le H_v(b).
\]

To obtain the reverse inequality, take any admissible system of pointed embedded disks and normalized maps \(f_h:\mathbb D\to\Omega_h\). For \(0<\rho<1\), the disks \(f_h(\rho\mathbb D)\) have pairwise disjoint analytic closures, avoid the other marked points, and have radii \(\rho R(\Omega_h)\). R2's radius realization assertion puts their logarithmic radius vector in \(K_v\). Sending \(\rho\) to one proves that the supremum over \(K_v\) is at least the weighted logarithmic radius of the original system. Taking the supremum over those systems proves

\[
\sup_{z_v\in K_v}b\cdot z_v=H_v(b).
\tag{3.2}
\]

This reasoning includes zero weights; no disk with zero weight is discarded. Finite products allow the vertex suprema to be approached independently, so

\[
\sup_{z\in K}b\cdot z=\mathscr H(b)\quad(b\ge0).
\tag{3.3}
\]

Let \(C=PK\). Since \(P\) is surjective, it is an open linear map: a right inverse is \(J\), and small changes \(\delta y\) are lifted by \(J\delta y\). Thus \(C\) is nonempty and open; it is convex because \(K\) is convex. It is also downward closed. For any \(\delta\ge0\), the vector \(J\delta\) is nonnegative, so

\[
P(z-J\delta)=Pz-\delta,\qquad z-J\delta\in K.
\]

For \(a\ge0\), (3.3) gives its exact support:

\[
\sup_{y\in C}a\cdot y
=\sup_{z\in K}(P^{\mathsf T}a)\cdot z
=H_\Gamma(a).
\tag{3.4}
\]

Every \(y=Pz\in C\) satisfies the strict inequalities defining \(V_{\rm rad}\). Indeed, for nonzero \(a\ge0\), at least one vertex block of \(P^{\mathsf T}a\) is nonzero. Its component inequality is strict, and each other block gives its own strict inequality or the identity \(0=0\). Their sum gives

\[
a\cdot y<H_\Gamma(a).
\tag{3.5}
\]

Here is a direct finite-dimensional separation argument for the converse. Fix \(y\notin C\) and \(c_0\in C\). Put \(B=\overline C\). For every \(\epsilon>0\), the point

\[
y_\epsilon=y+\epsilon(y-c_0)
\]

lies outside \(B\). To verify this, a point strictly between \(c_0\) and any point of \(B\) belongs to \(C\): take a ball around \(c_0\) contained in \(C\), approximate the point of \(B\) by points in \(C\), and use convexity to obtain a ball of a fixed smaller radius around the desired intermediate point. If \(y_\epsilon\) belonged to \(B\), the identity

\[
y=\frac{\epsilon}{1+\epsilon}c_0+
\frac{1}{1+\epsilon}y_\epsilon
\]

would therefore place \(y\) in \(C\), a contradiction.

The nonempty closed convex set \(B\) has a nearest point \(p_\epsilon\) to \(y_\epsilon\). Existence follows by minimizing the squared distance on a sufficiently large closed ball; a minimizing sequence is bounded and has a convergent subsequence. Set

\[
a_\epsilon=\frac{y_\epsilon-p_\epsilon}{|y_\epsilon-p_\epsilon|}.
\]

Differentiating squared distance along the segment from \(p_\epsilon\) toward any \(z\in B\) gives

\[
a_\epsilon\cdot z\le a_\epsilon\cdot p_\epsilon
<a_\epsilon\cdot y_\epsilon.
\]

Along a sequence \(\epsilon\downarrow0\), take a convergent subsequence of the unit vectors, with limit \(a\). For every \(z\in C\), passing to the limit yields \(a\cdot z\le a\cdot y\), and \(|a|=1\). Downward closure of \(C\) forces every coordinate of \(a\) to be nonnegative: a negative coordinate would make \(a\cdot(z-t e_j)\) tend to positive infinity as \(t\to\infty\), contradicting that upper bound. Equation (3.4) now gives

\[
H_\Gamma(a)\le a\cdot y,
\]

so \(y\) fails a defining strict inequality. This proves the exact projection identity

\[
PK=V_{\rm rad}.
\tag{3.6}
\]

It also proves that the target is nonempty, open, and convex. Alternatively, its openness follows directly by minimizing the continuous positive function \(H_\Gamma(a)-a\cdot y\) on the compact simplex \(a\ge0\), \(\sum a_j=1\). This argument explicitly includes the simplex faces with zero weights.

## 4. Every prescribed signed difference gives the entire target

Fix an arbitrary \(d\in\mathbb R^E\). On \(U_d\), set

\[
G_d(x)=PF(P^{\mathsf T}x+Qd).
\tag{4.1}
\]

Its values lie in \(V_{\rm rad}\) by (3.6). Its derivative is

\[
DG_d(x)=P M(P^{\mathsf T}x+Qd)P^{\mathsf T}.
\tag{4.2}
\]

For every nonzero \(\xi\in\mathbb R^{E\sqcup L}\), injectivity of \(P^{\mathsf T}\) and positivity of \(M\) give

\[
\xi^{\mathsf T}DG_d(x)\xi
=(P^{\mathsf T}\xi)^{\mathsf T}M(P^{\mathsf T}\xi)>0.
\tag{4.3}
\]

Thus \(G_d\) is a local real-analytic diffeomorphism. It is injective globally. For distinct \(x_0,x_1\in U_d\), put \(\xi=x_1-x_0\). The segment stays in \(U_d\), and

\[
\xi\cdot(G_d(x_1)-G_d(x_0))
=\int_0^1\xi^{\mathsf T}DG_d(x_0+t\xi)\xi\,dt>0.
\tag{4.4}
\]

We next prove properness into \(V_{\rm rad}\). Let \(C_0\) be any compact subset of that target, and consider vectors

\[
s=P^{\mathsf T}x+Qd,\quad x\in U_d,\quad
y=PF(s)\in C_0,\quad z=F(s).
\]

The cap logarithms have coordinatewise uniform upper bounds \(z_h\le U_h\). Let \(M_j^-\) be a lower bound for the \(j\)-th output coordinate on \(C_0\). At an edge \(e=\{h,h'\}\),

\[
z_h=y_e-z_{h'}\ge M_e^--U_{h'},
\qquad
z_{h'}\ge M_e^--U_h.
\tag{4.5}
\]

At an external leg \(l\), \(z_l=y_l\ge M_l^-\). Consequently all the vectors \(z\) lie in one fixed finite box. The uniform collapse estimate (1.1) then prevents any coordinate \(s_h\) from tending to zero. Equivalently, on this entire inverse image there is an \(\eta>0\) such that \(s_h\ge\eta\) for every flag.

The positive length vectors are also bounded above. To prove this, take a proposed unbounded sequence \(s^{(j)}\) in this inverse image, pass to a subsequence, and put

\[
T_j=\sum_hs_h^{(j)}\longrightarrow\infty,
\qquad a^{(j)}=s^{(j)}/T_j\longrightarrow a\ge0,
\qquad\sum_h a_h=1.
\tag{4.6}
\]

The fixed difference condition gives

\[
Da^{(j)}=d/T_j\longrightarrow0,
\qquad Da=0.
\]

By (2.2), there is a unique vector \(b\) with \(a=P^{\mathsf T}b\). More explicitly, \(b_e=a_{e,+}=a_{e,-}\) and \(b_l=a_l\). Therefore \(b\ge0\) and \(b\ne0\).

The box bounds allow a further subsequence with \(z^{(j)}=F(s^{(j)})\to z^*\); compactness of \(C_0\) gives \(y^*=Pz^*\in C_0\). Sum (1.2) over active vertices and set \(\kappa_* =\sum_{v:\mathcal H_v\ne\varnothing}\kappa_v\). Then

\[
0<\mathscr H(s^{(j)})-s^{(j)}\cdot z^{(j)}\le\kappa_*.
\]

After division by \(T_j\), homogeneity and continuity, including continuity on zero-weight faces, give

\[
\mathscr H(a)-a\cdot z^*=0.
\tag{4.7}
\]

Using \(a=P^{\mathsf T}b\) changes (4.7) into the exact equality

\[
H_\Gamma(b)=b\cdot y^*.
\tag{4.8}
\]

This contradicts the strict defining inequality at \(y^*\in V_{\rm rad}\) for the nonzero nonnegative weight \(b\). Thus the proposed unbounded sequence cannot exist.

We have shown that the inverse image of \(C_0\), expressed in \(s\), lies in a fixed closed box \([\eta,M]^n\). It is closed in that box because \(Ds=d\), continuity of \(PF\), and membership in the closed set \(C_0\) are closed conditions. The box is contained in the positive orthant. Hence this inverse image is compact, and (2.3) gives compactness of \(G_d^{-1}(C_0)\). This proves properness.

The image of \(G_d\) is nonempty and open by local invertibility. It is closed in \(V_{\rm rad}\): for a convergent sequence of image points whose limit belongs to \(V_{\rm rad}\), the sequence together with its limit is a compact subset of that target; properness supplies a convergent subsequence of preimages. The target is connected by convexity, so this nonempty open and closed image equals the entire target. Combined with (4.4), this proves

\[
G_d:U_d\overset{\sim}{\longrightarrow}V_{\rm rad}
\quad\text{is a real-analytic diffeomorphism for every }d\in\mathbb R^E.
\tag{4.9}
\]

## 5. The global analytic product and the exact fiber maps

Consider

\[
\Psi:\mathcal O\longrightarrow V_{\rm rad}\times\mathbb R^E,
\qquad \Psi(s)=(PF(s),Ds).
\tag{5.1}
\]

For each pair \((y,d)\), (4.9) gives exactly one \(x\in U_d\), and (2.3) gives exactly one positive \(s\). Thus \(\Psi\) is bijective.

Its derivative is nonsingular at every point. A vector \(v\) in its kernel satisfies \(Dv=0\), hence \(v=P^{\mathsf T}\xi\), and also \(PM(s)v=0\). Multiplying by \(\xi^{\mathsf T}\) gives

\[
0=(P^{\mathsf T}\xi)^{\mathsf T}M(s)(P^{\mathsf T}\xi),
\]

so \(\xi=0\) and \(v=0\). The dimensions agree because \(n=m+k\). The analytic inverse function theorem supplies local analytic inverses, and bijectivity makes them agree on every overlap. Therefore (5.1) is a global real-analytic diffeomorphism. Adding the untouched phase coordinates gives the precise map in Theorem A:

\[
\Theta(s,c)=(PF(s),c,Ds):
(0,\infty)^{\mathcal H}\times(S^1)^E
\overset{\sim}{\longrightarrow}
V_{\rm rad}\times(S^1)^E\times\mathbb R^E.
\tag{5.2}
\]

The numerical target is exactly the first two coordinates. In the fixed tangent frames,

\[
q_e=c_e\exp((PF(s))_e),\qquad
r_l=\exp((PF(s))_l).
\tag{5.3}
\]

Conversely, their moduli and phases recover \((y,c)\) uniquely. This uses precisely the circle-pairing convention in the packet, with \(c_e\in S^1\).

Fix \(y\in V_{\rm rad}\). The map \(F\) identifies the radial fiber with

\[
K_y=K\cap P^{-1}(y).
\tag{5.4}
\]

It is nonempty by (3.6), convex as the intersection of convex sets, and relatively open because \(K\) is open. The affine subspace \(P^{-1}(y)\) has dimension \(n-m=k\), so its nonempty relatively open subset \(K_y\) has that same dimension. The upper bounds together with the edge sums also bound every coordinate below as in (4.5), so this affine fiber is bounded in its cap-logarithm coordinates.

Here are the exact maps between its several coordinates:

\[
\begin{aligned}
\chi_y:K_y&\longrightarrow\mathbb R^E,
&\chi_y(z)&=D\bigl(F^{-1}(z)\bigr),\\
\chi_y^{-1}:\mathbb R^E&\longrightarrow K_y,
&\chi_y^{-1}(d)&=F\bigl(\Psi^{-1}(y,d)\bigr).
\end{aligned}
\tag{5.5}
\]

In (5.5), \(D\) is the difference matrix acting on the vector returned by the inverse radius map. These maps are mutual real-analytic inverses by (5.1). Equivalently, write

\[
z=Jy+Q\tau,\qquad\tau=Dz.
\tag{5.6}
\]

This is the unique affine parametrization of \(P^{-1}(y)\). Its allowed \(\tau\)-domain is open and convex, and the coordinate conversion is

\[
d=D\bigl(F^{-1}(Jy+Q\tau)\bigr).
\tag{5.7}
\]

For clarity, its ordinary derivative with respect to \(\tau\) is

\[
\frac{\partial d}{\partial\tau}
=\tfrac12D\,M(s)^{-1}D^{\mathsf T},
\qquad s=F^{-1}(Jy+Q\tau),
\tag{5.8}
\]

which is positive definite when \(k>0\). Formula (5.5), together with (4.9), proves that every signed squared-length difference vector occurs exactly once in this fiber.

## 6. The zero section and geodesic sewing

The full flat cylinder at flag \(h\) has coordinates \((u,t)\), with \(u\) of period \(2\pi\sqrt{s_h}\), \(t\ge0\), and metric \(du^2+dt^2\). Its pointed disk coordinate is

\[
w_h=\exp\bigl((-t+iu)/\sqrt{s_h}\bigr)
\]

up to the constant rotation fixed by the tangent frame. On its boundary write \(w_h=e^{i\theta_h}\). The cylinder and the matching hyperbolic boundary therefore have arclength element

\[
d\ell_h=\sqrt{s_h}\,|d\theta_h|.
\tag{6.1}
\]

The toric boundary pairing at an edge obeys

\[
\theta_{h'}=\arg c_e-\theta_h\pmod{2\pi}.
\tag{6.2}
\]

Pulling the arclength element from the second side back by (6.2) gives \(\sqrt{s_{h'}}|d\theta_h|\). Thus this pairing is an orientation-reversing boundary isometry exactly at \(s_h=s_{h'}\), equivalently \(d_e=0\). This calculation holds at every seam independently, including a seam joining two boundaries on the same core.

At equality, gluing the geodesic boundaries gives the usual smooth hyperbolic sewing: the Fermi metric on either side is \(dt^2+\cosh^2(t)\,du^2\), and after the arclength identification these are the two restrictions of the same even metric across \(t=0\). All the boundary circles are disjoint, so the construction applies simultaneously to every edge. Conversely, an equal-length geodesic sewing in these toric coordinates has \(Ds=0\). By (5.2), each numerical target \((y,c)\) has exactly one such point. Hence the zero section in the product is exactly simultaneous equal-length geodesic sewing.

## 7. The strong deformation retraction

Let \(\pi(s,c)=(PF(s),c)\). Define the section and deformation by

\[
\begin{aligned}
\iota(y,c)&=\Theta^{-1}(y,c,0),\\
R_u(s,c)&=\Theta^{-1}\bigl(PF(s),c,(1-u)Ds\bigr),
\qquad0\le u\le1.
\end{aligned}
\tag{7.1}
\]

The product diffeomorphism makes these maps defined on the entire stated source. Their identities are immediate substitutions:

\[
R_0=\mathrm{id},\qquad
R_1=\iota\circ\pi,\qquad
R_u\circ\iota=\iota,\qquad
\pi\circ R_u=\pi.
\tag{7.2}
\]

They prove the strong deformation-retraction and fiber-preservation assertions. The maps are jointly real analytic in the positive source variables, the phases in local circle charts, and \(u\); the same formula even extends to all real \(u\).

## 8. Variation of the marked normalization

Take a local marked parameter chart \(t\) for the fixed vertex surfaces, with analytic local tangent-frame choices. By background input 5, \(F(t,s)\) is jointly real analytic. Form

\[
\widehat\Psi(t,s)=(t,PF(t,s),Ds).
\tag{8.1}
\]

Its derivative is invertible: a kernel vector first has zero \(t\)-component because of the identity first coordinate, and its \(s\)-component then lies in the kernel already excluded in Section 5. For each fixed \(t\), Section 4 proves bijectivity onto the stated fiber \(V_{\rm rad}(t)\times\mathbb R^E\). It follows that (8.1) is a bijective local analytic diffeomorphism onto

\[
\{(t,y,d):y\in V_{\rm rad}(t),\ d\in\mathbb R^E\}.
\]

The latter is open because it is the image of a local diffeomorphism. Its local inverses agree by uniqueness, proving the claimed joint real analyticity. Adding the phases and using (7.1) proves the same statement for the section and deformation. This argument uses neither parameter derivatives of \(H_v\) nor estimates uniform over a noncompact normalization space.

## 9. Exact tangent-frame transitions

Write the old nonzero tangent frame at flag \(h\) as \(e_h\), and let

\[
e'_h=\alpha_h e_h,\qquad\alpha_h\in\mathbb C^*.
\]

Let \(f_h:\mathbb D\to D_h\) be the normalized cap map, so \(f_h'(0)=r_h e_h\) and \(w_h=f_h^{-1}\). The normalized cap map in the new frame is explicitly

\[
f'_h(\zeta)=f_h\bigl((\alpha_h/|\alpha_h|)\zeta\bigr).
\]

Its derivative and inverse give

\[
r'_h=\frac{r_h}{|\alpha_h|},\qquad
w'_h=\frac{|\alpha_h|}{\alpha_h}w_h.
\tag{9.1}
\]

For the same actual boundary pairing,

\[
c'_e=c_e\frac{|\alpha_h|}{\alpha_h}
               \frac{|\alpha_{h'}|}{\alpha_{h'}},\qquad
q'_e=\frac{q_e}{\alpha_h\alpha_{h'}}.
\tag{9.2}
\]

The last equality agrees exactly with expressing the same tensor in the new tensor frame \(e'_h\otimes e'_{h'}\).

Put \(b_h=\log|\alpha_h|\) and let \(\chi_e=(|\alpha_h|/\alpha_h)(|\alpha_{h'}|/\alpha_{h'})\). Then the complete coordinate transitions are

\[
F'=F-b,\qquad H'_v(a)=H_v(a)-a\cdot b|_v,
\qquad H'_\Gamma(a)=H_\Gamma(a)-a\cdot Pb,
\tag{9.3}
\]

and

\[
(s,c)\longmapsto(s,\chi c),\qquad
(y,c,d)\longmapsto(y-Pb,\chi c,d).
\tag{9.4}
\]

Here products of phases are coordinatewise. The transformations of \(H\) follow because every admissible disk radius changes by the factor in (9.1); taking a supremum commutes with subtracting the fixed linear functional. Thus \(V'_{\rm rad}=V_{\rm rad}-Pb\). Substitution into (5.2) proves a commuting diagram for the product diffeomorphism. The difference vector is unchanged, so (7.1) commutes with the transition as well. These formulas remain analytic when the nonzero \(\alpha_h\) vary analytically with the local normalization parameters.

## 10. Orientations, graph relabellings, and finite stabilizers

Reversing the chosen orientation of an edge multiplies its coordinate in \(D\) and in \(d\) by \(-1\), while preserving \(P\), \(y\), and the pairing phase. Multiplication by \(1-u\) commutes with that sign change.

For a graph relabelling \(\sigma\), let \(U\) be its flag permutation matrix, \(W\) its edge-and-leg permutation matrix, and \(C_\sigma\) its phase permutation. Let \(R\) be its signed edge permutation, with the sign determined by whether \(\sigma\) carries the old chosen edge orientation to the new chosen orientation. Then, exactly,

\[
P'U=WP,\qquad D'U=RD.
\tag{10.1}
\]

After transporting the marked surfaces and tangent frames by the corresponding biholomorphisms, naturality of the canonical caps gives \(F'(Us)=UF(s)\). A branch exchange leaves the product equation \(w_hw_{h'}=c_e\) unchanged. Hence

\[
\Theta'(Us,C_\sigma c)
=\bigl(WPF(s),C_\sigma c,RDs\bigr).
\tag{10.2}
\]

Any additional frame changes are precisely (9.4). Equations (9.4) and (10.2) prove all asserted commutations. In particular, the retraction commutes with graph automorphisms because \(R((1-u)d)=(1-u)Rd\).

Now take a local chart with its finite stabilizer group \(G\). Write \(B\) for its numerical target chart, including normalization parameters and phases. The product coordinates give the exact action

\[
g\cdot(b,d)=(g\cdot b,R_gd),\qquad b\in B,
\tag{10.3}
\]

where \(R_g\) is the signed edge permutation determined above. The incidence action gives \(R_{g_1g_2}=R_{g_1}R_{g_2}\). Thus the quotient has the local vector-orbibundle model

\[
[B\times\mathbb R^E/G]\longrightarrow[B/G],
\tag{10.4}
\]

with a linear action on the fiber. Transition maps are the same signed linear maps; the frame transitions act trivially on the fiber. The invariant zero section and scalar multiplication therefore descend, as does (7.1).

For the underlying coarse spaces, the fiber over the orbit \([b]\) is exactly

\[
\mathbb R^E/G_b,\qquad G_b=\{g\in G:g\cdot b=b\}.
\tag{10.5}
\]

Indeed, any point over \([b]\) has a representative whose base is \(b\), and two such representatives are equivalent precisely through an element of \(G_b\). This identifies the coarse fiber without assigning vector addition to an orbit set.

An actual branch-exchange example realizes a nontrivial quotient. Take one genus-zero vertex with marked points \(0,1,\infty\), a single labelled loop whose flags are \(0\) and \(1\), and the remaining point as an inactive cusp. It is stable because \(-2+3=1>0\). Give the flags the frames

\[
e_0=\partial_z|_0,\qquad e_1=-\partial_z|_1.
\]

The involution \(f(z)=1-z\) fixes the cusp, interchanges the loop flags, fixes the edge label, and satisfies \(f_*e_0=e_1\), \(f_*e_1=e_0\). Use the finite quotient allowing this incidence automorphism of the loop. Uniqueness of the cores and normalized cap maps shows that \(f\) swaps the two cap-radius coordinates, preserves their sum, and preserves \(c\). It therefore fixes the base \((y,c)\), while its action on the single difference is

\[
d=s_0-s_1\longmapsto-d.
\]

The coarse fiber is

\[
\mathbb R/\{d\sim-d\}\ \,\cong\ [0,\infty),\qquad[d]\longmapsto|d|.
\tag{10.6}
\]

This is a homeomorphism, with continuous inverse \(t\mapsto[t]\). Addition from \(\mathbb R\) does not descend: \([1]=[-1]\), whereas the two representative sums \(1+1\) and \(-1+1\) give the distinct classes \([2]\) and \([0]\). Moreover this quotient topology is not the topology of any finite-dimensional real vector space. Dimension zero would be a point. In dimension one, deleting any point disconnects the vector space, whereas deleting the endpoint of \([0,\infty)\) leaves a connected space. In dimension at least two, deleting any one point leaves the vector space connected, whereas deleting an interior point of \([0,\infty)\) disconnects it. This proves the coarse-fiber clause through its explicit quotient map. With a labelling convention that fixes every flag pointwise, this particular branch exchange is excluded; formula (10.5) gives the applicable coarse fiber for that convention as well.

## 11. Adversarial checks completed before freezing

| Potential failure | Check and resolution |
|---|---|
| No active flags | Section 2 identifies every relevant space and map with a point; parameter variation is the identity on the parameter chart. |
| Edges absent, legs present | \(P=I\), \(\mathbb R^E\) is a point, and the result is precisely the product radius diffeomorphism. |
| Legs absent | All coordinates and all estimates use paired flags only; no external lower bound is invoked. |
| Loop flags on the same vertex | The two flags remain distinct columns of \(P,D\); (2.1) holds, and positive definiteness is used on the complete vertex Hessian, including its mixed entries. |
| A very large prescribed positive or negative difference | \(U_d\) is nonempty for every real \(d\), and the proof uses the fixed equality \(Ds=d\) only through \(D(s/T)\to0\); it imposes no smallness requirement. |
| Compensating divergence of the two cap logarithms | Each has its own uniform upper bound, so a fixed lower bound on their sum bounds each separately below by (4.5). |
| One length tends to zero while others diverge | The collar estimate is uniform in every other coordinate, and the box bound excludes this escape. |
| Large lengths concentrate at only some vertices or seams | The normalized vector may have zero entries. Continuity of \(\mathscr H\) on the closed cone, not only its interior, is used in (4.7). |
| Hidden monotonicity of mixed radius derivatives | None is used. The required positivity is the full quadratic-form identity (4.3). |
| A strict-support intersection fails to be open | Section 3 proves it is the open linear image \(PK\), and also supplies the compact-simplex argument using support continuity. |
| A support function merely bounds the projected domain without determining it | Equations (3.2)–(3.4) prove exact supports, and the nearest-point separation argument proves the reverse inclusion in (3.6). |
| Local invertibility is mistaken for surjectivity | Section 4 proves properness using the uniform area defect and treats both zero-length and unbounded-length escape; open-and-closed image then proves surjectivity. |
| Separate inverses for fixed \(d\) fail to vary analytically with \(d\) | Section 5 proves invertibility of the full derivative of \((PF,D)\), and Section 8 repeats the argument with normalization parameters. |
| Radius differences are confused with squared-length differences | Formulas (5.5)–(5.8) give their exact conversion. The product coordinate is always \(Ds\). |
| A frame rotation changes the phase but is omitted from naturality | Equations (9.1)–(9.4) include both modulus and phase transformations and recover the exact intrinsic tensor transition. |
| A loop-branch exchange is treated as trivial on the vector coordinate | Its action is \(d\mapsto-d\); the actual quotient is calculated in (10.6). |
| A coarse quotient is assigned vector addition | Formula (10.5) identifies its orbit space, and the representative-sum calculation exhibits the failure of descended addition. |
| The corrected exhaustive-disk uniqueness scope of R2 is lost | The argument invokes no Jenkins–Strebel uniqueness result; the scope restriction is recorded in Section 1. |

All assertions of Theorem A have therefore been established from the statement packet and the exact audited background inputs listed in Section 1: the global product, its numerical target, the convex cap-logarithm fibers and their dimensions, the occurrence and uniqueness of every signed difference, the geodesic zero section, the strong fiber-preserving deformation, local real-analytic parameter variation, all stated equivariances, and the vector-orbibundle and coarse-fiber descriptions.

## 12. Exposure and freeze protocol

The first textual read was the statement-only packet. The next textual source was R2, whose complete file was requested once; that tool output was truncated, and subsequent searches and range reads were restricted to that same allowed file. The target manuscript and its proof were not searched. No web search, external citation lookup, previous-review read, or other-agent proof read was used. Root messages requested completion of the indexing, frame-change, and finite-quotient obligations; they supplied no target-proof text. The mathematical coordinate formulas sent back to root had already been derived here.

The first explicitly recorded clock during the reconstruction was `2026-12-07 03:03:33 UTC`; the first packet and R2 reads occurred before that observation. Source hashes were recorded at `2026-12-07T03:06:14.699262+00:00`. These observations are recorded as bounds where exact event timestamps were not captured; no earlier timestamp is invented. The machine receipt records the exact freeze time and final proof hash. Any comparison with the target manuscript must begin after that receipt, and must be recorded separately without rewriting this frozen proof.
