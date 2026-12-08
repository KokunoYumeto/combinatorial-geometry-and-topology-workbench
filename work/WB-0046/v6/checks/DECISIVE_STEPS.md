# Decisive steps, primary relationships, and adverse controls

## Status and exact artifact binding

This is a post-freeze, source-aware synthesis by **GPT-6 Astra Pro (OpenAI), ChatGPT Work**, prepared on **7 December 2026**. The effort selector is not exposed. It uses the final manuscript, actual primary sources, and the frozen reconstruction reports. It does not replace those reports or change their exposure histories.

The manuscript examined is next_version/grothendiecks_conformal_surgery_finite_cap_data_one_cut.tex, SHA-256 **9feaa8e02cb6450e07dfb5521d25ccc9f96163dc4b29f08332c37429d9677587**. Its compiled PDF has SHA-256 **ee16393c7ac02f7c7af19ddcfc5cabe95c6b66f232e66afa849a1f3cbb4cd9f3**. This binding includes corrections M1 and M2. Earlier bindings remain historical.

The pristine statement-only reconstruction of Theorem A is **FRESH_FINITE_CAP_REPROOF.md**. The earlier **BLIND_FINITE_CAP_AND_ADDITIONS_REPROOF.md** contains a complete independently derived argument, but recorded incidental target exposure occurred before freeze. That qualification applies to its proofs of Propositions 11.1 and 11.2. The statement-only one-cut reconstruction is **BLIND_ONE_CUT_REPROOF.md**; it was frozen before the worker's subsequent source-aware referee work. This synthesis read the relevant arguments after their freezes and claims no new blind status.

The full source and history audit is **PRIMARY_SOURCE_AND_HISTORY_REVIEW.md**, with SOURCE_USE_VERIFICATION.tsv, BIBLIOGRAPHY_SOURCE_VERIFICATION.tsv, and PRIMARY_RETRIEVAL_RECEIPTS.json. The final line binding is POST_M2_FINAL_CITATION_LINE_BINDING.tsv. There are **20 bibliography keys, 66 citation commands, and 68 individual key uses**. This report makes no universal absence or priority claim.

## 1. Theorem A: a finite normalized cap jet reconstructs the lengths

### Decisive identities and reconstruction

Fix the pointed surface \((X,D)\), a coordinate \(z\) at the observed positive cap, and \(\kappa=2g-2+n>0\). Its normalized coordinate \(h=z+O(z^2)\) satisfies

\[
P=S(h)+A(h'/h)^2,\qquad
A=\frac{1+(\ell/(2\pi))^2}{2}.
\]

The power developing coordinate on a positive end and the logarithmic developing coordinate at a cusp derive the corresponding coefficient at every marked end. In particular every \(A_i\ge1/2\), with equality exactly for a cusp. These coefficients at the unobserved marks are essential.

An \(N\)-jet determines the Laurent coefficients of both terms through exponent \(N-3\). A remainder \(O(z^{N+1})\) in \(h\) gives \(O(z^{N-2})\) in its Schwarzian and in \((h'/h)^2\). Put \(L=K_X^2(2D)\), so \(\deg L=2\kappa\), and \(V=H^0(X,L)\). With the observed length fixed, the connection difference has section vanishing order at least \(N\); \(N=2\kappa+1\) therefore annihilates it.

For the unknown length, the decisive additional object is

\[
\mathcal T(P,q,k)=
\left(Pq^2-\frac12qq''+\frac58(q')^2-kq^3\right)(dz)^6
\in H^0(X,K_X^6(6D)).
\]

Its transformation law follows from the actual natural coordinate \(v'=\sqrt q\):
\[
S(v)=\frac{q''}{2q}-\frac58(q'/q)^2.
\]
The difference \(P-S(v)\) is a quadratic differential. Multiplication by \(q^2(dz)^4\) gives the displayed sixth differential, whose polynomial expression extends across zeros. Its degree is \(6\kappa\).

A kernel vector \((q,\delta)\) of the finite coefficient map satisfies \(q=\delta(h'/h)^2+O(z^{N-2})\). For \(\delta\ne0\), set \(k=(A-1/2)/\delta\). The model term makes \(\mathcal T\) vanish identically locally; the error gives section vanishing order at least \(N\). At \(N=6\kappa+1\), degree forces \(\mathcal T=0\) globally.

The resulting identity cannot hold for nonzero \(q\). At an unmarked zero of order \(m>0\), it would force a double pole of \(P\) with coefficient \(-m(m+4)/8\). At a mark where \(q\) has order \(m\ge-1\), it would require coefficient \(3/8\) for \(m=-1\), or a nonpositive coefficient for \(m\ge0\). These contradict the actual regularity and \(A_i\ge1/2\). Thus \(q\) would have exact double poles at every mark and no other zero, producing a nowhere-zero section of the positive-degree bundle \(K_X^2(2D)\). This proves injectivity.

Choose the all-cusp reference connection \(P_0\) and a basis \(Q_j=q_j(dz)^2\) of \(V\). For the jet polynomial \(H_N\), solve
\[
\sum_j[z^r]q_j\,u_j-[z^r](H_N'/H_N)^2 A
=[z^r]\bigl(S(H_N)-P_0\bigr),
\quad r=-2,\ldots,N-3.
\]
There are exactly \(N\) equations. The actual canonical connection supplies existence; the kernel calculation supplies uniqueness over all complex solutions. Recover every length by \(\ell_i=2\pi\sqrt{2A_i-1}\), using the nonnegative root. The reference connection and basis belong to the fixed surface specified in the theorem.

Equal connections identify developing maps by a single Möbius postcomposition, through the common second-order ODE. Mondello's marked uniqueness identifies the cores. Extending an isometry over a full cylinder gives \(w\mapsto e^{2\pi i s_0/\ell}w\). The resulting conformal self-map of the fixed pointed surface is isotopic to the identity and hence is the identity: its lift centralizes the nonabelian punctured-surface uniformizing group, while the centralizer of any nonidentity element of \(\mathrm{PSL}_2(\mathbb R)\) is abelian. This identifies the actual embedded caps, beyond their local germs.

### Primary relationship and hypothesis use

The global input is Mondello, *Riemann surfaces with boundary and natural triangulations of the Teichmüller space*, JEMS 13 (2011), Theorem 5.4, p. 660. Full cylinders appear in §5.4, pp. 659–660; mixed positive/zero lengths appear in §5.5, p. 661. The actual PDF is /tmp/paper2_source_audit/Mondello_published/source.pdf. This is the corrected title recorded in the fresh packet receipt.

Fırat, JHEP 08 (2021) 035, p. 14, (3.11)–(3.14), supplies the three-end connection comparison, with the exact conversion \(A_i=(1+\lambda_i^2)/2\), \(\lambda_i=\ell_i/(2\pi)\). The arbitrary-surface reconstruction additionally uses the global degree and kernel arguments above.

Stability gives positive degree and the nonabelian uniformizing group. The observed cap has positive length; other ends may be cusps. Local proof locators are **FRESH_FINITE_CAP_REPROOF.md**, §§3–9, particularly (5.1)–(5.7), (6.1)–(6.7), (8.3), and (9.1)–(9.4).

### Adverse controls and limits

On the actual three-marked sphere, prescribe lengths \((2\pi,2\pi\sqrt{1+2s},2\pi\sqrt{1+2s})\), \(s\ge0\). The canonical cap at zero has
\[
h_s=z+\frac12z^2+\left(\frac38+\frac{s}{10}\right)z^3+O(z^4).
\]
Distinct actual objects have the same observed length and 2-jet, but different lengths and 3-jets. Thus the strict known-length bound \(2\kappa+1=3\) passes a genuine failure at order two.

The nonzero section \((dz)^6/(z-1)^6\) has section vanishing order exactly \(6\kappa=6\) at zero. This tests the strict degree inequality without claiming optimality of the unknown-length theorem. The family \(q=1/[z(z-1)]\), \(P_b=S(\int\sqrt q)+bq\), shares an entire normalized germ while its observed coefficient varies. Its other end coefficients are \(3/8\), directly violating the canonical lower bound. This verifies why every end is used. See the fresh proof, §§10.1–10.4.

The original finite-jets program checks local algebra, non-Möbius covariance, five Frobenius recovery cases, and false controls. It does not establish a uniform stability estimate, optimality of \(6\kappa+1\), or a universal divisor theorem by computation.

## 2. Theorem B: radius, global inverse, and tangent tensor

### The actual seam fixes the phase

Write \(\lambda=\ell/(2\pi)\), \(\xi=\lambda/2\). The developing coordinate \(f=i w^{i\lambda}\) has monodromy \(e^{-\ell}\) and pulls the hyperbolic metric back to
\[
\frac{\lambda^2|dw|^2}{|w|^2\cos^2(\lambda\log|w|)}.
\]
Thus \(|w|=1\) is the seam of length \(\ell\). Reflection fixes the cap diameter; the outgoing reflection arc to the cusp develops from \(i\) to \(-1\) in the upper half-plane, with lifted argument increasing from \(\pi/2\) to \(\pi\).

The three end coefficients determine the rational Schwarzian. Its hypergeometric solutions have \(a_\pm=(1\pm i\lambda)/2\). On the real interval \(0<x<1\), they satisfy \(\psi_-(x)=\overline{\psi_+(x)}\), while their Wronskian is \(-i\lambda\ne0\). A zero of either solution there would therefore be a common zero and would make the Wronskian vanish. Thus neither solution vanishes on the interval used for continuation. Comparing their ratio with the actual developing map gives \(f=i r^{-i\lambda}\psi_+/\psi_-\). The zero-balanced connection formula gives
\[
C_\lambda=\frac{\Gamma(1+i\lambda)}
{\Gamma((1+i\lambda)/2)^2},\qquad
\lambda\log r=2\,\operatorname{Im}\Log C_\lambda-\frac{\pi}{2}.
\]
The equality is real, fixed by the seam arc; monodromy alone would leave an integer phase ambiguity. Duplication gives
\[
r(\ell)=4\exp\!\left(\frac{\phi(\xi)-\pi/4}{\xi}\right),\quad
\phi(\xi)=\operatorname{Im}\!\left(\Log\Gamma(1+i\xi)
-\Log\Gamma(\tfrac12+i\xi)\right).
\]

For \(k(t)=(e^{t/2}+1)^{-1}\), the decisive global sign is
\[
\phi'(\xi)=\int_0^\infty k(t)\cos(\xi t)\,dt
=\xi^{-2}\int_0^\infty k''(s)(1-\cos(\xi s))\,ds>0.
\]
Here \(k''(s)>0\) for \(s>0\). The independent proof derives the equality using \(k(t)=\int_t^\infty(s-t)k''(s)\,ds\), and obtains \(\phi\to\pi/4\) by a sine-transform decomposition. Therefore \(0<\phi<\pi/4\) and
\[
\frac{d\log r}{d\xi}
=\frac{\pi/4-\phi+\xi\phi'}{\xi^2}>0.
\]
The endpoints are \(r\to0\) and \(r\to4\); at small length \(r\sim16e^{-\pi^2/\ell}\).

The tensor conversion pushes tangent vectors forward. From \(z=r w+O(w^2)\), one has \(\partial_w\mapsto r\partial_z\). Two caps give \(q=r(\ell)^2e^{i\theta}\). Its image is \(0<|q|<16\), its inverse is \(\ell=r^{-1}(\sqrt{|q|})\), \(\theta=\arg q\) modulo \(2\pi\), and its real Jacobian is \(2r^3r'>0\). A positive full twist has winding one.

### Primary relationship, controls, and scope

The gamma radius formula and leading constant have prior support in Fırat, SciPost Physics 15 (2023) 237: printed p. 11, (42)–(43); p. 22, (86)–(87); p. 24, (93)–(94). The actual PDF is /tmp/paper88_primary_sources/FiratTadpole_SciPost_via_INSPIRE.pdf. Equation (86) gives \(r=|dz/dw|\); the torus convention has its additional \(2\pi\) factor. The explicit sphere tangent map above fixes the present convention. Fırat 2021's relevant radius passages are pp. 22–24, (3.30)–(3.34), the locator repaired by C1.

DLMF 5.5.5 gives duplication; 5.9.16 gives the digamma integral with positive real parts; 15.4.21 gives the leading zero-balanced logarithm. The independent proof also checks the fuller expression in 15.8.10. Only the verified real interval is used for continuation. Public Radius Corollary 7.5 already identifies the radius-sixteen punctured disk; the checked argument here supplies the explicit inverse and global monotonicity in these conventions.

The dual differential \(dw=r^{-1}dz\) is a genuine normalization control. Substituting that reciprocal factor for a tangent vector would give \(r^{-2}\), contrary to the derivative pushforward and endpoint behavior. The value \(|q|=17\) is excluded; \(|q|=16\) is limiting and unattained. M2 below supplies an exact wrong-phase control.

Local proof locators are **BLIND_ONE_CUT_REPROOF.md**, §§1–5 and §§9–10. The original phase program samples special-function identities and ODE values. It does not prove the actual geometric seam choice, positivity for every length, or the global image through sampling.

## 3. Theorem C: the natural complex structure and the radial map

### The manuscript's decisive contradiction

The domain is \(\mathcal C=\mathcal T(S_{0,4})/\langle D_\alpha\rangle\), with \(\ell>0\), \(\tau\in\mathbb R\), and \(\theta=2\pi\tau/\ell\) modulo \(2\pi\). For \(h(\ell)e^{i\theta}\), continuity and strict monotonicity give an injective homeomorphism onto a round annulus. In the proof by contradiction, holomorphicity gives a holomorphic inverse. Conjugating rotations then gives the lifted maps
\[
T_s(\ell,\tau)=(\ell,\tau+s\ell).
\]
Wolpert's arclength convention is \(\omega(\partial_\tau,\cdot)=-d\ell\), hence \(\omega=d\ell\wedge d\tau\). Direct pullback gives \(T_s^*\omega=\omega\). The holomorphicity assumption also preserves \(J\), hence the Weil–Petersson metric determined by \(\omega\) and \(J\).

Brock–Margalit's Main Theorem makes the Weil–Petersson isometry group the image of the countable extended mapping class group. The distinct real maps \(T_s\) contradict this. The theorem explicitly includes \(S_{0,4}\), with kernel \(\mathbb Z_2\oplus\mathbb Z_2\).

The actual Wolpert author PDF is /tmp/paper88_primary_sources/Wolpert_1983_On_the_Symplectic.pdf: p. 215 fixes unit hyperbolic arclength, p. 228 fixes \(g=2\operatorname{Re}h\) and \(\omega(X,Y)=g(JX,Y)\), and p. 229, Lemma 4.1, gives \(\Omega(t_\alpha)=-d\ell_\alpha\). Brock–Margalit's actual v1 PDF, /tmp/paper88_primary_sources/BrockMargalit_v1.pdf, states its Main Theorem on p. 2.

### Independent adverse mechanism and exact complex maps

The frozen independent proof gives a complete second contradiction without the Brock–Margalit theorem. It identifies \(t=x+iy\in\mathbb H\) through the branched double cover \(\mathbb C/(\mathbb Z+t\mathbb Z)\) of the four-pointed sphere. The branch points are the four half-periods; periods on the elliptic curve give the inverse holomorphic parameter. The pure transformations used are \(t\mapsto t+2\) and \(t\mapsto t/(2t+1)\).

The presumed holomorphic twist flow centralizes the first and must act by \(t\mapsto t+2s\). Invariance under the second forces the Weil–Petersson metric to be \(K|dt|^2/y^2\), \(K>0\). The Fenchel–Nielsen symplectic identity then gives \(\ell(y)^2=4K/y+C\).

The actual strip \(0<\operatorname{Im}v<y/2\) in the torus quotient maps injectively to an annulus in the punctured sphere. Its modulus is \(y/2\), so its core length is \(2\pi/y\). Schwarz–Pick gives \(\ell(y)\le2\pi/y\). It follows first that \(C=0\), and then that \(4K/y\le4\pi^2/y^2\), contradicting arbitrarily large \(y\). This exact adverse degeneration detects the asserted holomorphic flow.

The fixed-arclength shift \(\tau\mapsto\tau+s\) is not substituted for the actual conjugated rotation \(\tau\mapsto\tau+s\ell\), whose time-one map is the Dehn twist. Strict monotonicity is used for injectivity; no differentiability of \(h\) is assumed. The real Jacobian in Theorem B alone proves no holomorphicity assertion.

For the algebraic consequence, the morphism is explicit: an étale realization under the stated complex identifications analytifies to a holomorphic local map, so \(Q=\iota_Y\circ f^{\mathrm{an}}\circ\iota_X^{-1}\) would make this \(Q\) holomorphic. That is the proved obstruction under those identifications. It makes no claim that algebraic and analytic theories are unrelated. See **BLIND_ONE_CUT_REPROOF.md**, §§6–8. Neither original program tests this universal nonholomorphicity argument.

## 4. Proposition 11.1: support equality occurs exactly on rays

### Equality is transported through the same embedded disks

The input is the corrected disk-only extremal theorem. The characteristic domains of \(Q_a\) are exactly punctured disks at positive-weight marks, with complement the critical graph. Their double-pole coefficients are \(-a_i\); other marks have at most simple poles. This is actual public Radius v3, Proposition 5.1, source lines 840–923, with zero weights at 894–901. The downloaded primary is /tmp/paper88_primary_sources/radius_public_v3.tex.

The zero-weight supremum is justified by shrinking the positive extremal disks by \(\rho<1\), then inserting small disks at zero-weight marks. The loss is \((\sum a_i)\log\rho\to0\). This proves the value comparison without asserting attainment by an all-active family on a zero-weight face.

Set \(c=a+b\). Its characteristic disks have two nonnegative deficits from the separate maxima for \(a\) and \(b\). Equality makes both zero. Uniqueness identifies the same embedded disk at each positive \(a_i\); pointed unit coordinates differ by rotation, leaving \(dw/w\) unchanged. On one such disk,
\[
Q_c=-c_i(dw/w)^2=\frac{c_i}{a_i}Q_a.
\]
Connectedness extends equality globally. Comparing every double-pole coefficient, including the zero-weight locations, gives \(c=sa\), hence \(b=(s-1)a\) with \(s-1>0\). Positive homogeneity supplies the converse.

For the product consequence, the exact candidate map is \(y\mapsto(y|_{I_1},y|_{I_2})\). The support identity \(\sup_{y\in K}a\cdot y=H(a)\) follows from the radius-domain theorem and disk shrinkage. A product across two nonempty blocks would allow simultaneous approximation of \(H(e_i)\) and \(H(e_j)\), contradicting \(H(e_i+e_j)<H(e_i)+H(e_j)\). The obstruction is proved for this precise coordinate-product map.

### Prior relationship and adverse control

Fırat, JHEP 05 (2023) 186, p. 4, (1.7), and p. 22, (3.44), uses the same fixed-sphere extremal quantity with weights \(\alpha_i^2\). The direct conversion is \(a_i=\alpha_i^2\). Known correction K1 specifies the existing disk-only uniqueness input and is not counted as a new result.

On the three-marked sphere, the actual one-weight extremal radius is \(4\), so \(H(e_0)=H(e_1)=\log4\), whereas \(H(e_0+e_1)=0\). These exact values occur in public Radius §7, its one-weight calculation and Example 7.2. They give a genuine disjoint-support control: \(0<2\log4\). At the differential level, equality would wrongly require the extra double pole of \(Q_{e_0+e_1}\) to appear in a scalar multiple of \(Q_{e_0}\).

The complete derivation is **BLIND_FINITE_CAP_AND_ADDITIONS_REPROOF.md**, §8 and §10.4, with its exposure qualification retained. No numerical optimization establishes the equality classification.

## 5. Proposition 11.2: cutting, full capping, and geodesic sewing

### Objects, arrows, and inverse constructions

The geometric objects include the actual labelled disjoint interior geodesic multicurve, active external geodesic boundaries, and inactive cusps. Cutting and taking metric completions gives bordered components. Attaching full canonical cylinders and filling their centers gives the capped normalization. At a paired seam of length \(\ell\),
\[
s_{h'}=-s_h+\tau\pmod\ell,\qquad
w_hw_{h'}=e^{2\pi i\tau/\ell}.
\]
Equal lengths make the toric pairing an arclength isometry. A morphism restricts to the cut components and extends over their cylinders by an arclength translation, hence a rotation in \(w\).

The inverse removes the interiors of the retained full caps and glues paired boundaries. The signed Fermi metric \(dr^2+\cosh^2(r)\,ds^2\) joins smoothly, has curvature \(-1\), and retains the seam as a geodesic. External boundaries stay unpaired; cusp ends remain complete. The metric is complete on the surface including its boundary and has finite area.

Compatible component conformal maps preserve the core metrics by hyperbolic uniqueness, obtained in the bordered case by doubling, and glue across the pairings. Restriction, extension, and gluing are inverse on Hom sets. The object identifications are the identity on recovered cores and full canonical cylinders and commute with these arrows. This proves natural inverse functors, including empty edge sets, loops, and active external flags.

### Primary relationship and adverse controls

Public Toric v1, Proposition 5.2, gives the no-active-external case; Theorem A and Corollary 2.3 provide its numerical and prescribed-domain context. The source is /tmp/paper88_primary_sources/toric_public_v1.tex. Mondello's Theorem 5.4 supplies each component's canonical core and full cylinders.

Radnell–Schippers, Theorem 5.9 in the actual primary preprint, gives the puncture-to-border map
\[
[\Sigma^P,\phi]\longmapsto
[\Sigma^P\setminus\phi^{-1}(\Delta),\,J\circ\phi|_{\partial}],
\qquad J(z)=1/z,
\]
with inverse capping and restriction/extension of morphisms. Theorem 6.7 gives holomorphic sewing. The checked construction uses this cut/cap relationship on canonical full-cap objects with equal-length geodesic data and proves its hyperbolic metric and arrow properties explicitly. The primary PDF is /tmp/paper5-root-literature/radnell_schippers_pdf_2.pdf.

A toric map between circles of unequal lengths pulls back the metric \(\ell'^2d\theta^2/(4\pi^2)\) in place of \(\ell^2d\theta^2/(4\pi^2)\). It is an arclength isometry exactly when lengths agree. Removing only \(|w|<\rho\) leaves a flat strip of height \(-\ell\log\rho/(2\pi)>0\); the asserted inverse identity on the hyperbolic core requires the full cap. These are exact adverse controls.

The detailed proof is **BLIND_FINITE_CAP_AND_ADDITIONS_REPROOF.md**, §9 and §10.5, with its exposure qualification. This was an analytic and morphism-level check; neither original numerical program tests a general groupoid equivalence.

## 6. Correction M1: numerical external data recover full caps

The earlier assertion that storing external radii does not produce the groupoid was overbroad for the complete numerical data retained. The corrected passage proves reconstruction.

Keep the marked normalization, labels, paired tensors \(q_e\), and external radii \(r_l\). In the Toric theorem's frames set
\[
y_e=\log|q_e|,\qquad y_l=\log r_l,\qquad c_e=q_e/|q_e|.
\]
Its Theorem A is the real-analytic product map
\[
(s,c)\longmapsto(PF(s),c,Ds),\qquad
s_h=(\ell_h/(2\pi))^2,\quad d_e=s_{e,+}-s_{e,-}.
\]
Equal paired lengths mean exactly \(d=0\). The inverse supplies \(s(y,0)\), all lengths \(2\pi\sqrt{s_h(y,0)}\), all canonical full domains, and every pairing \(w_hw_{h'}=c_e\).

On arrows, retain the underlying label-preserving conformal maps. Inverse uniqueness, canonical-core uniqueness, and frame equivariance force preservation of the reconstructed domains and pairings. Thus forgetting to the complete numerical coordinates and reconstructing are inverse on objects and morphisms. Prescribed external domains impose \(D_l(s(y,0))=D_l^*\), the \(d=0\) restriction of the equations in Toric Corollary 2.3.

An adverse control comes from the same product theorem: before \(d=0\) is imposed and with an edge present, the fixed \((y,c)\) fiber contains varying \(d\) coordinates. Omitting \(d\) there loses actual squared-length data. On the equal-length space, the exact restriction \(d=0\) removes this ambiguity. Another genuine forgetful map keeps only one external radius on a component with at least two active flags; varying another coordinate in the open radius domain while fixing that radius gives distinct recovered length vectors. These controls describe explicit incomplete maps and do not contradict the complete reconstruction.

Evidence and the separately checked literal correction are in **EXTERNAL_CAP_NUMERICAL_DATA_ANALYSIS.md**, EXTERNAL_CAP_RECONSTRUCTION_PROPOSAL.json, and ROOT_EXTERNAL_CAP_CORRECTION_PRECHECK.md. Public Toric v1 and already-closed paper5 repeated the overstatement. The correction was recorded as a post-closure dependency correction, preserving the original closure history. No main equivalence theorem was replaced.

## 7. Correction M2: reduced and unreduced gamma phases

The reduced quotient \(\Gamma(1+i\xi)/\Gamma(1/2+i\xi)\) has continuous phase \(\phi(\xi)\). The proved inequality \(0<\phi<\pi/4\) puts it inside the principal argument interval, so its principal argument equals \(\phi\) for every \(\xi>0\).

The unreduced connection coefficient is
\[
g_\lambda=\frac{\Gamma(1+i\lambda)}
{\Gamma((1+i\lambda)/2)^2},\qquad
A(\lambda)=\lambda\log2+\phi(\lambda/2).
\]
DLMF 5.5.5 gives the equality by duplication. The lift \(A\) is unbounded. In the seam formula \(\log r=(2A-\pi/2)/\lambda\), a change \(A\mapsto A+2\pi m\) multiplies the radius by \(e^{4\pi m/\lambda}\).

The adverse control is exact. At \(\lambda_0=2\pi/\log2\), the lift is \(2\pi+\phi(\lambda_0/2)\), while the principal argument is \(\phi(\lambda_0/2)\). Therefore
\[
\frac{r_{\mathrm{principal}}}{r_{\mathrm{geodesic}}}
=e^{-4\pi/\lambda_0}=\frac14.
\]
For the reduced quotient, principal substitution changes nothing. Both assertions follow from the explicit duplication and radius maps.

M2 narrows the warning to the unreduced coefficient and keeps all main formulas and proofs. Its records are **GAMMA_PHASE_SCOPE_CORRECTION_ANALYSIS.md**, GAMMA_PHASE_SCOPE_CORRECTION_PROPOSAL.json, and the separate root precheck; final adoption is bound by POST_M2_FINAL_SOURCE_BINDING.md. Fırat's published p. 11, (42)–(43), and p. 24, (93), also retain the relevant phase choices. The original program already tests the unreduced wrong-branch mechanism; it was not changed or rerun for M2.

## 8. Computed checks and their actual reach

The root read the complete recovered original programs before running them once in separate empty directories. Both exited successfully, created no files there, and retained their hashes. Receipts, stdout, stderr, and interpreter details are under checks/original_finite_jets/ and checks/original_capping_phase/. Provenance is in **ORIGINAL_PROGRAM_CODE_REVIEW.md** and **ORIGINAL_PROGRAM_RECOVERY_AND_REPLAY_BINDING.md**.

| Original program | Actual checks | Limits |
|---|---|---|
| Finite cap jets; SHA-256 f64897efe80f07364789ed5b0ed297b630178267bce6daa581f4eedbb8918f40 | Local Schwarzian and sixth-differential identities; covariance under \(z=t+t^2\); wrong \(5/8\) coefficient control; several zero/pole orders; five order-seven Frobenius recoveries; low-jet underdetermination and excluded unstable example | Does not prove arbitrary-genus divisor statements, quantitative numerical stability, or sharpness of the general unknown-length bound |
| Capping phase; SHA-256 85726f16dab39ec5f0ed7d16df6e16615e66444cb610313a541a458e8a677cf0 | 85-digit sampled gamma/connection/duplication, digamma, integral, cusp and expansion checks; seven length parameters, 35 ODE/argument points, and three small-length samples; wrong unreduced phase and wrong length normalization detected | Finite consistency checks without certified global error bounds; do not establish universal monotonicity, the geometric seam branch, nonholomorphicity, or support/equivalence results |

The finite-jets stdout is byte-identical to the archived output. The phase output matches the archived mathematical JSON values; elapsed seconds differ. Exact program bytes remain outside the deliverable at /tmp/paper88_primary_sources/original_programs/. The analytic proofs, exact adverse controls, actual primary passages, and separate nonauthor correction checks carry the universal mathematical conclusions.
