# Paper2 statement-only input for independent checks

Original source SHA256 3f725add21a45660a10fe645033b0147f7500296a41f3607ed8bef52fef7078a. The extract contains the setting, definitions and Theorems A–C before the proof sections. No manuscript proof or prior-review argument was supplied. Common macros: R=real numbers; C=complex numbers; D=unit disk; TT=unit circle; grad=gradient; PP=projective space.

```tex
Let $X$ be a connected compact Riemann surface of genus $g$, with
distinct labelled points $P=\{p_1,\ldots,p_n\}$, where
\[
                 \kappa=2g-2+n>0.
\]
Fix a nonzero tangent frame at every marked point. Equivalently, fix
a local coordinate $z_i$ with $z_i(p_i)=0$ and with prescribed first
derivative; only that derivative is used. If $D$ is a pointed embedded
disk at $p_i$, its conformal radius $R(D)$ is the positive derivative
of its normalized map $\D\longrightarrow D$ in this frame.

Choose a nonempty active set $I\subset\{1,\ldots,n\}$. Ends outside
$I$ remain cusps. Given $x=(x_i)_{i\in I}>0$, put
\begin{equation}\label{eq-radius-variables}
             \lambda_i=\sqrt{x_i},\qquad \ell_i=2\pi\lambda_i.
\end{equation}
Infinite grafting attaches a flat half-infinite cylinder of
circumference $\ell_i$ to each geodesic boundary of a hyperbolic core.
After filling the cylinder end by one point, its interior is a
\emph{full canonical cap}. Mondello's theorem gives a unique marked
core whose grafted conformal surface is the prescribed $(X,P)$,
for every length vector \cite[Theorem~5.4, p.~660]{Mondello}.
Denote these cap domains, their radii, and their logarithms by
\[
 D_i(x),\qquad r_i(x)=R(D_i(x)),\qquad F_i(x)=\log r_i(x).
\]
In particular, no arbitrary truncation of a cylinder enters $r_i$.

For $a=(a_i)_{i\in I}\geq0$, define
\begin{equation}\label{eq-radius-support}
 H(a)=\sup_{(\Omega_i)}\sum_{i\in I}a_i\log R(\Omega_i),
 \qquad H(0)=0,
\end{equation}
where the supremum runs over pairwise disjoint pointed embedded open
disks $\Omega_i\subset X$, each containing $p_i$ and no other marked
point. Set
\begin{equation}\label{eq-radius-domain}
 K=\{y\in\R^I:a\cdot y<H(a)\text{ for every }0\ne a\geq0\}.
\end{equation}
Weights equal to zero are allowed in this definition.

\begin{maintheorem}[The exact radius domain]\label{thm-radius-domain}
For every stable marked $(X,P)$, every nonempty active set $I$, and
every choice of tangent frames, $H$ is finite and continuous on the
closed nonnegative cone. The set $K$ is nonempty, open, convex, and
closed under decreasing any coordinate. The map
\[
 F:(0,\infty)^I\longrightarrow K
\]
is a real-analytic diffeomorphism. Its Jacobian is symmetric positive
definite, so $F=\grad\Phi$ for a strictly convex real-analytic potential
$\Phi$, unique up to a constant. Moreover,
\begin{equation}\label{eq-radius-defect-main}
              0<H(x)-x\cdot F(x)\leq\kappa.
\end{equation}
The domain $K$ is also exactly the set of logarithmic radius vectors
of systems of pairwise disjoint closed analytic disks avoiding the
other marked points. Thus each such vector has a unique canonical
cap system with those radii, although the original disks need not
be canonical.
\end{maintheorem}

This is a statement about all radii together. Positive definiteness
implies that a cap's radius increases with its own squared length
when the other lengths are fixed. It does not assert a sign for
every mixed derivative, or identify two disk domains having one
common radius.

For the next theorem, a \emph{Jenkins--Strebel disk system with weights
$a$} means the characteristic disk domains of the unique meromorphic
quadratic differential $Q_a$ whose double-pole coefficient at an
active point with $a_i>0$ is $-a_i$, and whose other marked poles are
at most simple. Its closed horizontal trajectories have circumference
$2\pi\sqrt{a_i}$. The complement of these disks is the critical graph,
with any zero-weight marked points on that graph. We justify existence,
uniqueness, and the exceptional three-puncture case in
Section~\ref{sec-radius-strebel}.

\begin{maintheorem}[Every large-length limit]\label{thm-radius-limit}
Let $x^{(m)}\in(0,\infty)^I$ satisfy
\[
 T_m=\sum_i x_i^{(m)}\longrightarrow\infty,
 \qquad x^{(m)}/T_m\longrightarrow a\geq0,
 \qquad \sum_i a_i=1.
\]
For $J=\{i:a_i>0\}$, the domains $D_i(x^{(m)})$, $i\in J$,
converge in pointed conformal-kernel sense to the Jenkins--Strebel
disks of $Q_a$, and their radii converge to the corresponding positive
radii $R_i(a)$. For $i\notin J$, $r_i(x^{(m)})\to0$, and every
normalized disk-map limit is the constant map $p_i$. Also
\[
 H(a)=\sum_{i\in J}a_i\log R_i(a),\qquad
 \lim_{t\to\infty}\frac{\Phi(x_0+ta)-\Phi(x_0)}t=H(a)
\]
for every $x_0>0$ and every $a\geq0$.
\end{maintheorem}

Conformal-kernel convergence concerns the domains seen from their
marked centers. No Hausdorff convergence of their boundaries is asserted.
If normalized lengths tend to $p$, the weights in this theorem are
proportional to $p_i^2$, rather than to $p_i$.

Here is the graph form of the result. Let $\Gamma$ be a connected
labelled graph with vertices $v$, internal edges $E$, and a set $L$
of active external legs. At $v$ fix a compact marked Riemann surface
$X_v$ with one marked point for every incident flag and any additional
cuspidal marks, and assume $\kappa_v=2g_v-2+n_v>0$.
Put $A=E\sqcup L\ne\varnothing$. A variable $x_e$ occurs at both
flags of edge $e$, including the two distinct flags of a loop; a
variable $x_l$ occurs once at its external leg. Write $B_vx$ for the
resulting vector of active squared lengths at $v$ and put
\begin{equation}\label{eq-radius-graph-data}
 \begin{split}
 H_\Gamma(a)&=\sum_v H_v(B_va),\qquad
 G(x)=\sum_v B_v^{\mathsf T}F_v(B_vx),\\
 K_\Gamma&=\{y\in\R^A:a\cdot y<H_\Gamma(a)
                         \text{ for every }0\ne a\geq0\}.
 \end{split}
\end{equation}
Vertices without active flags contribute zero to these sums.
The $e$th component of $G$ is $\log r_h+\log r_{h'}$ for its two
flags; the $l$th component is the external $\log r_l$.
Normalize the cap coordinates $w_h,w_{h'}$ by their tangent frames.
The toric twist $c_e\in S^1$ glues their boundary circles by
$w_hw_{h'}=c_e$ and determines the nonzero tangent tensor
\begin{equation}\label{eq-radius-tensor}
                     q_e=c_e r_hr_{h'}.
\end{equation}
The displayed scalar represents a tensor in
$T_{p_h}X_v\otimes T_{p_{h'}}X_{v'}$ in the chosen frames.

\begin{maintheorem}[The exact geodesic-gluing image]\label{thm-radius-graph}
In this setting, $G:(0,\infty)^A\to K_\Gamma$ is a real-analytic
diffeomorphism with symmetric positive definite Jacobian. Equal-length
geodesic gluing, with toric twists, has precisely the image
\[
 \bigl\{(q_e,r_l):
       ((\log|q_e|)_{e\in E},(\log r_l)_{l\in L})\in K_\Gamma\bigr\},
\]
and every choice of edge phases occurs exactly once for each length
vector. This image is a proper open subset of the full nonzero
tensor and positive-radius fiber. Its inclusion in that fiber is
a homotopy equivalence, naturally under changes of tangent frames
and finite automorphisms of the labelled construction. The same
conclusions hold fiberwise as the marked normalizations vary.
The surgery map is proper to its image, but is not proper to the
unrestricted target fiber. For a fixed labelled fiber, both spaces
have fundamental group $\mathbb Z^E$.
\end{maintheorem}

A fully marked real Fenchel--Nielsen twist records more than $c_e$:
one must either divide by integral twists on both sides, as here,
or lift the phase circle on both sides. After a finite quotient, the
equivariant homotopy equivalence still gives the appropriate induced
isomorphism of fundamental groups; the group of the quotient is not
asserted to be $\mathbb Z^E$.


```
