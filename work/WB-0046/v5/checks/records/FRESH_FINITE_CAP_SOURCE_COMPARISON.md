# Source-aware comparison with the frozen finite-cap reproof

## Verdict and provenance boundary

**PASS. Theorem A and the mathematics of Sections 3–5 agree with the complete frozen reproof. No genuine mathematical gap was found in the compared material.** The exact correspondence, including the scalar change between the two sextic expressions, is given below.

This is a **source-aware comparison after the independent freeze**, not a second statement-only reproof. The independent proof and its receipt were frozen at **2026-12-07 09:24:25 UTC**. The first target-source exposure in this task followed authorization and was recorded at **2026-12-07 09:28:30 UTC**. Both frozen files were rehashed before and after the comparison and remain unchanged.

This record was prepared at **2026-12-07 09:40:45 UTC**. The separate final-layout review completed individual inspection of all 26 final PDF pages at **2026-12-07 09:37:06 UTC**.

## Exact artifacts

| Artifact | SHA256 |
|---|---|
| Final source, grothendiecks_conformal_surgery_finite_cap_data_one_cut.tex | 9feaa8e02cb6450e07dfb5521d25ccc9f96163dc4b29f08332c37429d9677587 |
| Final PDF, same basename | ee16393c7ac02f7c7af19ddcfc5cabe95c6b66f232e66afa849a1f3cbb4cd9f3 |
| BUILD_RESULT.json | 742ab5ef5959fea40d78e2c87118e5fdce8034a0cb62bdc0cc5a575d05d0b59d |
| Frozen FRESH_FINITE_CAP_REPROOF.md | fa1c6df4228c20eabca6df22b2eec2da149ba1b92c8486fac4920b5c7db6196e |
| Frozen FRESH_FINITE_CAP_REPROOF.json | a67df17786c49c3d57dd782b7ff68ac502924fdd086806c407efe8d14f80f956 |

The source and PDF are in /workspace/scratch/c80dffcaa5c0/COMPLEXITY_JOINT/PART_A/AUDIT/papers/88_2612.00005v3/next_version/. The build receipt and both frozen files are in /workspace/scratch/c80dffcaa5c0/COMPLEXITY_JOINT/PART_A/AUDIT/papers/88_2612.00005v3/records/.

The verified build receipt is dated **2026-12-07T09:32:26.022412+00:00**, names the exact final source and PDF hashes above, records three successful TeX passes, and contains empty undefined-reference, overfull-hbox, and overfull-vbox lists. It reports 26 pages. I read and hashed that receipt; I did not rebuild the paper.

## Scope identity across the final phase correction

The first source inspected had SHA256 **8e1b62d2ed8d88f56f642fd2ba32e02d0297b1d280b2c565dcc7e968eef24d35**. I read its Theorem A and Sections 3–5. The root then paused the page review for a correction outside that mathematical scope. No page of the earlier PDF was rendered or viewed.

The final source above has the following exact scoped content:

| Scope and extraction rule | Bytes | Lines | SHA256 |
|---|---:|---:|---|
| Theorem A, from its begin-maintheorem tag through its end tag, with one trailing newline | 1080 | 22 | 90a03945e550be2d3d1b7117d41e02c70f9be992f1efef6180fcd1ba34b47c71 |
| Sections 3–5, from the projective-structure section heading up to the Part II heading, trimmed only at the end and given one trailing newline | 20157 | 449 | 2e945ece5c883cd65fb17105e01378304d1b2f23b382d6c391affb767904bba9 |

Theorem A is **byte-identical to the theorem in the frozen statement packet** under the stated extraction rule. The Sections 3–5 hash is unchanged across the phase correction. Thus the comparison of those sections applies to the actual final source. The corrected warning and closing provenance text were separately visible on final PDF pages 5 and 25.

## Exact correspondence of the main proof

| Final source | Frozen reproof | Verified correspondence |
|---|---|---|
| Theorem A, printed p. 4 | §§3–9 | Same surface, marks, positivity at the observed end, normalized jet, both bounds, linear reconstruction, all lengths, core and cap conclusions. |
| Lemma 3.2 and equations (3.1)–(3.3), pp. 8–9 | §§3.1–3.3 | Same collar continuation, power developing map, Schwarzian coefficient, and cusp value. |
| Lemma 4.1, pp. 9–10 | §5.1 | Same square-root primitive and global sixth differential, including extension through zeros and pole order at most six. |
| Lemma 4.2, p. 10 | §5.2 | Same local coefficient $-m(m+4)/8$, simple-pole coefficient $3/8$, exclusion at all marks, and positive-degree contradiction. |
| Proof of Theorem A: equal observed coefficients, p. 10 | §§4, 6–7 | Same loss of three derivative orders and vanishing as a section of $K^2(2\Delta)$ to order $N>2\kappa$. |
| Proof of Theorem A: unequal observed coefficients, pp. 10–11 | §§5–7 | Same sextic argument after the explicit invertible scalar change proved below. |
| Reconstruction equation (4.4), p. 11 | §8, equation (8.3) | Same affine space and same finite coefficient equations, with one scalar for the unknown observed length. |
| Length extraction and marked uniqueness, p. 11 | §9 | Same nonnegative inverse of the double-pole coefficient; the frozen proof expands the atlas and fixed-surface marking identifications. |
| Three-puncture connection and Proposition 5.1, pp. 12–13 | §10.1 and §10.6 | Same unique rational connection and the same simple-pole and constant-term coefficient calculations. |

### Local model: the exact choice of exponent

The source writes a developing map as $M(w^{ia})$, with $|a|=\ell/(2\pi)$. The frozen proof uses
\[
F=i\,w^{-i\ell/(2\pi)}.
\]
Taking $a=-\ell/(2\pi)$ and $M(\xi)=i\xi$ gives exactly the frozen expression. Reversing the collar convention gives the Möbius inversion $F\mapsto-1/F$, so the Schwarzian coefficient is unchanged. The source's $A_i$ is the frozen proof's $\rho_i$, and its observed $A_1$ is the frozen proof's observed $c$:
\[
A_i=\rho_i=\frac12\left(1+\frac{\ell_i^2}{4\pi^2}\right).
\]
The exact map $w\mapsto w/w'(0)$ is a nonzero scalar multiplication. Its Schwarzian and logarithmic derivative agree with those of $w$, as used in both proofs.

The source also explicitly states unchanged faithful hyperbolic holonomy. Its justification is valid: attaching cylinders retains the fundamental group and continues the original projective charts; completing the original core by funnels at positive boundaries gives a complete hyperbolic surface whose deck representation is faithful. This additional assertion does not enter the finite-degree obstruction.

### The scalar change in the unknown-length argument

Put $\delta=A_2-A_1\ne0$. Let
\[
Q_f=\mathcal P_2-\mathcal P_1
\]
be the differential used without rescaling in the frozen proof. The source uses
\[
Q_s=\frac{Q_f}{\delta}.
\]
This is multiplication by a fixed nonzero complex scalar, with inverse $Q_f=\delta Q_s$. It preserves the allowed poles and zeros with multiplicity.

Write
\[
\Theta(\mathcal P,Q)
=\left(\Pi q^2-\frac12qq''+\frac58(q')^2\right)(dz)^6.
\]
Every term is quadratic in $q$ and its derivatives, so
\[
\Theta(\mathcal P,\delta Q_s)=\delta^2\Theta(\mathcal P,Q_s).
\]
The frozen expression and source expression therefore satisfy the exact identity
\[
\begin{aligned}
R_f
&=\Theta(\mathcal P_1,Q_f)
-\frac{A_1-1/2}{\delta}Q_f^3\\
&=\delta^2\left(\Theta(\mathcal P_1,Q_s)
-(A_1-1/2)Q_s^3\right)
=\delta^2R_s.
\end{aligned}
\]
Thus their vanishing orders and zero identities coincide. The source's local estimate
$q_s=(h_1'/h_1)^2+O(z^{N-2})$ is precisely the frozen estimate
$q_f=\delta(h_1'/h_1)^2+O(z^{N-2})$ under this map. The two arguments reach the same global contradiction.

### The twisted-bundle vanishing orders

Both proofs keep the required local-frame correction. An ordinary coefficient $O(z^{N-2})$ becomes a section coefficient $O(z^N)$ in the frame $z^{-2}(dz)^2$ of $K^2(2\Delta)$. Likewise $O(z^{N-6})(dz)^6$ becomes a section coefficient $O(z^N)$ in the frame $z^{-6}(dz)^6$ of $K^6(6\Delta)$.

Consequently the comparisons are exactly
\[
N>2\kappa,\qquad N>6\kappa,
\]
giving the stated orders $2\kappa+1$ and $6\kappa+1$. The source includes the derivative explanation for both jet estimates and the order estimates for all four sextic terms. No extra vanishing order is assumed.

### Linear reconstruction, including algebraic competing solutions

Using the same cuspidal reference connection and basis of
$H^0(X,K^2(2\Delta))$, the source equation (4.4) has exactly the frozen matrix rows
\[
[z^k]\left(\Pi^0+\sum_j x_jq_j-\mathcal S(H_N)
-A(H_N'/H_N)^2\right)=0,
\qquad -2\leq k\leq N-3.
\]
There are $N$ rows. The unknowns are the basis coefficients and $A$. The canonical pair supplies consistency.

The source expressly compares an arbitrary other algebraic solution with the canonical pair. Its sextic construction uses the canonical connection for the inequalities at all marked ends. It does not impose those inequalities on the competing connection. This is the same kernel argument proved in the frozen §8 and establishes uniqueness over the full complex affine space. The all-end recovery
\[
\ell_i=2\pi\sqrt{2A_i-1}
\]
uses the nonnegative root and gives zero exactly at a cusp.

## Expanded identifications behind the source's final sentence

The source concludes that Mondello's marked uniqueness recovers the core and its caps. The frozen proof supplies the complete fixed-surface identification, which applies directly here.

A marked core isometry extends over a positive cylinder by
$\zeta\mapsto\zeta+s_0$, hence over its cap by
$w\mapsto e^{2\pi i s_0/\ell_i}w$. At a cusp it extends across the filled puncture. The resulting conformal self-map of the fixed $X$ is isotopic to the identity relative to its labelled marks. Its lift to $\mathbb H$ commutes with the deck group. That group is nonabelian, of free rank $\kappa+1\geq2$, while the centralizer of a nonidentity element of $\mathrm{PSL}_2(\mathbb R)$ is abelian. The lift and the self-map are therefore the identity. This proves equality of the embedded cores and cap domains, with their markings.

Corollary 4.5 additionally mentions equality of projective structures. Equality of connection coefficients gives that identification through
$y''+\tfrac12\Pi y=0$: two solution bases are related by a constant invertible matrix, and their ratios are related by its Möbius transformation. This is written out in frozen §9.2. These explicit bridges establish the source's conclusions; no mathematical gap remains in these abbreviated passages.

## Remaining mathematics in Sections 4–5

### Scalar germs, full caps, and forgetting an end

Corollaries 4.4–4.6 follow by exact maps already proved in the frozen document. Nonzero scalar multiplication cancels in $w/w'(0)$. A pointed disk automorphism is a rotation, so equal embedded pointed caps give the same normalized germ. Replacing a positive length by zero changes the labelled vector and therefore prevents equality of any retained positive cap, by Theorem A.

### The unstable example

Example 4.3 uses $Q=(dz)^2/z^2$ on the twice-punctured sphere, with two double poles and no zeros. Its divisor has degree $-4$, and $\kappa=0$; this is exactly the equality case left by the degree computation. The example is explicitly presented as a logarithmic projective model. The absence of a finite-area negative-curvature core with this unstable topology also follows from Gauss–Bonnet: with geodesic boundaries and cusp ends its area would be $-2\pi\chi=0$. There is no conflict with the theorem's stable surface hypothesis.

### The torus proposition

Proposition 4.7 is supported by its displayed computation. In an affine coordinate on the universal cover of a compact torus, transition maps are translations and have zero Schwarzian, so the coefficient of the canonical connection is lattice-periodic. A projected embedded round disk would give
\[
\Pi(z)=\frac{1+x}{2(z-z_0)^2}
\]
on an open set. Meromorphic continuation gives that equality on $\mathbb C$. The right side has one pole and cannot be invariant under a nonzero lattice translation: translation moves its pole to a different point. This contradicts periodicity. The Bergman metric is a positive constant multiple of $|dz|^2$ because the holomorphic one-forms are multiples of $dz$. Its balls below the injectivity radius are exactly the excluded embedded round disks. The proof gives the required concrete obstruction.

### The three-puncture coefficients

In the source notation the common rational connection is
\[
\Pi(z)=\frac{A_0}{z^2}+\frac{A_1}{(z-1)^2}
+\frac{A_\infty-A_0-A_1}{z(z-1)}.
\]
The source derives uniqueness directly and includes cusps. Expanding
$h=z+bz^2+cz^3+O(z^4)$ gives
\[
(h'/h)^2=z^{-2}+2bz^{-1}+4c-b^2+O(z),\qquad
\mathcal S(h)=6c-6b^2+O(z).
\]
These are the expansions already present in frozen §10.1. Equating the two coefficients gives exactly source (5.2)–(5.3). The inverse series in the source is the corresponding series reversion.

Source Example 5.2 obtains $b=1/2$ and $5/4$ from its two actual canonical length triples. The frozen proof contains a different actual family, with $A_0=1$, $A_1=A_\infty=1+s$, that keeps $b=1/2$ while changing $c=3/8+s/10$. These examples have the claimed relations to the same formulas. Corollary 5.3 follows from the exact map $u\mapsto u/\rho$ for a concentric subdisk, which leaves all derivative-normalized coefficients unchanged.

Historical attributions to Grothendieck and the bibliographic claims about Fırat are outside this finite-proof comparison. The formulas and deductions in this scope have direct proofs in the source, so this scope does not depend on validating those attributions.

## Exposure and execution record

After authorization I read the exact initial source's lines 105–137 and 308–758, together with a heading/label search restricted to that file. I verified the final source's scoped text by its exact extraction hashes and compared Theorem A byte-for-byte with the statement packet. I read the exact BUILD_RESULT.json. I then viewed every page of the final PDF through an individual view_image call on its rendered PNG; that exposed the rest of the final paper only after the independent proof freeze.

The PDF skill was read for the rendering workflow. No broad internet search, other agent's proof record, or other target/audit mathematical record was used in this comparison. The final-page review record contains the image hashes and individual observations.

No new numerical or symbolic test suite was run. The mathematical adverse controls cited here are those already frozen in the independent proof. The additional executable operations checked artifact hashes, scoped text identity, PDF metadata, rendering, and document formatting. No target source, target PDF, build receipt, frozen proof, shared REVIEW file, or shared event record was edited.

## Conclusion

The final Theorem A is the exact assertion independently proved before target exposure. Its source proof follows the same complete global argument, with the explicit scalar correspondence above. Its reconstruction clause proves uniqueness against arbitrary complex algebraic solutions, and its geometric conclusions have the exact local and marked-global identifications supplied in the frozen proof. The compared mathematics passes with **zero genuine gaps**.
