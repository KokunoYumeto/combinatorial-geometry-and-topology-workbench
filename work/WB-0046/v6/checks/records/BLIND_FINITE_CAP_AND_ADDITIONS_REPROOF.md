# Independent reconstruction: finite cap jets and the two additions

## 0. Scope, provenance, and exposure status

This record proves the three assertions in `STATEMENT_ONLY_FINITE_CAP_AND_ADDITIONS.md`. The input packet has SHA-256 `7451f2ab121f2ea9cc44576c0221ac57f7b9c5179bc031bdd55a8c6ad1234dec`. The checker is a fresh GPT-6 Astra Pro agent in ChatGPT Work. The exact effort selector is not exposed. The first file read was that packet, in its entirety.

**Exposure qualification.** This is a completed independent derivation with recorded pre-freeze incidental target exposure. It is not a pristine statement-only certificate. No target source, target proof, earlier target source, prior target review, or target audit record was opened. However, (i) a too-broad locator search in the two expressly permitted background files displayed some background passages referring to the target, and (ii) an independent Mondello search returned unsolicited target v1/v2 and landing-page snippets. The search-query snippets include a summary mentioning a divisor obstruction and a description of the old full-cap proof's scope. Both derivation messages giving the sixth-differential argument, and the second message also giving the support and sewing routes, were sent to the parent before that web search. The complete written proof was frozen only afterwards. The JSON companion preserves the three target snippet blocks as a **visible-output transcription**; no original raw-response byte hash is claimed.

The named permitted radius and toric results are used exactly as specified below. The only other substantive cited input is Mondello's infinite-grafting theorem, whose published statement was opened directly at the publisher after its URL was located. Basic facts about compact Riemann surfaces used below are the divisor degree of the canonical bundle, Riemann--Roch, analytic continuation, and the Riemann mapping theorem. All special differential identities, vanishing orders, linear equations, equality arguments, and sewing maps are derived here. No mathematical computation helper was created or run.

### Permitted background read log

1. Radius source: `../../02_2612.00008v2/next_version/canonical_caps_conformal_radii.tex`, SHA-256 `dcb338322bbdaa79caf9971769015129542f56f82626d013c8f9075fc36706b0`. Deliberate numbered reads: lines 90--180; 842--907; 1412--1417; 1424--1430. Used passages: 94--143 for the definitions and Theorem A; 842--904 for the corrected disk-only extremum, its equality statement, the exceptional three-marked sphere, and the zero-weight shrinking argument. The large-length statement at 162--179 was displayed but is not used.
2. Toric source: `../../05_2612.00028v2/next_version/isotopic_cuts_canonical_tangent_tensors.tex`, SHA-256 `c6a9b8cdf57b3893f563ff4071f13d37187c2d919e1aa6a988a178601e245870`. Deliberate numbered reads: 50--69 and 460--470. Used passages: stable-graph data and toric pairings at 50--68, and the permitted no-active-external-boundary equivalence at 460--467. The external extension below is proved with explicit maps, including its morphisms.
3. Before those range reads, a locator `rg` with the exact pattern recorded in the JSON searched both permitted files. Its output was truncated by the tool. This exposed scattered matching lines, including background introductions and target-derived coefficient references in the toric paper. It was a poor exposure-control choice. No assertion from those extra snippets is used in the proofs below. The JSON records the command, all matching line numbers conservatively as potentially exposed, and the exact snippets subsequently transcribed to the parent.

### Primary source

Gabriele Mondello, *Riemann surfaces with boundary and natural triangulations of the Teichmüller space*, J. Eur. Math. Soc. **13** (2011), 635--684, DOI `10.4171/JEMS/263`, published version. Publisher landing page: <https://ems.press/journals/jems/articles/4116>. Publisher PDF: <https://ems.press/content/serial-article-files/31778?nt=1>. Theorem 5.4 is on printed p. 660, PDF page index 25. Its map `(gr_infty,L)` is an equivariant homeomorphism, real analytic on each finite topological stratum. The preceding definition, printed p. 659, explicitly leaves cusps ungrafted. Section 5.5, printed p. 661, formulates bijectivity with some lengths zero and the remaining lengths positive. Section 2.1, printed p. 639, describes doubling and the correspondence between a complex structure and the complete hyperbolic metric with geodesic boundary. The exact query, retrieved references, displayed ranges, and incidental exposure are recorded in the JSON.

## 1. The canonical projective connection and every end coefficient

Write `D = p_1+...+p_n` for the marked divisor and `K_X` for the canonical line bundle. Throughout, the ambient compact marked surface is fixed. Let a positive boundary component have length `ell`, put `lambda=ell/(2*pi)>0`, and orient its arclength parameter `s` so that the attached cap has increasing angular coordinate. On the attached cylinder use

\[
 \zeta=s+it,\qquad s\pmod\ell,\quad t\geq0,
 \qquad w=\exp(2\pi i\zeta/\ell).
\]

Here `w` is a pointed unit-disk coordinate after filling the infinite end. In the upper half-plane developing coordinate the boundary geodesic can be placed on the positive imaginary axis. The core developing coordinate then extends across the cylinder as

\[
 f=i e^\zeta=i w^{-i\lambda}.
\]

The branch is taken on the universal cover. The arclength deck transformation `s -> s+ell` acts by the Möbius map `f -> e^ell f`. On the core all chart transitions are in `PSL_2(R)`; the cylinder formula analytically continues a boundary chart. These charts therefore define a projective structure on `X\D`, with no new singularities along the boundary circles. Direct differentiation gives

\[
 S_w(w^\alpha)=\frac{1-\alpha^2}{2w^2},\qquad
 S_w(\log w)=\frac1{2w^2}.
\]

A cusp has a parabolic upper-half-plane coordinate, a nonzero affine multiple of `log w` in its standard puncture coordinate. The cusp formula is consequently the second formula above. The Schwarzian chain rule follows by substituting the derivatives of a composite in its definition:

\[
 S_z(f\circ u)=(S_u f)\,(u')^2+S_z u.
\tag{1.1}
\]

At every marked point, positive end or cusp, the resulting connection coefficient is

\[
 P(z)=S_z(u)+c_i\left(\frac{u'}u\right)^2,
 \qquad c_i=\frac12\left(1+\frac{\ell_i^2}{4\pi^2}\right),
\tag{1.2}
\]

where `u` is respectively a pointed cap or cusp coordinate. In particular it has at most a double pole and

\[
 P(z)=\frac{c_i}{z^2}+\frac{b_i}{z}+O(1),\qquad
 c_i\geq\frac12,\qquad
 \ell_i=2\pi\sqrt{2c_i-1}.
\tag{1.3}
\]

The nonnegative square root is forced by the length convention. The equality `c_i=1/2` gives precisely length zero. All choices of signs for the cylinder developing exponent give the same coefficient because only its square enters (1.2). Under a holomorphic coordinate change with nonzero derivative, the Schwarzian of the coordinate change is holomorphic, and the coefficient of `z^{-2}` in `(u'/u)^2` is one. Thus `c_i` is an intrinsic end coefficient.

At the distinguished positive end normalize

\[
 h=w/w'(0)=z+a_2z^2+a_3z^3+\cdots.
\]

Changing `w` by a unit rotation changes its numerator and derivative by the same factor, so `h` is well defined. Multiplication by a nonzero constant leaves both `S(h)` and `h'/h` unchanged. The full local formula is

\[
 P=S(h)+cA_h,\qquad A_h=(h'/h)^2.
\tag{1.4}
\]

For reference, the first terms, including the simple-pole coefficient, are

\[
\begin{aligned}
 A_h&=z^{-2}+2a_2z^{-1}+(4a_3-a_2^2)+O(z),\\
 S(h)&=6(a_3-a_2^2)+O(z),\\
 P&=c z^{-2}+2ca_2z^{-1}
       +\bigl((6+4c)a_3-(6+c)a_2^2\bigr)+O(z).
\end{aligned}
\tag{1.5}
\]

In general `b_i=c_i u''(0)/u'(0)`. Formula (1.2), not only the double-pole term, describes the entire end expansion. At a cusp it is evaluated with its cusp coordinate; a unit cap is neither required nor assigned there.

Two projective connections with these pole bounds differ by a section of

\[
 L_2=K_X^{\otimes2}(2D),\qquad \deg L_2=4g-4+2n=2\kappa.
\tag{1.6}
\]

This follows immediately from the cancellation of the Schwarzian coordinate-change terms in (1.1). A nonzero holomorphic section of a line bundle of degree `d` has a zero divisor of total degree `d`. In a coordinate at a mark, `q(z)dz^2` represents a section of `L_2` by the holomorphic coefficient `z^2q(z)`.

## 2. Precisely how many coefficients the cap jet supplies

Let `N>=3` and let two derivative-one germs differ by `O(z^{N+1})`. Their first, second, and third derivatives differ by `O(z^N)`, `O(z^{N-1})`, and `O(z^{N-2})`. Since their first derivatives are nonzero at zero, substitution in the Schwarzian gives

\[
 S(h)-S(\widetilde h)=O(z^{N-2}).
\tag{2.1}
\]

Also `h/tilde h=1+O(z^N)`, whence

\[
 \frac{h'}h-\frac{\widetilde h'}{\widetilde h}=O(z^{N-1}),
 \qquad A_h-A_{\widetilde h}=O(z^{N-2}).
\tag{2.2}
\]

The second assertion uses that each logarithmic derivative is `z^{-1}+O(1)`. It follows that the normalized `N`-jet gives exactly the Laurent coefficients, through degree `N-3`, needed in (1.4). Equivalently, writing

\[
 H_N=z+a_2z^2+\cdots+a_Nz^N,
\]

one may replace `h` by `H_N` in both `S(h)` and `A_h` modulo `O(z^{N-2})`. This accounts for both the third-derivative loss and the double-pole shift; there is no tacit extra cap coefficient.

## 3. The known-length bound `2*kappa+1`

Suppose the two distinguished lengths agree, so their `c` agrees. Put `q=P_tilde-P`. Equations (1.4), (2.1), and (2.2) give

\[
 q(z)=O(z^{N-2}).
\]

As a section of `L_2`, `q` has a zero of order at least `N` at the distinguished mark. With `N=2*kappa+1`, this exceeds `deg L_2=2*kappa`; hence `q=0`. Formula (1.3) recovers equality of every length, including every zero length. Section 7 below gives the remaining equality-of-structures conclusion.

## 4. A global sixth differential and its exact obstruction

The following calculation is made for an actual canonical connection `P`; its end coefficients are the numbers `c_i>=1/2` in (1.3). Let `q` be any nonzero section of `L_2`, and let `k` be any complex constant. Where `q(z)` is nonzero choose a local natural coordinate `t` by `t'=sqrt(q)`. A change of square root and integration constant replaces `t` by `+t+C` or `-t+C`; its Schwarzian is unchanged. Direct differentiation yields

\[
 S_z(t)=\frac{q''}{2q}-\frac{5(q')^2}{8q^2}.
\tag{4.1}
\]

Both `P` and `S(t)` have the projective-connection transformation law. Their difference is a quadratic differential. Therefore

\[
 \mathcal T(P,q,k)
 =\left(q^2P-\frac12qq''+\frac58(q')^2-kq^3\right)dz^6
\tag{4.2}
\]

is coordinate independent on that open set. Its displayed polynomial expression extends meromorphically across zeros of `q`. At a mark, `P,q=O(z^{-2})`, `q'=O(z^{-3})`, and `q''=O(z^{-4})`, so its pole order is at most six. It is consequently a global holomorphic section of

\[
 L_6=K_X^{\otimes6}(6D),\qquad \deg L_6=12g-12+6n=6\kappa.
\tag{4.3}
\]

We now prove that **this section cannot vanish identically**, for every nonzero `q` and every `k` under the present hypotheses. At an unmarked zero of `q`, write `q=a z^m+O(z^{m+1})` with `a!=0` and integer `m>=1`. The coefficient of `z^{2m-2}` in (4.2) is

\[
 a^2\left[-\frac12m(m-1)+\frac58m^2\right]
 =a^2\frac{m(m+4)}8\ne0.
\tag{4.4}
\]

The terms `q^2P` and `kq^3` have strictly higher order there. At a marked point with `m=ord_p(q)>=-1`, the coefficient of `z^{2m-2}` is instead

\[
 a^2\left(c_i+\frac{m(m+4)}8\right).
\tag{4.5}
\]

Again `q^3` has higher order, since `3m>2m-2` for `m>-2`. For `m=-1` the parenthesis is `c_i-3/8>=1/8`; for `m=0` it is `c_i>=1/2`; and for `m>=1` it is positive. Thus (4.5) is nonzero even at cusps.

Finally, the zero divisor of the nonzero section `q` of `L_2` has total degree `2*kappa>0`. Each of its zeros is either an unmarked zero of the meromorphic quadratic differential or a marked point at which `ord_p(q)+2>0`. One of (4.4) or (4.5) therefore applies. This proves the claimed nonvanishing of (4.2). Equivalently, an identically zero expression would force no unmarked zeros and a double pole at every mark, giving the impossible divisor identity `4g-4=-2n`.

## 5. The unknown-length bound `6*kappa+1`

Put `P` for the first canonical connection, `P_tilde` for the second, `c` and `c_tilde` for their distinguished end coefficients, and `delta=c_tilde-c`. The equal normalized `N`-jets imply

\[
 q:=P_{\rm tilde}-P=\delta A_h+O(z^{N-2}).
\tag{5.1}
\]

The case `delta=0` has already been proved by Section 3, since the current bound is larger. Now take `delta!=0`, put `q_0=delta A_h`, and set

\[
 k=\frac{c-1/2}{\delta}.
\tag{5.2}
\]

The local identity `h=exp(log h)` and (1.1) give

\[
 P=S(\log h)+(c-1/2)A_h.
\tag{5.3}
\]

A local natural coordinate for `q_0` is `sqrt(delta) log h`. Its Schwarzian is `S(log h)`. Substitution in (4.2) therefore gives the exact local identity

\[
 \mathcal T(P,q_0,k)=0.
\tag{5.4}
\]

Write `e=q-q_0=O(z^{N-2})`. Then `e'=O(z^{N-3})`, `e''=O(z^{N-4})`, while `q_0=O(z^{-2})`, `q_0'=O(z^{-3})`, and `q_0''=O(z^{-4})`. The difference of each term in (4.2), evaluated at `q` and at `q_0`, is `O(z^{N-6})`: the leading products are respectively `P q_0 e`, `q_0 e''+e q_0''`, `q_0'e'`, and `q_0^2 e`. Products containing two or more copies of `e` have at least that order as well. Hence

\[
 \mathcal T(P,q,k)=O(z^{N-6})dz^6.
\tag{5.5}
\]

As a section of `L_6` this has a zero of order at least `N`. At `N=6*kappa+1` it must vanish identically by (4.3). But `q` is nonzero, since its double-pole coefficient at the distinguished mark is `delta`; Section 4 proves that identical vanishing is impossible. Thus `delta=0`, and Section 3 gives `P_tilde=P`. Formula (1.3) gives all the asserted equalities of lengths.

This proof used the true end coefficients of the first canonical connection. It did not assume that any second coefficient outside the distinguished end is positive. This observation supplies uniqueness of the full complex linear reconstruction in the next section, rather than only uniqueness among canonical solutions.

## 6. The complete finite linear reconstruction

Choose the connection `P_0` of the all-cuspidal canonical construction on the fixed `(X,D)`. It exists by the same infinite-grafting theorem at zero lengths. Choose a complex basis

\[
 Q_1,\ldots,Q_m\quad\text{of}\quad H^0(X,L_2).
\]

This is finite dimensional. More precisely, Riemann--Roch gives

\[
 m=3g-3+2n,
\tag{6.1}
\]

because the dual bundle `K_X^{-1}(-2D)` has degree `2-2g-2n=-(kappa+n)<0` and therefore no nonzero holomorphic section. Every connection with poles of order at most two at the marks has a unique expression

\[
 P_*=P_0+\sum_{j=1}^m u_jQ_j.
\tag{6.2}
\]

Let `Q_j=q_j(z)dz^2` near the distinguished point. From the given normalized jet form `H_N`, and compute the Laurent coefficients

\[
 a_r=[z^r](H_N'/H_N)^2,\quad
 s_r=[z^r]S(H_N),\quad
 p_{0r}=[z^r]P_0,\quad b_{jr}=[z^r]q_j,
\]

for the **exact finite index set** `r=-2,-1,...,N-3`, which has `N` elements. The unknowns are the `m` complex numbers `u_j` and one complex number `c_*`. Solve

\[
 \boxed{\quad
 \sum_{j=1}^m b_{jr}u_j-a_rc_*=s_r-p_{0r},
 \qquad r=-2,-1,\ldots,N-3.
 \quad}
\tag{6.3}
\]

These are ordinary linear equations. The actual canonical `P,c` solve them by Section 2. To prove uniqueness in the entire complex unknown space, compare any solution `(P_*,c_*)` with that actual solution. Their difference satisfies (5.1). When `c_*=c`, the section of `L_2` vanishes to order `N>2*kappa`, so it is zero. When `c_*!=c`, the identical argument (5.2)--(5.5), using the actual canonical `P`, contradicts Section 4. Thus the matrix has full column rank and (6.3) has exactly one solution for the actual cap input.

For the known distinguished length, insert its known value `c_*=(1+(ell/(2*pi))^2)/2` into (6.3) and use only `N=2*kappa+1`. The `m` remaining unknowns are unique by the `L_2` divisor argument of Section 3.

At every mark `p_i`, expand the now-known global expression (6.2) in any chosen coordinate `z_i`. Every Laurent coefficient is determined by the same recovered `u_j`; in particular

\[
 c_i=[z_i^{-2}]P_0+\sum_j u_j[z_i^{-2}]q_{j,i},
 \qquad
 b_i=[z_i^{-1}]P_0+\sum_j u_j[z_i^{-1}]q_{j,i}.
\tag{6.4}
\]

The coefficient of `z_i^r` for every `r>=0` is given by the same formula with that index. The reconstructed double-pole coefficients are real and at least `1/2` because the unique solution is the actual canonical one. Applying (1.3) recovers every length with its correct zero/positive status. The reference connection and basis are global data of the fixed marked surface; no claim that an unspecified ambient surface can be reconstructed from this jet is being made.

## 7. Equality of connections, projective structures, cores, and full caps

The argument has given equality of connection coefficients in every coordinate. To see the exact implication for projective structures, take local developing coordinates `f,g` and use `f` as coordinate. Equation (1.1) gives `S(g o f^{-1})=0`. Put `v=G''/G'` for `G=g o f^{-1}`; then `v'-(1/2)v^2=0`. Its solutions give a Möbius function `G` (the constant `v=0` gives the affine case). Thus the two projective atlases have Möbius transition maps on their overlaps and define the same projective structure. On the universal cover one constant Möbius transformation aligns the developing maps; analytic continuation then aligns them everywhere and conjugates their holonomy representations.

The recovered length vectors coincide. Mondello's uniqueness on that fixed marked conformal surface gives a marked isometry between the inverse-grafting cores. This isometry extends over each flat cylinder by its boundary arclength isometry and the identity on the distance coordinate, and then over its filled center. Under the given conformal identifications with `X`, the extension is a conformal automorphism isotopic to the identity relative to the labels.

That automorphism is the identity. In genus zero it fixes at least three distinct points. In genus one its induced action on homology is the identity, so its linear part in a complex-torus presentation is one; its translation part vanishes because it fixes a mark. In genus at least two, lift the automorphism to the disk using the identity isotopy; the lift commutes with the surface deck group. Choose two hyperbolic deck transformations with different axes. A disk Möbius transformation commuting with them fixes both pairs of endpoints and therefore fixes at least three boundary points, so is the identity. Thus the original automorphism is the identity in every allowed genus. The extended core isometry consequently carries each cap to the same embedded subset of `X`, and every labelled cap, positive boundary, and cusp agrees. This proves every conclusion of the finite-data theorem.

## 8. Exact equality in the support function

For a nonzero nonnegative weight vector `a`, write `J_a={i:a_i>0}`. The permitted corrected radius proposition supplies a unique disk-only Jenkins--Strebel differential `Q_a`, its characteristic disks `D_i(a)` for `i in J_a`, and

\[
 H(a)=\sum_{i\in J_a}a_i\log R(D_i(a)),
\tag{8.1}
\]

with equality among positive-weight competitors only for those same embedded domains. Its zero-weight argument is part of the permitted input: shrink the finitely many positive disks by a common unit-disk factor `rho<1`, insert small disjoint disks at the zero-weight active marks, and let `rho` tend to one. The loss is `(sum a_i) log rho`, which tends to zero. This proves that the positive-support maximum in (8.1) equals the supremum whose definition asks for disks at all active marks. Zero-weight disks need not exist in the full extremal complement, and no such existence is assumed here.

We also need the exact differential on a characteristic disk. On `D_i(a)\{p_i}`, the differential has no critical point and has only its central double pole. Choose a square root of `-Q_a` with residue `sqrt(a_i)` at the center. It exists globally on that punctured disk: the even pole has trivial square-root monodromy and there are no other zeros or poles there. Exponentiating its primitive defines

\[
 w=C\exp\left(\frac1{\sqrt{a_i}}\int\sqrt{-Q_a}\right).
\tag{8.2}
\]

The period around the puncture is `2*pi*i`, so `w` is single valued, extends with a simple zero at the center, and has nonzero derivative off it. Along each closed horizontal trajectory `|w|` is constant, and the same period shows that its winding degree on that trajectory is one. The characteristic punctured disk is the cylinder of these trajectories. Thus (8.2) maps it biholomorphically onto a punctured round disk, with the center filled by zero. The outer radius is finite: an infinite radius would give a conformal plane mapping into a unit disk, contradicting Liouville's theorem. Rescale its modulus to one. Consequently, in any pointed unit-disk coordinate on the full characteristic disk,

\[
 Q_a=-a_i(dw/w)^2.
\tag{8.3}
\]

The uniqueness of the pointed disk uniformization up to rotation makes this expression independent of the rotation.

For `c=a+b`, the restriction of the extremal disk system `D_i(c)` to `J_a` is an admissible positive-support competitor for `a`; all disks avoid every other marked point. Likewise for `b`. Therefore

\[
 \sum_i a_i\log R(D_i(c))\leq H(a),\quad
 \sum_i b_i\log R(D_i(c))\leq H(b),
\]

where terms of zero weight are omitted. Their sum is `H(c)`. Under the asserted equality `H(c)=H(a)+H(b)`, both nonnegative deficits are zero. Extremal uniqueness in (8.1) gives

\[
 D_i(c)=D_i(a)\quad(i\in J_a),\qquad
 D_i(c)=D_i(b)\quad(i\in J_b).
\tag{8.4}
\]

Choose any `i in J_a`. On the same embedded disk in (8.4), use its one pointed unit-disk coordinate in (8.3). It gives

\[
 Q_c=(c_i/a_i)Q_a
\]

on a nonempty open subset. The difference is a global meromorphic quadratic differential on connected `X`, so analytic continuation gives this equality everywhere. Comparing double-pole coefficients at **every** marked point now gives `c=s a`, where `s=c_i/a_i>=1`. At a zero-weight mark of `a`, `Q_a` has at most a simple pole, so this same comparison forces `c_j=0`; no positive-weight support can silently disappear. Thus `b=(s-1)a`. Since `b` is nonzero, `s>1`, giving the required `t=s-1>0`.

Conversely the definition as a supremum gives the exact positive homogeneity `H(u a)=u H(a)` for all `u>=0`. For `b=t a`, `t>0`, it follows that

\[
 H(a+b)=(1+t)H(a)=H(a)+H(b).
\]

This proves the asserted equality characterization, including disjoint supports and all zero-weight faces. When `|I|=1`, every pair of nonzero nonnegative weights has the stated form, so the characterization has the correct one-variable behavior.

### The precise coordinate-product consequence

First establish the support identity

\[
 \sup_{y\in K}a\cdot y=H(a)\qquad(a\geq0).
\tag{8.5}
\]

The upper bound follows from the definition of `K`. For any admissible disk system put `r_i=log R(Omega_i)`. For `epsilon>0` and any nonzero `b>=0`,

\[
 b\cdot(r-\epsilon\mathbf1)
 \leq H(b)-\epsilon\sum_i b_i<H(b).
\]

Thus `r-epsilon*1` belongs to `K`. Taking the supremum over disk systems and then letting `epsilon` decrease to zero gives the reverse bound in (8.5).

Let `I=A disjoint-union B` be any partition with both parts nonempty. The coordinate splitting map is

\[
 \pi: \mathbb R^I\longrightarrow\mathbb R^A\times\mathbb R^B,
 \quad y\longmapsto(y|_A,y|_B),
\]

with inverse given by concatenation. A product assertion across this partition is the concrete equality `pi(K)=pr_A(K) x pr_B(K)`. Such an equality would give, for a nonzero weight supported in `A` and a nonzero weight supported in `B`,

\[
 \sup_{K}(a+b)\cdot y
 =\sup_{\operatorname{pr}_A K}a\cdot y_A
  +\sup_{\operatorname{pr}_B K}b\cdot y_B
 =H(a)+H(b).
\]

By (8.5) its left side is `H(a+b)`. The supports are disjoint and nonempty, so `b=t a` is impossible for every `t>0`. The equality characterization just proved gives a contradiction. This is the specified product assertion across marked-coordinate blocks; no claim about arbitrary abstract diffeomorphisms is needed.

## 9. The full-cap equivalence with active external flags

### 9.1 The groupoids and coordinate choices

Fix the finite connected labelled stable graph `Gamma`. Its internal edges have two distinct incident flags, including for a loop; its active external legs are labelled and unpaired. At a vertex the marked normalization has the incident flags and all additional cusp marks and satisfies `2g_v-2+n_v>0`.

On the hyperbolic side objects are oriented complete finite-area hyperbolic surfaces, with geodesic boundary precisely at the active external labels, complete cusps at the inactive external or additional punctures, and an actual labelled disjoint interior geodesic multicurve of the stated graph type. Completeness for a surface with geodesic boundary means completeness of its path metric including that boundary. Morphisms are orientation-preserving hyperbolic isometries preserving the specified labels and actual curves, with the graph identifications specified in the data.

On the capped side objects are the compact marked conformal normalization components with their actual full canonical cap domains at all active flags, their positive boundary lengths, equal lengths on each internal pair, and actual toric boundary pairings. Morphisms are compatible conformal component isomorphisms preserving the graph labels, caps, and pairings. The lengths are also intrinsically recovered from the complete hyperbolic metric on the conformal cap complement, as verified below. External caps remain embedded domains in their labelled components and are never paired.

Choose a unit-cap coordinate `w_h` only to write formulas. On its boundary put `w_h=e^{2*pi*i*s_h/ell_h}` with `s_h` an arclength parameter modulo `ell_h`. An orientation-reversing circle isometry between equal-length banks has the exact form

\[
 s_{h'}=-s_h+\tau\pmod\ell,
 \qquad w_{h'}=e^{2\pi i\tau/\ell}/w_h.
\tag{9.1}
\]

This is the toric pairing `w_h w_{h'}=c_e` with `c_e in S^1`. Conversely that toric formula gives (9.1), hence an arclength isometry. Rotating either cap coordinate transforms the displayed phase by the corresponding product of rotation factors; the underlying boundary map is unchanged. Thus no coordinate-origin choice is extra object data.

### 9.2 Cutting and capping, on objects and morphisms

Cut a hyperbolic object along its specified actual curves and take the metric completions of the complementary components. Each internal curve gives two boundary banks with the same positive length; each active external boundary stays a boundary of its one component. The inherited metrics are hyperbolic with geodesic boundary and complete cusp ends. Attach the flat half-cylinder of the matching circumference to every active boundary and fill its infinite end. At a cusp fill only its puncture for the compact marked normalization. This constructs `X_v` and the full embedded disks `D_h`.

The completed components are exactly inverse-grafting cores of the resulting conformal components and their length vectors, by construction and Mondello uniqueness. The original identification of the two banks of an interior curve has formula (9.1), so it supplies the required toric pairing. The external disks are retained in the object with their labels and complete embedded domains.

An orientation-preserving hyperbolic isometry preserving the labelled actual curves restricts after cutting to core isometries. On each boundary it is `s -> s+delta` in compatible oriented arclength coordinates. Extend it to the attached cylinder by

\[
 (s,t)\longmapsto(s+\delta,t),
 \qquad w\longmapsto e^{2\pi i\delta/\ell}w.
\tag{9.2}
\]

The extension is holomorphic, preserves the full cap, and extends at its center. At cusp punctures the isometry extends conformally over the marked point. The extensions respect (9.1), since they came from the same uncut isometry. Composition and identities are preserved by (9.2). This defines a functor `C`.

### 9.3 Boundary sewing, with its metric and its morphisms

Start with a capped object. Remove the open full caps and the remaining cusp marks. Each resulting bordered surface is its retained canonical hyperbolic core. For every internal pair identify its boundary by the given toric map. Equal paired lengths and (9.1) make this an arclength isometry.

Here is the local metric verification. At a geodesic boundary the inward normal exponential coordinate `r>=0` and boundary arclength `s` give

\[
 ds_{\rm hyp}^2=dr^2+\cosh^2(r)\,ds^2.
\tag{9.3}
\]

Indeed the normal Jacobi field has length factor `J` satisfying `J''=J`, with `J(0)=1` and `J'(0)=0`; the second initial condition is exactly the zero geodesic curvature of the boundary. Hence `J=cosh r`. Use a signed normal coordinate across a sewn seam, taking `r` on one bank and `-r` on the other, and use (9.1) to identify arclength. The two formulas become the single expression (9.3) for signed `r`. It is smooth and analytic, with curvature `-J''/J=-1`, and the central circle is geodesic because `J'(0)=0`. The orientation-reversing boundary identification joins the oriented surfaces compatibly.

There are finitely many components and seams. Area is the sum of the core areas, since the seam circles have area zero, hence is finite. Outside finitely many standard cusp neighborhoods the glued surface is compact, including its remaining geodesic boundary. A Cauchy sequence cannot escape up a cusp, because the cusp height has unbounded distance from this compact part. Every Cauchy sequence therefore converges. This proves completeness with precisely the stated external geodesic boundaries and cusp ends. The sewn seam circles form the required actual multicurve of graph type `Gamma`.

For morphisms, a capped-component conformal isomorphism preserving the full cap domains restricts to a conformal isomorphism of their bordered core complements. Such an isomorphism is a hyperbolic isometry. One direct justification is to double the cores along their geodesic boundaries, using the even formula (9.3). Reflection extends the conformal map to the doubles. On each doubled complete hyperbolic surface, a lift to its simply connected hyperbolic cover is a conformal automorphism of the disk, hence a Möbius hyperbolic isometry. Restricting gives the asserted isometry on the cores and equality of their boundary lengths. For a component with no boundary the same universal-cover argument applies directly. Compatibility with the stored toric pairings makes the maps agree on the quotient seams; they glue to one hyperbolic isometry preserving the labelled multicurve and external boundaries. This defines a functor `S`.

### 9.4 Both inverse maps and full faithfulness

For a hyperbolic object `M`, the map `S(C(M))->M` is the identity on each cut core followed by its original inclusion into `M`. The quotient relations are the original bank identifications, so it is a globally defined isometry, maps every labelled seam to the same actual geodesic, and preserves each external boundary. These maps commute with every morphism.

For a capped object `A`, cut `S(A)` along its retained seams. The resulting cores and boundary bank identifications are exactly those used to define `S(A)`. Capping them uses the same circumference and the full cylinder `[0,infinity) x R/ell Z`. The identity core map extends by `(s,t)->(s,t)` on each attached cylinder, and over the filled center. It is therefore a conformal isomorphism `C(S(A))->A` carrying each entire cap domain to its original embedded domain. This explicitly includes every active external flag, whose cap was left unpaired throughout. The pairings and labels are also identical under these maps. The maps commute with component morphisms by (9.2).

Finally, an isometry of sewn objects restricts after cutting and extends over the full cylinders by (9.2); a compatible capped-component isomorphism restricts to cores and glues by the quotient construction. The two operations are inverse on each morphism set: on the core the maps are unchanged, and their holomorphic cap extensions are uniquely determined by the boundary map. Thus the functors are fully faithful and the displayed natural isomorphisms prove the claimed equivalence of groupoids.

### 9.5 Boundary cases

An empty internal-edge set leaves only the cap/remove-cap constructions and their identity maps. An empty active external set gives the permitted no-external-flag equivalence. A loop uses two distinct flags on the same core; its disjoint boundary collars obey the same signed-coordinate calculation. A component with no active flags contributes no cylinder or pairing. Inactive external labels remain cusp marks. An internal geodesic and an active external boundary always have positive length, so (9.1) never divides by zero; zero lengths occur only at the retained cusps. These cases are included by the actual constructions above.

## 10. Adverse controls and explicit checks

### 10.1 An actual canonical failure of the smaller known-length jet bound at the minimal stable type

Take `X=P^1` with marks `0,1,infinity`, so `kappa=1`, and distinguish `0`. A connection with double-pole coefficients `(c_0,c_1,c_infinity)` is forced to be

\[
 P(z)=\frac{c_0}{z^2}+\frac{c_1}{(z-1)^2}
       +\frac{c_\infty-c_0-c_1}{z(z-1)}.
\tag{10.1}
\]

The formula has exactly those coefficients, including the one obtained in `t=1/z` at infinity. Uniqueness follows because a difference with all double-pole coefficients zero is a section of `K_{P^1}^{2}(0+1+infinity)`, of degree `-1`, hence zero. Thus (10.1) is the connection of the actual canonical construction for those end coefficients by Section 1.

Take first `(c_0,c_1,c_infinity)=(1,1,1)`, and second `(1,2,2)`. Their actual length vectors are respectively `(2*pi,2*pi,2*pi)` and `(2*pi,2*pi*sqrt(3),2*pi*sqrt(3))`. Their difference is `dz^2/(z-1)^2`. At zero they have the same double coefficient `c_0=1` and simple coefficient `b_0=1`, hence both normalized cap germs have `a_2=1/2` by (1.5). Their constant coefficients are respectively `2` and `3`. Formula (1.5) gives

\[
 h_1=z+\tfrac12z^2+\tfrac38z^3+O(z^4),\qquad
 h_2=z+\tfrac12z^2+\tfrac{19}{40}z^3+O(z^4).
\]

They therefore have the same normalized 2-jet and the same distinguished length, but different other lengths. The asserted bound is 3 in this case and distinguishes them. This is an actual canonical adverse control, derived solely from the end coefficients and the negative-degree uniqueness calculation. No external cap coefficient formula was used.

### 10.2 A concrete degeneracy beyond the required stability range

On `P^1` marked only at `0,infinity`, the connections `P_c=c dz^2/z^2` share the derivative-one germ `h=z` in (1.4) for all `c`. Here `q=dz^2/z^2` has no zeros as a section of `K^2(2D)` and `kappa=0`. The sixth expression (4.2) vanishes with `k=c-1/2`. This is an exact algebraic check of the role of the positive divisor degree. No canonical hyperbolic core is claimed for this excluded two-marked sphere.

### 10.3 The end coefficient threshold in the local obstruction

The coefficient in (4.5) at a simple pole is exactly `c_i-3/8`; it is not merely asserted to be nonzero. On the stable three-marked sphere set

\[
 q=\frac{dz^2}{z(z-1)},\qquad
 P_k=S\!\left(\int\sqrt q\right)+kq.
\]

Equation (4.1) makes `P_k` a well-defined global meromorphic projective connection. At `0` and `1` the double coefficient is `3/8`; at infinity it is `1/2+k`. The expression (4.2) is identically zero by construction. In the coordinate `t=1/z`, write `s=sqrt(1-t)` near `t=0` and

\[
 h(t)=4\frac{1-s}{1+s}.
\]

Then `h(0)=0`, `h'(0)=1`, and `(h'/h)^2=1/[t^2(1-t)]`, the coefficient of `q` in that coordinate. All `P_k` share this germ and have `P_k=S(h)+(k+1/2)(h'/h)^2`. This explicit family verifies the exceptional value `3/8` in the obstruction; it has those noncanonical coefficients at the other ends, whereas the required canonical coefficients are all at least `1/2`.

### 10.4 Zero weights, disjoint supports, and coordinate products

For disjoint nonempty supports the proof in Section 8 would force `Q_{a+b}` to be proportional to `Q_a` on one of its disks, then globally. At a positive mark of `b`, the first differential has a nonzero double pole and the second has at most a simple pole; comparison of that exact Laurent coefficient is the contradiction. The shrinking construction (8.1) explicitly supplies the approximation at all omitted active marks. For one active mark the equality condition becomes exactly positive homogeneity and there is no nontrivial coordinate partition.

### 10.5 Sewing controls

For a toric map between circles of unequal lengths, the exact pullback of the second boundary metric is `(ell_{h'}^2/(4*pi^2))dtheta_h^2`, whereas the first is `(ell_h^2/(4*pi^2))dtheta_h^2`. Equality holds precisely when the positive lengths are equal. This verifies the metric compatibility required in Section 9 rather than inferring it from a phase alone.

For `0<rho<1`, the disk `|w|<rho` removes only the cylinder portion `t>T`, where `T=-(ell/(2*pi))log rho>0`. Its complement contains the entire cylinder strip `0<=t<=T`. The inverse constructions in Section 9 use the original core boundary at `t=0` and attach the entire cylinder. These explicit domains show where the requirement to retain full caps enters both inverse maps, including at the unpaired external flags.

## 11. Result and verification status

The finite normalized cap-jet theorem, both stated bounds, the full finite complex linear reconstruction, the zero-length end recovery, and equality of projective structures and canonical constructions are proved in Sections 1--7. The strict support equality and its coordinate-product consequence are proved in Section 8 using only the explicitly permitted corrected extremal proposition. The external full-cap equivalence, including object constructions, morphisms, natural inverse maps, completeness, loops, and empty edge/external sets, is proved in Section 9. Section 10 supplies exact adverse controls, including actual canonical 2-jet ambiguity at the minimal stable type.

No unresolved mathematical step was found in these three assertions under their stated canonical and disk-only definitions. This is not a formal proof-assistant verification. The exposure limitation in Section 0 remains part of the result; no source access is authorized by this record itself, and no retroactive pre-search freeze is asserted. The exact final UTC time and SHA-256 receipt are recorded in the JSON and the parent-facing tool receipt after self-review.
