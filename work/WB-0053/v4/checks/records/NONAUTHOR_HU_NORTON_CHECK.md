# Independent nonauthor check of the Hu–Norton credit

## Decision and exact approved wording

**Approved.** The inspected primary source supports this exact additional sentence proposed by the root referee:

```tex
Hu and Norton give a convergent recursive construction of normalized Abelian differentials under simultaneous plumbing \cite[Theorem~3.3, equations~(3.3) and~(3.9); Remark~3.5; \S5.3]{HuNorton}.
```

The bibliography may identify **Xuntao Hu and Chaya Norton, *General Variational Formulas for Abelian Differentials*, arXiv:1706.05366v2 (2018)**. The actual PDF first page gives the version date **16 May 2018**. This report approves that versioned citation; it makes no assertion about changes in a later published version.

The approved sentence gives credit to the convergent construction. The exact relationship to this paper's four-point invariant is proved below: after adding two specified auxiliary nodes, the target cross-ratio is the exponential of an off-diagonal period in the auxiliary plumbing limit. All branch orderings, coordinate maps, cycle orientations, and factors of \(2\pi i\) are explicit. The relation supplies substantive grounds for the methods credit. The target's displayed cubic remains a calculation with its particular germs and markings.

No manuscript edit was made. This is post-freeze, source-aware work. The original independent Theorem A proof and its frozen receipt remain unchanged.

## 1. Primary material actually inspected

The plumbing referee supplied the already downloaded versioned primary files. I independently checked their SHA-256 hashes, read the TeX passages listed below, and viewed the four listed rendered PDF pages. I did not perform a new web search or download, and I do not claim to have read the entire Hu–Norton paper.

| Artifact | Exact path | Independently verified SHA-256 |
|---|---|---|
| Versioned PDF | `/tmp/paper5_hu_norton/hu_norton_1706.05366v2.pdf` | `451f60c0530bb4dd82bc2791b4280b1a595168ded7b8966755b751ed1b911b31` |
| Source archive | `/tmp/paper5_hu_norton/hu_norton_1706.05366v2_source.bin` | `a480b90fd217fee72df9c3198ef75e6adf79aa6d598fe356291d3bcda19befe1` |
| Extracted TeX | `/tmp/paper5_hu_norton/source/hu_norton.tex` | `df6791a0f163560d9083e2f6eb7bddf19adb6a4389296c18da83d8f044a64daa` |

The associated source URLs are <https://arxiv.org/pdf/1706.05366v2> and <https://arxiv.org/src/1706.05366v2>. The first-page version, authors, title, and date were checked in `/tmp/paper5_hu_norton/hu_norton_1706.05366v2.txt`.

| Actual exposure | Content and purpose |
|---|---|
| TeX 450–611 and 612–745 | Local recursion, Lemma 3.2 and its proof, equation (3.9), Theorem 3.3 and its complete proof, Proposition 3.4, Remark 3.5 |
| TeX 745–835 | General-period statement, adjacent remark, rotation convention, and start of its local integral proof; used to assess and exclude the defective logarithmic formula from this comparison |
| TeX 895–965 | Period normalization and surrounding period-matrix discussion, including the additional seam-intersection assertion |
| TeX 1090–1168 | The concrete paired-point sphere model of §5.3, cycle orientations, normalized differentials, off-diagonal cross-ratio, and adjacent context |
| TeX 389–440, 568–585, 915–950 | Exact normalization, smallness, and seam-product locators rechecked |
| PDF images, pages 18, 27, 33, 34 | Theorem 3.3/equation (3.9), \(2\pi i\) normalization, oriented paths and differentials, cross-ratio constant |

Images viewed were `/tmp/paper5_hu_norton/primary_page_18.png`, `primary_page_27.png`, `primary_page_33.png`, and `primary_page_34.png`. A combined earlier tool request was truncated; the complete successful separate reads and image views, rather than that failed request, are the basis of this exposure record.

The first recorded clock for this check was **2026-12-07 03:49:24 UTC**. The primary-source conclusions and exact sentence approval were communicated to the root before reading the other referee's completed `HU_NORTON_LEAD_DISPOSITION.md`; that report was subsequently read for consistency. I independently verified its coordinate and coefficient algebra by hand. Its separate program was not run or reviewed as code by me.

## 2. What the cited construction establishes

Let \(C\) be a stable nodal curve and \(\Omega\) a stable differential. At branch \(e\), the stable differential has residue \(r_e\), and the opposite branch has residue \(-r_e\). With plumbing transition \(I_e:z_e\mapsto s_e/z_e\), the cited recursion starts with

\[
\xi_e^{(0)}=\Omega_v-r_e\frac{dz_e}{z_e},
\qquad
\xi_e^{(k)}(z_e)=\sum_{e'\in E_v}\int_{\gamma_{e'}}
\mathbf K_v(z_e,w_{e'})I_{e'}^*\xi_{-e'}^{(k-1)}(w_{e'}).
\]

Here \(\mathbf K_v\) is the local holomorphic part of the normalized Cauchy kernel. Equation (3.9) then defines

\[
\eta_v^{(k)}(z)=\sum_{e\in E_v}\int_{\gamma_e}
K_v(z,z_e)I_e^*\xi_{-e}^{(k-1)}(z_e),
\qquad \eta_v=\sum_{k\geq1}\eta_v^{(k)}.
\]

Lemma 3.2 bounds the successive local terms by a geometric series with ratio \(q=|s|M_1\). Taking \(q<1/2\) gives convergence and the bound used in the proof. Theorem 3.3 proves that the corrections have zero A-periods, cancel the jumps, and yield a holomorphic differential on the smooth plumbing, converging uniformly on compact sets away from the node branches to \(\Omega\). Thus a normalized initial stable differential produces a normalized holomorphic differential. The displayed normalization on p. 27 is

\[
\int_{A_j}v_{k,s}=2\pi i\delta_{jk},
\qquad \tau_{hk}(s)=\int_{B_h}v_{k,s}.
\]

This verifies the word “normalized” in the approved sentence with the source's actual convention.

Proposition 3.4 gives the leading parameter degree of each summand \(\eta_v^{(k)}\), expressed using paths of length \(k\) in the dual graph. Remark 3.5 explicitly explains that this is not yet the complete Taylor expansion of the sum: lower-index summands also have higher-degree terms. The full coefficients require expanding those terms and the higher bidifferential jets in the convergent recursion. The same remark identifies Yamada's one-node computation. This supports placing the short Hu–Norton credit beside the existing Yamada credit while preserving that earlier attribution.

## 3. An actual stable auxiliary family containing the target family

The target starts with two spheres, coordinates \(z,w\), retained marks \(1,\infty\), and the exact original sewing equation

\[
g_1(z)g_2(w)=t.
\]

Add the two auxiliary identifications specified in this table:

| Node | First sphere germ | Second sphere germ | Plumbing equation |
|---|---|---|---|
| Original zero node | \(g_1(z)\) | \(g_2(w)\) | \(g_1(z)g_2(w)=t\) |
| Auxiliary infinity node | \(1/z\) | \(1/w\) | \((1/z)(1/w)=\sigma_1\) |
| Auxiliary one node | \(z-1\) | \(w-1\) | \((z-1)(w-1)=\sigma_2\) |

Choose disjoint coordinate neighborhoods of \(0,1,\infty\) on each component. The central curve has two rational components with three node branches on each. It is stable, and the normalization exact sequence gives arithmetic genus \(3-2+1=2\). The equations provide a literal simultaneous plumbing instance of the source construction. Performing the original sewing first and then the two auxiliary sewings produces the same surface: the identity maps on all component pieces descend through the identical three transition equations, and give the inverse identification as well. This is an exact map of the constructed fibers with these specified germs.

On the central curve take

\[
\Omega_1|_z=\frac{dz}{z},\qquad
\Omega_1|_w=-\frac{dw}{w}.
\]

Its paired residues are \((1,-1)\) at the original node, \((-1,1)\) at the infinity node, and \((0,0)\) at the one node. The forms are regular and nonvanishing at the one marks; their residues there are zero. Orient \(A_1\) positively about \(w=\infty\) in coordinate \(1/w\), and \(A_2\) positively about \(w=1\) in coordinate \(w-1\). Then

\[
\int_{A_1}\Omega_1=2\pi i,\qquad
\int_{A_2}\Omega_1=0.
\]

These are independent seam classes forming the genus-two A-subspace. The correction retains both periods. A second initial normalized stable differential, if a full basis is desired, is

\[
\Omega_2|_z=\frac{dz}{z}-\frac{dz}{z-1},\qquad
\Omega_2|_w=-\frac{dw}{w}+\frac{dw}{w-1}.
\]

It has A-periods \((0,2\pi i)\), as the residues show directly.

Fix a sufficiently small nonzero \(t\). The original sewing gives the target four-point sphere \(X_t\). Pairing its retained points gives an irreducible stable curve whose normalization is \(X_t\) and whose dual graph has two loops. Its smooth auxiliary plumbing is the same fiber as the three-parameter construction above, by the identity of quotients just proved. The A-normalized differential produced from the two-loop central curve and the one from the three-parameter construction coincide on that smooth genus-two surface: their difference is a holomorphic differential with all A-periods zero, hence zero. For completeness, the Riemann bilinear identity applied to that difference \(\alpha\) gives \(i\int\alpha\wedge\overline\alpha=0\); its nonnegative local density then gives \(\alpha=0\).

## 4. Branch order, normalization, and the cross-ratio

The target normalized global coordinate \(U\) on \(X_t\) places its four retained points as follows:

| Retained point | \(U\)-value | Auxiliary branch |
|---|---:|---|
| \(A=p_{1,\infty}\) | \(\infty\) | \(q_{-1}\) |
| \(B=p_{1,1}\) | \(1\) | \(q_{-2}\) |
| \(C=p_{2,\infty}\) | \(0\) | \(q_1\) |
| \(D=p_{2,1}\) | \(\Lambda(t)\) | \(q_2\) |

Thus \((q_1,q_{-1};q_2,q_{-2})=(0,\infty;\Lambda,1)\). The source takes \(A_i=\gamma_i\), positively oriented about \(q_i\), and \(B_i\) degenerating to a path from \(q_{-i}\) to \(q_i\). With these choices, the first normalized stable differential on the two-loop central curve is exactly

\[
v_1=\frac{dU}{U}.
\]

Its residues are \(+1\) at \(q_1=0\), \(-1\) at \(q_{-1}=\infty\), and zero at the other branches. These data determine it uniquely because subtracting two such differentials gives a holomorphic differential on the sphere.

The limiting \(B_2\) path goes from \(1\) to \(\Lambda\). Consequently the period constant is

\[
\int_1^{\Lambda(t)}\frac{dU}{U}=\log\Lambda(t)\pmod{2\pi i\mathbb Z}.
\]

Section 5 below proves that this is the limit for the actual auxiliary germs in §3. Hence, in the source convention,

\[
\boxed{\displaystyle
\lim_{(\sigma_1,\sigma_2)\to(0,0)}
\exp\tau_{21}(t,\sigma_1,\sigma_2)=\Lambda(t).}
\]

For A-periods one, put \(\widehat v_1=v_1/(2\pi i)\) and \(\widehat\tau_{21}=\tau_{21}/(2\pi i)\). The corresponding exact identity is \(\exp(2\pi i\widehat\tau_{21})=\exp\tau_{21}\). Changing the path by a winding about \(0\) adds \(2\pi i\) times an integer. Reversing \(B_2\) negates its integral and gives the reciprocal cross-ratio. These checks fix the scale, orientation, and branch ambiguity.

The finite point coordinates used in the printed §5.3 model are obtained by the explicit Möbius map

\[
\zeta=\frac{U}{U-2},\qquad U=\frac{2\zeta}{\zeta-1}.
\]

Shrink the original punctured parameter disk so that \(|\Lambda(t)|<1/2\), using the target's already proved \(\Lambda(t)\to0\). Then \(2\) is different from every retained finite value, and the ordered images are

\[
(q_1,q_{-1};q_2,q_{-2})
=\left(0,1;\frac{\Lambda}{\Lambda-2},-1\right).
\]

The printed source differential has the exact pullback

\[
\left(\frac1\zeta-\frac1{\zeta-1}\right)d\zeta
=d\log\frac{\zeta}{\zeta-1}
=d\log\frac U2
=\frac{dU}{U}.
\]

Writing \(Q=\Lambda/(\Lambda-2)\), the exponential of its oriented integral from \(-1\) to \(Q\) is

\[
\frac{Q/(Q-1)}{(-1)/(-2)}
=\frac{2Q}{Q-1}=\Lambda.
\]

Equivalently it is the explicitly ordered ratio
\((q_2-q_1)(q_{-2}-q_{-1})/[(q_2-q_{-1})(q_{-2}-q_1)]\). This verifies the actual formula without relying on an unstated cross-ratio convention.

## 5. Direct proof of the limit for the prescribed auxiliary germs

The finite-coordinate linear germs of §5.3 and the retained component germs of §3 have the same marked normalization. The following argument proves their common period constant; it makes no assumption identifying their higher auxiliary-parameter coefficients.

Keep \(t\neq0\) fixed. At the second auxiliary node let \(x\) be the chosen germ at \(q_2\), \(y\) the chosen germ at \(q_{-2}\), and \(xy=\sigma_2\). The residue of \(v_1\) at both branches is zero. Summing the local identity `SP_fml` in the proof of Theorem 3.3, source 623–634 (equation (3.11)), gives on the neck

\[
v_{1,\sigma}=\xi_{+,\sigma}(x)+I^*\xi_{-,\sigma}(y),
\qquad I(x)=\sigma_2/x.
\]

Write \(\xi_{\pm,\sigma}=f_{\pm,\sigma}\,d(x\text{ or }y)\), with holomorphic primitives \(F_{\pm,\sigma}\) vanishing at zero. Then the neck differential is the exact differential

\[
d\bigl(F_{+,\sigma}(x)+F_{-,\sigma}(\sigma_2/x)\bigr).
\]

Here is a precise convergence justification at the endpoints. Choose a fixed circle \(|x|=\rho\) within the coordinate disk. For small auxiliary parameters it lies away from every shrinking seam, so Theorem 3.3 gives uniform convergence of the coefficient of \(v_{1,\sigma}\) on this circle. Its Laurent decomposition is

\[
\frac{v_{1,\sigma}}{dx}
=f_{+,\sigma}(x)-\frac{\sigma_2}{x^2}
f_{-,\sigma}(\sigma_2/x).
\]

The second term has only powers \(x^{-2},x^{-3},\ldots\). The nonnegative Laurent projection, expressed as the Cauchy integral on that circle, therefore equals \(f_{+,\sigma}\). Uniform convergence on the circle implies uniform convergence of this projection on every smaller closed disk to the coefficient of \(v_1\), which is holomorphic at \(q_2\). The identical argument at the other branch gives \(f_{-,\sigma}\) and their zero-based primitives converging uniformly on smaller disks as well.

Fix \(0<\varepsilon<\rho\). The neck segment from \(x=\varepsilon\) to \(y=\varepsilon\), equivalently from \(x=\varepsilon\) to \(x=\sigma_2/\varepsilon\), has exact integral

\[
F_{+,\sigma}(\sigma_2/\varepsilon)
+F_{-,\sigma}(\varepsilon)
-F_{+,\sigma}(\varepsilon)
-F_{-,\sigma}(\sigma_2/\varepsilon).
\]

As both auxiliary parameters tend to zero this tends to
\(F_{-,0}(\varepsilon)-F_{+,0}(\varepsilon)\). The complementary fixed path runs from \(y=\varepsilon\) to \(x=\varepsilon\). Compact convergence gives its limiting \(v_1\)-integral. Adding the two limits fills in the endpoint integrals from \(q_{-2}\) to \(y=\varepsilon\) and from \(x=\varepsilon\) to \(q_2\). The resulting limit is exactly \(\int_{q_{-2}}^{q_2}v_1\), as asserted in §4. This argument works with every specified holomorphic auxiliary germ, since it used the literal product \(xy=\sigma_2\) and the germ's own Laurent decomposition.

There is no residue logarithm at this auxiliary node. The calculation takes the auxiliary limit at fixed nonzero \(t\); it does not replace a simultaneous three-node complex period expansion by a real logarithm. The dependence on the original parameter is recovered by the actual function \(\Lambda(t)\) after this limit.

## 6. Exact v2 cautions and their effect on this decision

The following are bounded findings from the passages inspected. They remain in the audit record; the approved manuscript sentence needs no discussion of them.

1. **Smallness typo, source 568.** The text prints \(|s|<2M_1^{-1}\) before bounding a geometric series by twice its first term. Its preceding bound has ratio \(q=|s|M_1\). The actual sufficient condition is \(q<1/2\), since \(1+q/(1-q)<2\). This shrinking is compatible with Theorem 3.3's sufficiently-small-parameter statement and proves the needed convergence.

2. **Complex logarithm, source 757–835 and 923–936.** The general-period formula and local proof print \(\ln|s|\) for a complex B-period. On a continuous branch the exact residue integral is \(\int_1^{\sqrt s}r\,dx/x=(r/2)\operatorname{Log}s\), with an imaginary part \(r\arg(s)/2\). The adjacent path remark and rotation convention do not include that term or its monodromy. A rotation \(x'=e^{i\alpha}x,y'=e^{i\beta}y\) changes the parameter by the exact formula \(s'=e^{i(\alpha+\beta)}s\); making this \(|s|\) for a varying complex parameter uses parameter-dependent rotations. This report does not apply the printed general-period or diagonal logarithmic formulas. Its direct residue-zero proof in §5 supplies the needed off-diagonal constant.

3. **Extra seam-product assertion, source 928 and 942.** The assertion that every off-diagonal \(N_{e,h}N_{e,k}\) vanishes fails for the actual three-edge graph in §3. On the \(w\)-sphere the positively oriented three puncture loops satisfy \(\gamma_{w,0}+A_1+A_2=0\). Thus \(\gamma_{w,0}\cdot B_1=\gamma_{w,0}\cdot B_2=-1\) for the corresponding dual cycles, and their product is \(1\) with distinct indices. Reversing that seam orientation changes both signs and leaves the product one. Theorem 3.3's retention of A-periods and the one-component two-loop computation used here do not require the erroneous extra assertion.

4. **Arithmetic-genus phrase, source 1096.** The prefatory arithmetic-genus-zero wording does not describe the explicit following model of a sphere with \(g\) pairs identified. For that model, \(0\to\mathcal O_C\to\nu_*\mathcal O_{\mathbf P^1}\to\mathbb C^g\to0\) gives \(H^1(C,\mathcal O_C)\cong\mathbb C^g\): the constants map to zero node differences, and \(H^1(\mathbf P^1,\mathcal O)=0\). Its arithmetic genus is \(g\); the model actually used here has genus two. The comparison uses the explicit paired-point model and this computed genus.

5. **Prefatory kernel factor/sign, source 431.** The informal expression \(\widetilde K=dz/(w-z)\) is related to the formally normalized sphere kernel by \(\widetilde K=-2\pi iK\), where \(K=dz/[2\pi i(z-w)]\). For a negatively oriented contour and constant test function, the informal expression integrates to \(-2\pi i\,dz\), rather than the claimed \(dz\). The recursion's formal definition and the explicit §5.3 formula use the correct normalized kernel, which is the one used throughout this check.

These findings are restricted to arXiv v2 and the inspected passages. The credited convergent recursion uses the formal normalization and the explicit sufficient smallness bound. The cross-ratio identification has its own complete zero-residue period proof above.

## 7. Additional hand checks and preservation

After completing the primary check I read the plumbing referee's disposition. Its additional coefficient dictionary is also correct by direct hand expansion. For \(g(z)=z+az^2+bz^3+O(z^4)\), its inverse is \(h(x)=x-ax^2+(2a^2-b)x^3+O(x^4)\). Writing \(h=x+Ax^2+Bx^3+\cdots\) gives

\[
\frac{h'(x)}{h(x)^2}=\frac1{x^2}+B-A^2+O(x),
\qquad B-A^2=a^2-b.
\]

Thus the regular diagonal bidifferential coefficient is \(\kappa_i=a_i^2-b_i=1/4-\beta_i\) for the target germs. Substitution into the independently proved target cubic gives

\[
C=\frac3{16}+\frac{\kappa_1+\kappa_2}{4}+4\kappa_1\kappa_2,
\]

and expanding \(\log(1-t/2+Ct^2+O(t^3))\) gives the second regular coefficient \(C-1/8=1/16+(\kappa_1+\kappa_2)/4+4\kappa_1\kappa_2\). These identities are the comparison's derivations from the target's proved formula; they do not represent an independent extraction of that cubic from the full Hu–Norton recursion.

No mathematical program was written or executed during this check. All displayed equalities were checked by hand. The only tools used were file reads, local PDF-image viewing, hash calculations, clock reads, and writing this report and its receipt. Accordingly there is no new mathematical-program replay gate for this report. The separate plumbing referee owns its recorded exact-algebra program and replay.

**Final disposition:** the exact sentence at the start of this report is supported and ready for insertion with the versioned bibliography entry. This check calls for no target mathematical change.
