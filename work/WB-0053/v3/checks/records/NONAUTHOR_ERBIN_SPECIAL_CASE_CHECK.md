# Erbin's exact Möbius plumbing specialization

## Result

**The specialization is exact, and a short explicit credit sentence is warranted.** Harold Erbin's _A cubic closed string field theory_, arXiv:2611.14670v1, gives the plumbing equation and rational cross-ratio from which the \(\beta_1=\beta_2=1/4\) case of paper 5 follows by explicit coordinate and marking maps. The identity holds for the actual four-marked sphere throughout the indicated punctured plumbing disk, and hence at the level of its Taylor series at the node.

This check is source-aware work performed after the independent B/C proof was frozen. The frozen proof and computation were not modified. The primary-source passage, maps, and limits of the attribution are recorded below.

## 1. Primary source and checked passage

- **Author:** Harold Erbin.
- **Title:** _A cubic closed string field theory_. The author and title were checked in `cubic-closed-sft.tex`, lines 171–178.
- **Version:** arXiv:2611.14670v1.
- **Versioned primary source:** <https://arxiv.org/src/2611.14670v1>.
- **Archive SHA256:** `43ee8c92a297aad77155f3f613cfe0e79251845caf94e474e39a68e249164269`.
- **Extracted relevant file:** `sections/06-worldsheet.tex`.
- **Relevant file SHA256:** `7d410f00c94d4478b2b53d7e9e9edf4760ae77a3f6f6f9308b2fb0059ba5a038`.
- **Exact locator:** paragraph “The asymmetric cubic vertex,” source lines 224–259, with equation labels `eq:ws:half`, `eq:ws:plumbing`, and `eq:ws:cross-ratio`.

The source archive was retrieved by the source-audit agent from the versioned URL; its retrieval receipt reports HTTP 200, 213,510 bytes, and the archive hash above. I read the actual extracted primary source and independently rechecked its file hashes. I also read surrounding source lines 175–280, the section introduction, and keyword hits specifying the puncture positions and the later description of the normalizing map. No printed PDF section or equation number is asserted: this source pass supplied the TeX archive, without a PDF or `.aux` file.

The source's positive stub parameter will be denoted by \(b\) here, to distinguish it from paper 5's cubic germ coefficients \(\beta_i\). The checked passage places the ordinary component marks at \(\xi=0,\infty\), the gluing mark at \(\xi=1\), and gives the local gluing coordinate \(u\) by

\[
\xi=\frac{2b-u}{2b+u}.
\tag{1.1}
\]

It sews two copies by \(u_1u_2=q\) and prints

\[
Z(q)=\frac{(q+4b^2)^2}{16b^2q}
\tag{1.2}
\]

in a \((0,1,\infty,Z)\) frame. Its geometric discussion uses \(0<|q|<4b^2\), and restricts its vertex application to \(b\ge(1+\sqrt2)/2\). The correspondence below applies in particular to every parameter in that stated range.

## 2. Component coordinates, tangent normalization, and parameter scaling

On each component make the explicit Möbius coordinate change

\[
z=1-\xi=\frac{2u}{u+2b}.
\tag{2.1}
\]

It has the following exact effect on the three marks:

| Component mark | Erbin's \(\xi\) | Erbin's local \(u\) | Paper 5 component coordinate \(z\) |
|---|---:|---:|---:|
| Gluing mark | \(1\) | \(0\) | \(0\) |
| First retained mark | \(0\) | \(2b\) | \(1\) |
| Second retained mark | \(\infty\) | \(-2b\) | \(\infty\) |

Solving (2.1) gives

\[
u=\frac{bz}{1-z/2}.
\]

The derivative at the cap-center mark is \(du/dz=b\). Thus the derivative-one germ in the fixed \(z\)-frame is exactly

\[
g(z)=u/b=\frac{z}{1-z/2}
=z+\frac12z^2+\frac14z^3+\frac18z^4+\cdots.
\tag{2.2}
\]

On both components the same calculation applies. Consequently

\[
\boxed{\beta_1=\beta_2=\frac14},
\qquad
\boxed{t=q/b^2},
\]

because

\[
u_1u_2=q
\quad\Longleftrightarrow\quad
g_1(z)g_2(w)=q/b^2=t.
\tag{2.3}
\]

These are explicit biholomorphic component coordinate changes and an explicit parameter rescaling. They also show that all allowed values of the source's stub parameter produce the same two derivative-one germs after the prescribed marking normalization.

## 3. Exact global marking maps

Use the global coordinate \(W=u_1\) on the sewn sphere. On the second chart, \(u_2=q/W\). The four retained points, in paper 5's ordering, are

\[
\begin{array}{ll}
A=p_{1,\infty}:&W=-2b,\\
B=p_{1,1}:&W=2b,\\
C=p_{2,\infty}:&W=-q/(2b),\\
D=p_{2,1}:&W=q/(2b).
\end{array}
\tag{3.1}
\]

They are distinct for \(0<|q|<4b^2\). Paper 5 assigns \((A,B,C)\) the values \((\infty,1,0)\). The unique Möbius map doing so is

\[
M(W)=\frac{8b^2}{4b^2+q}
\frac{W+q/(2b)}{W+2b}.
\tag{3.2}
\]

Direct substitution gives \(M(A)=\infty\), \(M(B)=1\), and \(M(C)=0\), and gives at the fourth mark

\[
\Lambda=M(D)=\frac{16b^2q}{(4b^2+q)^2}.
\tag{3.3}
\]

An explicit ordering realizing Erbin's displayed \((0,1,\infty,Z)\) frame is the same list \((A,B,C,D)\), with normalizing map

\[
N(W)=\frac1{M(W)}
=\frac{4b^2+q}{8b^2}
\frac{W+2b}{W+q/(2b)}.
\tag{3.4}
\]

It has values \((0,1,\infty,Z(q))\) at that ordered list. Therefore \(\Lambda=1/Z\) here is realized by the explicit inversion of the global normalized coordinate.

The ordinary punctures in the source are also listed as \(0,\infty\) on each component, which gives the alternative ordered list \((B,A,D,C)\) in the notation (3.1). The corresponding normalizing map is

\[
N_+(W)=\frac{4b^2+q}{8b^2}
\frac{W-2b}{W-q/(2b)}.
\tag{3.5}
\]

Its values at \((B,A,D,C)\) are again \((0,1,\infty,Z(q))\). Thus the simultaneous swap of the two marks within each pair preserves the printed cross-ratio. In this alternative convention the direct coordinate map from \(v=N_+(W)\) to paper 5's normalized coordinate is

\[
v\longmapsto\frac{Z-v}{Z(1-v)}.
\tag{3.6}
\]

It sends the values at \((A,B,C)\), namely \((1,0,Z)\), to \((\infty,1,0)\), and sends the value \(\infty\) at \(D\) to \(1/Z\). Equations (3.4)–(3.6) make the marking relation explicit under either within-pair indexing convention; the conclusion does not depend on leaving a cross-ratio permutation implicit.

Substituting \(q=b^2t\) into (3.3) proves the exact identity

\[
\boxed{\displaystyle
\Lambda(t)=\frac1{Z(b^2t)}
=\frac{16t}{(4+t)^2}
=\frac{t}{(1+t/4)^2}.}
\tag{3.7}
\]

It is the same solvable Möbius family used as an adverse control in the independently frozen reconstruction. Its Taylor expansion begins

\[
\Lambda(t)=t-\frac12t^2+\frac3{16}t^3-\frac1{16}t^4+O(t^5).
\]

The generic cubic polynomial in paper 5 evaluates at this point to

\[
\frac9{16}-\frac54\left(\frac14+\frac14\right)
+4\left(\frac14\right)^2=\frac3{16},
\]

as required.

## 4. What this credit establishes

The checked Erbin passage supplies the **exact rational family** (3.7), including every Taylor coefficient, for the Möbius germs (2.2). This is a direct, explicitly proved specialization of Theorem B. A credit sentence next to the broader plumbing-expansion literature is therefore warranted.

The relationship to the generic coefficient has the precise algebraic form of the evaluation map

\[
\operatorname{ev}_{(1/4,1/4)}:
\mathbf C[\beta_1,\beta_2]\longrightarrow\mathbf C.
\]

Its kernel contains \(\beta_1-1/4\) and \(\beta_2-1/4\). Thus the single specialization does not determine the entire two-variable cubic polynomial: adding any multiple of either of these kernel elements preserves the verified special value. The generic jet-dependence statement still requires its full coefficient argument.

There is also a numerical obstruction to identifying these normalized Möbius germs with the particular full canonical pants caps used in Theorems B and C. For every positive canonical boundary parameter \(\lambda\),

\[
\beta_{\rm cap}(\lambda)-\frac14
=\frac1{16}+\frac{1}{16(\lambda^2+4)}>0.
\]

The three labelled marks fix the component coordinate uniquely, and division by the first derivative has already been performed. Hence the positive difference proves that the displayed Möbius germ and these canonical germs cannot be identified under those fixed normalizations. This explicitly states how the credited example relates to the canonical construction without inferring the latter from the former.

The scope audited here is the displayed passage and its exact coordinate correspondence. No claim is made that the 2026 citation is the earliest publication of this rational identity. The source itself cites earlier work on the same Möbius-coordinate vertices. The wider Yamada attribution is being handled by the parent literature audit; this check supplies an additional concrete specialization to credit alongside it.

## 5. Suggested short manuscript credit

A concise sentence supported by the checked primary source and the maps above is:

> Erbin also gives the exact Möbius-coordinate sewing \(Z(q)=(q+4b^2)^2/(16b^2q)\); with component coordinate \(z=1-\xi\), parameter \(t=q/b^2\), and the corresponding ordering of the four marks, it is the specialization \(\beta_1=\beta_2=1/4\) of Theorem B, for which \(\Lambda=1/Z=t/(1+t/4)^2\).

The citation should identify **Harold Erbin, _A cubic closed string field theory_, arXiv:2611.14670v1, paragraph “The asymmetric cubic vertex,” equations labelled `eq:ws:half`, `eq:ws:plumbing`, and `eq:ws:cross-ratio` in the versioned source**. A printed locator can replace these source labels once checked directly in the corresponding PDF. The sentence credits a verified exact special case; it is compatible with a separate citation of Yamada for the general plumbing-expansion framework.

## 6. Provenance and computation scope

This task began with a clock sample of **2026-12-07 03:23:33 UTC**, after both the blind freeze and the target comparison. The web service's attempt to open the arXiv abstract returned an access error. The source-audit agent then supplied the versioned archive's actual local path and retrieval receipt; the source itself was read from that archive. The first independent proof remains frozen, and none of its earlier exposure claims has been changed.

All new algebra is displayed in full in §§2–4. No new algebra program was executed in this check. The already frozen standalone program's exact Möbius-family calculation checks (3.7) through quartic order; its source and final empty-folder replay are unchanged. The new primary-source attribution and the explicit marking maps are documented here and in the companion JSON, without being backdated into the blind reconstruction.
