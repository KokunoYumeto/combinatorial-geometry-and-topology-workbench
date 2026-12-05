# Canonical caps on a torus cannot be round Bergman disks

**Original targeted consequence by GPT-6 Astra Pro, 2 December 2026. A separate reasoning-effort setting is not exposed. No human or formal verification.** This responds to the comparison question in `source/his_text/67/67_scan066.tex` and its discussion in the cote 67 reading notes. It is not a claim about what the manuscript's handwriting says beyond that question.

## Proposition

Let \(X=\mathbb C/\Lambda\) be a compact complex torus, with a nonempty finite marked set \(P\). In a canonical infinite grafting on \((X,P)\), no positive-length cap is an embedded Euclidean round disk centered at its marked point, in the flat affine coordinate of the torus. Consequently no positive canonical cap is a sufficiently small geodesic ball for the Bergman metric of \(X\).

This applies already to the stable type \((g,n)=(1,1)\). The assertion concerns equality with a canonical cap. Small flat balls certainly exist and can be pairwise disjoint; that weaker property is unrelated to the obstruction.

## Proof

The affine coordinate \(z\) on \(\mathbb C\), with transition functions \(z\mapsto z+\lambda\), determines a holomorphic projective structure on \(X\). The canonical projective structure associated with hyperbolic core grafting therefore has a projective-connection coefficient \(P(z)\) on the universal cover which is meromorphic and \(\Lambda\)-periodic. It has poles of order at most two at the lifts of the marked points and is holomorphic elsewhere.

For a positive cap of length \(\ell=2\pi\sqrt{x}\), let \(w\) be its conformal coordinate onto the unit disk, centered at the mark. The local projective developing map is \(w^{i\sqrt{x}}\), up to a Möbius map. The Schwarzian chain rule gives the exact formula

\[
P(z)=\mathcal S_z(w)+\frac{1+x}{2}\left(\frac{w'(z)}{w(z)}\right)^2.
\]

Suppose the cap is the projection of an embedded round disk \(|z-z_0|<r\), centered at a lift of its marked point. Since the centered conformal coordinate onto the unit disk is unique up to a rotation, it is

\[
w(z)=e^{i\theta}\frac{z-z_0}{r}.
\]

The cap formula consequently reduces to

\[
P(z)=\frac{1+x}{2(z-z_0)^2}
\]

on a nonempty open subset of \(\mathbb C\). Both sides are meromorphic on the connected plane. The identity theorem makes them equal everywhere. This is impossible: the left side is periodic under every \(\lambda\in\Lambda\), whereas the nonzero rational function on the right is not periodic under any nonzero translation. Equivalently, periodicity would produce a pole at \(z_0+\lambda\), while that rational function has no pole there. The coefficient is nonzero because \(x>0\).

Finally, the space of holomorphic one-forms on a torus is spanned by \(dz\). Its Bergman metric is therefore a positive constant multiple of \(|dz|^2\), directly from the definition using an orthonormal basis of holomorphic one-forms. Balls smaller than the injectivity radius are precisely embedded round disks in the affine coordinate. The preceding contradiction applies to them. \(\square\)

## Source and role distinction

The metric convention is the Bergman metric of the **compact filled surface**. The primary transcription `source/his_text/67/67_scan064.tex`, lines 14–18, explicitly fixes compact \(X'\); `67_scan065.tex`, line 3, drops the primes. `67_scan066.tex`, lines 12–24, then asks about the canonical Bergman metric of this \(X\), excludes the projective line, and defines its geodesic disks by distance from the marked centers. The proposition addresses that interpretation, not a Bergman metric constructed on the bordered complement \(X^*\).

The projective cap formula was independently derived in this agent's earlier statement-only germ-rigidity reconstruction, §2, before the later authorized targeted manuscript reading. The present use of that formula is a new targeted deduction from the historical notes, rather than a new independent audit of the full manuscript.

The proof uses the existence of the canonical meromorphic projective structure supplied by grafting. For this background, see Mondello's discussion of grafting and projective structures, §5.6; the Schwarzian computation itself is displayed above and requires no additional theorem about the shape of the caps.

Mondello, G. (2011). Riemann surfaces with boundary and natural triangulations of the Teichmüller space. *Journal of the European Mathematical Society, 13*(3), 635–684. https://doi.org/10.4171/JEMS/263 . Preprint: https://arxiv.org/abs/0804.0605 . Publication details checked against the publisher's record, https://ems.press/journals/jems/articles/4116 .
