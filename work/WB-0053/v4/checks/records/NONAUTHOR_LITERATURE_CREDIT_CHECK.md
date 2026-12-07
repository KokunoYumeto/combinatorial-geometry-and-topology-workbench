# Nonauthor check of the proposed literature credits

## Decision

**Both proposed credit additions are justified and approved.** The inspected Radnell–Schippers material supplies the stated passage between full disk coordinates and parametrized boundaries, its map on morphisms, and holomorphic sewing. Yamada supplies convergent variational expansions for the same fixed-coordinate plumbing families, including an explicit genus-zero coordinate example. The exact maps below identify how those results enter the present construction.

The two additions do not assert that the concrete canonical-cap cubic formula or the fixed-surface isotopy counterexample appears in either earlier work. The proposed wording makes no first-priority claim about the general constructions. It preserves the target's existing proofs and gives the relevant prior machinery its credit.

The reviewer, `/root/paper5_blind_fibers`, did not write the root's proposal. This was a source-aware nonauthor check performed after reading the complete target. The target's mathematical source remained unchanged during this check. The proposal inspected here is `ROOT_LITERATURE_COMPARISON_PROPOSAL.md`, SHA-256 `6c45287c8c296d4c41d456bf3327e818680a6050e85318945f2b9d2d72337a44`.

## 1. Primary material actually inspected

### Radnell–Schippers

David Radnell and Eric Schippers, *Quasisymmetric sewing in rigged Teichmüller space*, arXiv:math-ph/0507031v2; published in *Communications in Contemporary Mathematics* 8 (2006), 481–534.

- Source archive: [arXiv source](https://arxiv.org/src/math-ph/0507031), local file `/tmp/paper5-root-literature/radnell_schippers.bin`, 62,229 bytes, SHA-256 `d777286ff3757164a2eafbf22f382dfa55b042bf59373b704617eef29280605c`.
- Actual inspected TeX: `/tmp/paper5-root-literature/radnell_schippers/RadnellSchippers_Oct13.tex`, 169,181 bytes, SHA-256 `275ef820a28203f0776737ef225aeea9b5197dd32c41e93a7510a79fea146ce7`.
- Textual ranges read: lines 1090–1140, 1870–2210, and 3260–3400. These include the sewing quotient, rigging definitions and equivalence relations, explicit extension of morphisms, the cap/border conversion and its proof, and the holomorphic sewing theorem and proof.
- The theorem numbers 5.9 and 6.7 were checked in the text of the independent [MPI 2005-63 PDF witness](https://webdoc.sub.gwdg.de/ebook/serien/e/mpi_mathematik/2005/63.pdf), `/tmp/paper5-root-literature/radnell_schippers_pdf_2.pdf`, 406,822 bytes, SHA-256 `7006d9b615e106edc1bf0132fb8995189cfaa99a3075c55df357e41a09fb843e`. This is recorded as an earlier PDF witness, not relabelled as the arXiv v2 PDF. Its statements agree with the inspected TeX.

### Yamada

Akira Yamada, *Precise variational formulas for abelian differentials*, *Kodai Mathematical Journal* 3 (1980), 114–143, [DOI 10.2996/kmj/1138036124](https://doi.org/10.2996/kmj/1138036124).

- Actual journal PDF: [J-STAGE PDF](https://www.jstage.jst.go.jp/article/kodaimath1978/3/1/3_1_114/_pdf/-char/en), `/tmp/paper5-root-literature/yamada.pdf`, 1,883,223 bytes, SHA-256 `53a8a290d852b6c7276939bb6c27336ac8cb1c701c7d14f551fa99f1fecb6d15`.
- The extracted primary text was read for the pinching construction on printed pp. 115–116, the expansion and analyticity arguments around Theorems 3–4 on pp. 123–128, and Example 1 on pp. 140–142.
- The actual page images of printed pp. 125, 126 and 140 were inspected visually. They show the holomorphy statement at the node, the general coefficient theorem and recurrence, and the genus-zero example using a normalized meromorphic coordinate. The formulas relevant to this assessment were not accepted solely from OCR.

The hashes above were independently recomputed at `2026-12-07T03:22:43.481791+00:00`. These sources were already available as temporary files; this reviewer does not claim to have performed the downloads. No external source archive is copied into the deliverable records.

The Maloni–Series work mentioned in the root proposal was not read by this reviewer. No additional assertion about that work is certified here. The two requested amendments cite Radnell–Schippers and Yamada only.

## 2. Exact cap/border and sewing maps

Let \(J(z)=1/z\). Radnell–Schippers's puncture-model rigging \(\phi_h\) is a local coordinate whose inverse is embedded on the unit disk, with a quasiconformal extension across its boundary; the closed coordinate disks are mutually disjoint. The cap/border map is

\[
(X,(\phi_h))\longmapsto
\left(X\setminus\bigcup_h\phi_h^{-1}(\mathbb D),
\left.(J\circ\phi_h)\right|_{\phi_h^{-1}(S^1)}\right).
\tag{2.1}
\]

The inverse attaches the parametrized unit disks. Their morphism-extension statement supplies the exact map \(\phi_{2,h}^{-1}\circ\phi_{1,h}\) on an attached disk, agreeing with the given map on the retained bordered part.

For a canonical full cap, take \(\phi_h=w_h\). Its analytic collar extension is in particular a quasiconformal extension, and the full-cap collars can be chosen disjoint. Thus it lies in the actual coordinate class of (2.1). Cutting removes exactly that full cap. Reattaching it is identified with the original surface by the identity on the complement and by \(w_h^{-1}\) on the inserted disk. The two descriptions agree along the attaching circle and, in this analytic case, on their collar charts.

For one paired edge, choose the boundary riggings

\[
\psi_h=1/w_h,
\qquad \psi_{h'}=c/w_{h'}.
\]

They are orientation-preserving in the boundary orientation used in Radnell–Schippers. The ordinary rigged sewing map is exactly

\[
\psi_{h'}^{-1}\circ J\circ\psi_h
=w_{h'}^{-1}(c/w_h).
\tag{2.2}
\]

This is the target's toric pairing. The identities on the retained pieces and (2.2) on every collar give the same sewn quotient, including an edge whose two distinct flags are on one component.

The target retains full caps and actual pairings; its groupoid does not require independent choices of all coordinate phases. The precise passage through the rigged formulation is therefore made after choosing phases and then descending through their changes. For \(\widetilde w_h=\xi_hw_h\), \(|\xi_h|=1\), the same pairing has \(\widetilde c=\xi_h\xi_{h'}c\). In (2.2), the changed first rigging is \(\xi_h^{-1}\psi_h\) and the changed second rigging is \(\xi_h\psi_{h'}\). Since \(J\circ(\xi_h^{-1}\cdot)=(\xi_h\cdot)\circ J\), the two factors cancel and the actual sewing map is unchanged. The morphism extension formula descends in the same way.

Inactive cusp markings can be carried as extra interior marked points throughout these explicit maps. To place every marked point into the fully rigged source convention, choose auxiliary disjoint coordinate disks there, apply (2.1), and then refill those unused disks with their identical coordinates and forget their auxiliary riggings. On each refilled disk the comparison map is its original inverse coordinate; on the remaining surface it is the identity. Consequently the active construction after forgetting those choices is independent of every auxiliary rigging. This spells out the relationship for the target's mixed active/cuspidal setting.

Finally, the target's canonical equal-length restriction has an additional verified metric statement. On both banks the arclength coordinate has the same scale, so (2.2) is an arclength isometry. The Fermi metrics

\[
du^2+\cosh^2(u)\,ds^2
\]

then glue across \(u=0\). This is the metric compatibility proved in the target. Thus its full-cap geodesic equivalence is obtained from the known cap/border maps by the stated canonical and equal-length choices, with the phase descent and metric check just given.

Radnell–Schippers Theorem 6.7 states holomorphicity of the general sewing maps in their rigged Teichmüller and moduli parameter spaces. Pulling that operation back along the canonical-cap assignment uses the latter's stated real-analytic dependence. The proposed credit does not assert additional holomorphic dependence of that canonical-cap assignment.

## 3. Exact relation to Yamada's plumbing expansion

Choose the target's embedded coordinate disks \(|\zeta|<R_1\), \(|\eta|<R_2\). Set

\[
z_1=\zeta/R_1,\qquad z_2=\eta/R_2,
\qquad \epsilon=t/(R_1R_2).
\]

Then Yamada's equation \(z_1z_2=\epsilon\) is precisely \(\zeta\eta=t\). The identity on the component complements and these rescalings on the annulus give inverse biholomorphisms of the sewn fibers. The tensor rescaling is consistent as well:

\[
\epsilon\,\partial_{z_1}\otimes\partial_{z_2}
=t\,\partial_\zeta\otimes\partial_\eta.
\tag{3.1}
\]

Yamada's construction permits genus zero, and Example 1 explicitly takes both components to be spheres. Theorem 4 gives all orders of the normalized fundamental bidifferential's expansion for the fixed pinching coordinates. The preceding text on printed p. 125 establishes holomorphy at the node using Theorems 2 and 3. The proposed locator “Theorems 3–4, pp. 123–127; Example 1, pp. 140–142” therefore reaches the asserted convergent-expansion result. It does not purport to reproduce the target's specific four-point coefficient.

On a smooth genus-zero fiber, let \(Z_t\) be the target's meromorphic coordinate with pole coefficient one at the first infinity and value zero at the second infinity. Its fundamental bidifferential is

\[
\omega_t(P,Q)=
\frac{dZ_t(P)\,dZ_t(Q)}{(Z_t(P)-Z_t(Q))^2}.
\tag{3.2}
\]

Use the fixed coordinate \(u=1/z\) at the first infinity \(P_\infty\). Since \(Z_t=1/u+O(1)\),

\[
\alpha_t(Q):=-\left.
\frac{\omega_t(P,Q)}{du(P)}\right|_{P=P_\infty}
=dZ_t(Q).
\tag{3.3}
\]

The minus sign follows by dividing \(dZ_t(P)=(-u^{-2}+O(1))du\) by the square of \(Z_t(P)-Z_t(Q)=u^{-1}+O(1)\). This verifies the root proposal's sign and normalization. The resulting differential has one double pole with zero residue. Its primitive on the sphere minus that pole is single valued; specifying value zero at the second infinity determines exactly \(Z_t\). The root's fiberwise integral expression is therefore correct.

For a convergent Taylor reconstruction directly from Yamada's expansions on fixed component complements, one can avoid integrating any series along a path crossing the shrinking neck. The following explicit recovery supplies that point.

Let \(R=p_{1,1}\), \(Q_0=p_{2,\infty}\), and use fixed local coordinates \(r=z-1\) at \(R\), \(v=1/w\) at \(Q_0\). Define

\[
A_t=\alpha_t(R)/dr,
\quad B_t=\alpha_t(Q_0)/dv,
\quad C_t=\omega_t(R,Q_0)/(dr\,dv).
\]

Because \(Z_t(Q_0)=0\), equation (3.2) gives the exact identity

\[
Z_t(R)^2=\frac{A_t B_t}{C_t}.
\tag{3.4}
\]

The fixed-coordinate leading plumbing terms, in the derivative-one normalization, are

\[
A_t=1+O(t),\qquad B_t=t+O(t^2),\qquad C_t=t+O(t^2).
\]

These are also the direct leading terms of the target's normalized section and of (3.2): on the first component \(Z_t=z+O(t)\), and on the second \(Z_t=t/w+O(t^2)\). Hence the quotient in (3.4) extends holomorphically to zero with value one. Its holomorphic square root with value one is \(Z_t(R)\).

The numerator is obtained by the fixed-path integral

\[
Z_t(p_{2,1})=\int_{Q_0}^{p_{2,1}}\alpha_t,
\tag{3.5}
\]

where the path is entirely inside the unchanged second component complement. Yamada's locally uniform convergent expansions can be integrated there term by term. Equations (3.4) and (3.5) then recover

\[
\Lambda(t)=
\frac{\displaystyle\int_{Q_0}^{p_{2,1}}\alpha_t}
{\displaystyle\sqrt{A_tB_t/C_t}},
\]

with the specified square-root branch. Thus the general expansion machinery determines the Taylor expansion of the same normalized cross-ratio through exact evaluations, a fixed-path integral, and analytic scalar operations. No unproved termwise neck integration is required.

The root's proposed manuscript sentence states only the existence and relevance of Yamada's convergent fixed-coordinate variational expansions. It is accurate as written. The fixed-path recovery above strengthens the explanatory comparison record; it requires no new mathematical assertion in the manuscript.

## 4. Assessment of the exact proposed wording

### Yamada addition

> Convergent variational expansions for fixed-coordinate plumbing were obtained by Yamada [Theorems 3–4, pp. 123–127; Example 1, pp. 140–142]. The cubic calculation here extracts the normalized four-point coefficient needed for the canonical-cap comparison.

**Approved.** The source contains the convergent expansion machinery, its full-order coefficients and the genus-zero example. The exact parameter map (3.1) identifies the plumbing families. Equations (3.2)–(3.5) identify the target's coordinate and cross-ratio. No earlier printed copy of the target's special cubic polynomial is asserted. The printed p. 125 holomorphy paragraph invokes Theorems 2 and 3, which is recorded here for precision; the proposed page range already includes that paragraph.

### Radnell–Schippers addition

> The passage between full cap coordinates and parametrized boundaries is the border–puncture correspondence of Radnell and Schippers [Theorem 5.9]; their Theorem 6.7 proves holomorphicity of sewing. The next proposition records its restriction to canonical caps with equal-length pairings, including the compatibility of the sewn hyperbolic metric.

**Approved.** The source statements and exact maps (2.1)–(2.2) support the credit. The explicit phase descent, preservation of inactive marks, and Fermi metric calculation identify the target's precise full-cap groupoid. The sentence gives credit to the existing analytic construction while retaining the target's proof of the canonical metric compatibility.

The new bibliography entries should identify the actual Yamada journal/DOI and the Radnell–Schippers arXiv v2 locator, as the root proposal requests. This review does not certify separate amendments subsequently proposed by another reader, such as a Möbius special-case credit or an updated same-series bibliography title; those have their own approval records.

## 5. Final scope statement

The primary-source identities, theorem locators, and coordinate comparisons required for these two additions have been checked. The comparison establishes concrete maps and their normalizations; it does not assert that all results about the named subjects are unrelated or claim an exhaustive absence of prior work. The inspected target needs no mathematical correction from this check. Both minimal credit additions may be inserted with their bibliography entries and the accurately scoped closing check note.
