# Blind re-proof target: regular figures over rings

Prepared 2 December 2026 by GPT-6 Astra Pro; separate reasoning setting not exposed. The excerpts below contain definitions and candidate conclusions only, deliberately no arguments. Candidate numbering is inherited and will change. Please derive or refute them from these definitions; do not open source papers or source programs before reporting.

## Polyhedra: four candidate main results

We state the geometric conditions explicitly. Every ring in this paper is commutative with identity, and a nonzero ring has $1\ne0$. A selected point of $\A_R^d$ is an $R$-section. A selected line or plane is a closed relative affine subspace obtained from a coordinate line or plane by an invertible affine transformation. Containment is containment of these subspaces over $R$.

\begin{definition}\label{def-poly-weak}
A \emph{weak regular affine configuration} consists of finite selected sets $V,E,F$ of points, lines and planes in $\A_R^d$ with the following properties.
\begin{enumerate}
\item The points affinely span $\A_R^d$. Each selected line contains exactly two selected points and belongs to exactly two selected planes. For each incident selected point and plane, precisely two selected lines lie between them. Every incident partial flag extends to a full flag $v\subset e\subset f$.
\item The graph of full flags, joined when one member changes, is connected. The affine automorphisms preserving the selected sets act transitively on its full flags.
\item Distinct selected members remain distinct, and all the preceding incidences and properties persist after every further nonzero base change.
\end{enumerate}
An automorphism must induce one global permutation of each finite selected set. We denote this group by $G$.
\end{definition}

The last convention matters over a disconnected base. Preserving only the union of the members as a subscheme allows different permutations on different connected components. Definition~\ref{def-poly-weak} concerns the specified global members. Its finite group-order assertions are therefore not assertions that a constant finite group scheme has only that many points over every disconnected ring.

Thinness makes each rank change unique. A combinatorial automorphism fixing a full flag fixes every adjacent flag and hence every object. Thus the action in Definition~\ref{def-poly-weak} is free as well as transitive. Fix a base flag $\phi$ and let $s_i$ carry it to its rank-$i$ neighbour, for $i=0,1,2$. For a set $H$ of ranks put
\begin{equation}\label{eq-poly-parabolic}
 P_H=\langle s_i:i\notin H\rangle,
 \qquad K_H=\Stab_G(\phi|_H).
\end{equation}
The map $G/P_H\to G/K_H$ sends formal partial flags onto geometric ones. Grothendieck asks whether it is bijective. The margin on scan 118 explicitly considers adding this requirement to global connectivity; scan 119 says that a negative answer would require a stronger definition. We treat it as a question, not as a theorem asserted without qualification.

\begin{mainthm}\label{thm-poly-five}
Over $\F_5$ define
\begin{equation}\label{eq-poly-five-generators}
\begin{split}
s_0(x,y,z)&=(1-x+y+z,y,z),\\
s_1(x,y,z)&=(y,x,z),\qquad s_2(x,y,z)=(x,z,y).
\end{split}
\end{equation}
Take the orbits of the origin, the $x$-axis and the plane $z=0$ under their generated group. Over every nonzero $\F_5$-algebra these give a weak regular affine configuration with
\[
 |V|=25,\qquad |E|=75,\qquad |F|=25,\qquad |G|=300.
\]
The group is regular on its 300 full flags. At the origin,
\[
 |K_{\{0\}}|=12,\qquad |P_{\{0\}}|=6,
\]
so the formal-to-geometric vertex map has two-element fibres. Every vertex residue, viewed as the bipartite incidence graph of its lines and planes, is the disjoint union of two six-cycles.
\end{mainthm}

This example uses rank-one affine involutions in dimension three. The literal text on scan 116 also contains the condition that the ambient dimension be greater than three. The next example meets that condition; it uses affine permutations of a coordinate simplex and does not assert that its involutions are rank-one reflections.

\begin{mainthm}\label{thm-poly-seventyeight}
There is a single finite incidence structure with 78 vertices, 546 edges and 364 triangular faces which has the following realization over every nonzero ring $R$. Its vertices are the coordinate sections of
\[
 X_R=\{(t_v)\in R^{78}:\textstyle\sum_vt_v=1\}\simeq\A_R^{77};
\]
its selected lines and planes are the affine spans of its edge pairs and face triples. This is a weak regular affine configuration. Its full affine automorphism group has order $2184$ and is regular on its $2184$ full flags. The vertex stabilizer has order $28$, whereas its complementary rank-change subgroup has order $14$. The formal-to-geometric vertex map has two-element fibres. Each ordinary vertex link is two seven-cycles, and its bipartite line--plane residue is two fourteen-cycles.
\end{mainthm}

The incidence structure in Theorem~\ref{thm-poly-seventyeight} is constructed explicitly in Section~\ref{sec-poly-fold} from four displayed matrices over $\F_{13}$. The theorem disproves the sufficiency of the weak geometric conditions even with the literal dimension restriction. Neither theorem classifies all stronger reflection-realization conditions.

There is also a positive integral result. Set
\[
 \OO=\Z[t]/(t^2+t-1),\qquad t'=-1-t.
\]
For parameters $a,b$ in a coefficient ring $A$ let
\begin{equation}\label{eq-poly-universal}
\begin{split}
 s_0(x,y,z)&=(1-x+ay+az,y,z),\\
 s_1(x,y,z)&=(y-(1+b)z,x+(1+b)z,z),\\
 s_2(x,y,z)&=(x,z,y).
\end{split}
\end{equation}
Let $G_A$ be the generated affine matrix group, and select its orbits of the origin, the $x$-axis and $z=0$.

\begin{table}[htbp]
\centering\small
\begin{tabular}{llrrrrr}
\toprule
Configuration & $A;(a,b)$ & $|V|$&$|E|$&$|F|$&$|G_A|$&$L$\\
\midrule
Tetrahedron & $\Z;(-1,-1)$ &4&6&4&24&6\\
Cube & $\Z;(0,-1)$ &8&12&6&48&9\\
Octahedron & $\Z;(-1,0)$ &6&12&8&48&9\\
Icosahedron & $\OO;(-1,t)$ &12&30&20&120&15\\
Dodecahedron & $\OO;(t,-1)$ &20&30&12&120&15\\
Great icosahedron & $\OO;(-1,t')$ &12&30&20&120&15\\
Great stellated dodecahedron & $\OO;(t',-1)$ &20&30&12&120&15\\
Small stellated dodecahedron & $\OO;(t,t')$ &12&30&12&120&9\\
Great dodecahedron & $\OO;(t',t)$ &12&30&12&120&9\\
\bottomrule
\end{tabular}
\caption{Parameters and finite counts. The number of full flags is $|G_A|$. The last column is the largest shortest-word length in the three generators.}\label{tab-poly-models}
\end{table}

\begin{mainthm}\label{thm-poly-integral}
For each row of Table~\ref{tab-poly-models} and every nonzero $A$-algebra $R$, the selected configuration defined by \eqref{eq-poly-universal} is a weak regular affine configuration with exactly the displayed counts. Every face and vertex residue is connected. The map $G_A\to\Aut_R(V,E,F)$ is an isomorphism under the global-permutation convention of Definition~\ref{def-poly-weak}. All selected incidences and nonincidences persist under every further nonzero base change.

No prime is inverted. In particular the six golden-ring models exist over
\[
 \OO/2\simeq\F_4,\qquad \OO/3\simeq\F_9,\qquad
 \OO/5\simeq\F_5[\epsilon]/(\epsilon^2),\quad t=2+\epsilon.
\]
The statement includes this nonreduced characteristic-five ring.
\end{mainthm}

Different rows can become identical after a specialization, since $t$ and $t'$ can coincide. The theorem preserves the members and incidences within each row; it does not claim that the nine specialized configurations remain mutually different.

There is a second arithmetic distinction: an action can recover each geometric flag while losing individual cells when they are replaced by their supporting affine subspaces. We make this explicit using the adjoint action on trace-zero matrices. For $N=9$ or $15$, put $A_N=\Z/N\Z$ and identify
\[
 (x,y,z)\longleftrightarrow\begin{pmatrix}x&y\\z&-x\end{pmatrix},
 \qquad q(x,y,z)=x^2+yz.
\]
Let $\Ad(g)(B)=gBg^{-1}$, and define
\begin{equation}\label{eq-poly-adjoint-generators}
 R_0=\begin{pmatrix}0&1\\1&0\end{pmatrix},\quad
 R_1=\begin{pmatrix}-1&1\\0&1\end{pmatrix},\quad
 R_2=\begin{pmatrix}-1&0\\0&1\end{pmatrix},\qquad T_i=-\Ad(R_i).
\end{equation}
Set
\[
 H_N=\{\det(g)\Ad(g):g\in\GL_2(A_N),\ \det(g)\in\{1,-1\}\}.
\]
Here $1,-1$ are the two global signs, even when $A_N$ is a product of rings. Take
\[
 v_0=(0,-1,0),\quad v_1=(0,0,1),\quad v_2=(1,-1,1),
\]
and let $L$ and $\Pi$ be their affine spans of dimensions one and two:
\[
 L=\{(0,u-1,u):u\in A_N\},\qquad \Pi=\{(x,y,z):z-x-y=1\}.
\]
Write $P_0=\langle T_1,T_2\rangle$, $P_1=\langle T_0,T_2\rangle$ and $P_2=\langle T_0,T_1\rangle$. The abstract vertices, edges and faces are the coset sets $H_N/P_0,H_N/P_1,H_N/P_2$.

\begin{mainthm}\label{thm-poly-adjoint-supports}
The elements $T_i$ generate $H_N$, and the action on the orbit of the genuine affine flag $(v_0,L,\Pi)$ is free. The maps
\[
 hP_0\mapsto hv_0,\qquad hP_1\mapsto hL,\qquad hP_2\mapsto h\Pi
\]
are well defined. The first is bijective onto the point orbit. The exact counts are
\[
\begin{array}{c|r|rrr|rr}
 N&|H_N|&\text{vertices}&\text{edges}&\text{faces}&\text{lines}&\text{planes}\\\hline
 9&648&36&162&108&162&36\\
 15&1440&48&360&240&180&80.
\end{array}
\]
Every face-support fibre has size three. The edge-support fibres have size one at level nine and size two at level fifteen. At level fifteen, $L$ contains four point-orbit elements, corresponding to $u=0,1,6,10$, whereas its abstract edge has the two endpoints $u=0,1$.

At level nine the homomorphism $\operatorname{SL}_2(A_9)/\{I,-I\}\to\Ad(\operatorname{SL}_2(A_9))$ is injective. Thus the loss of face supports persists even when this adjoint kernel is trivial.
\end{mainthm}

Theorem~\ref{thm-poly-adjoint-supports} concerns the specified coset cells and their affine supports. Its level-fifteen example fails the two-selected-endpoint condition of Definition~\ref{def-poly-weak}; it is not a stronger instance of Theorems~\ref{thm-poly-five} and~\ref{thm-poly-seventyeight}. The point is that faithfulness on an orbit of geometric flags and injectivity on individual cell supports are different requirements.



The 78-vertex structure may be specified without proof as follows. In PSL_2(F_13) put x=((0,1),(12,0)), y=((1,2),(5,11)), z=(xy)^(-1), a=((1,10),(5,12)). Its original vertices are left cosets g<z>, edges are {g<z>,gx<z>}, and triangles {g<z>,gy<z>,gy^2<z>}. Identify g<z> with ga<z>; project edges and triangles as vertex subsets. All projective matrices are modulo scalar. This paragraph is part of the definitions only.

## Faithful polygons: two candidate main results

All rings are commutative with identity. For $\alpha$ in a ring $A$, let
\begin{equation}\label{eq-period-rotation}
 u_\alpha(x,y)=(1-y+\alpha x,x)
\end{equation}
be an affine automorphism of $\A_A^2$. Its linear part has determinant one. The ordered frame is
\[
 s_0=(0,0),\qquad s_1=(1,0),\qquad s_{-1}=(0,1),
\]
and $u_\alpha(s_{-1})=s_0$, $u_\alpha(s_0)=s_1$. Thus the parameter is read in fixed coordinates; there is no quotient by changes of frame.

\begin{definition}\label{def-period-functor}
For an integer $n\geq3$, let $\PP_n(A)$ be the set of $\alpha\in A$ such that
\begin{enumerate}
\item $u_\alpha^n=\id$ as an affine transformation over $A$;
\item for every homomorphism $A\to k$ to an algebraically closed field, the induced affine transformation has exact order $n$.
\end{enumerate}
We call these the \emph{faithful parameters of order $n$} in the pinned proper family~\eqref{eq-period-rotation}. Ring homomorphisms act by base change. For the zero ring the second condition is vacuous and the set has one element.
\end{definition}

Here ``proper'' names the one-parameter family~\eqref{eq-period-rotation}; the definition does not classify the other determinant branch of the source's polygon problem. The word ``faithful'' will always include both conditions of Definition~\ref{def-period-functor}.

We use the following integral polynomials. Put $S_{-1}=0$, $S_0=1$, and
\begin{equation}\label{eq-period-recurrence}
 S_{m+1}(U)=U S_m(U)-S_{m-1}(U)\qquad(m\geq0).
\end{equation}
For $m\geq1$ set $F_{2m}=S_{m-1}$, and for $m\geq0$ set
$F_{2m+1}=S_m+S_{m-1}$. In particular
\[
 F_1=F_2=1,\quad F_3=U+1,\quad F_4=U,\quad
 F_5=U^2+U-1,\quad F_6=U^2-1.
\]
Let $\Phi_n(T)$ be the $n$th cyclotomic polynomial. For $n\geq3$, its monic integral trace polynomial $\Psi_n$ is characterized by
\begin{equation}\label{eq-period-trace}
 \Phi_n(T)=T^{\varphi(n)/2}\Psi_n(T+T^{-1}),
\end{equation}
where $\varphi(n)$ is Euler's totient function. Lemma~\ref{lem-period-trace} recalls why this is an identity over $\Z$.

\begin{mainthm}\label{thm-period-rings}
For every $n\geq3$, the functor $\PP_n$ is represented by
\begin{equation}\label{eq-period-open}
 D(g_n)\ \subset\ \Spec\bigl(\Z[U]/(F_n)\bigr),
 \qquad g_n=\prod_{\substack{d\mid n\\d<n}}F_d(U).
\end{equation}
Here $D(g_n)$ is the open subset where $g_n$ is invertible, with its induced scheme structure. It is affine, and its coordinate ring, with the universal parameter given by the image of $U$, is
\begin{equation}\label{eq-period-rings}
 B_n=
 \begin{cases}
 \Z[U]/(\Psi_p),&n=p\text{ an odd prime},\\[2pt]
 \Z[1/2,U]/(\Psi_{2p}),&n=2p,\ p\text{ an odd prime},\\[2pt]
 \Z,&n=4,\quad U=0,\\[2pt]
 \Z[1/n,U]/(\Psi_n),&\text{all other }n\geq3.
 \end{cases}
\end{equation}
These identifications are natural for all commutative rings, including nonreduced rings.
\end{mainthm}

Theorem~\ref{thm-period-rings} proves Grothendieck's displayed integral formulas for the explicitly defined pinned functor. It says more than which parameters exist over fields: the same ring controls families over rings with nilpotents. The exceptions to inverting $n$ are exactly the bad-characteristic fibres described next.

\begin{mainthm}\label{thm-period-wild}
For every odd prime $p$, the characteristic-$p$ fibres of the two exceptional rings are
\begin{align}
 B_p\otimes_\Z\F_p&\simeq
 \F_p[U]/\bigl((U-2)^{(p-1)/2}\bigr),\label{eq-period-prime-fibre}\\
 B_{2p}\otimes_\Z\F_p&\simeq
 \F_p[U]/\bigl((U+2)^{(p-1)/2}\bigr).\label{eq-period-twice-fibre}
\end{align}
They have their displayed nonreduced structure when $p\geq5$. For $n=4$, the characteristic-two fibre is $\Spec\F_2$, and its affine rotation has exact order four. These are all nonempty fibres of $\PP_n$ at primes dividing $n$; every other such fibre is empty.
\end{mainthm}

The order summary on scan 120 gives order $p$ when the part of $n$ prime to $p$ is one. It needs the characteristic-two exception: the square already singled out on scan 117 has order four. Theorem~\ref{thm-period-wild} includes that exception, which is also recognized in~\cite[p.~212]{Hua2026}.


