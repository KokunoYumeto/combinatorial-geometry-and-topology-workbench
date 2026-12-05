# Strict subadditivity of the disk-radius support function

**Statement-only challenge supplied by root; original targeted derivation by GPT-6 Astra Pro, 2 December 2026. A separate reasoning-effort setting is not exposed. No human or formal verification. No root proof was supplied or read for this challenge.**

## Statement

Fix a compact connected Riemann surface with labelled marked set \(P\), with \(2g-2+|P|>0\), and tangent frames at the active marks. Let \(H\) be the supremum of the weighted sum of logarithmic conformal radii over pairwise disjoint pointed disks avoiding the other marked points. For every two nonzero nonnegative weight vectors \(a,b\),

\[
H(a+b)\leq H(a)+H(b),
\]

and equality holds if and only if \(a\) and \(b\) lie on the same positive ray. Consequently \(H\) is strictly convex on every normalized weight simplex \(\sum_i a_i=1\), including its boundary faces.

The assertion is conditional only on the classical disk-only Jenkins–Strebel existence theorem and the equality clause of its weighted reduced-modulus extremum. Arbarello and Cornalba (2010), Theorem 33 and Lemma 35, provide exactly those ingredients; their Theorem 36 explicitly includes zero weights by omitting the zero-weight marks from the finite-type surface.

## Proof

Extend the weights by zero to every inactive marked point. For a nonzero nonnegative vector \(u\), write \(J(u)=\{i:u_i>0\}\). Apply Arbarello–Cornalba Theorem 33 on

\[
S_u=X\setminus\{p_i:i\notin J(u)\}
\]

with distinguished points \(p_i\), \(i\in J(u)\), and circumferences \(L_i=2\pi\sqrt{u_i}\). The theorem's Euler-characteristic hypothesis is

\[
\chi(S_u\setminus\{p_i:i\in J(u)\})=2-2g-|P|<0.
\]

Let \(q_u\) be its unique disk-only differential and \(D_i(u)\) its pointed disks. Its double-pole coefficient at \(p_i\) is \(-u_i\); at the omitted zero-weight marked points it has at most simple poles. Lemma 35 gives

\[
H(u)=\sum_{i\in J(u)}u_i\log R(D_i(u)),
\]

and, for any competing disjoint disk family indexed by \(J(u)\), equality holds only when each competing disk is the corresponding \(D_i(u)\). This remains the same supremum if disks at zero-weight active marks are required: shrink the positive disks concentrically and insert sufficiently small disks at the remaining active marks, then let the shrink factors tend to one.

Set \(c=a+b\) and use the \(c\)-extremal disks as competitors for the \(a\)- and \(b\)-problems. This yields

\[
\begin{aligned}
H(c)
&=\sum_{i\in J(c)}c_i\log R(D_i(c))\\
&=\sum_{i\in J(a)}a_i\log R(D_i(c))
  +\sum_{i\in J(b)}b_i\log R(D_i(c))\\
&\leq H(a)+H(b).
\end{aligned}
\]

Suppose equality holds. Each of the two summands must then attain its separate upper bound. In particular, Lemma 35's equality clause gives

\[
D_i(c)=D_i(a)\qquad(i\in J(a)).
\]

Choose any \(i\in J(a)\), which exists because \(a\ne0\). On this common pointed disk choose a unit-disk coordinate \(w\), with \(w(p_i)=0\). A disk domain of a Jenkins–Strebel differential with double-pole coefficient \(-u_i\) has the exact expression

\[
q_u=-u_i\left(\frac{dw}{w}\right)^2.
\]

Indeed its punctured disk is the full half-infinite flat cylinder; the exponential of its flat cylinder coordinate is a conformal coordinate onto the punctured unit disk. Any two unit-disk coordinates centred at the marked point differ by a rotation, which leaves \((dw/w)^2\) unchanged.

It follows on a nonempty open subset of \(X\) that

\[
q_c=tq_a,\qquad t=\frac{c_i}{a_i}>0.
\]

Both sides are global meromorphic quadratic differentials on the connected compact surface. The identity theorem therefore gives the same equality globally. At every marked point, compare their double-pole coefficients, taking that coefficient to be zero when the differential has at most a simple pole. One obtains

\[
c_j=t a_j\quad\text{for every }j,
\qquad b=(t-1)a.
\]

Since \(b\ne0\) and \(b\ge0\), necessarily \(t>1\), so \(a,b\) lie on the same positive ray. This argument automatically rules out equality when their positive supports differ; no positive lower bound for the vanishing weights is used.

Conversely, if \(b=s a\) with \(s>0\), positive homogeneity of \(H\) gives equality. To obtain strict convexity on the simplex, apply strict subadditivity to \((1-\theta)a\) and \(\theta b\), where \(a\ne b\) are normalized vectors and \(0<\theta<1\). Their rays differ because their sums have the same normalization.

## Non-product radius domains

Suppose the established radius theorem identifies the canonical logarithmic-radius image with the strict support region \(K\), and \(H\) is its support function. If \(|I|\ge2\), then \(K\) is not a Cartesian product in the marked radius coordinates. More strongly, it does not split as a product across any nontrivial partition of the active marks.

For if \(K=K_A\times K_B\) for a nontrivial partition, choose \(i\in A\) and \(j\in B\). Support functions of a Cartesian product add on vectors supported in the separate factors, giving

\[
H(e_i+e_j)=H(e_i)+H(e_j),
\]

contrary to the strict inequality just proved. In particular no independent coordinate bounds \(r_i<\rho_i\) describe the full canonical radius image on any stable marked surface with at least two active ends.

Here the support-function identification can also be checked without the canonical-family theorem: the positive-weight Strebel disks, shrunk concentrically with small disks inserted at zero-weight marks, are pairwise disjoint analytic closed disks. They approach \(H(u)\) from inside the realizable logarithmic-radius region. Thus the strict support region has support exactly \(H\), once that region has been identified with the realizable analytic closed-disk radii.

## Limits of this conclusion

Strict convexity of this support function is not a proof of strong convexity, a positive-definite Hessian for \(H\), differentiability on zero-weight faces, or smoothness of the boundary of \(K\). The proof does not claim that every off-diagonal entry of the finite-length cap Jacobian is nonzero. It establishes global coordinate coupling and the exact equality condition for subadditivity.

## Reference

Arbarello, E., & Cornalba, M. (2010). Jenkins–Strebel differentials. *Rendiconti Lincei—Matematica e Applicazioni, 21*(2), 115–157. https://doi.org/10.4171/RLM/564 . Theorem 33, p. 150; Lemma 35 and Theorem 36, p. 155; reduced-modulus normalization (9), p. 123 (the radius is defined on p. 122). Author PDF: https://mate.unipv.it/cornalba/papers/RLM_10.pdf .
