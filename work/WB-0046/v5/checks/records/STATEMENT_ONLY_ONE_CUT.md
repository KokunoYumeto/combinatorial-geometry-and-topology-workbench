# Statement-only packet B/C: one separating cut

Allowed exposure: only this packet until complete independent proofs of both main assertions and their actual geometric normalization are written, self-checked and frozen with exact time/hash receipts. Do not read the target source, its proof overview, prior reviews, records or a search result for its title/identifier. Search primary background independently and record exact queries, URLs, editions and passages. Excerpts are the geometric construction, definitions and theorem statements only.


Let \(S=S_{0,4}\) be an oriented sphere with four individually labelled punctures.
Fix a simple closed separating curve \(\alpha\), up to isotopy, which divides the punctures into two specified pairs.
Its geodesic representative for a complete finite-area hyperbolic metric has length \(\ell>0\).
Cutting along it gives two labelled hyperbolic pairs of pants with boundary lengths \((\ell,0,0)\); zero denotes a cusp.
The pair of pants with these lengths is unique up to the prescribed isometry conventions.
Length and twist coordinates, including cusp ends, are recalled by \citet[\S2.2, p.~640]{Mondello}.

Attach to the geodesic boundary a semi-infinite flat cylinder of circumference \(\ell\), then fill its puncture.
This is the infinite grafting construction of \citet[\S5.4, pp.~659--660]{Mondello}.
Equivalently, attach the unit disk by normalized hyperbolic arclength.
The resulting sphere has three distinguished points: the cap centre and the two cusps.
Let \(z\) be its unique global coordinate taking these points, in their fixed order, to \(0,1,\infty\).
For a holomorphic cap coordinate \(w\), rotated so that its first derivative is positive, write
\begin{equation}\label{eq-cap-radius-definition}
z=r(\ell)w+O(w^2),\qquad |w|=1\text{ on the seam},\qquad r(\ell)>0.
\end{equation}
Thus \(r\) is the derivative from the unit disk to the capped sphere.
This is a tangent-vector normalization.

On the two capped components write the coordinates as \(z_+,z_-\).
The node tensor is expressed as
\begin{equation}\label{eq-cap-tensor-definition}
q\,\left.\frac{\partial}{\partial z_+}\right|_0
 \otimes\left.\frac{\partial}{\partial z_-}\right|_0,
\qquad q\in\C^\times.
\end{equation}
Choose the normalized twist angle \(\theta\in\R/2\pi\Z\) so that increasing it multiplies this coefficient by \(e^{i\theta}\).
The zero of this angle fixes only a choice of relative phase.
The unrestricted target in this labelled one-node problem is \(\C^\times\).

\subsubsection{The two main theorems}

On the right half-plane use the analytic logarithm of \(\Gamma\) that is real on the positive real axis.
Put
\begin{equation}\label{eq-cap-gamma-phase}
\xi=\frac{\ell}{4\pi},\qquad
\phi(\xi)=\operatorname{Im}\!\left(
\log\Gamma(1+i\xi)-\log\Gamma\!\left(\tfrac12+i\xi\right)\right).
\end{equation}
Specifying this logarithm is necessary: replacing a continuous phase by the principal argument of a quotient would leave a spurious exponential ambiguity in the radius.

\begin{maintheorem}[Exact radius and exact tensor image]\label{thm-cap-exact}
For the labelled geodesic capping construction just defined,
\begin{equation}\label{eq-cap-main-radius}
r(\ell)=4\exp\!\left(\frac{\phi(\xi)-\pi/4}{\xi}\right),
\qquad \xi=\frac{\ell}{4\pi}.
\end{equation}
The function \(r:(0,\infty)\to(0,4)\) is a real-analytic diffeomorphism with \(r'(\ell)>0\).
Its endpoint behaviour is
\begin{equation}\label{eq-cap-main-endpoints}
r(\ell)=16\exp\!\left(-\frac{\pi^2}{\ell}+O(\ell^2)\right)
\quad(\ell\downarrow0),
\qquad
\lim_{\ell\to\infty}r(\ell)=4.
\end{equation}
The tensor coefficient is
\begin{equation}\label{eq-cap-main-map}
Q(\ell,\theta)=r(\ell)^2e^{i\theta}.
\end{equation}
Consequently
\[
Q:(0,\infty)\times(\R/2\pi\Z)
 \longrightarrow\{q\in\C:0<|q|<16\}
\]
is a real-analytic diffeomorphism.
In the coordinates \((\ell,\theta)\) and \((\operatorname{Re}q,\operatorname{Im}q)\), its real Jacobian determinant is \(2r(\ell)^3r'(\ell)>0\).
Its composite with the inclusion into \(\C^\times\) induces an isomorphism of fundamental groups, taking a positive full twist to the positive generator.
\end{maintheorem}

The theorem determines both the possible tensors and their inverse length coordinate.
The radius sixteen is a strict boundary of the image, attained only as a limiting size.
For comparison, Koebe's quarter theorem gives the weaker bound \(|q|\le16\) for any two embedded caps omitting the two labelled punctures; Section~\ref{sec-cap-bound} gives this consequence with its exact normalization.
The tensor \(q=17\) of the unrestricted target \(\C^\times\) is not attained, so the map is not surjective onto that target.

To formulate the complex-analytic assertion, let \(\T(S)\) have its natural Teichm\"uller complex structure and let \(D_\alpha\) denote the positive Dehn twist about \(\alpha\).
Define
\begin{equation}\label{eq-cap-complex-domain}
\mathcal C=\T(S)/\langle D_\alpha\rangle.
\end{equation}
Fenchel--Nielsen coordinates upstairs are \((\ell,\tau)\in(0,\infty)\times\R\), with arclength twist \(\tau\), and
\begin{equation}\label{eq-cap-twist-period}
D_\alpha(\ell,\tau)=(\ell,\tau+\ell),
\qquad \theta=\frac{2\pi\tau}{\ell}\pmod{2\pi}.
\end{equation}
The quotient is a complex manifold because the deck action is free and properly discontinuous.
Its underlying real cylinder is the domain in Theorem~\ref{thm-cap-exact}.

\begin{maintheorem}[Failure of holomorphicity]\label{thm-cap-nonholomorphic}
With the natural complex structure on \(\mathcal C\) in \eqref{eq-cap-complex-domain}, the canonical tensor map
\[
Q:\mathcal C\longrightarrow\C^\times
\]
is not holomorphic. More generally, for every continuous strictly
monotone function $h:(0,\infty)\to(0,\infty)$, the radial coordinate
$h(\ell)e^{i\theta}$ is not holomorphic on $\mathcal C$.
In particular, its invertible real differential does not make it a holomorphic local isomorphism for these complex structures, or a complex-algebraic \emph{\'etale} map realizing the same construction.
\end{maintheorem}
