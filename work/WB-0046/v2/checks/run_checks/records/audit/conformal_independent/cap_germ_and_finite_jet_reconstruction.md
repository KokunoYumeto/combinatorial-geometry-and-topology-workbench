# Independent proof of cap-coordinate-germ and finite-jet rigidity

**Instance:** GPT-6 Astra Pro; separate reasoning-effort setting not exposed. **Date:** 2 December 2026. **Status:** an original statement-only proof reconstruction using standard projective-connection and divisor facts. No cap-rigidity source, working manuscript, or parent proof was read. The parent supplied the finite-jet candidate \(N=6\kappa+1\) after first asking about scalar-proportional coordinate germs; the argument below was then independently derived. No novelty or priority claim is made. No human or formal check has occurred.

## 1. Statement proved

Let \((X,P)\) be a fixed connected stable marked compact Riemann surface, with \(g=g(X)\), \(n=|P|\), and \(\kappa=2g-2+n>0\). Consider two canonical infinite graftings on it, allowing geodesic ends and cusps. At a common marked point \(p\), assume both ends have positive length, and let \(w_1,w_2\) be their unit-disk cap coordinates.

Choose any common centered holomorphic coordinate \(z\) and set

\[
h_j(z)=\frac{w_j(z)}{w_j'(0)}=z+O(z^2).
\]

If

\[
h_1-h_2=O(z^{N+1}),\qquad N>6\kappa,
\tag{1.1}
\]

then the canonical projective structures, every boundary length, both hyperbolic cores, and all caps agree. In particular \(N=6\kappa+1\) suffices. If the chosen local lengths are known in advance to agree, the smaller sufficient bound is \(N>2\kappa\), hence \(N=2\kappa+1\).

As a consequence, equality of the holomorphic coordinate germs up to an arbitrary nonzero scalar suffices. Equality of entire cap domains is unnecessary as a hypothesis. A germ of the underlying open neighborhood, without its coordinate, would contain no comparable information.

## 2. Canonical projective connections

Use the Schwarzian convention

\[
\mathcal S(f)=\frac{f'''}{f'}-\frac32\left(\frac{f''}{f'}\right)^2.
\]

For a cap whose squared length is \(x=(\ell/2\pi)^2>0\), a local projective developing map is \(w^{i\sqrt x}\), up to a Möbius transformation. Its monodromy is multiplication by \(e^{-2\pi\sqrt x}=e^{-\ell}\), with hyperbolic translation length \(\ell\). The associated projective connection is

\[
P=\mathcal S(w)+\frac{1+x}{2}\left(\frac{w'}w\right)^2.
\tag{2.1}
\]

At a cusp the analogous developing map is a logarithmic cusp coordinate and the double-pole coefficient is \(1/2\). Therefore the canonical projective connection is holomorphic away from \(P\), meromorphic with poles of order at most two at the marked points, and at every marked point its \(z^{-2}\) coefficient equals

\[
\frac{1+x_j}{2}\ge\frac12,
\qquad x_j=0\text{ for a cusp}.
\tag{2.2}
\]

The difference of two projective connections is a globally defined meromorphic quadratic differential. Write

\[
Q=P_2-P_1\in H^0\bigl(X,K_X^{\otimes2}(2P)\bigr).
\]

These are standard consequences of the Schwarzian chain rule and the projective grafting model. The same convention is used in Fırat (2023), §2.1, with coefficient \((1+\lambda_i^2)/2\). The all-genus grafting/projective framework is discussed by Mondello (2011), §5.6. Nothing about the putative rigidity conclusion is imported from those references.

## 3. A coordinate-invariant differential expression

On an open set where a nonzero meromorphic quadratic differential \(Q=q(z)dz^2\) has no zero or pole, choose a local square root and put \(\zeta=\int\sqrt q\,dz\). Changing the root or primitive changes \(\zeta\) by an affine transformation, so its Schwarzian is well-defined. Direct differentiation gives

\[
T(Q):=\mathcal S(\zeta)
=\frac{q''}{2q}-\frac{5(q')^2}{8q^2}.
\tag{3.1}
\]

It transforms as a projective connection. Thus \(P_1-T(Q)-cQ\) is a quadratic differential for any constant \(c\). Multiplying by \(Q^2\) defines a meromorphic sextic differential

\[
\mathcal R_c
=Q^2\bigl(P_1-T(Q)-cQ\bigr).
\]

In a coordinate, its coefficient is the polynomial differential expression

\[
\boxed{\mathcal R_c
=\left(q^2P_1-\frac12qq''+\frac58(q')^2-cq^3\right)dz^6.}
\tag{3.2}
\]

Although the individual terms in the parentheses depend on the coordinate, their sum transforms as a sextic differential. The formula shows that the apparent poles at zeros of \(Q\) disappear after multiplication. Since \(P_1\) has poles of order at most two and \(Q\) has poles of order at most two, \(\mathcal R_c\) is holomorphic away from marked points and has pole order at most six at each mark:

\[
\mathcal R_c\in H^0\bigl(X,K_X^{\otimes6}(6P)\bigr).
\tag{3.3}
\]

The degree of this line bundle is

\[
6(2g-2)+6n=6\kappa.
\tag{3.4}
\]

## 4. Local consequences of the normalized jet hypothesis

Condition (1.1) is equivalent to

\[
w_2=c_0w_1\bigl(1+O(z^N)\bigr),\qquad c_0\ne0.
\]

Let \(q_1=(w_1'/w_1)^2\). Since \(w_1=z\,b(z)\), \(b(0)\ne0\),

\[
q_1=z^{-2}+O(z^{-1}).
\]

Writing \(\beta=\log(w_2/(c_0w_1))=O(z^N)\) gives

\[
\left(\frac{w_2'}{w_2}\right)^2-q_1
=2\frac{w_1'}{w_1}\beta'+(\beta')^2=O(z^{N-2}),
\]

and differentiation of the normalized analytic germs gives

\[
\mathcal S(w_2)-\mathcal S(w_1)=O(z^{N-2}).
\]

Let \(x_1,x_2>0\) be the local squared lengths, and set

\[
d=\frac{x_2-x_1}{2}.
\]

Equation (2.1) now implies

\[
Q=d\,q_1dz^2+O(z^{N-2})dz^2.
\tag{4.1}
\]

The order condition is invariant under choosing a different common centered holomorphic coordinate. The coefficient arrays themselves change, but equality through a fixed order does not.

## 5. The equal-local-length case

If \(d=0\), (4.1) says that \(Q\) vanishes to order at least \(N-2\) at the selected mark. Viewed as a section of \(K_X^2(2P)\), its zero order there is at least \(N\). That line bundle has degree

\[
4g-4+2n=2\kappa.
\]

A nonzero holomorphic section of a line bundle of degree \(2\kappa\) cannot have a zero of order larger than \(2\kappa\). Hence \(N>2\kappa\) implies \(Q\equiv0\).

Equivalently, in elementary meromorphic-divisor terms: the poles at the other \(n-1\) marks have total order at most \(2(n-1)\), so a nonzero quadratic differential could have zero order at the selected mark at most \(4g-4+2(n-1)=2\kappa-2\), whereas \(N-2>2\kappa-2\).

For exactly proportional coordinate germs this case is even simpler: (2.1) already gives \(Q=0\) locally, hence globally.

## 6. The unequal-local-length case

Assume \(d\ne0\), so \(Q\) has a genuine double pole at the selected mark. By (4.1),

\[
Q=d\,q_1\bigl(1+O(z^N)\bigr)dz^2.
\tag{6.1}
\]

The scalar \(d\) has no effect on \(T\), because scaling the primitive by a nonzero constant leaves its Schwarzian unchanged. To check the error order explicitly, write \(q=dq_1e^{\epsilon}\), \(\epsilon=O(z^N)\), and \(L=q_1'/q_1=O(z^{-1})\). Then (3.1) gives

\[
T(Q)-T(q_1dz^2)
=\frac12\epsilon''-\frac14L\epsilon'-\frac18(\epsilon')^2
=O(z^{N-2}).
\tag{6.2}
\]

Since \(\int\sqrt{q_1}\,dz=\log w_1\) up to sign and constant,

\[
T(q_1dz^2)=\mathcal S(\log w_1)=\mathcal S(w_1)+\frac12q_1.
\]

Equation (2.1) therefore becomes

\[
P_1=T(q_1dz^2)+\frac{x_1}{2}q_1.
\tag{6.3}
\]

Choose

\[
c=\frac{x_1}{2d}=\frac{x_1}{x_2-x_1}.
\]

Equations (6.1)–(6.3) imply

\[
P_1-T(Q)-cQ=O(z^{N-2})dz^2.
\]

Multiplication by \(Q^2=O(z^{-4})dz^4\) gives

\[
\operatorname{ord}_p\mathcal R_c\ge N-6.
\tag{6.4}
\]

As a section of \(K_X^6(6P)\), this is a zero of order at least \(N\) at \(p\). By degree (3.4), \(N>6\kappa\) forces

\[
\mathcal R_c\equiv0.
\]

On the nonzero locus of \(Q\), and then meromorphically everywhere, we have obtained

\[
P_1=T(Q)+cQ.
\tag{6.5}
\]

For exactly proportional coordinate germs, (6.5) holds directly by analytic continuation, and no finite-jet estimate is needed.

## 7. Why equation (6.5) contradicts stability

Let \(m=\operatorname{ord}_zQ\), so locally \(q=z^mb(z)\), \(b(0)\ne0\). Directly from (3.1), the double-pole coefficient of \(T(Q)\) is

\[
-\frac{m(m+4)}8.
\tag{7.1}
\]

At an unmarked point, \(P_1\) is holomorphic and \(Q\) has no pole. If \(Q\) had a zero of order \(m\ge1\), (7.1) would be a nonzero negative double-pole coefficient, which cannot be cancelled by the vanishing term \(cQ\). Thus \(Q\) has no zero away from the marks.

At a marked point, \(Q\) has order at least \(-2\). If its order is \(-1\), (7.1) equals \(3/8\), and \(cQ\) has at most a simple pole. This contradicts the canonical coefficient \((1+x_j)/2\ge1/2\). If its order is zero, the right side of (6.5) is holomorphic; if its order is positive, its double-pole coefficient is negative. These possibilities also contradict (2.2).

Consequently \(Q\) must have a double pole at **every** marked point and have no zero anywhere. Its divisor would have degree \(-2n\). But every meromorphic quadratic differential has divisor degree \(4g-4\). Thus

\[
4g-4=-2n\quad\Longrightarrow\quad\kappa=2g-2+n=0,
\]

contradicting stability. Hence the unequal-local-length case is impossible.

## 8. Recovering all geometry

The only remaining possibility is \(Q=0\), so the canonical projective connections agree. Their double-pole coefficients (2.2) recover every squared length, including whether the end is a cusp. All boundary lengths therefore agree. Mondello's uniqueness for inverse infinite grafting on the fixed marked complex surface gives the same core and the same caps. The projective structures already agree by \(Q=0\).

If the original germ equality was \(w_2=c_0w_1\), agreement of the entire unit-cap domain implies \(|c_0|=1\); under a common tangent-frame phase normalization, \(c_0=1\). This is a consequence, not an extra assumption.

## 9. Checks, scope, and negative controls

- The sufficient order is \(6\kappa+1\), not a claim of optimality. The degree argument needs a **strict** inequality \(N>6\kappa\); equality merely permits a section whose full degree is concentrated at the selected point.
- The normalized coordinates discard the conformal radius and phase. The theorem says that sufficiently many shape coefficients nevertheless recover the full length vector. Equality of first derivatives alone would carry no information after this normalization.
- The proof needs the canonical projective connection's marked coefficients to be at least \(1/2\). It would not automatically hold for arbitrary elliptic projective singularities: a simple pole of \(Q\) produces \(3/8\), precisely an elliptic-type coefficient that could then be allowed.
- Stability is essential to the divisor contradiction. On the twice-marked sphere, the meromorphic projective family \(P_x=(1+x)dz^2/(2z^2)\) shares the coordinate \(w=z\) while \(x\) varies, and \(Q\propto dz^2/z^2\) has exactly the divisor permitted by \(\kappa=0\). This is a negative control for the projective statement, not an example of a stable hyperbolic core.
- Positivity at the selected cap is needed to have a canonical unit-disk coordinate in the stated form. The other ends may independently be cusps or positive boundaries.
- The proof is all-genus and does not use a sphere-only rational projective connection, a generic divisor, trivalence, simple zeros, or a numerical approximation.

## 10. References for imported background

- Fırat, A. H. (2023). Bootstrapping closed string field theory. *Journal of High Energy Physics, 2023*(5), Article 186. https://doi.org/10.1007/JHEP05(2023)186 . https://arxiv.org/abs/2302.12843 . Used only to verify the Schwarzian convention and canonical local hyperbolic coefficient.
- Mondello, G. (2011). Riemann surfaces with boundary and natural triangulations of the Teichmüller space. *Journal of the European Mathematical Society, 13*(3), 635–684. https://doi.org/10.4171/JEMS/263 . https://arxiv.org/abs/0804.0605 . Used for canonical grafting/projective structures and uniqueness at fixed conformal structure and lengths.

The divisor-degree identities, Schwarzian chain rule, and local meromorphic-order calculations are standard complex geometry; their application to this finite-jet claim is fully displayed above.
