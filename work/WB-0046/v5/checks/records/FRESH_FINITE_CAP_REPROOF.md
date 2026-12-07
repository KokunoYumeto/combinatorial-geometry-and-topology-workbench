# Fresh statement-only reproof of the finite-cap assertion

## Status and scope

This document proves every clause of the supplied finite-cap assertion from the isolated statement, the permitted published Mondello theorem, and the classical results stated explicitly below. It includes the construction of the projective structure, the local cap and cusp formulas, both jet orders, the finite linear reconstruction, the recovery of every length, and the identification of the marked cores and embedded caps. The final section contains explicit adverse controls, including an actual family of canonical graftings.

The associated JSON receipt records the completion and self-check time in UTC and the SHA256 of this complete document. No target proof, prior audit proof, review, proof overview, history, or another agent's mathematical record was read before that freeze. No mathematical helper program was created or used.

## 1. Exact source exposure and bibliographic identity

### 1.1 Statement packet

The complete statement packet read was:

`/workspace/scratch/c80dffcaa5c0/COMPLEXITY_JOINT/PART_A/AUDIT/papers/88_2612.00005v3/records/FRESH_FINITE_CAP_STATEMENT_ONLY.md`

Its SHA256, checked before the derivation, was:

`3d2d290b79bf7b961e2ba1032aa7dec6198d6ff75f4050be609a4f8eb8661734`.

### 1.2 Permitted primary source

The actual permitted publisher bytes are Gabriele Mondello, **Riemann surfaces with boundary and natural triangulations of the Teichmüller space**, *Journal of the European Mathematical Society* **13** (2011), 635–684, DOI [10.4171/JEMS/263](https://doi.org/10.4171/JEMS/263).

The PDF path and SHA256 are:

`/tmp/paper2_source_audit/Mondello_published/source.pdf`

`422704aaf610ea6838ef51588ead7640df9b150c8b18bad6316157acd07cd33f`.

The permitted extracted text path and SHA256 are:

`/tmp/paper2_source_audit/Mondello_published/extracted.txt`

`b57133f1bdad3e7fef4435945eeebdd20728a6d3e21f97120f940e136f1194fc`.

The packet's prose names a different Mondello title, *Triangulated Riemann surfaces with boundary and the Weil–Petersson Poisson structure*. The actual permitted PDF instead has the title and bibliographic identity given above, and its Theorem 5.4 is on printed page 660, exactly as the packet's theorem locator specifies. After I reported the discrepancy, the root agent confirmed that the title in the packet was mistaken and that the permitted PDF path, bytes, and theorem locator were intended. That communication supplied no mathematical premise or proof route. The original packet was neither edited nor rehashed as a replacement packet.

### 1.3 Exposure sequence

The source reads, in their actual order, were:

1. `sha256sum` and `cat` of the exact statement path in §1.1, reading the entire packet.
2. `sha256sum` of the two exact Mondello paths in §1.2, followed by `rg -n -C 18 'Theorem 5\.4|infinite graft|grafting|graft|hyperbolic surface'` restricted to the permitted extracted text. The tool reported 17,428 output tokens and truncated its returned excerpt. The returned published-source snippets included the title and abstract, the introduction, §2.2, portions of §5, appendices, the symbol table, and references. This was an exposure to that permitted published text, not a search of the audit workspace or of the internet. A concurrent clock reading was **2026-12-07 09:10:32 UTC**.
3. `sed -n '1090,1210p'` and `sed -n '1240,1310p'` of that same extracted text. These returned the end of §5.4, §5.5, part of §5.6, Theorem 5.12, and Remark 5.13, on printed pages 661–666.
4. `sed -n '999,1090p'` and `sed -n '1214,1254p'` of that same extracted text. These returned the end of the preceding discussion, §5.4 and Theorem 5.4 on printed pages 659–660, and §5.6.1 on printed page 664 with adjacent text.
5. The root agent's bibliographic clarification described in §1.2.

The PDF itself was hashed; the mathematical reading used its permitted extracted text. No other external mathematical source was consulted. There was no accidental exposure to forbidden material. A later working clock reading was **2026-12-07 09:18:04 UTC**; that was a progress timestamp, not a freeze timestamp.

Artifact maintenance also used readback, line and word counts, and three executed one-shot Python commands to inspect or repair Markdown math delimiters. One attempted orchestration call had a JavaScript syntax error before its command executed. These were text-maintenance operations on this proof file; they performed no mathematical computation and created no helper file. The completed proof was then read back in full for self-check before the freeze.

### 1.4 Primary result used

The substantive published input is Mondello's Theorem 5.4, printed p. 660, in its finite, smooth, marked stratum: the conformal marked surface together with its prescribed nonnegative boundary lengths determines a unique marked hyperbolic core whose infinite grafting has that conformal surface. Section 5.4, pp. 659–660, specifies the attachment of a flat half-infinite cylinder at each positive boundary and the retention of a cusp at each zero boundary. Section 5.5, p. 661, explicitly treats vectors with both zero and positive entries. Definition 2.1 and §2.2, p. 640, specify equivalence of marked hyperbolic cores by marked isometry. The projective terminology in §5.6.1, p. 664, and Remark 5.13, p. 666, is consistent with the projective construction proved directly in §3 below; no asymptotic result from §5.6 is used.

## 2. Classical inputs and notation

Let

\[
\Delta=p_1+\cdots+p_n,\qquad X^*=X\setminus\{p_1,\ldots,p_n\},
\qquad \kappa=2g-2+n>0.
\]

The coordinate specified at the observed mark is denoted by $z$, with $z(p)=0$. All compared jets are taken in this same coordinate.

The following standard classical results are used with these precise meanings.

1. **Uniformization.** The conformal surface $X^*$ has a complete finite-area hyperbolic metric of curvature $-1$, unique in its conformal class. Its ends are cusps. Its universal covering is the upper half-plane with its curvature-$-1$ metric, and the deck transformations are Möbius transformations in $\mathrm{PSL}_2(\mathbb R)$.
2. **Divisor degree.** A nonzero holomorphic section of a line bundle $L$ on a compact Riemann surface has a zero divisor of total degree $\deg L$. In particular $\deg K_X=2g-2$ and $\deg K_X^{\otimes r}(a\Delta)=r(2g-2)+an$.
3. **Riemann–Roch and Serre duality for a line bundle.** $h^0(L)-h^0(K_X\otimes L^{-1})=\deg L+1-g$.
4. **Local analytic differential equations and covering theory.** The equation $y''+\tfrac12\Pi y=0$ on a simply connected coordinate neighborhood with holomorphic $\Pi$ has a two-dimensional solution space and constant Wronskians. Analytic continuation gives projective developing maps. A self-map inducing the identity outer automorphism of a deck group has a lift commuting with that deck group after changing its lift by a deck transformation.

The Schwarzian chain rule used throughout is

\[
\mathcal S_z(f\circ u)
=\mathcal S_u(f)(u')^2+\mathcal S_z(u).
\tag{2.1}
\]

It follows directly by differentiating $(f\circ u)'=(f'\circ u)u'$ three times and substituting in the definition in the packet. In particular a projective connection has the transformation law

\[
\Pi_z=\Pi_u(u')^2+\mathcal S_z(u),
\tag{2.2}
\]

so the difference of two connections is a quadratic differential. The Schwarzian of a Möbius transformation is zero, as direct substitution in its defining formula verifies.

Write

\[
V=H^0\bigl(X,K_X^{\otimes2}(2\Delta)\bigr),\qquad
W=H^0\bigl(X,K_X^{\otimes6}(6\Delta)\bigr).
\tag{2.3}
\]

Their line-bundle degrees are, respectively,

\[
\deg K_X^{\otimes2}(2\Delta)=2\kappa,
\qquad
\deg K_X^{\otimes6}(6\Delta)=6\kappa.
\tag{2.4}
\]

A local coefficient $q(z)=O(z^{M-2})$ of an element of $V$ has section-vanishing order at least $M$ at $p$: its coefficient in the holomorphic local frame $z^{-2}(dz)^2$ is $z^2q(z)$. The corresponding statement for an element of $W$ is that a coefficient $O(z^{M-6})$ has section-vanishing order at least $M$, using the frame $z^{-6}(dz)^6$.

## 3. The grafted projective structure and every end coefficient

### 3.1 Projective charts across a positive boundary

Fix one of the canonical hyperbolic cores and one positive boundary of length $\ell>0$. A lift of its boundary geodesic in the upper half-plane can be sent by a real Möbius transformation to the positive imaginary axis. Choose its arclength parameter $s$ so that its developing map along that lift is $F=i e^s$, and choose the side coordinate so the core lies at negative transverse coordinate.

In a small core collar put

\[
\zeta=s+it,\qquad F=i e^\zeta,\qquad -\epsilon<t\leq0.
\tag{3.1}
\]

The pullback of the hyperbolic metric is

\[
\frac{|dF|^2}{(\operatorname{Im}F)^2}
=\frac{|d\zeta|^2}{\cos^2t}.
\tag{3.2}
\]

Consequently $s$ is precisely the boundary arclength coordinate at $t=0$. Attach the flat cylinder with the same $\zeta=s+it$, now $t\geq0$, modulo $s\mapsto s+\ell$. This gives a conformal coordinate through the seam: the metric factor is $\cos^{-2}t$ on the core side and $1$ on the flat side. The same locally univalent holomorphic map $F=i e^\zeta$ supplies projective charts on both sides. Under the cylinder deck transformation it changes by the Möbius transformation $F\mapsto e^\ell F$.

The core charts already have real Möbius transition maps. The formula just given agrees with a core developing chart on the collar, so these charts extend its projective atlas over each attached cylinder. Changes of core developing chart are Möbius changes, and changes of the starting arclength parameter give $\zeta\mapsto\zeta+s_0$, hence also Möbius changes of $F$. This verifies that the construction defines a projective structure on all of $X^*$. Its projective connection, denoted $\mathcal P$, has holomorphic coefficients away from the marks.

### 3.2 The exact cap formula

The pointed unit-disk coordinate of the attached cylinder, after filling its end, is

\[
w=\exp\left(\frac{2\pi i\zeta}{\ell}\right),
\qquad |w|=e^{-2\pi t/\ell}.
\tag{3.3}
\]

It maps the cylinder interior with its filled end to the unit disk, takes the filled end to zero, and has $\lvert w\rvert=1$ at the seam. This is the exact relation between the flat cylinder and its pointed cap coordinate. In that coordinate the projective developing map is

\[
F=i\,w^\alpha,\qquad \alpha=\frac{\ell}{2\pi i}.
\tag{3.4}
\]

The expression is interpreted on a simply connected punctured neighborhood or on its universal cover, as required for a developing map. Direct differentiation yields

\[
\mathcal S_w(w^\alpha)=\frac{1-\alpha^2}{2w^2}
=\frac{c}{w^2},\qquad
c=\frac12\left(1+\frac{\ell^2}{4\pi^2}\right).
\tag{3.5}
\]

Every other pointed unit-disk coordinate is $e^{i\theta}w$: a disk automorphism fixing zero is a rotation, by applying Schwarz's lemma to it and to its inverse. Therefore

\[
h=\frac{w}{w'(0)}
\tag{3.6}
\]

is independent of that choice. Explicitly, both numerator and denominator are multiplied by $e^{i\theta}$. Moreover $h(0)=0$ and $h'(0)=1$. Multiplication by the nonzero constant $1/w'(0)$ leaves the Schwarzian and the logarithmic derivative unchanged. Applying (2.1) to (3.4) gives the exact local formula

\[
\boxed{\Pi_z=\mathcal S_z(h)+c\left(\frac{h'}h\right)^2.}
\tag{3.7}
\]

Equivalently, on a branch of $u=\log h$, since $\mathcal S(e^u)=\mathcal S(u)-\tfrac12(u')^2$,

\[
\Pi_z=\mathcal S_z(u)+(c-\tfrac12)(u')^2.
\tag{3.8}
\]

### 3.3 Cusp ends and coordinate-independent double-pole coefficients

A cusp has a hyperbolic developing coordinate $F$ with parabolic deck transformation $F\mapsto F+L$, $L>0$. Its filled puncture coordinate is $v=e^{2\pi iF/L}$, so $F=(L/(2\pi i))\log v$. The same calculation gives

\[
\Pi_z=\mathcal S_z(v)+\frac12\left(\frac{v'}v\right)^2.
\tag{3.9}
\]

More explicitly, a cusp neighborhood is $\{\operatorname{Im}F>Y\}/\langle F\mapsto F+L\rangle$, and $v$ maps it biholomorphically to $0<|v|<e^{-2\pi Y/L}$. On filling the end, this map and its inverse extend over their missing points by the removable-singularity theorem. Their compositions remain the identity, so the extension has nonzero derivative. Formula (3.3) gives the same conclusion for the filled cylinder.

At a filled cylindrical or cuspidal end the displayed coordinate extends across the puncture with a simple zero. Thus in any coordinate $z$ centered there, $v(z)=az+O(z^2)$, or $w(z)=az+O(z^2)$, with $a\ne0$. Its Schwarzian is holomorphic and its squared logarithmic derivative is $z^{-2}+O(z^{-1})$. It follows that $\mathcal P$ has poles of order at most two at all marks and that its double-pole coefficient at $p_i$ is

\[
\boxed{\rho_i=\lim_{z_i\to0} z_i^2\Pi_{z_i}
=\frac12\left(1+\frac{\ell_i^2}{4\pi^2}\right)\geq\frac12.}
\tag{3.10}
\]

The formula includes $\ell_i=0$, with $\rho_i=1/2$. Its value is unchanged by replacing $z_i$ with another coordinate centered at the same mark, by the Taylor calculation just made and (2.2).

Consequently differences of canonical connections lie in $V$. More generally, once one connection with these permitted pole orders has been fixed, all meromorphic projective connections with these pole orders have the form $\mathcal P^0+Q$, $Q\in V$: their differences transform as quadratic differentials by (2.2), and addition of a quadratic differential preserves that rule.

## 4. Exact precision supplied by a normalized jet

Write the normalized jet polynomial as

\[
H_N(z)=z+a_2z^2+\cdots+a_Nz^N.
\tag{4.1}
\]

For the actual cap germ $h=H_N+O(z^{N+1})$, with $N\geq3$, the following are exact order estimates:

\[
\mathcal S(h)-\mathcal S(H_N)=O(z^{N-2}),
\qquad
\left(\frac{h'}h\right)^2-
\left(\frac{H_N'}{H_N}\right)^2=O(z^{N-2}).
\tag{4.2}
\]

For the first estimate, the first, second, and third derivatives of the remainder have orders at least $N,N-1,N-2$. The derivatives $h',H_N'$ are units at zero, so substituting in the Schwarzian gives the asserted order. For the second, $h/H_N=1+O(z^N)$; hence

\[
\frac{h'}h-\frac{H_N'}{H_N}
=\bigl(\log(h/H_N)\bigr)'=O(z^{N-1}).
\]

The sum of these logarithmic derivatives has a simple pole, proving the squared-difference estimate.

Thus the given $N$-jet determines exactly the Laurent coefficients, through exponent $N-3$, of

\[
B=\mathcal S(h),\qquad A=(h'/h)^2.
\tag{4.3}
\]

The range $k=-2,-1,\ldots,N-3$ contains exactly $N$ coefficients. The same estimates hold for the difference between two actual normalized cap germs agreeing through order $N$.

## 5. A global sixth differential and the obstruction at every mark

### 5.1 Construction and covariance

Fix the actual canonical connection $\mathcal P$, and let $Q\in V$. In a coordinate write $Q=q(z)(dz)^2$. Define

\[
\Theta(\mathcal P,Q)
=\left(\Pi_zq^2-\frac12qq''+\frac58(q')^2\right)(dz)^6.
\tag{5.1}
\]

Here is the complete verification that this is a global tensor. On a small simply connected open set where $q\ne0$, choose a square root and a primitive $v$ with $v'=\sqrt q$. Differentiation gives

\[
\mathcal S_z(v)=\frac{q''}{2q}-\frac58\left(\frac{q'}q\right)^2.
\tag{5.2}
\]

Different choices of $v$ are related by $v\mapsto\pm v+b$, which is a Möbius transformation. Hence their Schwarzian is the same. Both $\Pi_z$ and $\mathcal S_z(v)$ obey the connection transformation rule (2.2). Their difference is the coefficient of a quadratic differential, and multiplication by $Q^2$ produces a sixth differential. The resulting coefficient is exactly (5.1). That polynomial formula extends across zeros of $Q$; its agreement on the open set where $Q\ne0$ proves the global transformation law everywhere.

At a mark, $q=O(z^{-2})$, $q'=O(z^{-3})$, $q''=O(z^{-4})$, and $\Pi_z=O(z^{-2})$. Every summand of (5.1) has pole order at most six. Therefore

\[
\Theta(\mathcal P,Q)\in W,
\qquad
\Theta(\mathcal P,Q)-\tau Q^3\in W
\quad(\tau\in\mathbb C).
\tag{5.3}
\]

### 5.2 A global identity excluded by the canonical end coefficients

We now prove that for this actual canonical $\mathcal P$, no nonzero $Q\in V$ and constant $\tau\in\mathbb C$ satisfy

\[
\Theta(\mathcal P,Q)=\tau Q^3.
\tag{5.4}
\]

Suppose such a nonzero $Q$ has been obtained. At any point choose a coordinate centered there and write

\[
q=z^m b(z),\qquad b(0)\ne0,
\tag{5.5}
\]

where $m\geq0$ at an unmarked point and $m\geq-2$ at a mark. On its punctured neighborhood division of (5.4) by $q^2$ gives

\[
\Pi_z=\frac{q''}{2q}-\frac58\left(\frac{q'}q\right)^2+\tau q.
\tag{5.6}
\]

The double-pole coefficient of the first two terms is obtained from

\[
\frac{q'}q=\frac mz+\frac{b'}b,
\qquad
\frac{q''}q=\frac{m(m-1)}{z^2}+O(z^{-1}),
\]

and is

\[
\frac{m(m-1)}2-\frac{5m^2}8
=-\frac{m(m+4)}8.
\tag{5.7}
\]

At an unmarked zero, $m>0$, the term $\tau q$ is holomorphic and (5.7) is nonzero. Equation (5.6) would give a double pole of $\Pi_z$ at an unmarked point, contrary to its construction. Hence $Q$ has no zero outside the marks.

At a mark with $m\geq-1$, the term $\tau q$ has no double pole. For $m=-1$, (5.7) is $3/8$; for $m\geq0$ it is at most zero. Every one of these values is strictly below the actual canonical coefficient $\rho_i\geq1/2$ proved in (3.10). Thus $m=-2$ at every mark.

It follows that, as a section of $K_X^{\otimes2}(2\Delta)$, $Q$ has no zeros at all: it is nonvanishing away from the marks, and at every mark its exact double pole gives a nonzero coefficient in the local frame $z^{-2}(dz)^2$. This contradicts the positive degree $2\kappa$ in (2.4). This proves the claimed exclusion of (5.4). In terms of the ordinary meromorphic divisor, the same contradiction is $4g-4=\deg\operatorname{div}Q=-2n$, which would give $\kappa=0$.

This exclusion has used every marked end, including cusps; no positive-length assumption was imposed at the other marks.

## 6. The finite coefficient map is injective

Fix the observed actual cap, put $A=(h'/h)^2$, and set

\[
N=6\kappa+1.
\]

Consider the following explicitly defined linear map:

\[
J_N:V\oplus\mathbb C\longrightarrow\mathbb C^N,
\qquad
(Q,\delta)\longmapsto
\left([z^k]\bigl(q-\delta A\bigr)\right)_{k=-2}^{N-3}.
\tag{6.1}
\]

Only the coefficients of $A$ supplied by the $N$-jet occur. We prove that $J_N$ has zero kernel.

Take a vector in its kernel. Then

\[
q=\delta A+E,\qquad E=O(z^{N-2}).
\tag{6.2}
\]

For $\delta=0$, the section $Q$ has a zero of order at least $N>2\kappa$ at $p$. The divisor degree in (2.4) gives $Q=0$.

It remains to exclude $\delta\ne0$. Put

\[
q_0=\delta A=\delta(u')^2,\qquad u=\log h,
\qquad \tau=\frac{c-1/2}{\delta},
\tag{6.3}
\]

where $c$ is the actual coefficient (3.5) of the observed cap. The local square-root primitive of $q_0$ is a nonzero constant multiple of $u$; its Schwarzian is $\mathcal S(u)$. Therefore (3.8) gives the exact local identity

\[
\Pi_zq_0^2-\frac12q_0q_0''+\frac58(q_0')^2-\tau q_0^3=0.
\tag{6.4}
\]

The corresponding global sixth differential

\[
R=\Theta(\mathcal P,Q)-\tau Q^3\in W
\tag{6.5}
\]

has coefficient $O(z^{N-6})$ at $p$. To check the order without dropping a derivative, use

\[
q_0=O(z^{-2}),\quad q_0'=O(z^{-3}),\quad q_0''=O(z^{-4}),
\]

\[
E=O(z^{N-2}),\quad E'=O(z^{N-3}),\quad E''=O(z^{N-4}),
\quad \Pi_z=O(z^{-2}).
\]

Subtract (6.4) from (6.5). The lowest possible orders of its terms are respectively those of $\Pi_zq_0E$, $q_0E''$, $Eq_0''$, $q_0'E'$, and $q_0^2E$, all at least $N-6$. Terms with two or more factors of $E$ or its derivatives have still higher order because $N\geq7$.

Thus $R$, as a section of $K_X^{\otimes6}(6\Delta)$, has a zero of order at least

\[
N=6\kappa+1>6\kappa.
\]

The divisor-degree formula forces $R=0$. But $Q\ne0$, since (6.2) with $\delta\ne0$ gives it a double pole with leading coefficient $\delta$ at $p$. This is exactly the global identity excluded in §5.2. The remaining case is impossible. Therefore

\[
\boxed{\ker J_{6\kappa+1}=\{0\}.}
\tag{6.6}
\]

For a fixed value of $c$, the relevant map is the restriction to $V\oplus\{0\}$. The first paragraph of this argument gives directly

\[
\boxed{\left(Q\mapsto([z^k]q)_{k=-2}^{2\kappa-2}\right)
\text{ is injective}.}
\tag{6.7}
\]

Its coefficient range has $2\kappa+1$ entries, corresponding to the improved jet order $N=2\kappa+1$.

## 7. The two stated jet orders

Let $\mathcal P,\widetilde{\mathcal P}$ be the actual canonical connections of the two graftings, and let their observed end coefficients be $c,\widetilde c$. Write

\[
Q=\widetilde{\mathcal P}-\mathcal P\in V,
\qquad \delta=\widetilde c-c.
\]

When $h-\widetilde h=O(z^{N+1})$, the estimates (4.2), applied to the two germs, and the exact cap formula give

\[
q-\delta A
=\mathcal S(\widetilde h)-\mathcal S(h)
 +\widetilde c\left((\widetilde h'/\widetilde h)^2-(h'/h)^2\right)
=O(z^{N-2}).
\tag{7.1}
\]

For $N=6\kappa+1$, this places $(Q,\delta)$ in the kernel of (6.1), so (6.6) proves

\[
\widetilde{\mathcal P}=\mathcal P,\qquad \widetilde c=c.
\tag{7.2}
\]

When the two observed lengths are already equal, formula (3.5) gives $\delta=0$. Taking instead $N=2\kappa+1$, equation (7.1) and (6.7) again give $Q=0$. This establishes precisely the two sufficient orders in the packet, with the convention that equality of $N$-jets means a remainder $O(z^{N+1})$.

## 8. Reconstruction by a finite linear system

Choose once and for all the projective connection $\mathcal P^0$ of the complete hyperbolic uniformization of $X^*$. Section 3.3 proves that it has only the permitted double poles, with coefficient $1/2$ at every mark. It is determined by the fixed pointed conformal surface; it requires no cap datum. Choose any complex basis

\[
Q_1,\ldots,Q_m\quad\text{of }V.
\]

For completeness, Riemann–Roch gives

\[
m=3g-3+2n.
\tag{8.1}
\]

Indeed the Serre-dual line bundle is $K_X^{-1}(-2\Delta)$, of degree $2-2g-2n$, which is negative for every $n\geq1$, $2g-2+n>0$. It has no nonzero holomorphic section, and Riemann–Roch then gives (8.1).

Write the local coefficients of $\mathcal P^0,Q_j$ as $\Pi^0,q_j$. Compute from the supplied jet polynomial $H_N$ the finite Laurent expansions

\[
A_N=(H_N'/H_N)^2,\qquad B_N=\mathcal S(H_N).
\tag{8.2}
\]

The unknowns are $x_1,\ldots,x_m,c$. The following is the promised finite system of linear equations:

\[
\boxed{
\sum_{j=1}^m [z^k]q_j\,x_j
-[z^k]A_N\,c
=[z^k](B_N-\Pi^0),
\qquad k=-2,-1,\ldots,N-3.
}
\tag{8.3}
\]

Here $N=6\kappa+1$. All matrix entries apart from the finite cap-jet entries are fixed by $X,\Delta,z,\mathcal P^0$, and the chosen basis. Computing a reference connection or a basis is a choice on the given surface, not additional information about the unknown grafting.

The actual canonical $\mathcal P$ is uniquely expressible as

\[
\mathcal P=\mathcal P^0+\sum_{j=1}^m x_jQ_j,
\tag{8.4}
\]

and its actual $c$ supplies a solution of (8.3), by (3.7) and (4.2). Thus the system is consistent. A vector in the homogeneous kernel of (8.3) gives a pair $(Q,\delta)$ satisfying $q-\delta A_N=O(z^{N-2})$. Equation (4.2) replaces $A_N$ by the actual $A$ without changing this order, so (6.6) shows that the homogeneous vector is zero. Consequently (8.3) has exactly one solution over $\mathbb C$, not merely among solutions satisfying real end conditions.

This proves that the normalized $N$-jet determines its connection by finite linear equations, with the observed unknown length encoded by the additional scalar $c$. No nonlinear selection of the solution is required. With the observed length given, $c$ is given by (3.5); moving its column to the right-hand side and taking $N=2\kappa+1$ gives a consistent unique system by (6.7).

The asserted reconstruction is on the fixed pointed Riemann surface in the theorem. The construction does not claim that a finite list of complex numbers, without that surface and coordinate, determines an unrelated global surface.

## 9. All lengths, projective atlases, marked cores, and actual caps

### 9.1 Every length, including every zero entry

After reconstructing $\mathcal P$, compute its double-pole coefficient $\rho_i$ in any coordinate at each labelled mark. The exact inverse of (3.10), using the prescribed nonnegative length range, is

\[
\boxed{\ell_i=2\pi\sqrt{2\rho_i-1},\qquad 1\leq i\leq n,}
\tag{9.1}
\]

where the square root is the nonnegative real root. The reconstructed connection is the actual canonical one by §8, so $2\rho_i-1$ is a nonnegative real number. At $\rho_i=1/2$ the recovered length is exactly zero and the corresponding end is the cusp in §3.3. All other recovered lengths are positive and correspond to the capped cylinders in §3.1–3.2.

In particular (7.2), or its known-length counterpart, implies equality of the complete labelled length vectors.

### 9.2 Equality of projective atlases and developing data

Equality of the connections also identifies their projective structures. On a simply connected coordinate neighborhood in $X^*$, two independent solutions of

\[
y''+\tfrac12\Pi_z y=0
\tag{9.2}
\]

have a locally univalent ratio with Schwarzian $\Pi_z$, by direct differentiation using their constant nonzero Wronskian. Conversely a local developing map $f$, after a local Möbius change making it finite, produces the independent solutions

\[
\frac{f}{\sqrt{f'}},\qquad\frac{1}{\sqrt{f'}}.
\]

Differentiation verifies (9.2). Two solution bases differ by a constant invertible matrix, and their ratios therefore differ by a Möbius transformation. This identifies the maximal projective atlases locally. Analytic continuation identifies them globally on $X^*$; their developing maps differ by one global Möbius postcomposition on the universal cover, and their holonomy representations are conjugate by that same transformation.

### 9.3 From the length vector to the embedded core and caps

Choose a common topological marking of the fixed pointed surface $X$. Mondello's Theorem 5.4 on the finite stratum gives a marked orientation-preserving hyperbolic isometry between the two cores with the equal length vector just obtained. On a positive boundary it is an arclength translation. In the collar and cylinder coordinates of (3.1), its extension is explicitly

\[
\zeta\longmapsto\zeta+s_0.
\tag{9.3}
\]

This is conformal on the seam and the full cylinder, and in the cap coordinate it is the rotation

\[
w\longmapsto e^{2\pi i s_0/\ell_i}w.
\tag{9.4}
\]

At a cusp the core isometry is already defined on the punctured neighborhood and extends across its puncture conformally. The extended map is therefore a conformal automorphism $F:X\to X$ fixing the labels and isotopic to the identity relative to them, by the marked conclusion of the theorem.

Here the fact that this automorphism is the identity is necessary to identify subsets of this fixed $X$, so we verify it. Uniformize $X^*=\mathbb H/\Gamma$. Its fundamental group is free of rank

\[
2g+n-1=\kappa+1\geq2,
\]

as is seen from a standard punctured-surface polygon or spine. In particular $\Gamma$ is nonabelian. Because $F|_{X^*}$ is isotopic to the identity, covering theory gives a lift $\widehat F\in\mathrm{PSL}_2(\mathbb R)$ commuting with every element of $\Gamma$.

The centralizer in $\mathrm{PSL}_2(\mathbb R)$ of any nonidentity element is abelian: conjugating a hyperbolic element to a positive dilation gives its positive-dilation centralizer; conjugating a parabolic element to a real translation gives its translation centralizer; conjugating an elliptic element to a disk rotation gives its rotation centralizer. These statements follow either by substituting a general fractional-linear map in the commuting equation, or, in the elliptic case, by observing that commuting maps preserve its unique fixed point in the disk and therefore are rotations. A nonidentity $\widehat F$ would place the nonabelian group $\Gamma$ inside such an abelian centralizer. Thus $\widehat F$ is the identity, and so is $F$ on $X^*$, hence on $X$.

Consequently the images of the two marked cores inside the specified $X$ are the same, their hyperbolic metrics agree under the identity, and each positive-length cap is the same embedded pointed disk. At the zero-length entries both constructions retain the same cusp and attach no cap. Formula (9.4) also records precisely the remaining rotation freedom of a unit-cap coordinate on an identical cap; its derivative-normalized germ is unchanged by that freedom.

This finishes all conclusions of the supplied theorem.

## 10. Explicit adverse controls and independent self-checks

These computations test actual failure mechanisms that the proof has to exclude. They do not claim that the general order $6\kappa+1$ is optimal.

### 10.1 An actual canonical family: order two fails for the known-length assertion when $\kappa=1$

Take $X=\mathbb P^1$, with labels $0,1,\infty$, and observe $p=0$ in coordinate $z$. Here $\kappa=1$. A projective connection having only double poles at these points and prescribed double-pole coefficients $a,b,d$ has the unique coefficient

\[
\Pi_{a,b,d}(z)=\frac{a}{z^2}+\frac{b}{(z-1)^2}
 +\frac{d-a-b}{z(z-1)}.
\tag{10.1}
\]

To verify uniqueness, a rational coefficient with finite poles of order at most two has these double-pole terms, two simple-pole terms, and a polynomial part. The condition that its coefficient in $t=1/z$ have pole order at most two says $\Pi(z)=O(z^{-2})$, because $\mathcal S_t(1/t)=0$. It kills the polynomial part and the total $z^{-1}$ term. The remaining simple-pole parameter is fixed by the $z^{-2}$ coefficient at infinity, giving (10.1).

For every real $s\geq0$, prescribe the actual boundary lengths

\[
\ell_0=2\pi,\qquad
\ell_1=\ell_\infty=2\pi\sqrt{1+2s}.
\tag{10.2}
\]

Mondello's theorem supplies the canonical grafting on this fixed three-marked sphere. Its residues from (3.10) are $(a,b,d)=(1,1+s,1+s)$, so its actual connection, by (10.1), is

\[
\Pi_s(z)=\frac1{z^2}+\frac{1+s}{(z-1)^2}
-\frac1{z(z-1)}.
\tag{10.3}
\]

Write its actual normalized cap germ at zero as

\[
h_s=z+A_s z^2+B_s z^3+O(z^4).
\]

Direct expansion gives

\[
(h_s'/h_s)^2=z^{-2}+2A_sz^{-1}+4B_s-A_s^2+O(z),
\]

\[
\mathcal S(h_s)=6B_s-6A_s^2+O(z).
\]

Since the observed coefficient $c$ is $1$, and (10.3) has $z^{-1}$ coefficient $1$ and constant coefficient $2+s$, formula (3.7) yields

\[
\boxed{h_s=z+\frac12z^2+
\left(\frac38+\frac{s}{10}\right)z^3+O(z^4).}
\tag{10.4}
\]

Thus two distinct values of $s$ give actual canonical graftings whose observed lengths agree and whose normalized 2-jets agree, while their length vectors and 3-jets differ. The stated improved order $2\kappa+1=3$ passes this control, whereas replacing it by $2\kappa=2$ fails on these actual objects.

The corresponding nonzero difference is a scalar multiple of

\[
Q=\frac{(dz)^2}{(z-1)^2}.
\tag{10.5}
\]

As a section of $K^{\otimes2}(2(0+1+\infty))$, it has a zero of order exactly $2=2\kappa$ at zero. This also directly checks the strict degree inequality used in the proof.

### 10.2 The sixth-differential degree threshold also requires strict inequality

On the same marked sphere the explicit nonzero section

\[
R=\frac{(dz)^6}{(z-1)^6}
\tag{10.6}
\]

belongs to $K^{\otimes6}(6(0+1+\infty))$. At $1$ it has a pole of order six. At infinity its coefficient in $t=1/z$ is $t^{-6}(1-t)^{-6}$, also of order six. At zero its ordinary coefficient is nonzero, so its section coefficient in the frame $z^{-6}(dz)^6$ has a zero of order exactly $6=6\kappa$. Therefore vanishing to degree $6\kappa$ alone does not annihilate an arbitrary section of the required bundle. The proof uses the verified order $6\kappa+1$. This control concerns the actual divisor argument; it makes no sharpness claim for the full cap theorem at that lower jet order.

### 10.3 A global family with the same full local germ exposes the role of the other end coefficients

Again use the marked sphere, and put

\[
Q=\frac{(dz)^2}{z(z-1)},\qquad q(z)=\frac1{z(z-1)}.
\]

Its square-root primitive has Schwarzian

\[
T(z)=\frac38\left(\frac1{z^2}+\frac1{(z-1)^2}\right)
-\frac1{4z(z-1)}.
\tag{10.7}
\]

Indeed $q'/q=-1/z-1/(z-1)$, and inserting that expression in (5.2) gives (10.7). For each real $b>0$, the rational connection

\[
\Pi_b=T+bq
\tag{10.8}
\]

defines a projective structure off the three marks by the local ODE (9.2), and satisfies the exact global identity

\[
\Theta(\mathcal P_b,Q)=bQ^3.
\tag{10.9}
\]

At the observed point $p=\infty$, use $t=1/z$. The quadratic coefficient becomes $1/(t^2(1-t))$. The explicit holomorphic germ

\[
h(t)=4\frac{1-\sqrt{1-t}}{1+\sqrt{1-t}}
=\frac{4t}{(1+\sqrt{1-t})^2},
\qquad h(0)=0,\quad h'(0)=1,
\tag{10.10}
\]

has

\[
\frac{h'}h=\frac1{t\sqrt{1-t}},\qquad
\Pi_{b,t}=\mathcal S_t(h)+(b+1/2)(h'/h)^2.
\tag{10.11}
\]

Thus every member of this family has the same entire normalized local germ $h$ and a different positive local length parameter $2\pi\sqrt{2b}$. Their double-pole coefficients at the other two marks, $0$ and $1$, are exactly $3/8$, because $bq$ has only simple poles there. Those values violate the necessary canonical formula (3.10), so none of these global connections can be a canonical infinite grafting of the stated surface. The obstruction is proved by the explicit residues, not by an unsupported classification assertion.

This is a genuine global adverse family for any proposed proof that uses only meromorphicity of the connection and the observed positive local coefficient. It explains the exact use of every mark in §5.2 and the appearance of the value $3/8$ in its local calculation.

### 10.4 Derivative precision cannot be silently increased

For the explicit normalized germs $h=z$ and $\widehat h=z+\varepsilon z^{N+1}$, $N\geq3$, $\varepsilon\ne0$, direct differentiation gives

\[
(\widehat h'/\widehat h)^2-z^{-2}
=2N\varepsilon z^{N-2}+O(z^{2N-2}),
\]

\[
\mathcal S(\widehat h)
=N(N^2-1)\varepsilon z^{N-2}+O(z^{2N-2}).
\tag{10.12}
\]

For a fixed $c\geq1/2$, the difference of the corresponding expressions in (3.7) has leading coefficient $N(N^2-1+2c)\varepsilon$, which is nonzero. Hence agreement through degree $N$ supplies the order $N-2$ used in (4.2), not an additional unproved order. The coefficient range in (8.3) stops at exactly $N-3$.

### 10.5 Equality of a normalized germ alone does not identify an arbitrary disk domain

On $\mathbb P^1$ with marks $0,1,\infty$, choose $0<r<s<1$ and the two embedded pointed disks $D_r=\{|z|<r\}$, $D_s=\{|z|<s\}$. Their pointed unit coordinates are $w_r=z/r$ and $w_s=z/s$. The exact derivative normalization gives

\[
\frac{w_r}{w_r'(0)}=z=\frac{w_s}{w_s'(0)},
\]

although $D_r\ne D_s$. In fact neither can be a positive canonical cap on this three-marked sphere: (3.7) would force its connection to equal $c/z^2$ on the disk, hence everywhere by meromorphic continuation. At the other mark $1$ this connection has double-pole coefficient zero, contrary to (3.10). This supplies an exact necessary-condition obstruction for these particular disks. It also checks why §9.3 uses the marked grafting theorem to identify the complete embedded domains instead of extending a local germ identity without a global argument.

### 10.6 Mixed positive and zero boundary lengths

For the same three-marked sphere prescribe the actual length vector $(2\pi,0,0)$ at $(0,1,\infty)$. Existence is the finite mixed stratum of Mondello's theorem. Its coefficients are $(1,1/2,1/2)$, so (10.1) gives its actual connection as

\[
\Pi(z)=\frac1{z^2}+\frac1{2(z-1)^2}-\frac1{z(z-1)}.
\tag{10.13}
\]

The coefficient at infinity is $1+1/2-1=1/2$, as is also seen by transforming with $t=1/z$. Formula (9.1) returns precisely $(2\pi,0,0)$, with cusps at the latter two entries. This checks the sign and factor $2\pi$, the cusp value $1/2$, and the treatment of all entries of a nonnegative vector.

## 11. Completion check

Every inference needed for the packet's assertion has now been supplied:

- The grafting defines the relevant projective structure through explicit compatible seam charts (§3.1), and its cap germ has the exact power-developing relation (§3.2).
- Every marked end, including a cusp, has the double-pole coefficient in (3.10) (§3.3).
- The jet truncation orders and the local-frame zero orders are explicit (§§2, 4).
- The sixth-order expression is a global meromorphic tensor with the claimed pole bounds (§5.1), and the canonical end coefficients exclude its nonzero exact identity (§5.2).
- Those facts give the stated order $6\kappa+1$, with $2\kappa+1$ for an equal observed length (§§6–7).
- The displayed finite complex linear system is consistent and has trivial homogeneous kernel (§8).
- Its connection recovers every labelled length by the explicit inverse formula, and the core/cap equality is established as equality of subsets of the given $X$, with its marking, rather than only an abstract isometry (§9).
- The adverse controls include an actual canonical family failing at the next lower known-length order, exact bundle-degree threshold examples, a global same-germ family excluded by other-end residues, the exact jet-derivative loss, arbitrary disk domains with identical normalized germs, and an actual mixed cusp example (§10).

All self-checks in this document are analytic calculations written out above. There is no unreported numerical computation, helper script, source exposure, or comparison with the target proof. The independent reproof ends here; the freeze receipt is created only after this complete document has been written and self-checked.
