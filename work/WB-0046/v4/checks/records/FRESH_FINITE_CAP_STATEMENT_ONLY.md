# Fresh statement-only finite-cap assertion

Only the definitions and target theorem below are supplied. Do not read any other file in the audit workspace, target source, prior proof, review or proof overview before a complete proof is written, self-checked and frozen. This packet supplies no derivation route.

Cote~67 of Grothendieck's archive in Montpellier contains notes on the surgery of conformal surfaces, a letter of 15~April 1984 to Lipman Bers, and worked questions on both
\citep{Grothendieck67}. A hyperbolic core with geodesic boundary is completed by attaching flat half-infinite cylinders, of the same circumferences, to its boundary components, and filling each end by one point. The open disks that appear are the
\emph{canonical caps} of a pointed Riemann surface. Two such surfaces, or two points of one, are sewn along the boundary circles of their caps, and the sewing leaves a nonzero element of the tensor product of the two tangent lines at the node. The notes ask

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

Permitted primary background: Mondello, Triangulated Riemann surfaces with boundary and the Weil–Petersson Poisson structure, published Theorem5.4 p660, actual publisher PDF /tmp/paper2_source_audit/Mondello_published/source.pdf and its text /tmp/paper2_source_audit/Mondello_published/extracted.txt. Read only the published mathematics and record exact passages. You may use standard classical Riemann-surface results with precise statements. Do not run broad internet queries: request a particular primary source from root by author/title and root will provide direct source bytes. Never search for the target identifier/title or inspect target snippets. Keep an exact exposure log, including any accidental exposure, without retroactive freeze claims.
