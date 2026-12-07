# Proof audit: signed-adjoint support maps at all odd levels

**Status:** proposed new generalization, proved here independently of the inherited numerical examples. Prepared by GPT-6 Astra Pro on 2 December 2026; the separate reasoning setting is not exposed. The claims to be checked blindly are in ADJOINT_ALL_ODD_STATEMENTS_ONLY.md. Finite experiments are corroborating evidence and do not establish the universal assertions.

## 1. Definitions and scope

Write \(A=\mathbb Z/N\mathbb Z\), where \(N\geq3\) is odd, and \(\omega=\omega(N)\). Identify \(V=\mathfrak{sl}_2(A)\) with coordinates \((x,y,z)\) through \(\bigl(\begin{smallmatrix}x&y\\z&-x\end{smallmatrix}\bigr)\). Put \(q=x^2+yz\), \(G^\pm=\{g:\det g=\pm1\}\), and \(\psi(g)=\det(g)\operatorname{Ad}(g)\). The signs in this definition are global signs. Let \(H=\psi(G^\pm)\).

Use the three matrices
\[
 R_0=\begin{pmatrix}0&1\\1&0\end{pmatrix},\qquad
 R_1=\begin{pmatrix}-1&1\\0&1\end{pmatrix},\qquad
 R_2=\begin{pmatrix}-1&0\\0&1\end{pmatrix},
\]
and \(T_i=-\operatorname{Ad}(R_i)\). The base affine flag is
\[
 v_0=(0,-1,0),\quad
 L=\{(0,u-1,u):u\in A\},\quad
 \Pi=\{z-x-y=1\}.
\]
Put \(P_0=\langle T_1,T_2\rangle\), \(P_1=\langle T_0,T_2\rangle\), and \(P_2=\langle T_0,T_1\rangle\), and let \(K_i\) be the actual stabilizers of these three supports in \(H\).

The result concerns this family. It neither classifies all regular polyhedra over finite rings nor asserts that support injectivity alone prevents every extra incidence between supports.

## 2. Kernel, order, and generators of the acting group

The map \(\psi\) is a homomorphism on \(G^\pm\). Conjugation on all two-by-two matrices has determinant one: its determinant is \((\det g)^2(\det g^{-1})^2\). Since 2 is a unit, the decomposition into scalar matrices and trace-zero matrices is a direct sum. Conjugation fixes the scalar summand, so \(\det(\operatorname{Ad}(g)|_V)=1\). Consequently \(\det\psi(g)=\det g\).

If \(\psi(g)=1\), this determinant computation first gives \(\det g=1\). Thus \(g\) commutes with every trace-zero matrix. Commuting with the two off-diagonal matrix units forces \(g=uI\), and then \(\det g=1\) gives \(u^2=1\). Conversely every such scalar is in the kernel. Over each odd prime-power factor of \(N\), the two factors \(u-1\) and \(u+1\) cannot both be divisible by the prime; hence the only roots are \(1\) and \(-1\). The Chinese remainder theorem therefore gives exactly \(2^\omega\) scalar roots.

There are
\[
 J_2(N)=N^2\prod_{p\mid N}(1-p^{-2})
\]
primitive columns in \(A^2\). Every primitive column \((a,c)^t\) can be extended to a determinant-one matrix by the Bézout identity. Its determinant-one completions are a single family \((b,d)^t+t(a,c)^t\), with \(t\in A\), and hence number \(N\). Thus
\[
 |\operatorname{SL}_2(A)|=N J_2(N),\qquad
 |H|=\frac{2N J_2(N)}{2^\omega}.
\]

Direct multiplication gives
\[
 R_0R_1=X=\begin{pmatrix}0&1\\-1&1\end{pmatrix},\qquad
 R_1R_2=Y=\begin{pmatrix}1&1\\0&1\end{pmatrix},\qquad
 XY=\begin{pmatrix}0&1\\-1&0\end{pmatrix}.
\]
Powers of \(Y\) are all upper elementary matrices. Conjugation by \(XY\) gives all lower elementary matrices. These generate \(\operatorname{SL}_2(A)\): over a local prime-power factor a primitive column has a unit entry, so elementary elimination reduces any determinant-one matrix to the identity; Chinese remainder idempotents allow an elementary operation in one factor with the identity in all others. Therefore \(T_0T_1\) and \(T_1T_2\) generate \(\operatorname{Ad}(\operatorname{SL}_2(A))\). Adding \(T_2\) supplies the determinant-minus-one coset. This proves \(\langle T_0,T_1,T_2\rangle=H\).

The matrices \(R_i\) square to the identity. Also \(R_0R_2=-R_2R_0\), so their adjoint actions commute. Thus the \(T_i\) are involutions and \(T_0T_2=T_2T_0\).

## 3. The point orbit and its stabilizer

For a column \(v=(a,c)^t\), define
\[
 M(v)=vv^t\begin{pmatrix}0&-1\\1&0\end{pmatrix}
      =\begin{pmatrix}ac&-a^2\\c^2&-ac\end{pmatrix}.
\]
The identity \(g^tJg=(\det g)J\) yields
\[
 M(gv)=\det(g)\,gM(v)g^{-1}=\psi(g)M(v).
\]
Since \(M(e_1)=v_0\) and \(\operatorname{SL}_2(A)\) acts transitively on primitive columns, the orbit of \(v_0\) consists exactly of their images \(M(v)\).

For a primitive column \(v\), the image of the rank-one endomorphism \(M(v)\) is precisely the free summand \(Av\), because the row \(v^tJ\) is unimodular. If \(M(v)=M(w)\), these images agree, so \(w=uv\) for a unit \(u\). The entries \(a^2,ac,c^2\) generate the unit ideal, since \((a,c)=A\); hence \(M(w)=u^2M(v)=M(v)\) implies \(u^2=1\). The converse is immediate. The point orbit therefore has \(J_2(N)/2^\omega\) elements.

If \(\psi(g)\) fixes \(v_0\), the first column of \(g\) is \(u e_1\), for some \(u^2=1\). Dividing \(g\) by this scalar produces a unique lift
\[
 g(t,\delta)=\begin{pmatrix}1&t\\0&\delta\end{pmatrix},
 \qquad t\in A,\quad \delta\in\{1,-1\}.
\]
Its action is
\[
 A(\delta,t)=
 \begin{pmatrix}
 \delta&0&\delta t\\
 -2t&1&-t^2\\
 0&0&1
 \end{pmatrix}.
\]
There are \(2N\) such actions. Here \(T_2=A(-1,0)\), \(T_1=A(-1,-1)\), and \(T_1T_2=A(1,1)\). The latter has order \(N\), and conjugation by \(T_2\) inverts it. Thus these actions are exactly \(P_0\), proving \(K_0=P_0\) and \(|P_0|=2N\).

## 4. Lines: extra scalar signs and idempotent vertices

Every orbit point is on \(q=0\). Restricting this equation to \(L\) gives \(u(u-1)=0\). Conversely, if \(u^2=u\), the primitive column \((1-u,u)^t\) maps to \((0,u-1,u)\). Therefore
\[
 (H\cdot v_0)\cap L=\{(0,u-1,u):u^2=u\}.
\]
There are exactly \(2^\omega\) idempotents.

The matrix
\[
 g_u=\begin{pmatrix}1-u&-u\\u&1-u\end{pmatrix}
\]
has determinant one and maps \(v_0\) to this point. It also preserves \(L\). To see this without cancellation over a ring, pass to each prime-power factor: \(u\) is either zero, when \(g_u=I\), or one, when \(g_u=\bigl(\begin{smallmatrix}0&-1\\1&0\end{smallmatrix}\bigr)\), whose adjoint action sends the line parameter \(t\) to \(1-t\). Thus \(K_1\) is transitive on the \(2^\omega\) orbit points of \(L\).

An element of \(K_0\), in the above normal form, preserves \(L\) exactly when it preserves its direction \((0,1,1)\). The image of this direction is \((\delta t,1-t^2,1)\), which lies in \(A(0,1,1)\) exactly when \(t=0\). Hence \(K_0\cap K_1=\{1,T_2\}\), and orbit-stabilizer gives
\[
 |K_1|=2^{\omega+1}.
\]
The involutions \(T_0,T_2\) are distinct, nonidentity, and commute. They preserve \(L\), so \(P_1\) is a group of order four. The line-support fibres \(K_1/P_1\) consequently have size \(2^{\omega-1}\).

The kernel of \(\operatorname{SL}_2(A)/\{I,-I\}\to\operatorname{Ad}(\operatorname{SL}_2(A))\) is the same scalar-root group after division by the two global signs. Its order is also \(2^{\omega-1}\). This accounts for the line collapse but will not account for all face collapse.

## 5. Planes: a quadratic norm-one stabilizer

The polar bilinear form of \(q\) is
\[
 B((x,y,z),(x',y',z'))=2xx'+yz'+zy'.
\]
It is perfect because 2 is a unit. Put \(w=(-1/2,1,-1)\), so \(\Pi=\{B(w,-)=1\}\). Every element of \(H\) preserves \(q\) and \(B\).

A linear automorphism preserves the affine hyperplane \(\{f=1\}\), for a surjective linear form \(f\), precisely when it preserves \(f\) itself. Indeed choose \(v\) with \(f(v)=1\); equality of the two hyperplane sets implies that the second form takes value one on \(v\) and vanishes on \(\ker f\), so the forms coincide on \(Av\oplus\ker f\). Thus an isometry preserves \(\Pi\) exactly when it fixes \(w\).

Represent \(-2w\) by
\[
 W=\begin{pmatrix}1&-2\\2&-1\end{pmatrix},\qquad W^2=-3I.
\]
For a lift \(g\) with determinant \(\delta\), fixing \(w\) is equivalent to \(gW=\delta Wg\).

Solving \(gW=Wg\) entry by entry, using invertibility of 2, gives exactly
\[
 g=rI+sW=
 \begin{pmatrix}r+s&-2s\\2s&r-s\end{pmatrix}.
\]
Its determinant is \(r^2+3s^2\). Thus the determinant-one lifts fixing \(w\) are counted by
\[
 C(N)=\#\{(r,s)\in A^2:r^2+3s^2=1\}.
\]
The matrix \(R_0\) anticommutes with \(W\) and has determinant minus one. Multiplication by \(R_0\) bijects these determinant-one centralizers with the determinant-minus-one anticommuting lifts. After quotienting by the scalar kernel,
\[
 |K_2|=\frac{2C(N)}{2^\omega}.
\]

Both \(T_0\) and \(T_1\) fix \(w\). Since \(X^3=-I\), their product has order three; neither \(X\) nor \(X^2\) is scalar over any of these rings, because it has a unit off-diagonal entry. Two distinct involutions with product of order three generate a group of order six. Therefore \(|P_2|=6\), and the plane-support fibres have size
\[
 [K_2:P_2]=\frac{C(N)}{3\cdot2^\omega}.
\]

## 6. Plane vertices, the string intersection property, and cell partitions

Substituting \(M(a,c)\) into the plane equation gives
\[
 c^2-ac+a^2=1.
\]
Such a column is automatically primitive. The invertible linear change \(r=a-c/2,\ s=c/2\) transforms this equation into \(r^2+3s^2=1\). Hence the plane contains exactly \(C(N)/2^\omega\) orbit points.

Every such column is the first column of a unique matrix \(rI+sW\) of determinant one. These centralizing matrices fix the plane, so \(K_2\) acts transitively on its orbit points.

For \(A(\delta,t)\in K_0\), the equation \(A(\delta,t)w=w\) first gives \(\delta(1+2t)=1\), and then \(t+t^2=0\). The first equation forces \(t=0\) if \(\delta=1\), and \(t=-1\) if \(\delta=-1\); both satisfy the second. Thus \(K_0\cap K_2=\{1,T_1\}\).

To compute \(K_1\cap K_2\), first work over an odd prime-power factor. There the preceding line calculation gives \(K_1=\{1,T_0,T_2,T_0T_2\}\). Exactly \(1,T_0\) preserve the plane, since \(T_2(x,y,z)=(-x,y,z)\) does not preserve \(z-x-y=1\), and \(T_0\) does. In the Chinese remainder product, every component of an element of \(K_1\cap K_2\) is therefore \(1\) or \(T_0\). But these have determinants \(1\) and \(-1\) on \(V\), respectively. Every element of \(H\) has a single global determinant sign; therefore all components must make the same choice. This proves \(K_1\cap K_2=\{1,T_0\}\).

The three pairwise intersections give the rank-three string intersection property for the subgroups generated by the \(T_i\). Together with their involutory relations this yields the regular abstract polyhedron of type \(\{3,N\}\). In particular all abstract faces have three vertices and all abstract edges have two. This use of the string-group/coset correspondence is classical; the new assertion here is the explicit arithmetic classification of its affine-support map.

The vertex map is already bijective. The vertices on the base plane are \(K_2/(K_2\cap K_0)\), and \(K_2\cap K_0=\langle T_1\rangle\subset P_2\). The intermediate quotient by \(P_2\) partitions these vertices into the three-element vertex sets of the abstract faces whose support is \(\Pi\). Likewise \(K_1\cap K_0=\langle T_2\rangle\subset P_1\) partitions the line vertices into the two-element vertex sets of the abstract edges supported on \(L\).

Since \(K_0\cap K_1=\{1,T_2\}\) and \(T_2\notin K_2\), the stabilizer of the actual affine flag is trivial. Thus its orbit has \(|H|\) flags despite the identifications among supporting cells.

## 7. Exact norm counts and the injective levels

The Chinese remainder theorem makes \(C\) multiplicative.

At \(3^k\), for each \(s\) the right side \(1-3s^2\) is one modulo three. It has exactly two square roots modulo \(3^k\), by the elementary unique lifting of roots with derivative \(2r\) a unit. Therefore \(C(3^k)=2\cdot3^k\).

For an odd prime \(p\ne3\), the equation is the norm-one equation in the quadratic algebra \(\mathbb F_p[t]/(t^2+3)\). In the split case its norm kernel has \(p-1\) elements; in the nonsplit finite-field case it has \(p+1\). These cases are distinguished by \(\left(\frac{-3}{p}\right)=1\) and \(-1\). At every solution one of \(2r,6s\) is nonzero, so each solution modulo \(p^j\) has exactly \(p\) lifts modulo \(p^{j+1}\). Consequently
\[
 C(p^k)=p^{k-1}\left(p-\left(\frac{-3}{p}\right)\right)\quad(p\ne3).
\]

The line fibres have size one if and only if \(\omega=1\), equivalently \(N\) is a prime power.

For every odd prime power, \(C(p^k)/2\geq3\), with equality exactly for \(p^k=3,5,7\). The plane fibre is
\[
 \frac{1}{3}\prod_{p^k\parallel N}\frac{C(p^k)}2.
\]
If \(N\) has at least two prime divisors, this is at least three. If \(N\) is a prime power, it is one exactly at \(3,5,7\). This establishes the claimed exact classification.

Finally the support counts follow by dividing \(|H|\) by the actual stabilizer orders:
\[
 \#(H\cdot L)=\frac{N J_2(N)}{2^{2\omega}},\qquad
 \#(H\cdot\Pi)=\frac{N J_2(N)}{C(N)}.
\]

## 8. Verification and limits

The accompanying standard-library Python program constructs each \(T_i\) by two-by-two conjugation, then enumerates the generated three-dimensional matrix group. It computes the affine support stabilizers by testing one point and free direction bases, independently of the predicted orders. It checks all pairwise stabilizer intersections and directly constructs the vertex-set partitions of support fibres. It also counts norm solutions independently.

The sampled levels are all odd \(N\) from 3 to 35, together with the three-prime level \(N=105\). Controls include the tetrahedron at \(N=3\); false universal plane injectivity rejected at \(N=9\); false universal line injectivity rejected at \(N=15\); false prime-level plane injectivity rejected at \(N=11\); and the false explanation that every loss comes from scalar roots rejected at \(N=9\). A separate direct enumeration of determinant-one matrices detects the printed general Farey-covering degree error discussed in PREPARATION_HANDOFF.md.

These are finite checks of a universal proof, not a proof by extrapolation. They establish no untested assertion about even moduli, other coefficient rings, or arbitrary realizations. No RH or GRH input occurs.
