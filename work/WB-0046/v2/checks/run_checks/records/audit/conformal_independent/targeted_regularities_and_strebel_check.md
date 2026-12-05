# Targeted regularity and Jenkins–Strebel source check

**GPT-6 Astra Pro; 2 December 2026. A separate reasoning-effort setting is not exposed. No human or formal verification.**

## 0. Status and change of checking role

This document records a **subsequent targeted check**. After completing the earlier statement-only reconstruction, I received explicit authorization to read:

- `source/held_back/E_IVB_CAP_V2/paper.tex`, specifically the analytic-variation lemma and weighted-extremum proposition;
- `source/literature/works/0804.0605/Triang-submitted.tex`;
- `external/beltrami_source/main.tex`;
- the relevant published Arbarello–Cornalba material.

No assertion of continued blindness is made. I did not edit the manuscript or global records. The earlier independent reports retain their original scope; this later check supplies the resolution of the gate they identified.

**Verdict:** the analytic-family gate is closed by the argument below, with the standard analytic smooth representative construction for local Fenchel–Nielsen families made explicit. The manuscript's reflected-Beltrami and deck-conjugacy argument is mathematically sound. Two details should be stated rather than left implicit: the starting analytic smooth representatives exist before the collar cutoff correction, and derivatives at filled punctures are obtained by Cauchy integration on a fixed circle, not merely by Sobolev convergence on the punctured surface. No further unsolved analytic assertion was found after supplying those details.

The source check also yields a shorter, direct all-genus citation for the weighted extremum: Arbarello–Cornalba **Theorem 33 and Lemma 35**, with **Theorem 36** explicitly recording the zero-weight convention. Lemma 26 by itself is not a literal theorem about the double-pole metric because its earlier definition of admissibility requires finite area.

## 1. Precise analytic statement

Fix a positive active vector \(x^0\) and a fixed set of inactive cusp ends. On a sufficiently small real parameter neighborhood \(U\) of \(x^0\), there are:

1. a fixed differentiable punctured surface \(S\), with fixed disk ends and fixed collar neighborhoods of their seams;
2. an analytic family \(J_x\) of smooth complex structures on \(S\), with \(J_x=J_{x^0}\) on those collars and on fixed neighborhoods of all punctures;
3. real-analytic conformal identifications
   \[
   H_x:(S,J_x)\longrightarrow (X\setminus P,J_X)
   \]
   in the prescribed marking class;
4. normalized cap embeddings, obtained by restricting \(H_x\) to the fixed disk ends, which are real analytic in the parameter and holomorphic on fixed neighborhoods of the closed unit disk, after local domain coordinates are chosen.

The pushforward of the piecewise flat/hyperbolic metric is \(C^{1,1}\) spatially, smooth on either side of each seam. Its first parameter variation is continuous across the seam and has smooth one-sided derivatives. The cap radii and cap boundary parametrizations are real analytic. The same construction supplies analytic local cusp coordinates at inactive marks.

The point requiring care is not a global second derivative across a moving seam. No such derivative is needed or asserted.

## 2. Analytic representatives and conformally fixed collars

Mondello's finite-stratum real-analytic inverse gives an analytic map from \(x\in U\) into the appropriate marked hyperbolic Teichmüller stratum. A local Fenchel–Nielsen construction realizes this as a spatially smooth family of hyperbolic metrics on a fixed differentiable core, real analytic in \(x\) in every finite smooth norm on compact subsets. This representative statement is standard and can be seen concretely: choose a fixed pants decomposition; construct its finitely many hyperbolic pieces from analytic polygon/isometry data; truncate fixed cusp ends in their standard coordinates; choose maps of the resulting compact pieces matching the side identifications; and interpolate coordinate displacements with spatial cutoffs fixed independently of the parameter. All target polygon charts and side isometries are real analytic in their finite-dimensional hyperbolic data. Fixed cutoffs therefore preserve parameter analyticity. For small parameter changes the maps remain diffeomorphisms. The untruncated cusp ends are reattached by their standard conformal coordinates.

This supplies the starting family before the collar adjustment. The phrase “use the identity outside those charts” in the manuscript must be read relative to that pre-existing family of representatives, not as an identification of unrelated geometric cores without first choosing representatives.

Near active boundary \(i\), put \(\lambda_i=\sqrt{x_i}\) and choose a conformal coordinate \(\zeta=u+iy\), with \(u\) of period \(2\pi\lambda_i\). The hyperbolic and flat metrics are

\[
g_x=\sec^2y\,|d\zeta|^2\quad(y\le0),
\qquad
g_x=|d\zeta|^2\quad(y\ge0).
\]

If \(\lambda_i'=b\lambda_i\), the identification \((u,y)\mapsto(bu,by)\) pulls the new metric back to

\[
b^2\sec^2(by)|d\zeta|^2\quad(y\le0),
\qquad b^2|d\zeta|^2\quad(y\ge0).
\]

Thus the complex structure is unchanged on both sides of the seam. The unit cap coordinate

\[
w=\exp((-y+iu)/\lambda_i)
\]

is also unchanged by this identification. Shrink the parameter neighborhood so that a fixed collar width works throughout. Modify the original family of representatives on somewhat larger collars by fixed-cutoff coordinate displacements to agree with these explicit identifications on the smaller collars. This is a local adjustment of maps close to the identity; its differential stays invertible after shrinking \(U\). Choose standard conformal identifications on fixed cusp neighborhoods as well.

The resulting Beltrami family \(\mu_x\), measured relative to \(J_{x^0}\), is spatially smooth, real analytic in the parameters, zero near the seams and punctures, and supported in a fixed compact subset of \(S\). In particular it is analytic into \(L^\infty\) as well as into every finite local \(W^{l,\infty}\) space. Its uniform norm is bounded by some \(k<1\).

The fact that the grafted **metric** is merely \(C^{1,1}\) does not obstruct this step: in the conformal collar its complex structure is the fixed standard complex structure, so its Beltrami coefficient is actually smooth there.

## 3. Application of the exact Beltrami theorem

Uniformize the reference punctured surface by \(\pi:\mathbb H\to S\), with deck group \(\Gamma\subset\operatorname{PSL}_2(\mathbb R)\). Lift \(\mu_x\) to \(\mathbb H\). Extend it to the lower half-plane by Schwarz reflection,

\[
\widehat\mu_x(z)=
\begin{cases}
\mu_x(z),&\Im z>0,\\
\overline{\mu_x(\bar z)},&\Im z<0.
\end{cases}
\]

The values on the real axis are immaterial. Lifting is bounded linear in the relevant norms, and reflection is bounded real-linear. Consequently \(x\mapsto\widehat\mu_x\) is real analytic in \(L^\infty(\mathbb C)\) and locally in \(W^{l,\infty}(\mathbb H)\). It admits a local complexification in these spaces. Reflection need not preserve holomorphic dependence on an already complex parameter; that is not being asserted. We first form a real-analytic family and then complexify it.

Choose \(p>2\) sufficiently close to two that \(kN_p<1\), where \(N_p\) is the norm of the Beurling transform. After slightly shrinking the complexified neighborhood, El Emam–Sagman Theorem A applies for every required finite \(l\). It gives real-analytic dependence of the normalized solutions \(f_x\) in \(W^{l+1,p}_{\rm loc}(\mathbb H)\). Sobolev embedding supplies analytic dependence in every prescribed finite \(C^r\) norm on compact subsets. Equivalently, one can use their explicit \(C^\infty\) corollary following the proof of Theorem A.

Normalize \(f_x\) to fix \(0,1,\infty\). For real \(x\), \(\overline{f_x(\bar z)}\) has the same coefficient and normalization, so uniqueness implies that it is \(f_x\). Thus \(f_x\) preserves the real line and maps \(\mathbb H\) to itself, the latter choice following by continuity from the identity. The manuscript uses the unit disk rather than \(\mathbb H\); the same reasoning works with reflection \(z\mapsto1/\bar z\), which interchanges zero and infinity and fixes one, so the normalized uniqueness argument still applies.

No spatial regularity of \(\widehat\mu_x\) across the real line is required: Theorem A is used with \(\Omega=\mathbb H\), while only the global \(L^\infty\) bound is needed outside \(\Omega\).

## 4. Analytic identification with the fixed marked target

For \(\gamma\in\Gamma\), invariance of the lifted coefficient implies that

\[
\rho_x(\gamma)=f_x\gamma f_x^{-1}
\]

is a conformal automorphism of \(\mathbb H\). Its Möbius coefficients depend real analytically on \(x\): choose three distinct interior points \(z_1,z_2,z_3\); the map is uniquely determined by the analytic triples

\[
f_x(z_j)\longmapsto f_x(\gamma z_j),\qquad j=1,2,3.
\]

In particular there is no need to evaluate \(f_x\) at ideal boundary points in order to prove analyticity of \(\rho_x(\gamma)\).

The punctured stable surface has non-elementary deck group. Choose three hyperbolic elements whose attracting fixed points \(b_1^0,b_2^0,b_3^0\) are pairwise distinct. Their images under \(\rho_x\) remain hyperbolic nearby, and their attracting fixed points \(b_j(x)\) depend real analytically on \(x\), by the analytic implicit-function theorem at the simple roots of their Möbius fixed-point equations. Let \(A_x\) be the unique Möbius transformation taking \(b_j(x)\) to \(b_j^0\) for all three \(j\). It is real analytic and preserves \(\mathbb H\) for real \(x\).

Because all \((S,J_x)\) have the same **marked** conformal structure, for each \(x\) there exists a conformal marked identification with \((S,J_{x^0})\). A lift conjugates \(\rho_x(\gamma)\) to \(\gamma\) for every labelled \(\gamma\), after the harmless deck adjustment fixing the marking representative. Any such conjugacy takes each attracting fixed point \(b_j(x)\) to \(b_j^0\), so it must equal \(A_x\). Hence

\[
A_x\rho_x(\gamma)A_x^{-1}=\gamma\qquad(\gamma\in\Gamma).
\]

The maps \(A_xf_x\) therefore descend to the required analytic marked conformal maps \(H_x:(S,J_x)\to(S,J_{x^0})\). There is no circular assumption that an analytic family of marked conformal maps already existed: their pointwise existence follows from the fixed Teichmüller class, and the three-fixed-point construction proves their analytic dependence. The centralizer of the non-elementary group is trivial, equivalently a conformal automorphism in the identity marking class is trivial, so the normalization introduces no residual ambiguity.

This argument works for the three-punctured sphere as well. Its group has no nonperipheral simple closed geodesic, but it does have hyperbolic group elements with distinct fixed points; simplicity of the chosen group words is unnecessary.

## 5. Caps, puncture derivatives, and moving-seam differentiation

The maps \(H_x\) are holomorphic in the fixed cap and collar coordinates because \(\mu_x=0\) there. Their restrictions give cap embeddings and real-analytic parametrizations of the seam circles. A slightly wider fixed collar exists, so Cauchy's formula gives analytic dependence of every complex derivative on a narrower collar.

At a puncture, the marked map extends holomorphically across the filled point and sends it to the fixed labelled point. To obtain analytic dependence of its Taylor coefficients, choose a fixed small circle in the end on which a fixed target coordinate is valid. The map and all parameter derivatives on that circle are already analytic by the preceding compact-subset result. Cauchy coefficient integrals then give analytic dependence at the filled point, including the nonzero first derivative. This extra step is necessary: local Sobolev dependence on a punctured surface alone would not mention the filled-point derivative.

Normalize each cap-coordinate derivative to be positive in its tangent frame. The modulus and phase of a nonzero analytic complex-valued function are real analytic locally. The inverse cap coordinate is analytic by the local holomorphic inverse theorem with parameters. Therefore the radii, coordinate germs, and boundaries have the asserted analytic dependence.

To check the transmission assertion, use the common collar to extend the flat expression and the hyperbolic expression smoothly a little beyond their respective sides. In fixed target coordinates write their log densities as \(u_x^+\) and \(u_x^-\), and let \(z_x\) be a point of the moving seam. The explicit collar formulas give

\[
(u_x^+-u_x^-)(z_x)=0,
\qquad \nabla(u_x^+-u_x^-)(z_x)=0.
\]

Differentiating the first identity gives

\[
\delta u^+-\delta u^-+
\nabla(u^+-u^-)\cdot\delta z=0,
\]

so the first variation has equal traces. Each side is smooth up to the seam, giving its smooth one-sided normal derivatives. Differentiating the second identity yields precisely the second-derivative-jump/normal-velocity term used in the energy computation. One must not replace that identity by equality of the one-sided derivatives of the first variation.

At an inactive cusp, the same construction gives a varying holomorphic coordinate \(q_x(z)=b_xz+O(z^2)\), with \(b_x\ne0\) analytic in the parameter. Differentiating

\[
g_x=\frac{|dq_x|^2}{|q_x|^2(\log|q_x|)^2}
\]

gives the decay and vanishing cusp boundary terms stated in the independent audit. This completes the exact regularity needed for the local energy and global radius-domain proofs.

## 6. Genuine Arbarello–Cornalba hypotheses

I checked both the author PDF and the publisher PDF. The relevant printed pages are as follows.

| Source item | Printed page | Exact role |
|---|---:|---|
| Equation (9), reduced modulus | 123 | \(\dot M_v=\log R/(2\pi)\), for a specified nonzero tangent vector; the conformal radius itself is defined on p. 122 |
| Finite-area admissibility, equation (15) | 131 | Earlier holomorphic-differential convention; at most simple puncture poles |
| Lemma 26 | 141–143 | Length extremality for that finite-area admissible differential |
| Definition 31 | 149 | Meromorphic admissibility: at most simple poles at omitted punctures, negative double poles at distinguished points in the surface |
| Theorem 33 | 150 | Unique **disk-only** meromorphic JS differential; hypothesis \(\chi(S\setminus\{x_i\})<0\), not \(3g+n-3>0\) |
| Lemma 35 | 155 | Weighted reduced-modulus inequality and the strict equality case for those meromorphic disks |
| Theorem 36 | 155 | Explicit zero-weight restatement on a compact marked surface |

### Why Lemma 26 is not the best direct citation

The earlier admissibility convention requires finite \(\int|q|\), so a differential with double poles does not literally satisfy it. My first audit described an extension of its annular-cover argument; that extension is unnecessary here. Lemma 35 is the precise published meromorphic replacement and explicitly includes the strict equality characterization needed for the kernel-limit argument.

### All stable types and zero weights

Extend the active weight vector by zero at every inactive mark. Let \(J=\{i:a_i>0\}\), \(Y=P\setminus\{p_i:i\in J\}\), and \(S=X\setminus Y\). Then

\[
\chi\bigl(S\setminus\{p_i:i\in J\}\bigr)
=\chi(X\setminus P)=-\kappa<0.
\]

Use the positive circumference parameters \(L_i=2\pi\sqrt{a_i}\) in Theorem 33. Its residues are \((L_i/(2\pi i))^2=-a_i\), and Definition 31 supplies the at-most-simple poles at \(Y\). Its disk-only condition is essential: prescribed double-pole coefficients alone should not be advertised as uniqueness among all possible JS differentials with additional finite annuli. Theorem 36 explicitly places the zero-weight marks on the marked critical graph, permitting simple poles, regular bivalent marked points, or zeros there. Its function \(h\) is normalized so the printed quadratic residue is \(-[h/\pi]^2\); if that statement is used directly, take \(h(p_i)=\pi\sqrt{a_i}\). Using Theorem 33's actual circumferences avoids this extra convention.

Lemma 35 gives

\[
\sum_{i\in J}L_i^2\dot M_{v_i}(\Omega_i\setminus\{p_i\})
\le
\sum_{i\in J}L_i^2\dot M_{v_i}(D_i\setminus\{p_i\}),
\]

with equality exactly when every \(\Omega_i=D_i\). Since \(L_i^2\dot M_{v_i}=2\pi a_i\log R_i\), division by \(2\pi\) is exactly the manuscript's functional. Zero-weight active disks are inserted after shrinking positive disks, so the positive-only maximum equals the full-system supremum \(H(a)\).

### A small bookkeeping issue in the source proof

The proof of Theorem 33 occasionally writes its doubling calculation in compact-surface language, even though its statement allows omitted punctures. For \(m=|Y|\) and \(q=|J|\), the actual double has genus \(2g+q-1\) and \(2m\) punctures, with Euler characteristic

\[
\chi(\widehat R)=2(2-2g-m-q)<0.
\]

Theorem 25 applies to finite-type surfaces with negative Euler characteristic, so this is the correct bookkeeping when some weights vanish. In particular there is no need to impose \(2g-2+q>0\) after forgetting the zero-weight marks. The explicit Theorem 36 confirms this intended convention. This observation is a clarification of the source proof, not an extra assumption imposed on the manuscript.

## 7. Recommended manuscript adjustments

1. At the start of the regularity proof, specify that one has chosen spatially smooth, parameter-analytic representatives of the hyperbolic family on a fixed differentiable core using the local Fenchel–Nielsen construction; the cutoff maps then modify those representatives.
2. In the Beltrami passage, mention that smoothness is only required inside the covering half-plane/disk, not across the reflection circle, and choose \(p>2\) with \(kN_p<1\) if using finite Sobolev norms.
3. Add the fixed-circle Cauchy argument for derivatives at the filled punctures.
4. Replace the Liu-plus-three-puncture covering proof by Theorem 33, Lemma 35, and the explicit zero-weight convention. A ready-to-use proof is in `weighted_extremum_source_paragraph.tex`.
5. In the definition of the unique limiting differential, make the disk-only/critical-graph-complement property part of the uniqueness specification, rather than suggesting that residues alone suffice among arbitrary JS differentials.

## 8. Independence and future referee suitability

I am **not suitable as the requested fresh referee uninvolved in authorship**. I independently reconstructed several arguments, supplied a new finite-jet proof, proposed proof wording, and have now read the relevant merged manuscript passages. I remain suitable for a disclosed targeted consistency, normalization, or source-coverage check. A genuinely fresh automated referee should be a new instance that has not inherited these proof derivations or authoring interactions, should receive a frozen source snapshot and the claims to assess, and should have its own exposure/scope record. That would still be a same-model automated check, not a human or model-diverse review.

## 9. References

Arbarello, E., & Cornalba, M. (2010). Jenkins–Strebel differentials. *Rendiconti Lincei—Matematica e Applicazioni, 21*(2), 115–157. https://doi.org/10.4171/RLM/564 . Author PDF: https://mate.unipv.it/cornalba/papers/RLM_10.pdf . Publisher PDF: https://ems.press/content/serial-article-files/39689 .

El Emam, C., & Sagman, N. (2025 version). *Holomorphic dependence for the Beltrami equation in Sobolev spaces* (arXiv:2410.06175v2). https://arxiv.org/abs/2410.06175 . Checked the provided TeX, including exact Theorem A hypotheses and the subsequent \(C^\infty\) remark. Bibliographic searches also return a 2026 Proceedings of the AMS publication, DOI 10.1090/proc/17402, but the primary publisher page did not open during this targeted check; the mathematical source used here is the checked author TeX/preprint.

Mondello, G. (2011). Riemann surfaces with boundary and natural triangulations of the Teichmüller space. *Journal of the European Mathematical Society, 13*(3), 635–684. https://doi.org/10.4171/JEMS/263 . https://arxiv.org/abs/0804.0605 . Checked the named author TeX, the grafting theorem, the Fenchel–Nielsen setup, and the analytic-representative discussion in the bijectivity proof.
