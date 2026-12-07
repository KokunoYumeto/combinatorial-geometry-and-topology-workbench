# Post-freeze comparison of the actual Theorem B proof

Worker: `/root/trace_failures_blind`. Completed 2026-12-07T01:08:10.947489+00:00. This is actual-source comparison after the independently recorded derivation, not a relabeling of source-aware work as blind.

## Provenance and disposition

The frozen reconstruction is `records/BLIND_RADIUS_LIMIT.md`, 39,893 bytes, SHA-256 `5697137ada238c55e38b4a380f9fa4a0ed177be8bf092ceec418b42b8d65c991`. It was frozen at `2026-12-07T00:58:33.734168+00:00`, before the first actual manuscript read at `2026-12-07T00:58:45.473137+00:00`. Its precise incidental-search exposure remains recorded there. That file was not edited during this comparison.

Actual input: `/tmp/complexity_joint_inputs/PART_A/AUDIT/papers/02_2612.00008v2/source/canonical_caps_conformal_radii.tex`, 65,369 bytes, SHA-256 `3f725add21a45660a10fe645033b0147f7500296a41f3607ed8bef52fef7078a`. The comparison read Lemma 4.1, the support/defect dependencies, Corollary 4.5, Proposition 5.1, the full proof of B, the graph proof's uses of B, and examples 7.1–7.6.

**Disposition:** the manuscript's actual limit argument passes the comparison with the corrected characteristic-domain predicate. The original pole-data-only uniqueness sentence in Proposition 5.1 and the introductory definition needs mathematical correction, recorded as M1 below. Theorem A remains a declared preceding dependency and is under its separate audit. This record does not close paper 2.

## 1. Lemma 4.1: radius bound, normality, and kernels

Actual TeX lines 590–641 use the peripheral cyclic cover of the complete hyperbolic surface `X\P`, rather than the surface obtained by restoring one puncture before choosing its universal cover. Stability `2g−2+n>0` supplies the complete finite-area hyperbolic metric even for the three-punctured sphere and once-punctured torus. The peripheral deck element is parabolic, so the cyclic cover is conformally `D*`.

The extension of the projection `π_i:D*→X\P` at zero is locally univalent. A sufficiently small cusp neighborhood has a degree-one lift at the selected peripheral end; in cusp coordinates the projection is therefore holomorphic with a simple zero at its filled center. The modulus of its derivative in the fixed target frame is the manuscript's `C_i>0`.

For an admissible pointed disk map f, the punctured restriction carries the positive generator to the peripheral conjugacy class with degree one. It lifts to the chosen cyclic cover, after choosing the end above its center. The lift extends by zero and is injective, since equality of lifted values would give equality of f-values. Schwarz's lemma gives exactly `R(f(D))=C_i |f̃'(0)|≤C_i`. Thus both the global radius bound and normality are established within this lemma, without using B or its limiting differential.

A positive radius lower bound keeps the derivative of a normal limit nonzero. The limit is univalent upstairs; its projection is locally biholomorphic because both the limiting map and the covering projection have nonzero derivative. An alleged double projected value has two disjoint inverse neighborhoods. The argument principle forces sufficiently late approximating images to overlap there, contradicting injectivity. This also proves disjointness for two limiting disk images. The covering projection never reaches another mark, including after filling its one distinguished end.

The kernel paragraph is valid. Compact subsets of the limit image persist by finitely many local inverse neighborhoods. On any larger connected candidate kernel, take inverses on an exhaustion and a diagonal Montel subsequence. This supplies the normal subsequence implicit in lines 634–635 even though eventual containment is stated compact by compact. Its limit maps into D by the maximum principle and agrees with the inverse near the center. The identity `f∘g=id` extends on the connected candidate kernel, which must therefore be contained in the limit image. The same argument for every subsequence gives the claimed kernel convergence.

The frozen reconstruction used universal covers and schlicht growth bounds genus by genus. The actual peripheral-cover proof yields the same needed compactness and injectivity statements and a direct constant `C_i`. Its radius bound also gives the exact comparison `H(e_i)≤log C_i` with the bound used in the reconstruction: shrink any admissible candidate and insert the other active disks before taking the support supremum. No equality of these two bounds is asserted or needed.

## 2. Proposition 5.1: the source theorem, descent, and extremality

The primary source loci used by the manuscript match the freshly checked PDF: Liu, Theorem 3.4 p. 226; Lemma 1.7 pp. 218–219; Lemma 1.2 p. 215. The latter two produce the exact objective conversion

\[
 \sum_i(2\pi\sqrt{a_i})^2 M_i
 =2\pi\sum_i a_i\log R_i.
\]

The weighted inequality has the correct direction and its equality statement identifies each characteristic domain. Theorem 3.4 specifies that all characteristic domains are the prescribed punctured disks. The correction of the uniqueness predicate is discussed in Section 3.

The exceptional three-puncture proof at TeX 864–891 agrees with the independently developed two-sheeted descent. Its coordinate constants were checked exactly. For `z=w²`, the branches at 0 and ∞ have local degree 2, yielding upstairs weights `4a_0,4a_∞` and radius equation `R_up²=R_down`. At the two preimages ±1 of 1, the manuscript uses ordinary coordinates `w−1,w+1`; the derivative of `z−1` is respectively 2 and −2, so `R_up=R_down/2`. Therefore

\[
 \sum\widehat a_q\log\widehat R_q
 =2(a_0\log R_0+a_1\log R_1+a_\infty\log R_\infty)
       -2a_1\log2.
\]

The frozen reconstruction instead chose upstairs coordinates `ζ_q` with `z_i∘π=ζ_q^{e_q}`. At an unramified preimage of 1, this changes the radius from the ordinary-coordinate radius by the factor 2; both preimages contribute, canceling the manuscript's additive term. These are exactly the same extremal comparison under the displayed coordinate change. The constant is independent of every competitor, so it leaves the maximizers and equality criterion unchanged.

Invariance under the deck involution follows from upstairs uniqueness. At an inactive branch mark, the invariant Laurent coefficient is an even function and cannot have a simple pole. Division by the square of the coordinate derivative descends its holomorphic term to at most a simple pole. At a selected branch mark the coefficient divides by 4, precisely undoing the assigned weight. Invariant pointed disks quotient by the order-two disk rotation, and unramified disk orbits descend injectively. These steps preserve the complete disk decomposition and the empty-interior complement.

The supremum comparison at TeX 893–900 is valid. Shrinking positive-weight characteristic disks gives compact disjoint closures avoiding every remaining mark. Adding small disks at zero-weight active marks gives competitors for H with objective tending to the positive-subfamily maximum. Conversely every competitor for H restricts to an admissible positive subfamily and is bounded by the extremal inequality. No attainment by a full family with nondegenerate zero-weight disks is claimed.

## 3. M1: the literal uniqueness statement has an omitted condition

The actual introductory definition at lines 151–159 first asserts uniqueness of a meromorphic differential from the specified pole behavior, and only afterwards states that its characteristic disks exhaust the complement of a graph. Proposition 5.1 at lines 842–846 likewise places only the pole data inside its first uniqueness sentence. A search of the full actual TeX found no global definition of a Jenkins–Strebel differential excluding characteristic annuli. The next sentence's asserted exhaustion explains the intended object but does not state that restriction within the uniqueness predicate.

The omitted condition is mathematically necessary. On the fixed sphere `P¹\{0,1,2,∞}`, the curve `γ={|z−1/2|=3/4}` separates two marks from two and is admissible and nonperipheral. Liu's Theorem 3.1 p. 223, with all four puncture circumferences equal to `2π`, gives differentials for annulus heights 1 and 2. Both have coefficient −1 at each of the four marks. They are distinct because the intrinsic height of their characteristic annulus is determined by the differential. Each has an open annulus outside its characteristic disks. Thus the pole data admit multiple Jenkins–Strebel differentials, while Liu 3.4 uniquely specifies the one whose characteristic domains are exactly the prescribed punctured disks.

This counterexample is defined on a single fixed conformal surface with fixed markings and exact circumferences. It does not change the surface as the annulus height changes, and it does not rescale the double-pole coefficients. All source hypotheses and the distinctness argument are checked in `records/NONAUTHOR_CORRECTION_PRECHECK.md`.

The parent's exact five-change proposal, SHA-256 `78f676e2907de3b69c5b0bdbefd5cf07612e22df837ebbff735613aef6e8c64a`, corrects both uniqueness sentences, matches the citation sentence to the disk-only theorem, inserts this proved counterexample, and records the correction. The nonauthor precheck found every old literal exactly once and passed each proposed mathematical edit. Its in-memory result has 66,932 bytes and SHA-256 `dcb338322bbdaa79caf9971769015129542f56f82626d013c8f9075fc36706b0`; this comparison does not claim that result has been written or built. No manuscript edit was made by this worker.

## 4. Theorem B: exact comparison of the two arguments

The manuscript uses `a^(m)=x^(m)/T_m`, upper bounds `U_i=log C_i`, nonnegative costs `b_i^(m)=U_i−F_i(x^(m))`, and `J(a)=a·U−H(a)`. Its defect identity is related to the frozen reconstruction by the exact equality

\[
 \sum_i a_i^{(m)} b_i^{(m)}-\mathcal J(a^{(m)})
 =H(a^{(m)})-a^{(m)}\cdot F(x^{(m)}).
\]

Continuity of `J` and the bounded defect control the total nonnegative cost. A positive limiting coefficient bounds its individual cost, giving a positive lower bound for that radius. This proves normal nondegeneracy at every index in J even when some other squared lengths grow at slower rates or shrink to zero.

Dropping the nonnegative zero-direction costs and passing along a simultaneous normal subsequence gives `Σ_{i∈J}a_i log R_i*≥H(a)`. The shrinking/insertion comparison gives the reverse inequality. The corrected Proposition 5.1 then identifies every limiting domain with the unique extremal disk system. Every subsequence has a further such limit, and the normalized maps are unique; this proves full-sequence map, radius, and kernel convergence.

For any zero-weight active index, failure of radius collapse supplies a subsequence with a fixed positive lower radius bound. Simultaneous normal compactness produces an additional nonempty open disk disjoint from all positive-weight limiting disks. Their empty-interior complement forbids that open disk. Once the radii vanish, every normal lifted-map limit has derivative zero; the univalent-or-constant alternative forces the constant center map. The projection preserves this conclusion.

These are precisely the conclusions in B. They require the exhaustive characteristic-disk system, which both the actual proof and the corrected predicate supply. They do not invoke the false unrestricted uniqueness claim. No other gap was found in the passage from the bounded support defect to the limiting domains.

## 5. Corollary 4.5 and absence of circular dependence on B

Actual TeX 823–833 gives a shorter direct ray estimate than the frozen reconstruction. With `x=x_0+ta`, the defect says

\[
 H(x)-\kappa\le x_0\cdot F(x)+t\,a\cdot F(x)
 \le x_0\cdot U+t\,a\cdot F(x),
\]

because each coordinate of `x_0` is positive. Rearrangement is exactly the printed lower bound. Positive homogeneity and continuity give `H(x_0+ta)/t=H(a+x_0/t)→H(a)`. The upper bound `a·F(x)<H(a)` gives the matching limit. It does not require boundedness of the zero-direction coordinates of F from below. The potential integral and Cesàro argument are valid, and `a=0` is evaluated directly.

This corollary precedes and does not use Proposition 5.1 or B. The actual proof of A uses the radius/collar bounds, support continuity, energy identity, and defect before B is proved. Thus insertion of the corrected disk-system predicate does not introduce a circular proof dependency. Verification of A's substantive ingredients remains assigned to its independent worker.

## 6. The regular zero-weight mark and downstream scope

For the equal two-positive-weight sphere example, `Q=−dz²/[z²(z−1)²]` is regular at ∞: with `s=1/z`, `Q=−ds²/(1−s)²`. The separating line is a circle through that removed mark. On the marked punctured surface, the trajectory stops there. The convention is explicitly supported by Arbarello–Cornalba p. 130, which includes punctures among critical points, and by Liu p. 221, which permits a removable pole at a remaining puncture. The two half-planes therefore are exactly the characteristic disks; the mark is a valence-two point on their graph boundary. This requires no new singularity or numerical correction.

The graph proof uses B at lines 1046–1061 to obtain positive finite limiting flag radii on the all-positive ray. That conclusion is preserved by the corrected Proposition 5.1. The other graph arguments use A and the support/defect estimates, without unrestricted pole-data uniqueness. The example calculations and their exact dependencies are checked separately in `records/NONAUTHOR_EXAMPLE_RECHECK.md`.

**Result:** M1 is a proved scope defect in the original uniqueness statement and is corrected by the prechecked explicit predicate. The actual large-length proof, its kernel lemma, its recession corollary, and its marked-point convention pass this comparison. The frozen reconstruction remains intact, and no whole-paper closure is asserted.
