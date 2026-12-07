# Hu–Norton lead: primary-source disposition

## Decision

**The lead is substantiated. Add one concise methods citation alongside the existing Yamada credit.** Hu–Norton supply an explicit convergent recursion that is related to the present fixed-coordinate calculation by the maps proved below. The present cubic can be read from a regularized period of a concrete auxiliary genus-two family. The inspected passages do not print the present generic cubic polynomial; the recursion still requires coefficient extraction with the prescribed germs and markings.

Exact insertion supplied by the root and approved after an independent primary reading by the other referee:

> Hu and Norton give a convergent recursive construction of normalized Abelian differentials under simultaneous plumbing [Theorem 3.3, equations (3.3) and (3.9); Remark 3.5; §5.3].

Its literal citation command is `\cite[Theorem~3.3, equations~(3.3) and~(3.9); Remark~3.5; \S5.3]{HuNorton}`. The stable-curve and stable-differential hypotheses of the referenced construction are retained in the scope analysis below.

The existing Yamada sentence continues to give the earlier one-node credit. This addition identifies the later general recursion without adding a mathematical dependency to the independently proved Theorem B. No manuscript edit was made in this task.

## 1. Primary source and exact access

Xuntao Hu and Chaya Norton, *General Variational Formulas for Abelian Differentials*, **arXiv:1706.05366v2**, submitted 16 May 2018. The arXiv version history independently confirms v1 on 16 June 2017 and v2 on 16 May 2018. The associated journal reference is *International Mathematics Research Notices* 2020, no. 12, 3540–3581, DOI `10.1093/imrn/rny106`.

- Version metadata: <https://arxiv.org/abs/1706.05366>.
- Actual versioned PDF downloaded: <https://arxiv.org/pdf/1706.05366v2>.
- Actual versioned TeX downloaded: <https://arxiv.org/src/1706.05366v2>.
- Author-hosted primary PDF also opened through the web reader: <https://www.math.stonybrook.edu/~xuntaohu/docs/GenVarFor.pdf>. Numerical locators below were checked against the downloaded arXiv v2 PDF/TeX.

| Artifact | Exact local path | SHA-256 |
|---|---|---|
| Versioned PDF, 433,968 bytes, 40 pages | `/tmp/paper5_hu_norton/hu_norton_1706.05366v2.pdf` | `451f60c0530bb4dd82bc2791b4280b1a595168ded7b8966755b751ed1b911b31` |
| Versioned source archive, 34,223 bytes | `/tmp/paper5_hu_norton/hu_norton_1706.05366v2_source.bin` | `a480b90fd217fee72df9c3198ef75e6adf79aa6d598fe356291d3bcda19befe1` |
| Extracted single TeX file, 116,200 bytes | `/tmp/paper5_hu_norton/source/hu_norton.tex` | `df6791a0f163560d9083e2f6eb7bddf19adb6a4389296c18da83d8f044a64daa` |

The relevant source statements are the following. Their source-line locators refer to that exact extracted TeX file.

| Locator | Inspected content |
|---|---|
| Definition 2.2, p. 8; source 285–291 | Plumbing uses chosen node coordinates with product equal to the parameter. |
| §2.2, p. 9; source 313–317 | Stable differentials have only simple node poles, with opposite residues. |
| §3.3, pp. 15–20; source 488–675 | Recursions (3.3), (3.9), the convergence estimate of Lemma 3.2, and Theorem 3.3 construct the correction differential. |
| Proposition 3.4 and Remark 3.5, pp. 20–22; source 678–730 | The displayed leading term for each recursive summand still needs further expansion to recover the full Taylor coefficients. |
| Theorem 4.2 and adjacent remarks, pp. 22–27; source 757–791, 891–896 | Inspected for the proposed period comparison; the literal complex-logarithm issue in §5 below excludes this formula from the relied-on argument. |
| §4.2, p. 27; source 915 | The exact normalization is \(\int_{A_j}v_k=2\pi i\delta_{jk}\), with \(\tau_{hk}=\int_{B_h}v_k\). |
| §5.1, p. 29; source 966 | The authors identify Yamada's arbitrary-order one-node work. |
| §5.3, pp. 33–34; source 1098–1131 | Paired points on a sphere give stable differentials, oriented paths, and an off-diagonal constant term expressed by a cross-ratio. |

PDF pages 18, 27, 33 and 34 were also directly viewed as rendered images. In particular, page 27 authenticates the factor \(2\pi i\), page 33 authenticates the path direction, and page 34 authenticates the cross-ratio term. This was a targeted source check, not a review of the entire Hu–Norton paper.

## 2. Exact plumbing-data map and the necessary extra data

Write the target family as the plumbing of two spheres with coordinates \(z,w\), node marks at zero, and retained marks at \(1,\infty\), using

\[
g_1(z)g_2(w)=t.
\]

The exact map to Definition 2.2 is

\[
z_e=g_1(z),\qquad z_{-e}=g_2(w),\qquad s_e=t.
\]

The transition is therefore precisely \(z_{-e}=s_e/z_e\). The identity maps on the two component complements and these identical transitions give the identification of the plumbed curves.

The bare two-sphere, one-node central curve supplies no nonzero stable differential of the type specified in §2.2. Indeed, each sphere has only one possible simple pole, at the node. Its residue is zero by the residue theorem; a simple pole of residue zero is removable. The resulting holomorphic differential on each sphere is zero. This proves directly that its ordinary dualizing-differential space is zero. The same compact curve, with the four retained marks forgotten, also lacks the three special points on each rational component required for unpointed stability. These facts identify the extra data needed for a literal application of Theorem 3.3; they do not prevent an explicit relation to its construction.

Here is that data. Add two nodes by identifying the retained infinity marks with each other and the retained one marks with each other. Use the following three simultaneous plumbing products:

| Node | First-component coordinate | Second-component coordinate | Parameter |
|---|---|---|---|
| Original zero node | \(g_1(z)\) | \(g_2(w)\) | \(t\) |
| Auxiliary infinity node | \(1/z\) | \(1/w\) | \(\sigma_1\) |
| Auxiliary one node | \(z-1\) | \(w-1\) | \(\sigma_2\) |

Choose disjoint coordinate neighborhoods at \(0,1,\infty\) on each component. The central curve has two rational components, each with three node branches, and dual graph consisting of two vertices and three edges. It is stable and has arithmetic genus \(3-2+1=2\). The three products define an actual auxiliary plumbing family. Performing the original sewing first and the other two sewings afterwards gives the same quotient: all three equivalence relations have the specified, disjoint supports, and the identity on the component complements respects every relation.

Two explicit stable differentials on the central curve are

\[
\begin{aligned}
\Omega_1|_{\mathbf P^1_z}&=\frac{dz}{z},&
\Omega_1|_{\mathbf P^1_w}&=-\frac{dw}{w},\\
\Omega_2|_{\mathbf P^1_z}&=\frac{dz}{z}-\frac{dz}{z-1},&
\Omega_2|_{\mathbf P^1_w}&=-\frac{dw}{w}+\frac{dw}{w-1}.
\end{aligned}
\]

For \(\Omega_1\), the paired residues are \((+1,-1)\) at the original zero node, \((-1,+1)\) at the infinity node, and \((0,0)\) at the one node. For \(\Omega_2\), they are \((+1,-1)\), \((0,0)\), and \((-1,+1)\), respectively. Thus every paired residue sum is zero. In particular, \(\Omega_1\) is regular and nonvanishing at the two one marks; its **residues** there are zero.

Orient \(A_1\) positively about the second-component infinity branch in coordinate \(1/w\), and \(A_2\) positively about the second-component one branch in coordinate \(w-1\). The residue calculation gives

\[
\int_{A_j}\Omega_k=2\pi i\delta_{jk}.
\]

The convergent corrections in Theorem 3.3 have zero \(A\)-periods, so this normalization is retained by the resulting holomorphic differentials on the smooth genus-two fibers.

## 3. Exact ordered cross-ratio and period identity

Fix a sufficiently small nonzero \(t\). Let \(U\) be the target's normalized coordinate on the four-marked sphere, with ordered retained points

\[
(A,B,C,D)=(\infty,1,0,\Lambda(t)).
\]

The auxiliary ordered branch pairs are

\[
(q_1,q_{-1})=(C,A)=(0,\infty),\qquad
(q_2,q_{-2})=(D,B)=(\Lambda,1).
\]

This order matters. Hu–Norton take \(B_i\) from \(q_{-i}\) to \(q_i\) on the normalization (p. 33, source line 1112), closed across the corresponding auxiliary neck. Consequently \(B_2\) tends to the path **from \(1\) to \(\Lambda\)**.

At \(\sigma_1=\sigma_2=0\), the stable differential with \(A_1\)-period \(2\pi i\) and \(A_2\)-period zero has residues \(+1\) at \(C=0\), \(-1\) at \(A=\infty\), and zero at the other two node branches. It is exactly

\[
v_1=\frac{dU}{U}.
\]

Uniqueness follows because subtracting this differential from any other with the same principal parts gives a holomorphic differential on \(\mathbf P^1\), hence zero. For comparison, the second normalized stable differential is \(dU/(U-\Lambda)-dU/(U-1)\).

The period limit can be proved directly from the correction construction, without using the general-period formula of Theorem 4.2. At the second auxiliary node, write \(xy=\sigma_2\). Summing the node identity (3.11) in the proof of Theorem 3.3 gives, because this node's residue is zero,

\[
v_{1,\sigma}=\xi_e(x)+I_e^*\xi_{-e}(y)
=d\bigl(F_e(x)+F_{-e}(y)\bigr),\qquad
F_e(0)=F_{-e}(0)=0.
\]

Here \(\xi_e=f_e(x)dx\) and \(\xi_{-e}=f_{-e}(y)dy\) are holomorphic local differentials. Their bounds on fixed smaller node disks follow directly from compact convergence in Theorem 3.3: on a fixed circle, \(f_e\) is the nonnegative Laurent projection of the coefficient of \(v_{1,\sigma}\), whereas the pulled-back opposite-branch term has only powers \(x^{-2},x^{-3},\ldots\). The Cauchy projection on that fixed circle transfers uniform convergence to every smaller disk. Thus \(|f_e|,|f_{-e}|\le C\) there uniformly for sufficiently small auxiliary parameters.

Across the neck, from \(x=\varepsilon\) to \(y=\varepsilon\), the exact integral is

\[
F_e(\sigma_2/\varepsilon)-F_e(\varepsilon)
+F_{-e}(\varepsilon)-F_{-e}(\sigma_2/\varepsilon),
\]

whose absolute value is at most \(2C(\varepsilon+|\sigma_2|/\varepsilon)\). First let the auxiliary parameters tend to zero, then let \(\varepsilon\) tend to zero. The neck contribution tends to zero; on the complementary fixed path, compact convergence gives the integral of \(dU/U\). This proves, for the fixed component-coordinate germs as well as the linear germs used in §5.3,

\[
\lim_{(\sigma_1,\sigma_2)\to(0,0)}\tau_{21}(t,\sigma_1,\sigma_2)
=\int_1^{\Lambda(t)}\frac{dU}{U}\pmod{2\pi i\mathbf Z}.
\]

Exponentiation removes the path ambiguity:

\[
\boxed{\displaystyle
\Lambda(t)=\lim_{(\sigma_1,\sigma_2)\to(0,0)}
\exp\bigl(\tau_{21}(t,\sigma_1,\sigma_2)\bigr).}
\]

Here \(\tau_{21}=\int_{B_2}v_1\) is **Hu–Norton's exact convention**. The formula contains no additional factor \(2\pi i\) in the exponent. With a separately defined period matrix \(\widehat\tau=\tau/(2\pi i)\), the same identity becomes \(\exp(2\pi i\widehat\tau_{21})\); this equality explicitly supplies the convention change.

To match the finite point coordinates used in §5.3, take the actual Möbius map

\[
\zeta=\frac{U}{U-2},\qquad U=\frac{2\zeta}{\zeta-1}.
\]

For the small values of \(\Lambda\) under consideration, all four images are distinct and finite:

| Branch | Target \(U\) | Source-style \(\zeta\) |
|---|---:|---:|
| \(q_1\) | \(0\) | \(0\) |
| \(q_{-1}\) | \(\infty\) | \(1\) |
| \(q_2\) | \(\Lambda\) | \(\Lambda/(\Lambda-2)\) |
| \(q_{-2}\) | \(1\) | \(-1\) |

The printed source differential pulls back exactly:

\[
\left(\frac1\zeta-\frac1{\zeta-1}\right)d\zeta
=d\log\frac{\zeta}{\zeta-1}
=d\log\frac U2
=\frac{dU}{U}.
\]

The exponential of the oriented source integral is consequently

\[
\frac{(q_2-q_1)(q_{-2}-q_{-1})}
{(q_2-q_{-1})(q_{-2}-q_1)}
=\frac{2q_2}{q_2-1}=\Lambda.
\]

This verifies the cross-ratio order directly from the differential and path, without assuming a convention for the word “cross-ratio.” Reversing the second ordered pair gives \(1/\Lambda\), a useful adverse control.

The finite-coordinate auxiliary products of §5.3 and the fixed component-coordinate products in §2 above need not have identical higher auxiliary-parameter terms. The common constant term has just been proved from the nodal differential and the path integral, which uses their exact common marked normalization. No equality of their complete auxiliary families is assumed.

## 4. Relation of the germ jets to the kernel coefficients

There is also a direct coefficient dictionary. Write one target germ as

\[
g(z)=z+az^2+bz^3+O(z^4),\qquad
h(x)=g^{-1}(x)=x-ax^2+(2a^2-b)x^3+O(x^4).
\]

The sphere bidifferential in the node coordinate \(x=g(z)\) is

\[
\frac{h'(x)h'(y)}{(h(x)-h(y))^2}\,dx\,dy.
\]

Hu–Norton's coefficient \(\beta^v_{e,e}\) in (3.1) is the constant term after subtracting \(dx\,dy/(x-y)^2\). Setting \(y=0\) and writing \(h=x+Ax^2+Bx^3+\cdots\) gives

\[
\frac{h'(x)}{h(x)^2}
=\frac1{x^2}+(B-A^2)+O(x),
\qquad B-A^2=a^2-b.
\]

Thus define \(\kappa_i:=\beta^{v_i}_{e,e}=a_i^2-b_i\). With the target's \(a_i=1/2\), \(b_i=\beta_i\), this is the exact relation

\[
\kappa_i=\frac14-\beta_i.
\]

The independently proved target cubic coefficient becomes

\[
C=\frac9{16}-\frac54(\beta_1+\beta_2)+4\beta_1\beta_2
=\frac3{16}+\frac{\kappa_1+\kappa_2}{4}+4\kappa_1\kappa_2.
\]

Finally, the analytic logarithm near \(\Lambda(t)/t=1\) satisfies

\[
\log\frac{\Lambda(t)}t
=-\frac t2+
\left(\frac1{16}+\frac{\kappa_1+\kappa_2}{4}+4\kappa_1\kappa_2\right)t^2
+O(t^3).
\]

Accordingly, the target cubic is recovered from the second regular coefficient of the auxiliary period after its \(\log t\) term. These last coefficient formulas are the present comparison's derivations from the already independently proved cubic. They are not represented as a formula printed by Hu–Norton. Their recursive method provides the related expansion machinery; extracting this coefficient requires the specified branch germs, stable differential, cycles, and the higher terms of the recursive summands identified in Remark 3.5. The bare leading path term of Proposition 3.4 alone does not supply that extraction.

## 5. Precise source cautions and the exact relied-on scope

The independent reader, the root's primary-source reading, and this check identified the following details relevant to invoking the machinery accurately. The relied-on material is Theorem 3.3 with its correctly normalized recursion and the explicitly checked fixed-\(t\), two-loop off-diagonal constant in §5.3.

1. **Smallness bound in the proof of Lemma 3.2, p. 17.** After the valid bound with ratio \(q=|s|M_1\), the text prints \(|s|<2M_1^{-1}\) before bounding the geometric sum by two. The stated conclusion follows after shrinking to \(q<1/2\), since \(1+q/(1-q)<2\). The theorem only requires sufficiently small parameters, so this explicit shrinking supplies the needed estimate.

2. **Extra sentence about off-diagonal seam products after Corollary 4.6, p. 28.** Its assertion that every off-diagonal product \(N_{e,h}N_{e,k}\) vanishes is not valid for the three-edge auxiliary graph above. With our orientations, the boundary relation on the first punctured sphere is \([\gamma_0]=[A_1]+[A_2]\). For dual cycles \(B_1,B_2\), both \(\gamma_0\cdot B_1\) and \(\gamma_0\cdot B_2\) equal one; their product is one with distinct indices. The common original neck therefore supplies the expected \(\log t\) term. The direct zero-residue neck proof in §3 does not use this extra vanishing assertion.

3. **Literal \(\log|s|\) in the complex-period formula.** Theorem 4.2, Corollary 4.6, and the holomorphy claim in Remark 4.5 print logarithms of moduli. A residue-\(r\) term on \(xy=s\), integrated from \(x=\varepsilon\) to \(x=s/\varepsilon\) along a continuously chosen path, is exactly \(r(\log s-2\log\varepsilon)\) on a branch. Its continuation around \(s=0\) changes by \(2\pi i r\). Replacing it by \(r\log|s|\) removes both the phase and this monodromy. The difference cannot be absorbed into the claimed holomorphic remainder: \(\partial_{\bar s}(\log s-\log|s|)=-1/(2\bar s)\). The adjacent remarks about paths and rotations do not supply a fixed holomorphic convention resolving this. Under \(x'=e^{i\alpha}x\), \(y'=e^{i\beta}y\), the parameter is exactly \(s'=e^{i(\alpha+\beta)}s\); making it \(|s|\) for all complex \(s\) requires parameter-dependent rotations. This check therefore does not invoke those literal general complex-period formulas. The direct residue-zero argument above proves the needed period limit, and the fixed-\(t\) off-diagonal constant in §5.3 contains no auxiliary logarithmic term.

4. **Arithmetic-genus wording in the introduction to §5.3, source 1096.** The passage uses arithmetic genus zero, while its concrete next model is a sphere with \(g\) pairs identified. For that model, the normalization exact sequence gives

   \[
   0\longrightarrow\mathcal O_C\longrightarrow\nu_*\mathcal O_{\mathbf P^1}
   \longrightarrow\mathbf C^g\longrightarrow0.
   \]

   The map from the one-dimensional space of constants to the node-difference space is zero, and \(H^1(\mathbf P^1,\mathcal O)=0\); hence \(H^1(C,\mathcal O_C)\cong\mathbf C^g\). Its arithmetic genus is \(g\). The comparison uses the explicit paired-point model and does not adopt the introductory wording or make any broader claim about Teichmüller-curve limits.

5. **Prefatory kernel normalization in §3.2, source 431.** The informal genus-zero example writes \(\widetilde K(z,w)=dz/(w-z)\). The formal normalization used by the recursion and by §5.3 is \(K(z,w)=dz/[2\pi i(z-w)]\). Their exact relation is \(\widetilde K=-2\pi iK\). The comparison uses the latter, together with \(\omega=2\pi i\,d_wK=dz\,dw/(z-w)^2\), throughout. It does not import the prefatory missing factor/sign into the period or kernel-coefficient dictionary.

These cautions are recorded with their exact effect. They do not alter the explicit marked-period identity proved here, or the prior independent proof of Theorem B.

## 6. Exact algebra control and final fresh-folder replay

`HU_NORTON_MAP_CHECK.py` is a complete standalone SymPy program checking the rational coordinate map, ordered cross-ratio, differential pullback, kernel coefficient, cubic coefficient dictionary, and regular logarithmic coefficient. It also checks the adverse reversed-mark order. It does not claim to test the analytic convergence theorem or period-degeneration argument.

After the final code was written, its SHA-256 was frozen as

`40cf8db2942bf4b3f9847af805a5065e57d6dda748b9c1af8088418e0a71c481`.

It was copied into the verified initially empty directory `/tmp/paper5_hu_norton_final_replay_z30m_q8x` and run there. The code was unchanged after this replay. The exact stdout, also preserved separately, is:

```text
Python: 3.12.16
SymPy: 1.14.0
inverse_coordinate_residual: 0
ordered_cross_ratio_residual: 0
dlog_pullback_residual: 0
swapped_pair_reciprocal_residual: 0
adverse_swapped_pair_minus_target: -(L - 1)*(L + 1)/L
kernel_regular_coefficient_residual: 0
cubic_coefficient_dictionary_residual: 0
regular_period_second_coefficient_residual: 0
mobius_special_case_residual: 0
PASS: all exact map identities; swapped-mark adverse control is nonzero.
```

The replay exited zero with empty stderr. The exact stdout SHA-256 is `bd3a329afa4aab52e35b2d79db2854dea89dff59490a21899a95ba1262a103b2`. The separate replay receipt is `HU_NORTON_MAP_CHECK_REPLAY.json`.

## 7. Exposure and preservation

This task began at `2026-12-07T03:43:25Z`, after the independent B/C proof, its freeze, the source comparison, the Erbin check, and the final-page visual review. The only new literature search was the exact Hu–Norton title/author lead. Versioned arXiv PDF and source were downloaded at approximately `03:43:51Z`. The search also returned publisher metadata, author-hosted primary material, and secondary listings; mathematical claims here use the actual primary text. Web-reader opens of the versioned arXiv URLs and publisher DOI failed, while the actual versioned downloads succeeded; the unversioned arXiv version-history page and author-hosted PDF opened successfully.

Source exposure comprised the relevant passages listed in §1, their local extracted-text contexts, keyword locator searches within this paper, and direct images of PDF pages 18, 27, 33 and 34. No other new literature lead was pursued. The source path/hash, page-image hashes, timestamps, independent-reader contribution, and output hashes are recorded in the machine receipt. The manuscript, the previously frozen blind proof, and its receipt and manifest were not edited.
