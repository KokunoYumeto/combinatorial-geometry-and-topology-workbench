# Signed-adjoint support maps at every odd level: statements for blind reproof

Prepared 2 December 2026 by GPT-6 Astra Pro. The separate reasoning setting is not exposed. This file deliberately contains definitions and assertions only, with no proofs, experimental output, or literature assessment.

## Definitions

Let (N\geq 3) be odd, let (A=\mathbb Z/N\mathbb Z), let (\omega(N)) be the number of distinct prime divisors of (N), and put

\[
J_2(N)=N^2\prod_{p\mid N}(1-p^{-2}),\qquad
C(N)=\#\{(r,s)\in A^2:r^2+3s^2=1\}.
\]

Identify (V=\mathfrak {sl}_2(A)) with (A^3) by

\[
(x,y,z)\longleftrightarrow
\begin{pmatrix}x&y\\z&-x\end{pmatrix},\qquad q(x,y,z)=x^2+yz.
\]

For (g\in\mathrm {GL}_2(A)), let (\operatorname {Ad}(g)(X)=gXg^{-1}). Define

\[
G_N^{\pm}=\{g\in\mathrm {GL}_2(A):\det(g)\in\{1,-1\}\},
\quad
\psi(g)=\det(g)\operatorname {Ad}(g),\quad H_N=\psi(G_N^{\pm}).
\]

Here (\{1,-1\}) means the two global elements of (A), not all independent choices of local signs in the Chinese remainder decomposition. Put

\[
R_0=\begin{pmatrix}0&1\\1&0\end{pmatrix},\quad
R_1=\begin{pmatrix}-1&1\\0&1\end{pmatrix},\quad
R_2=\begin{pmatrix}-1&0\\0&1\end{pmatrix},\qquad T_i=\psi(R_i)=-\operatorname {Ad}(R_i).
\]

The base point, line, and plane are

\[
v_0=(0,-1,0),\quad
L=\{(0,u-1,u):u\in A\},\quad
\Pi=\{(x,y,z)\in V:z-x-y=1\}.
\]

The plane is free of rank two with affine basis (v_0,(0,0,1),(1,-1,1)). Let

\[
P_0=\langle T_1,T_2\rangle,\quad
P_1=\langle T_0,T_2\rangle,\quad
P_2=\langle T_0,T_1\rangle.
\]

Write (K_0,K_1,K_2\leq H_N) for the setwise stabilizers of (v_0,L,\Pi), respectively. The three support maps are

\[
H_N/P_0\longrightarrow H_N\cdot v_0,\qquad
H_N/P_1\longrightarrow H_N\cdot L,\qquad
H_N/P_2\longrightarrow H_N\cdot\Pi,
\]

where (hP_i) is sent to the corresponding translate. An abstract edge or face below means an element of the corresponding coset set; no claim that these coset sets already equal all affine incidences is built into the terminology.

## Theorem A: group and stabilizer classification

For every odd (N\geq3):

1. The three (T_i) generate (H_N). They are involutions and (T_0T_2=T_2T_0).
2. The kernel of (\psi:G_N^{\pm}\to H_N) is
   \(\{uI:u\in A^\times,\ u^2=1\}\), of order (2^{\omega(N)}). Consequently
   \[
   |H_N|=\frac{2N J_2(N)}{2^{\omega(N)}}.
   \]
3. \(|P_0|=2N,\ |P_1|=4,\ |P_2|=6\), and (P_i\subseteq K_i).
4. The stabilizers have orders
   \[
   K_0=P_0,\qquad |K_1|=2^{\omega(N)+1},\qquad
   |K_2|=\frac{2C(N)}{2^{\omega(N)}}.
   \]
5. The common stabilizer (K_0\cap K_1\cap K_2) is trivial.
6. More precisely, (K_0\cap K_1=\langle T_2\rangle), (K_0\cap K_2=\langle T_1\rangle), and (K_1\cap K_2=\langle T_0\rangle). In particular the distinguished involutions satisfy the rank-three string intersection property. Their regular abstract polyhedron has triangular faces and vertex valency (N).

## Theorem B: point orbit and support fibres

For every odd (N\geq3):

1. The point orbit consists of
   \[
   (ac,-a^2,c^2),\qquad (a,c)\in A^2\text{ primitive},
   \]
   where primitive means (Aa+Ac=A). Two primitive columns give the same point precisely when one is (u) times the other for (u^2=1). Thus the orbit has (J_2(N)/2^{\omega(N)}) points.
2. The points of this orbit on (L) are exactly
   \[
   \{(0,u-1,u):u^2=u\},
   \]
   and their number is (2^{\omega(N)}).
3. The point support map is bijective. Every fibre of the line support map has size (2^{\omega(N)-1}). Every fibre of the plane support map has size
   \[
   \frac{C(N)}{3\cdot2^{\omega(N)}}.
   \]
4. The numbers of distinct line and plane supports are, respectively,
   \[
   \frac{N J_2(N)}{2^{2\omega(N)}},\qquad
   \frac{N J_2(N)}{C(N)}.
   \]
5. The natural scalar kernel of
   \[
   \mathrm {SL}_2(A)/\{I,-I\}\longrightarrow\operatorname {Ad}(\mathrm {SL}_2(A))
   \]
   has order (2^{\omega(N)-1}).
6. The points of the orbit on (\Pi) are the images of precisely the columns satisfying (a^2-ac+c^2=1). Their number is (C(N)/2^{\omega(N)}), and (K_2) acts transitively on them. The abstract faces with support (\Pi) partition these vertices into sets of three. Likewise the abstract edges with support (L) partition its orbit vertices into sets of two.

## Theorem C: explicit arithmetic and injectivity classification

The function (C) is multiplicative on relatively prime odd positive integers, and for odd prime powers it is

\[
C(3^k)=2\cdot3^k,
\qquad
C(p^k)=p^{k-1}\left(p-\left(\frac{-3}{p}\right)\right)\quad(p\ne3),
\]

where the parenthesized expression is the Legendre symbol.

The line support map is injective exactly when (N) is a prime power. The plane support map is injective exactly when (N\in\{3,5,7\}). Consequently both support maps are injective exactly at these three levels.

In particular, at (N=9) the scalar kernel in Theorem B.5 is trivial, the line support map is bijective, and the plane support fibres have size three. At (N=15), the line fibres have size two and the plane fibres have size three. At the prime level (N=11), the plane fibres have size two.

## Scope

These are assertions about the explicitly defined linear action on (\mathfrak {sl}_2(\mathbb Z/N\mathbb Z)), affine supports, and coset maps. They do not assert that every additional incidence between distinct supports is excluded at the injective levels, and they do not assert a classification of all regular polyhedra over finite fields or rings. No RH or GRH assumption is made.
