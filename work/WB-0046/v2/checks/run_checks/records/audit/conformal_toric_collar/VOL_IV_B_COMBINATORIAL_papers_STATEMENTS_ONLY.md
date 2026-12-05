# Statements for independent reconstruction

Model: GPT-6 Astra Pro; separate reasoning-effort setting not exposed. The material below contains only definitions, hypotheses and claims, not the earlier proofs.

## Available radius-theorem hypotheses
For each stable marked component kappa=2g-2+n>0, F is real analytic with symmetric positive-definite Jacobian, and is a diffeomorphism from the positive squared-length orthant to K={y: a.y<H(a) for every nonzero a>=0}. H is finite continuous positively homogeneous on the nonnegative cone. Its definition is the supremum of weighted logarithmic radii of disjoint pointed disks; K is open convex downward and every coordinate has a finite upper bound U_i. F=gradient Phi. The area defect is 0<H(x)-x.F(x)<=kappa. Along an own-length boundary x_i->0, F_i(x)->-infinity uniformly in all other coordinates. The recession slope [Phi(x0+t a)-Phi(x0)]/t is H(a), also for a with zero coordinates. Changes of bounded basepoint preserve this slope by convexity. These are geometric radius results, so an arbitrary convex-gradient map is not the hypothesis.

## Statements copied from the candidate formulation
```latex
We first specify the finite-dimensional data. Let $\Gamma$ be a connected labelled stable graph, with internal edge set $E$ and active external leg set $L$. At each vertex $v$ fix a compact marked Riemann surface $X_v$. Its marked points are the incident flags and any additional cuspidal points; write their total number as $n_v$ and require $2g_v-2+n_v>0$. A loop has two distinct flags. Let $\mathcal H$ be the set of active flags, so $|\mathcal H|=2|E|+|L|$. Fix nonzero tangent frames at those points. Unless a statement concerns variation of the normalization, the $X_v$ and these frames remain fixed.

For a vector $s=(s_h)_{h\in\mathcal H}>0$, the hyperbolic boundary length at flag $h$ is
\begin{equation}\label{eq-toric-length}
                  \ell_h=2\pi\sqrt{s_h}.
\end{equation}
Infinite grafting attaches a flat half-cylinder of that circumference to the geodesic boundary. Filling its infinite end gives a full pointed cap $D_h(s)\subset X_v$. Mondello's theorem gives the unique marked core for every positive length vector \cite[Theorem~5.4, p.~660]{Mondello}. The adjective \emph{full} excludes arbitrarily shortened cylinders. Write $r_h(s)>0$ for the cap's conformal radius in the chosen frame and $w_h$ for its pointed unit-disk coordinate, with derivative $1/r_h$ at its centre.

\begin{definition}[Toric boundary pairing]\label{def-toric-pairing}
A pairing of the two boundary circles at an edge $e=\{h,h'\}$ is toric if, in their pointed disk coordinates, it has the form
\begin{equation}\label{eq-toric-pairing}
                   w_hw_{h'}=c_e,\qquad c_e\in S^1.
\end{equation}
It is the boundary value of a pointed antiholomorphic disk isomorphism. Its tangent tensor is represented in the fixed frames by
\begin{equation}\label{eq-toric-tensor}
                       q_e=c_e r_h(s)r_{h'}(s).
\end{equation}
The toric source consists of the length vector and the actual circle pairings, hence of $(s,c)\in(0,\infty)^{\mathcal H}\times(S^1)^E$.
\end{definition}

A real marked twist contains more information than a phase $c_e$. We use circle pairings, or equivalently divide full marked twists by integral twists on both sides. This convention is retained throughout.

For each component let
\[
 F_v(s|_v)=(\log r_h(s))_{h\text{ at }v}.
\]
The radius theorem (Theorems~\ref{thm-radius-domain}--\ref{thm-radius-graph}) identifies $F_v$ with the gradient of a strictly convex real-analytic potential $S_v$, with positive definite Hessian. Its image is the open convex downward domain
\begin{equation}\label{eq-toric-component-domain}
 K_v=\{z:a\cdot z<H_v(a)\text{ for all }0\ne a\geq0\},
 \qquad
 H_v(a)=\sup_{(\Omega_h)}\sum_h a_h\log R(\Omega_h),
\end{equation}
where the $\Omega_h$ are disjoint pointed embedded disks avoiding the other marked points. We set $H_v(0)=0$ and allow zero weights. Components with no active flags contribute no variables.

Let $P:\R^{\mathcal H}\to\R^{E\sqcup L}$ add the two entries of an edge and retain each external entry. Put
\begin{equation}\label{eq-toric-target}
 \begin{split}
 H_\Gamma(a)&=\sum_v H_v((P^{\mathsf T}a)|_v),\\
 V_{\rm rad}&=\{y:a\cdot y<H_\Gamma(a)\text{ for every }0\ne a\geq0\},\\
 V&=V_{\rm rad}\times(S^1)^E.
 \end{split}
\end{equation}
Here $y_e=\log|q_e|$ and $y_l=\log r_l$. The word \emph{radius} in this target records a number, not a complete embedded external disk.

Choose an orientation of each edge and let $D:\R^{\mathcal H}\to\R^E$ take the difference of its plus and minus entries. Thus
\begin{equation}\label{eq-toric-difference}
                     d_e=s_{e,+}-s_{e,-}.
\end{equation}

\begin{maintheorem}[All toric fibers]\label{thm-toric-fibers}
The map
\[
 (s,c)\longmapsto(PF(s),c,Ds),\qquad F=\prod_v F_v,
\]
is a real-analytic diffeomorphism
\begin{equation}\label{eq-toric-product}
 (0,\infty)^{\mathcal H}\times(S^1)^E
       \ \simeq\ V\times\R^E.
\end{equation}
Its first two coordinates are exactly the tensor and external-radius map. In cap-logarithm coordinates each radial fiber is the nonempty relatively open convex set
\[
          \left(\prod_vK_v\right)\cap P^{-1}(y)
\]
of dimension $|E|$. In squared-length coordinates every signed difference vector $d\in\R^E$ occurs exactly once in each fiber.

The zero section $d=0$ is simultaneous equal-length geodesic sewing. Multiplication of $d$ by $1-u$, $0\leq u\leq1$, gives a fiber-preserving strong deformation retraction onto that section. These assertions vary real analytically in local marked normalization parameters. They commute with changes of edge orientations, graph relabellings and tangent frames. After a finite stabilizer quotient they describe a vector orbibundle; a coarse fiber need not be a vector space.
\end{maintheorem}

The theorem compares two sources with the same numerical target. It does not say that unequal-length sewings in a fiber give the same uncut Riemann surface. The next two results show that this generally fails.

Take two copies of $\PP^1$, with coordinates $z,w$ and markings $0,1,\infty$ on each. At their zero markings choose holomorphic coordinate germs
\begin{equation}\label{eq-toric-general-germs}
 g_i(z)=z+\tfrac12z^2+\beta_i z^3+O(z^4),\qquad i=1,2.
\end{equation}
Plumb by $g_1(z)g_2(w)=t$. On the resulting four-marked sphere normalize the first infinity to $\infty$, the first point $1$ to $1$, and the second infinity to $0$. Denote the coordinate of the second point $1$ by $\Lambda(t)$.

\begin{maintheorem}[The cubic sewing coefficient]\label{thm-toric-cubic}
The normalized coordinate is holomorphic at $t=0$ and satisfies
\begin{equation}\label{eq-toric-cubic-general}
 \Lambda(t)=t-\frac12t^2+
 \left[\frac9{16}-\frac54(\beta_1+\beta_2)+4\beta_1\beta_2\right]t^3
 +O(t^4).
\end{equation}
This is the Taylor expansion of the actual analytic plumbing family. No fourth or higher coefficient of either germ contributes to the displayed cubic coefficient.

For the canonical caps of two pairs of pants, each with one geodesic boundary of length $2\pi\lambda_i$ and two cusps, in the marked normalization $0,1,\infty$, the derivative-one coordinate at the cap has
\[
 \beta_i=\frac5{16}+\frac1{16(\lambda_i^2+4)}.
\]
Consequently the cubic coefficient in \eqref{eq-toric-cubic-general} is
\begin{equation}\label{eq-toric-cubic-cap}
            \frac{11}{64}
              +\frac1{64(\lambda_1^2+4)(\lambda_2^2+4)}.
\end{equation}
\end{maintheorem}

\begin{maintheorem}[Failure of isotopy descent]\label{thm-toric-isotopy}
There is a fixed labelled four-punctured Riemann sphere $X$ with an analytic separating circle $C$ for which the canonical pairing after cutting is toric. Let $C_{\rm geo}$ be its complete-hyperbolic geodesic representative. The circles are isotopic, and the canonical pairing for $C_{\rm geo}$ is also toric, but their nonzero tangent tensors differ after the two labelled capped normalizations are identified with the same two three-marked spheres. Thus the raw canonical tensor does not descend to the isotopy class of the cut, even within the torically compatible class.
\end{maintheorem}

Theorem~\ref{thm-toric-isotopy} concerns two cuts on one fixed surface. Distinct cut surfaces with a common tensor would not by themselves establish it.

\subsection*{Credit, known inputs, and scope}

The questions and geometric constructions are Grothendieck's. Scan~74 uses the canonical metric of each cut component. Scan~75 attaches a tensor to the pointed-cap antiisomorphism; its star means the deleted zero section. Scan~78 separately introduces the reciprocal conormal tensor. Scans~79--80 explicitly distinguish the seam from its geodesic representative and question the proposed independence from polar radii. We treat these as questions and tentative proposals, not as an established theorem attributed to their author. The dimension count below is derived independently of a doubtful digit in scan~77.

Throughout, $(M,g)$ is a compact connected oriented smooth surface with nonempty geodesic boundary, Gaussian curvature $-1$ and Euler characteristic $\chi(M)<0$. Write its boundary components as $B_1,\ldots,B_b$, of lengths $L_1,\ldots,L_b$. In a disjoint inward Fermi collar of $B_i$, let $r\ge0$ be distance from the old boundary and $s\in\R/L_i\mathbb Z$ its original arclength coordinate. Then
\begin{equation}\label{eq-collar-fermi}
                   g=dr^2+\cosh^2r\,ds^2.
\end{equation}
After deleting disjoint smooth open boundary collars without changing the diffeomorphism type, denote the remaining compact surface by $M'$. Bordered uniformization gives its unique conformally compatible hyperbolic metric with geodesic boundary, which we write
\[
                         g'=e^{2u}g|_{M'}.
\]
Thus $u>0$ at a point means that every nonzero tangent vector has greater length in $g'$ there; $u<0$ means the reverse.

The normal $n$ always points \emph{out of $M'$}. Our signed boundary curvature is the outward component of the acceleration of a unit tangent:
\begin{equation}\label{eq-collar-convention}
                     k_g=g(\nabla_TT,n).
\end{equation}
Our Laplacian is $\Delta_g=\operatorname{div}_g\nabla$. These conventions matter: at a constant-width cut $r=d$, the normal is $-\partial_r$ and $k_g=\tanh d$.

\begin{maintheorem}[Shape response and failure of pointwise order]\label{thm-collar-nonorder}
Let $(M,g)$ satisfy the hypotheses above. Choose smooth positive periodic functions $a_i(s)$, and for sufficiently small $\epsilon>0$ cut along
\[
                    r=\epsilon a_i(s),\qquad i=1,\ldots,b.
\]
Write $M_\epsilon$ for the remaining surface and $g'_\epsilon=e^{2u_\epsilon}g|_{M_\epsilon}$ for its geodesic-boundary hyperbolic metric. After any smooth family of identifications $F_\epsilon:M\to M_\epsilon$ with $F_0=\mathrm{id}$,
\begin{equation}\label{eq-collar-shape-main}
 u_\epsilon\circ F_\epsilon=\epsilon h+O(\epsilon^2)
 \quad\text{in }C^2(M),\qquad
 (\Delta_g-2)h=0,\quad \partial_nh=a_i-a_i''\text{ on }B_i.
\end{equation}
The derivative $h$ is independent of the identifications; the primes mean differentiation in original boundary arclength.

For every sufficiently large integer $N$, take
\begin{equation}\label{eq-collar-family}
 k=\frac{2\pi N}{L_1},\qquad
 a_1(s)=1+\frac12\cos(ks),\qquad a_i=1\quad(i>1).
\end{equation}
Then, for all sufficiently small positive $\epsilon$, the function $u_\epsilon$ is negative at the new first-boundary point with $s=\pi/k$ and positive somewhere else. The new boundaries are analytic, embedded, disjoint and strictly inward. For every fixed finite $m$ they can be made arbitrarily close to the original boundaries in $C^m$.
\end{maintheorem}

The theorem applies to every compact hyperbolic pair of pants and every compact one-holed torus, as well as every other surface in the stated class. It shows why an inclusion of bordered surfaces alone does not decide the pointwise order of their geodesic-boundary metrics. The boundary curvature enters the comparison through its normal derivative, and an oscillation of the cut changes that datum by its second arclength derivative.

The next result removes the unspecified frequency and perturbation threshold in one fixed example. A hyperbolic pair of pants is a sphere with three disks removed, equipped with a curvature $-1$ metric and geodesic boundary.

\begin{maintheorem}[A fixed analytic example]\label{thm-collar-explicit}
Let $(M,g)$ be the hyperbolic pair of pants whose three boundary lengths are $2\pi$. On $B_1$, choose $s=0$ at the foot of the shortest perpendicular to $B_2$. Put
\begin{equation}\label{eq-collar-fixed}
 N=10^4,\qquad \epsilon=10^{-14},\qquad
 a_1(s)=1+\tfrac12\cos(Ns),\qquad a_2=a_3=1.
\end{equation}
Delete the collars $0\le r<\epsilon a_i(s)$. They are analytic, embedded, disjoint and strictly inward. For the resulting geodesic-boundary hyperbolic metric $g'=e^{2u}g$, the point on the first new boundary with $s=\pi/N$ satisfies
\begin{equation}\label{eq-collar-numeric-bound}
                         u<-2999\cdot10^{-14}<0.
\end{equation}
The same function is positive at another point of the remaining pair of pants.
\end{maintheorem}

```
