# Statement-only packet: finite cartographic reconstruction and maps

Prepared by GPT-6 Astra (OpenAI), ChatGPT Pro mode, reasoning effort not separately exposed by the runtime, 2 December 2026. A separate worker must read only this packet until its reconstruction has been written and hashed. The packet states definitions and claims, with no candidate proof. The recognition and algorithm claims were in an earlier prepared manuscript and are not assumed checked in this run. Classical sphere/manifold results may be consulted independently and must be identified by exact scope.

## Definitions and recognition claims

The following mathematical TeX defines the category on objects and the explicit finite tests. Labels are merely local names. The claims A and B here require independent reconstruction.

All manifolds are topological, without boundary, unless a boundary is explicitly specified. All cell collections below are finite. A finite map means a continuous map with finite point fibres, not a finite-sheeted covering on the whole space.

\begin{definition}[Admissible ball filtration]\label{def-flags-filtration}
An \emph{admissible filtration} of a compact Hausdorff space is a finite filtration
\[
 \varnothing=X_{-1}\subset X_0\subset\cdots\subset X_m=X
\]
obtained by the following attachments. The space $X_0$ is finite discrete. At level $i\geq1$ there are finitely many characteristic maps
\[
                    \alpha_e:D_e^i\longrightarrow X_i,
\]
where each $D_e^i$ is a closed topological $i$-ball, the restriction to its interior is a homeomorphism onto an open $i$-cell, the interiors are disjoint, and the entire boundary maps into $X_{i-1}$. These maps are finite, and $X_i$ has the quotient topology of the attachments. On the disjoint union of the boundary spheres, the inverse images of $X_j$ give an admissible filtration, defined recursively in lower dimension. Over every open lower cell, the boundary map is a covering map, allowing an empty inverse image for a nonincident cell. A \emph{filtered $n$-manifold} is such a space $X_n$ whose underlying space is a compact $n$-manifold.
\end{definition}

The ball $D_e^i$ is the \emph{normalized closure} of the cell. Its boundary may identify different points in the target. For example, the two endpoints of a normalized interval may map to the same vertex. Thus Definition~\ref{def-flags-filtration} allows multiple incidences and does not require embedded closed cells. It imposes neither a piecewise-linear manifold condition nor local flatness of the strata.

Flags remember these incidences. The flags of an $i$-cell are the flags of its normalized boundary, with the incidence to that cell appended. At level one these are its two normalized endpoints. Changing an entry of a full flag gives an involution $\sigma_i$; the top involution interchanges the two top incidences of a codimension-one flag. The ball and covering conditions make the lower changes compatible, and the manifold condition gives exactly two top incidences. We justify these facts during the reconstruction argument in Section~\ref{sec-flags-necessity}.

For $n\geq1$ put
\begin{equation}\label{eq-flags-group}
 G_n=\left\langle\sigma_0,\ldots,\sigma_n\ \middle|\
 \sigma_i^2=1,\quad \sigma_i\sigma_j=\sigma_j\sigma_i\quad(|i-j|\geq2)
 \right\rangle.
\end{equation}
A \emph{finite cartographic set} is a finite $G_n$-set $F$. We require each individual $\sigma_i$ to have no fixed point. This is the generator-wise freeness on scan~39; it does not mean a free action of the whole infinite group. The flag set of a connected filtered manifold is transitive under these changes.

\subsection{Constructions from the permutations}

Here are the finite objects used in the criterion. They contain no unknown attaching maps.

\begin{definition}[Chambers and lower quotients]\label{def-flags-chambers}
For a finite set $Q$ with involutions $r_0,\ldots,r_d$, define
\begin{equation}\label{eq-flags-chamber}
 K_d(Q)=(Q\times\Delta^d)/\sim,\qquad
 (q,t)\sim(r_kq,t)\quad\hbox{if }t_k=0,
\end{equation}
where $\Delta^d=\{(t_0,\ldots,t_d):t_k\geq0,\ \sum t_k=1\}$ and its $k$th vertex has color $k$. A point retains all its simplex coordinates during an identification.

For a finite cartographic set $F$, let
\begin{equation}\label{eq-flags-cascade}
 F_i=F/\langle\sigma_{i+1},\ldots,\sigma_n\rangle\quad(0\leq i\leq n),
 \qquad F_n=F.
\end{equation}
The slash denotes the set of orbits. The lower operators $\sigma_0,\ldots,\sigma_{i-1}$ descend to $F_i$, because they commute with every omitted operator. For each orbit $O\subset F_i$ under those lower operators, put
\begin{equation}\label{eq-flags-boundary}
                         B(i,O)=K_{i-1}(O)\qquad(i\geq1).
\end{equation}
For $0\leq j<i$ there is a natural map
\begin{equation}\label{eq-flags-q}
 q_{i,O,j}:O/\langle\sigma_{j+1},\ldots,\sigma_{i-1}\rangle
                 \longrightarrow F_j.
\end{equation}
It commutes with $\sigma_0,\ldots,\sigma_{j-1}$. An empty list of operators generates the trivial group.
\end{definition}

The top operator on $F_i$ has deliberately not been asserted to descend. It need not commute with $\sigma_{i+1}$. Exactly the operators stated in Definition~\ref{def-flags-chambers} are used.

The chamber space is a finite regular simplicial cell complex, possibly with distinct faces having the same vertices. Its ordinary barycentric subdivision uses chains of \emph{actual face identities}. Replacing it first by a list of vertex sets would discard incidence data. Lemma~\ref{lem-flags-coordinate} verifies the asserted subdivision.

\begin{definition}[The topological link test]\label{def-flags-linktest}
For a finite pure $d$-dimensional ordinary simplicial complex $L$, let $\mathcal M_d(L)$ mean that every nonempty simplex $\tau$ has a link with integral reduced homology
\[
       \widetilde H_*(\lk_L\tau;\Z)
       \cong\widetilde H_*(S^{d-\dim\tau-1};\Z),
\]
and, if $d\geq3$, every vertex link is simply connected. The empty $(-1)$-sphere convention is used. For $d=0$ the condition means a finite discrete space.
\end{definition}

The integral condition includes torsion; rational homology is not enough. The test concerns nonempty simplices, so it does not require the whole manifold to be a homology sphere.

\begin{maintheorem}[Exact recognition]\label{thm-flags-recognition}
Let $n\geq1$, and let $F$ be a nonempty finite cartographic set as in \eqref{eq-flags-group}, with every $\sigma_i$ fixed-point-free. It is the flag set of a filtered $n$-manifold in Definition~\ref{def-flags-filtration} if and only if all three conditions hold:
\begin{enumerate}
\item[\textup{(S)}] For every $1\leq i\leq n$ and lower orbit $O\subset F_i$, the space $B(i,O)$ is homeomorphic to $S^{i-1}$.
\item[\textup{(R)}] Every map $q_{i,O,j}$ restricts on each orbit of $\sigma_0,\ldots,\sigma_{j-1}$ to a bijection onto its image orbit in $F_j$.
\item[\textup{(M)}] The ordinary barycentric subdivision of $K_n(F)$ satisfies $\mathcal M_n$.
\end{enumerate}
The realization is obtained explicitly from $X_0=F_0$ by attaching one cone on each $B(i,O)$ at level $i$, using the quotient maps and unchanged simplex coordinates. Its underlying space is $K_n(F)$, and its lower flag sets are exactly $F_i$ with their lower operators. A realization is connected if and only if the $G_n$-action on $F$ is transitive.
\end{maintheorem}

Condition (S) says that every proposed normalized cell has a spherical boundary. Condition (R) says that each lower boundary cell is one copy of a target normalized cell, retaining all its flags. Condition (M) tests the resulting ambient space. These are different requirements. The theorem answers the essential-image question rather than imposing a new combinatorial-manifold category on the archive.

\begin{maintheorem}[Decision and undecidability]\label{thm-flags-algorithms}
For each fixed $n$ with $1\leq n\leq4$, an algorithm decides whether a finite cartographic set belongs to the essential image in Theorem~\ref{thm-flags-recognition}. For each fixed $n\geq6$, no such algorithm exists. The positive assertion uses three-sphere recognition; the negative assertion uses Novikov's effective sphere/nontrivial-fundamental-group family in dimension $n-1$. No decidability assertion is made in dimension five.
\end{maintheorem}

If the empty manifold is admitted, the empty flag set adds a vacuous positive case. Dimension zero is treated as finite discrete spaces and finite sets, without an extra geometric flag-changing involution. These conventions do not affect either positive-dimensional theorem.



## Maps, isotopy, and proposed additional main claims

An admissible map f:X→Y between fixed-dimensional admissibly filtered spaces is continuous with finite point fibres, satisfies f⁻¹(Yᵢ)=Xᵢ for each i, and on each stratum Xᵢ∖Xᵢ₋₁→Yᵢ∖Yᵢ₋₁ is a covering map (empty sheets over a component are allowed). An isotopy of such maps is a jointly continuous family fₜ, 0≤t≤1, each satisfying those same conditions. For filtered n-manifolds define a restricted admissible map to be such a map which is also a local homeomorphism at every point of X∖Xₙ₋₂. For n=1 this means a local homeomorphism everywhere. Isotopies in the restricted category must remain restricted maps at every time.

Claim C (corrected cartographic equivalence). The isotopy category of compact filtered n-manifolds with restricted admissible maps is equivalent, by the incidence-flag construction, to the following finite combinatorial category: objects are the finite cartographic sets satisfying (S), (R), (M) above; morphisms φ:F→F′ are Gₙ-equivariant maps which restrict to a bijection from each orbit of ⟨σ₀,…,σₙ₋₁⟩ onto its image orbit. The coordinate chamber/multicone construction is a quasi-inverse. The top-orbit bijectivity condition implies bijectivity on every lower normalized-cell orbit in the cascades Fᵢ→F′ᵢ. In particular these finite morphism conditions are sufficient, as well as necessary, for a unique isotopy class of restricted admissible maps. Arbitrary choices of ball parametrizations yield isomorphic filtered realizations.

Claim D (the two morphism obstructions). For the unqualified admissible maps above the flag construction need not commute with the top involution, even when n=1, both objects are circles, and the map is surjective on every stratum. A concrete instance is the six-edge circle mapped edgewise homeomorphically to the three-edge circle with successive vertex images 0,1,2,0,2,1,0. Thus the functor to Gₙ-sets asserted using those source morphisms is not defined on all morphisms. Moreover, even after imposing top equivariance, a Gₙ-equivariant map between valid objects need not be geometrically induced. For p≥3 let Xₚ be two p-gons glued along their boundaries and let Fₚ={(i,ε,f):i∈Z/p,ε,f∈{0,1}}, with σ₀ toggling ε, σ₁(i,0,f)=(i−1,1,f), σ₁(i,1,f)=(i+1,0,f), and σ₂ toggling f. If q≥3 divides p with p>q, reduction of i modulo q is G₂-equivariant but is induced by no admissible map Xₚ→X_q. Both Xₚ and X_q are admissibly filtered spheres.

Optional strengthening E (all admissible maps via cascades). For any finite admissibly filtered spaces X,Y of filtration length n, write Eᵢ(X) for flags ending in an i-cell, a Gᵢ₋₁-set whose orbits are the normalized i-cells, and E₀(X)=X₀. A map of cascades is a compatible family ψᵢ:Eᵢ(X)→Eᵢ(Y), each equivariant for all its internal operators. Such a family is induced by an admissible map, uniquely up to isotopy through admissible maps, if and only if ψᵢ is bijective on every Gᵢ₋₁-orbit onto its image orbit for each i≥1. More strongly, two maps with the same cascade map differ by precomposition with a filtration-preserving self-homeomorphism inducing the identity on every incidence flag; that self-homeomorphism is isotopic to the identity through such self-homeomorphisms. No assertion of an adjunction to all cascades or all cartographic sets is made.

All of these categories use the finite normalized-ball definition above, not an unqualified CW category or an unspecified convention for generalized-map morphisms. The term isotopy is exactly the jointly continuous family specified here. An independent proof should attack both the constancy of incidence flags under such families and the existence and uniqueness of normalized lifts; no proof is supplied in this packet.
