# Statement-only packet A: finite cap data and two additions

Allowed exposure: only this packet until a complete proof is written, self-checked and frozen with an exact time/hash receipt. No target paper, source, prior review, target records or search for target title/identifier. The excerpts below are definitions and target statements, not their proofs. No proof overview or auxiliary target proof lemma is included. Root source review is separate. Background sources may be sought independently; log exact queries/URLs/read passages and any incidental target exposure.

## Canonical construction and projective-connection definition

Cote~67 of Grothendieck's archive in Montpellier contains notes on the surgery of conformal surfaces, a letter of 15~April 1984 to Lipman Bers, and worked questions on both
\citep{Grothendieck67}. A hyperbolic core with geodesic boundary is completed by attaching flat half-infinite cylinders, of the same circumferences, to its boundary components, and filling each end by one point. The open disks that appear are the
\emph{canonical caps} of a pointed Riemann surface. Two such surfaces, or two points of one, are sewn along the boundary circles of their caps, and the sewing leaves a nonzero element of the tensor product of the two tangent lines at the node. The notes ask

This section fixes the local normalization and proves the properties
of developing maps used in the rigidity argument. Put
$X^*=X\setminus\{p_1,\ldots,p_n\}$. For a length vector
$\ell\in[0,\infty)^n$ the canonical infinite grafting is unique
\citep[Theorem~5.4, p.~660]{Mondello}. An end with $\ell_i=0$ is a cusp
and has no cap; when $\ell_i>0$ we write $D_i=D_i(\ell)$ for the
canonical cap at $p_i$, a pointed embedded open disk in $X$.

\begin{definition}[Projective connection]\label{def-cap-projective}
For a locally univalent meromorphic function $f$ in a coordinate $z$,
write
\[
 \Sch_z(f)=\frac{f'''}{f'}-\frac32\left(\frac{f''}{f'}\right)^2.
\]
A complex projective structure is an atlas of holomorphic local
coordinates in $\PP^1(\C)$ with M\"obius transition maps. Continuing
these coordinates gives a locally univalent meromorphic developing
map $f$ on the universal cover and a holonomy representation into
$\PSL_2(\C)$. Its projective connection has coefficient
$P(z)=\Sch_z(f)$; this is unchanged by a M\"obius transformation of
$f$ and obeys the Schwarzian coordinate-change rule.
\end{definition}

## Main finite-data assertion

\begin{maintheorem}[Finite cap data]\label{thm-cap-finite-jets}
Let $(X;P)$ be a connected compact Riemann surface of genus $g$, with
$n\geq1$ distinct labelled marks and $\kappa=2g-2+n>0$.
Choose a local coordinate $z$ at one mark $p$.
For two canonical infinite graftings with length vectors
$\ell,\widetilde\ell\in[0,\infty)^n$, suppose the lengths at $p$ are
positive. If $w,\widetilde w$ are their pointed unit-cap coordinates, put
$h=w/w'(0)$ and $\widetilde h=\widetilde w/\widetilde w'(0)$, where the
derivatives use $z$. Set $N=6\kappa+1$. Then
\[
       h-\widetilde h=O(z^{N+1})
       \quad\Longrightarrow\quad \ell=\widetilde\ell.
\]
The associated projective connections, marked cores and every canonical
cap also coincide. If the two lengths at $p$ are known to be equal, the
sufficient bound improves to $N=2\kappa+1$.

In addition, the normalized $N$-jet of a single cap determines its
projective connection by a finite system of linear equations. Once that
system is solved, all boundary lengths are obtained from its double-pole
coefficients.
\end{maintheorem}

## Additional assertions: definitions

Let $X$ be a connected compact Riemann surface of genus $g$ with distinct
labelled points $P=\{p_1,\ldots,p_n\}$, where $\kappa=2g-2+n>0$, and fix a nonzero
tangent frame at every marked point; the conformal radius $R(D)$ of a pointed
embedded disk is taken in that frame. Fix a nonempty set
$I\subset\{1,\ldots,n\}$ of active marks: the ends at active marks
receive positive boundary lengths, and the ends outside $I$ remain
cusps. For $x\in(0,\infty)^I$, $F_i(x)$ is the logarithm of the conformal radius of the full
canonical cap at $p_i$ for the boundary lengths $2\pi\sqrt{x_i}$. For $a\geq0$ in
$\R^I$, $H(a)$ is the supremum of $\sum_{i\in I}a_i\log R(\Omega_i)$ over pairwise
disjoint pointed embedded open disks $\Omega_i\ni p_i$ containing no other marked
point, $H(0)=0$, and
\[
 K=\{y\in\R^I:a\cdot y<H(a)\text{ for every }0\ne a\geq0\}
\]
is the radius domain, and $F$ is a real-analytic diffeomorphism of
$(0,\infty)^I$ onto $K$ \citep[Theorem~A]{OwnRadius}. For $0\ne a\geq0$, $Q_a$ is the The differential Q_a is defined with the corrected disk-only predicate: its characteristic domains are exactly punctured disks at the positive-weight marks, with double-pole coefficient -a_i there and at most simple poles at all other marks. Their complement is the critical graph. This is the known correction explicitly requested by telegram006, not an assertion inferred from pole coefficients alone.

The already audited radius paper2612.00008v3 is permitted named background: its TheoremA identifies F with a real-analytic diffeomorphism onto K, and Proposition5.1 states that these positive-weight disks uniquely maximize the positive-weight functional, whose value equals H(a), with the precise zero-weight approximation argument. Its exact source and proof may be read as background, with ranges recorded. The already audited toric paper2612.00028 correctedv3 is also permitted named background for stable-graph definitions and its no-external-flag equivalence. Do not read current target proof.

\begin{proposition}[Strict coupling of cap radii]\label{prop-radius-strict-support}
For nonzero nonnegative weight vectors $a,b$,
\[
 H(a+b)=H(a)+H(b)
 \quad\Longleftrightarrow\quad b=t a\text{ for some }t>0.
\]
Consequently the radius domain is not a product across any nontrivial
partition of the active marks.
\end{proposition}

\subsection{Full caps with external boundary}
Stable graphs, canonically capped normalization components and toric
pairings are as in Section~1 and Definition~1.1 of our paper on toric sewing
\citep{OwnToric}, whose Proposition~5.2 is the case without active external flags.

\begin{proposition}[The full-cap geodesic equivalence]\label{prop-toric-full-cap-equivalence}
For a fixed stable graph, with labelled active external flags allowed, the following groupoids are equivalent: complete finite-area hyperbolic surfaces, possibly with labelled geodesic boundary at the active external flags, equipped with an actual labelled disjoint interior geodesic multicurve of that graph type; and systems of canonically capped normalization components with their full caps at all active flags, equal lengths on paired flags, and toric pairings on those pairs. The external caps are left unpaired and their full embedded domains remain part of the component data. Morphisms preserve the labels, caps and pairings. The equivalence is cutting and canonical capping in one direction, and boundary sewing in the other.
\end{proposition}
