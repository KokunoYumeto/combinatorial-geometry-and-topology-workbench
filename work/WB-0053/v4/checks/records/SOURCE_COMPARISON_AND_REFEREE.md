# Source comparison and whole-manuscript mathematical referee report

## Result and provenance

**Result:** all 19 named mathematical units and all 22 numbered equations pass the proof check described below. No mathematical correction to the inspected target source is requested. The independent reconstruction of Theorem A supplies a complete additional proof, with its source boundary and immutable freeze recorded separately. Two proposed literature-credit additions were checked in a separate nonauthor report; they concern attribution, and do not alter the mathematical statements or arguments assessed here.

The inspected target is:

`/tmp/complexity_joint_inputs/PART_A/AUDIT/papers/05_2612.00028v2/source/isotopic_cuts_canonical_tangent_tensors.tex`

Its SHA-256 is `1c3a949058d3e527989d4dea9a7b2c11389f452ee982964af44511a460c9434f`, with 60,181 bytes and 692 lines. The entire source, including its bibliography, was read after authorization to begin comparison. The first comparison clock was `2026-12-07 03:14:25 UTC`; a repeated middle-range read completed the textual coverage by `2026-12-07T03:14:34.735661+00:00`. The first combined tool result was truncated, so lines 220–480 were explicitly reread; no missing output is counted as a read.

The independent Theorem A proof was frozen beforehand, at `2026-12-07T03:13:23.577402+00:00`, with SHA-256 `0cd126d3b96181cab32ae648d8032b608ef37e6213193f83d60a3e4130a6be2e`. Neither that proof nor its original receipt has been modified. This report is a source-aware comparison and referee check, rather than a second statement-only reconstruction of Theorems B and C.

The reviewer is the separate agent `/root/paper5_blind_fibers`. The target manuscript was not edited by this agent. The root's literature proposal was read only after the target, and its mathematical comparison was independently adjudicated in `NONAUTHOR_LITERATURE_CREDIT_CHECK.md`.

## 1. Exact comparison of the two proofs of Theorem A

### Shared coordinate calculation

Both proofs use the actual maps specified in the theorem:

\[
P(s)_e=s_{e,+}+s_{e,-},\quad P(s)_l=s_l,
\qquad D(s)_e=s_{e,+}-s_{e,-}.
\]

The fixed difference slice is

\[
s=P^{\mathsf T}x+\tfrac12D^{\mathsf T}d,
\qquad x_e>|d_e|/2,\quad x_l>0.
\]

The derivative of its radial map is

\[
P D^2S(s)P^{\mathsf T},
\]

and the proof of positivity is the exact quadratic-form identity

\[
\xi^{\mathsf T}P D^2S P^{\mathsf T}\xi
=(P^{\mathsf T}\xi)^{\mathsf T}D^2S(P^{\mathsf T}\xi)>0
\quad(\xi\ne0).
\]

Distinct loop flags remain distinct columns throughout. The relation \(PP^{\mathsf T}=\operatorname{diag}(2I_E,I_L)\) proves injectivity of \(P^{\mathsf T}\). No sign assumption on the mixed entries of the radius Hessian is used.

### Exact radial image

The target's Lemma 2.1 obtains \(PK=V_{\rm rad}\) from the component support inequalities and the separately established equal-branch graph theorem in the radius paper. This is a valid use of that named input.

The frozen reconstruction proves the same identity without using the graph theorem as a premise. It first proves that the component support is exactly the supremum over \(K_v\), by shrinking arbitrary embedded disks to closed analytic disks and applying radius realization. It then identifies the support of \(PK\) and proves the converse strict-support inclusion by a complete nearest-point separation argument. These explicit steps verify the same target, including support directions with zero coordinates.

### Global existence on every difference slice

The target minimizes

\[
\Phi_{y,d}(x)=S(P^{\mathsf T}x+\tfrac12D^{\mathsf T}d)-y\cdot x.
\]

Its recession in every nonzero nonnegative direction is \(H_\Gamma(a)-y\cdot a>0\). The source does not assume uniform convergence of the recession quotients. Given an unbounded sublevel sequence, its normalized displacement has a nonnegative unit limit \(a\). Convex interpolation from an interior base point to that sequence places every point of the ray \(x_0+ta\) below the base-point value, contradicting positive recession. This proves boundedness of each sublevel set.

The lower-semicontinuous convex closure has a supporting affine lower bound. On a bounded nonempty sublevel closure that affine function has a finite lower bound; hence the infimum cannot be minus infinity. A minimizing sequence in that compact closure has a limit attaining the infimum. This spells out the finite-value point in the source's compactness paragraph.

At a finite boundary minimum, the inward path \(x_*+\epsilon\mathbf1\) has at least one branch length tending to zero. Its own cap logarithm tends uniformly to minus infinity; all other cap logarithms are bounded above. Therefore the derivative of \(\Phi\) along the path tends to minus infinity. A closed convex function with finite value at that boundary point converges to that value along the interior segment: lower semicontinuity gives the lower bound and convexity gives the upper bound. Integrating a negative derivative then gives a smaller interior value. This excludes every boundary minimum and supplies the critical equation in the positive orthant. The argument is valid.

The frozen proof uses a different global step. It proves properness of the fixed-difference radial map. A compact set of output sums bounds every cap logarithm above and below; uniform collar collapse excludes lengths approaching zero. An unbounded length sequence, normalized by its total squared length, has a limit \(a=P^{\mathsf T}b\), since \(Ds=d\) stays fixed. The uniform support-defect inequality gives \(H_\Gamma(b)=b\cdot y\), contradicting strict target membership. The image is then nonempty, open and closed in the connected target. Both arguments prove actual existence for every prescribed \((y,d)\).

### Analytic inverse, section, and equivariance

The source's analytic implicit-function argument applies to the actual equations, which are analytic in \(d\); the absolute value used to describe the slice boundary is irrelevant to the interior derivative. Uniqueness patches the local inverses. The frozen proof also checks the derivative of the full map \((PF,D)\) directly and repeats the kernel argument with marked normalization parameters included.

The zero section is geodesic sewing because \(d_e=0\) gives equal arclength scales on the two circle coordinates. Their toric map reverses angular parameter and preserves arclength. The deformation follows by conjugating \(d\mapsto(1-u)d\) through the product diffeomorphism. It fixes the entire zero section at every time and preserves each numerical target fiber.

The source's concise naturality statements are substantiated by the frozen proof's full formulas. For \(e'_h=\alpha_he_h\),

\[
r'_h=r_h/|\alpha_h|,\quad
w'_h=(|\alpha_h|/\alpha_h)w_h,\quad
c'_e=c_e\prod_{h\in e}(|\alpha_h|/\alpha_h),\quad
q'_e=q_e/(\alpha_h\alpha_{h'}).
\]

The squared lengths and their differences are unchanged. Orientation and graph changes act through signed edge permutations. The resulting finite stabilizer action is linear on the difference factor. The frozen proof also supplies an actual loop branch-exchange action \(d\mapsto-d\), whose coarse fiber is \(\mathbb R/\{\pm1\}\cong[0,\infty)\), with explicit failure of descended addition. This verifies the scope of the source's coarse-fiber statement.

The empty active-set case is a point; the edge-free case is the component-radius product; the leg-free case uses paired flags only. The source's formulas have these meanings under the usual zero-dimensional conventions, and the independent proof records each case explicitly.

## 2. Mathematical checks of the plumbing and cubic argument

### Actual analytic family

The node chart \(\zeta\eta=t\) is the same transition used by the full-cap sewing after collar extension. In derivative-one coordinates \(x=r_hu\), \(y=r_{h'}v\), its parameter is \(t=c r_hr_{h'}\). The tensor transformation is checked by the chain rule, including the inverse factors in \(\partial_x\) and \(\partial_y\). Identity maps on the retained component pieces and the transition on the collar give the claimed fiber isomorphism.

For the two-sphere family, \(\mathcal O(p_{1,\infty})\) has degrees \((1,0)\) on the central components. The normalization sequence has the surjective value-difference map at the node, so \(h^0=2\) and \(h^1=0\), matching every smooth sphere fiber. The two normalizations—pole coefficient one at the first infinity and value zero at the second infinity—are independent on the central fiber. They remain independent on every smooth fiber because a degree-one coordinate separates the two infinities. Thus the cited base-change theorem produces the actual holomorphic family of normalized sections. Dividing by the nonzero value at the first marked point \(1\) gives the normalized cross-ratio. The denominator tends to one at the node and stays nonzero on smooth fibers because the two marked points are distinct.

### Pole bounds and control of omitted jets

The normalized section vanishes on the second central component \(\zeta=0\), so its germ in the node's two-dimensional total space is divisible by \(\zeta\). A monomial \(\zeta^i\eta^j\), \(i\ge1\), contributes \(t^j\zeta^{i-j}\) on the first component and \(t^i\eta^{j-i}\) on the second. Hence a node pole of order \(m\) first occurs in order \(t^{m+1}\) on the first component and \(t^m\) on the second. An invertible analytic change of local node coordinate preserves these bounds.

For the additional omission needed in the matching calculation, \(A_m(t)h_1(t/g_2(w))^{-m}\) starts at order \(t\,g_2(w)^m\), which is regular at \(w=0\). A negative power of \(w\) first appears with the \(\xi^1\) term after the leading \(\xi^{-m}\) in the reciprocal series, and hence at order \(t^{m+2}\). Thus \(m\ge2\) cannot affect the negative-power matching through cubic order. This validates the precise use of the pole lemma, without discarding the regular terms where those same coefficients can contribute.

### Direct algebra check

With \(g_i=z+a_i z^2+b_i z^3+\cdots\), set

\[
c=2a_1^2-b_1,
\qquad A_1=(b_2-a_2^2)t^2+O(t^3).
\]

The displayed equations give

\[
\begin{aligned}
B_3&=ct^3+O(t^4),\\
B_2&=-a_1t^2-3a_2ct^3+O(t^4),\\
B_1&=t+2a_1a_2t^2+
[(6a_2^2-3b_2)c+(b_2-a_2^2)(b_1-a_1^2)]t^3+O(t^4),\\
A_0&=a_2t+a_1(4a_2^2-3b_2)t^2+O(t^3).
\end{aligned}
\]

Each identity follows by direct triangular substitution; in particular, the \(-a_1A_1\) term in the constant equation is needed to obtain the stated coefficient of \(A_0\).

At \(a_1=a_2=1/2\), the numerator's quadratic coefficient is zero, its cubic coefficient is

\[
\frac9{16}-\frac54b_1-\frac74b_2+4b_1b_2,
\]

and the denominator is

\[
1+\tfrac12t+(\tfrac14-\tfrac12b_2)t^2+O(t^3).
\]

The reciprocal denominator adds \(b_2/2\) to the cubic coefficient and produces the claimed symmetric expression

\[
\Lambda=t-\tfrac12t^2+
\left(\tfrac9{16}-\tfrac54(b_1+b_2)+4b_1b_2\right)t^3+O(t^4).
\]

This verifies the arithmetic independently of the companion series programs. The pole argument is the proof that higher jets cannot enter; finite symbolic calculation alone would not establish that assertion for all higher orders.

The canonical substitution is also exact. With \(A=(1+\lambda^2)/2\),

\[
\frac{A+1/2+(A+6)/4}{4A+6}
=\frac{5\lambda^2+21}{16(\lambda^2+4)}.
\]

The local coefficient identity can be checked directly from

\[
T(z)=\{g,z\}+A(g'/g)^2,
\quad T(z)=A/z^2+A/z+(A+1/2)+O(z).
\]

For \(g=z+a z^2+b z^3+\cdots\), the simple-pole comparison gives \(a=1/2\), and the constant comparison gives \((4A+6)b-(A+6)a^2=A+1/2\), exactly the expression used in the text. The geometric cap-coefficient theorem establishing this projective-connection input is the explicitly cited earlier CapRigidity result; it was not re-proved in this source-comparison task. Writing \(b_i=5/16+\delta_i\), \(\delta_i=1/[16(\lambda_i^2+4)]\), cancels the terms linear in \(\delta_i\) and gives \(11/64+4\delta_1\delta_2\), the stated canonical cubic.

## 3. Fixed-surface argument and the retained-data statements

The chosen unbalanced radius lies in the actual radius range:

\[
0<r(1)^2/r(2)<r(1)<4,
\qquad 0<b<1.
\]

Thus \((1,1)\) and \((2,b)\) are genuine length pairs with the same radius product. Their cubic coefficients satisfy

\[
c_0=69/400,\qquad
c_1<11/64+1/2048,\qquad
c_0-c_1>7/51200.
\]

The last equality used in the estimate is

\[
\frac1{1600}-\frac1{2048}=\frac7{51200}.
\]

The full cap coordinates extend beyond both unit circles, so the two actual plumbing functions share a parameter disk whose radius exceeds the common radius product. Their difference has a nonzero cubic coefficient and therefore cannot vanish on that whole interior circle. A nonzero value at a dyadic phase follows from density and continuity, which justifies the exact choice rule.

On the chosen unbalanced surface, the original analytic seam recovers its actual two initial cores. Cutting its complete-hyperbolic geodesic representative produces equal-length pants, whose capped marked normalizations are the unique three-pointed spheres. Equality of its tensor with the chosen tensor would force \(r(\lambda)^2=r(1)^2\), hence \(\lambda=1\), and would force the same phase. The entire recovered data would then be the balanced data, contradicting the different labelled cross-ratio. This is the required contradiction on one fixed unbalanced surface. It does not merely compare two unrelated cut surfaces with equal tensors.

The Fermi metric \(du^2+\cosh^2u\,ds^2\) joins smoothly along every equal-length toric seam, and cusp ends remain complete. This proves the metric compatibility used both in Theorem C and in the full-cap groupoid equivalence. Restriction to retained cores and extension across their canonical cylinders are inverse operations on morphisms, so the groupoid assertion includes full faithfulness.

For the analytic non-toric example,

\[
H(w)=w^{-1}\exp((w-w^{-1})/4)
\]

has boundary argument \(-\theta+\tfrac12\sin\theta\), derivative \(-1+\tfrac12\cos\theta<0\), and nonzero holomorphic derivative on the circle. The compactness and local-injectivity argument gives an embedded annular sewing chart. Its pairing product is the explicitly nonconstant function \(\exp(i\sin\theta/2)\); coordinate rotations multiply this function by a constant and preserve its variation. This supplies the claimed analytic cut and the exact obstruction to a pointed-disk antiisomorphism.

The dimension formulas use \(g=\sum_vg_v+|E|-|V|+1\) and \(\sum_vn_v=2|E|+n\). Substitution gives the stated normalization dimension and then the stated source and target dimensions. For a prescribed external embedded cap, the recovered length data determine its entire domain, so equality with that domain is the exact extra condition. The loss of domain data under the radius map can also be witnessed directly: for a small coordinate disk, the injective maps \(u\mapsto r u\) and \(u\mapsto r u+\epsilon u^2\), with sufficiently small nonzero \(\epsilon\), have the same derivative and radius but different images. These maps can be chosen inside a fixed marked-point-free chart.

For the cut-class moduli proposition, the stated slope stabilizer gives the exact quotient

\[
\mathbb H/\langle\tau\mapsto\tau+2\rangle
\longrightarrow\{0<|q|<1\},\qquad[\tau]\mapsto e^{\pi i\tau}.
\]

This map is bijective and locally biholomorphic, with inverse defined by a logarithm modulo translation by two. The compactification/fundamental-group argument then leaves only the candidate \(\mathbb C^\times\) among smooth finite-type algebraic curves. Its universal cover \(\mathbb C\) cannot be biholomorphic to the disk cover of the displayed quotient: composing such a biholomorphism with a Cayley map would give a bounded nonconstant entire function. This checks the precise obstruction stated in the proposition.

## 4. Boundary-theory checks

The slit argument localizes to a genuinely rectifiable Jordan domain before applying the cited Hardy boundary result. Injectivity and boundedness of the bank chart give finite image area. Fubini and the displayed weighted Cauchy–Schwarz estimate give two finite-length radial sides. Together with the compact analytic inner arc and the chosen rectifiable bank subarc, they form a Jordan boundary; the chart's stated disjointness prevents unintended side intersections.

The transition from that Jordan domain's Riemann parameter to the original bank parameter extends analytically across an interior circle arc by reflection. Its inverse also extends, so the derivative is nonzero. Composing with this local analytic diffeomorphism transfers the positive, integrable arclength density supplied by the Hardy theorem to the bank parameter.

The inverse-absolute-continuity argument is correct. For an increasing absolutely continuous homeomorphism with positive derivative almost everywhere, the set where the derivative is below \(\eta\) has arbitrarily small measure as \(\eta\downarrow0\). For inverse images \(I\) of a finite union of intervals \(J\),

\[
|I|\le |\{s'<\eta\}|+|J|/\eta.
\]

This gives the interval criterion for absolute continuity of the inverse. The composition argument is valid for increasing absolutely continuous homeomorphisms because images of disjoint ordered intervals remain disjoint. No statement about arbitrary compositions of arbitrary absolutely continuous functions is needed.

For the Cantor example, the values and integral are exactly

\[
h(1/3)-h(2/9)=13/72,\qquad
\int_{2/9}^{1/3}h'=4/72.
\]

The defect occurs on an interior compact interval, so it is covered by the local slit obstruction. The graph-length bound follows by summing horizontal and vertical increments over every ordered partition. The inequality \(h(t)-h(s)\ge(t-s)/2\) gives the asserted inverse Lipschitz bound.

For the power-fold example, the same-side adjacent increment ratio for \(t^2\) lies between one and three. The two cross-fold increments of the displayed involution at zero have lengths \(\delta^2\) and \(\sqrt\delta\), so their ratio diverges as \(\delta^{-3/2}\). This proves the failure of the full-fold quasisymmetry test used in the cited slit criterion. The source correctly limits the resulting exclusion to that quasiconformal slit criterion.

The final welding proposition uses the precise comparison map between two realizations of the same input identification. On each component it is the composition of one conformal realization with the inverse of the other; the common boundary identification makes these maps one sphere homeomorphism. It is conformal off the proposed rectifiable seam. Removability forces it to be Möbius, which cannot carry the seam's zero spherical area to the positive area of Bishop's welded seam. This verifies the deduction from the cited Bishop example and the stated removability input.

## 5. Ledger of all 19 named units

“Pass” means that the statement and its proof/deduction were checked at the mathematical level here. The exact upstream source authenticity for citations outside the primary material listed in Section 7 is assigned to the separate source worker; it is not claimed as a read performed by this agent.

| Unit | Source lines and label | Verdict | Decisive check |
|---|---|---|---|
| Definition 1.1 | 58–68, `def-toric-pairing` | Pass | Pointed antiholomorphic disk maps are rotations followed by conjugation; on the unit circle this is \(w'=c/w\), with tensor \(cr_hr_{h'}\). |
| Theorem A | 99–116, `thm-toric-fibers` | Pass | Complete frozen reproof; source recession/minimization proof also checked above. |
| Theorem B | 126–144, `thm-toric-cubic` | Pass | Actual section, node divisibility, full cubic algebra and canonical substitution checked. |
| Theorem C | 146–148, `thm-toric-isotopy` | Pass | Equal geodesic tensor would force the balanced reconstruction of the fixed unbalanced surface. |
| Lemma 2.1 | 187–196, `lem-toric-common-image` | Pass | Strict-support inclusion plus the cited equal-branch inverse; rank and affine dimension are exact. |
| Proposition 2.2 | 198–242, `prop-toric-difference-slice` | Pass | Strict convexity, bounded sublevels, finite boundary closure, collar exclusion and analytic inverse checked. |
| Corollary 2.3 | 250–259, `cor-toric-dimensions-disks` | Pass | Euler/flag count gives both dimensions; reconstructed-domain equality is necessary and sufficient. |
| Proposition 3.1 | 265–279, `prop-toric-exact-plumbing` | Pass | Exact collar transition and tangent-tensor chain rule; fixed-coordinate overlap maps identified. |
| Lemma 3.2 | 281–298, `lem-toric-analytic-coordinate` | Pass | Proper nodal plumbing, flat local model, \((1,0)\) line bundle cohomology and independent section normalizations. |
| Lemma 3.3 | 300–315, `lem-toric-pole-orders` | Pass | Node divisibility gives both pole bounds; negative-power threshold is \(t^{m+2}\). |
| Lemma 4.1 | 378–406, `lem-toric-different-surfaces` | Pass | Valid radii, strict coefficient gap, collar extension past \(|t|=\rho\), and identity theorem. |
| Example 4.2 | 429–431, `ex-toric-same-product` | Pass | Both ordered radius pairs lie in \((0,4)^2\), have product one, and give distinct labelled cap data. |
| Proposition 5.1 | 437–452, `prop-toric-nontoric-cut` | Pass | Explicit analytic annulus map has nonconstant pairing product; rotation cannot make it constant. |
| Proposition 5.2 | 454–461, `prop-toric-full-cap-equivalence` | Pass | Equal-length Fermi metrics glue; restriction/extension provides inverse object and morphism maps. |
| Proposition 5.3 | 465–477, `prop-toric-cut-class-moduli` | Pass | Slope stabilizer quotient is exactly a punctured disk; finite-type algebraic alternative is excluded by universal covers. |
| Proposition 6.1 | 485–519, `prop-toric-slit-biAC` | Pass | Localization yields a rectifiable Jordan domain; positive a.e. density proves local AC in both directions. |
| Example 6.2 | 521–539, `ex-toric-cantor` | Pass | Explicit interior variation defect \(13/72\ne4/72\), graph-length bound, and inverse Lipschitz estimate. |
| Example 6.3 | 543–552, `ex-toric-power-fold` | Pass | Same-side ratio bounded by three; cross-fold ratio \(\delta^{-3/2}\) diverges. |
| Proposition 6.4 | 554–559, `prop-toric-rectifiable-inputs` | Pass | Comparison homeomorphism plus rectifiable removability contradicts the positive-area realization. |

## 6. Ledger of all 22 numbered equations

| Number | Label and source line | Verdict | Check |
|---|---|---|---|
| (1) | `eq-toric-length`, 53 | Pass | Definition of the squared-length variable and circumference scale. |
| (2) | `eq-toric-pairing`, 60 | Pass | Exact boundary form of the pointed antiholomorphic disk map. |
| (3) | `eq-toric-tensor`, 64 | Pass | Product of inverse-coordinate tangent derivatives and pairing phase. |
| (4) | `eq-toric-component-domain`, 77 | Pass | Matches the audited component-radius theorem, including zero support weights. |
| (5) | `eq-toric-target`, 85 | Pass | Pullback of weights by \(P^{\mathsf T}\) gives exactly the sum of vertex supports. |
| (6) | `eq-toric-difference`, 95 | Pass | Oriented difference of the two distinct internal-flag squared lengths. |
| (7) | `eq-toric-product`, 105 | Pass | Global analytic product established by the frozen proof and by the source's slice argument. |
| (8) | `eq-toric-general-germs`, 121 | Pass | Derivative-one normalization with prescribed quadratic coefficient; higher terms left free. |
| (9) | `eq-toric-cubic-general`, 128 | Pass | Direct division gives the displayed symmetric cubic polynomial. |
| (10) | `eq-toric-cubic-cap`, 140 | Pass | Linear terms in \(\delta_i=b_i-5/16\) cancel; the remaining product is exact. |
| (11) | `eq-toric-recession-input`, 177 | Pass | Correct product sum of the audited radius potential's recession formula. |
| (12) | `eq-toric-minimum`, 212 | Pass | Its gradient in \(x\) is \(PF(s)-y\) and its Hessian is \(PD^2SP^{\mathsf T}\). |
| (13) | `eq-toric-positive-recession`, 216 | Pass | The slice translation changes the starting point; direction becomes \(P^{\mathsf T}a\), giving the stated positive support defect. |
| (14) | `eq-toric-crossratio-coordinate`, 294 | Pass | Scaling the normalized degree-one coordinate fixes the first point \(1\) and leaves the second infinity at zero. |
| (15) | `eq-toric-laurent`, 302 | Pass | Divisibility by \(\zeta\) proves \(A_m=O(t^{m+1})\), \(B_m=O(t^m)\); infinity normalizations determine the polynomial parts. |
| (16) | `eq-toric-inverse-jets`, 322 | Pass | Series inversion and reciprocal powers checked coefficient by coefficient through the needed orders. |
| (17) | `eq-toric-matching`, 334 | Pass | Laurent coefficient equations at \(\zeta^3,\zeta^2,\zeta,\zeta^{-1},1\), with omitted terms bounded by the pole orders. |
| (18) | `eq-toric-matched-coefficients`, 345 | Pass | Triangular substitution gives the three displayed coefficient series. |
| (19) | `eq-toric-numerator`, 351 | Pass | Evaluation at \(w=1\) uses \(B_1+B_2+B_3\); denominator uses \(1+A_0+A_1\) to the required order. |
| (20) | `eq-toric-radius-range`, 373 | Pass | The one-variable audited radius theorem and three-puncture support radius give the actual interval \((0,4)\). |
| (21) | `eq-toric-balanced-choice`, 383 | Pass | The inverse argument lies strictly between zero and \(r(1)\); the two products equal \(\rho\). |
| (22) | `eq-toric-coefficient-gap`, 393 | Pass | \(1/1600-1/2048=7/51200\), and the upper bound for \(c_1\) is strict because \(b>0\). |

## 7. Source-reading scope and limitations of this report

The complete target source and the allowed audited radius manuscript were read. For the separate credit check, actual Radnell–Schippers TeX, its earlier MPI PDF text witness, and actual Yamada journal PDF/text and selected page images were inspected; their exact files, hashes, scopes and maps are recorded in the nonauthor report.

This agent did not independently reopen every original cited work in the target bibliography. In particular, the historical manuscript scans, Mondello, CapRigidity, Grauert and its correction, Hubbard–Koch, Kra, Hinich, Farb–Margalit, Stacks, Liontou–Nestoridis, Hamilton, Marshall–Rohde, Lind, Bishop and Younsi source authenticity and locator checks belong to the separate source worker's task. Their declared standard or previously audited mathematical inputs are identified in the arguments above. No claim is made here to have read original source pages that were not opened.

The internal proof deductions were checked throughout, including the source's stated scope qualifications. Historical claims about earlier authors' precise intentions, authorship of earlier checks, and program execution before this audit are not certified by merely reading those paragraphs. The new exact-fraction check actually run in this audit has its preserved program, historical stdout, finalized portable replay, empty-folder input manifest, and supplemental receipt. That supplementary computation checks the finite linear algebra; it is not presented as a proof of the analytic or boundary theorems.

The target's 692-line source remains unchanged at the inspected hash. This report requests no mathematical edits. The two literature additions have their own affirmative nonauthor assessment and exact comparison maps.
