# Post-freeze nonauthor comparison: Theorem A, Theorem C, Corollary 6.1

Reviewer: /root/trace_foundations_reproof, separate same-model GPT-6 Astra Pro instance. Exact effort setting is not exposed. Date: 7 December 2026 UTC.

**Result:** the checked original-source proofs of A and C, and Corollary 6.1, pass this comparison. The suspected moving-seam omission is resolved by the actual manuscript's additional cap energies: its formula agrees exactly with the previously frozen independent identity. No mathematical correction to these statements or proofs is required by this check. This is a scoped mathematical result, not a claim that the paper-level audit, source-credit work, build, or page gates are complete.

## 1. Provenance and actual inputs

The independent A record was completed and frozen before opening the target proof. Its unchanged SHA-256 is:

    fee60f1b1f891e36fd13eff640313b492348161d44d77342607d8f172c97697e

Its provenance receipt has SHA-256:

    60374649fcb7f6db45b55a0c9e371903328d6c556091d9e612f3706e79ffc104

Only after writing that receipt and notifying the parent did this reviewer open the actual target TeX. The freshly computed target identity is:

- Input: /tmp/complexity_joint_inputs/PART_A/AUDIT/papers/02_2612.00008v2/source/canonical_caps_conformal_radii.tex
- Bytes: 65,369; lines: 1,405.
- SHA-256: 3f725add21a45660a10fe645033b0147f7500296a41f3607ed8bef52fef7078a.

The target was read at lines 245–1040 and 1034–1135. The A proof and all its supporting lemmas occupy 334–834; the C proof and Corollary 6.1 occupy 949–1083. The displayed intermediate B proof was also read in that contiguous range; responsibility for its independent proof and primary extremal input remains with the B worker. Selected completed B-record passages were read for dependency context; the initial long output was truncated, so this record does not claim a fresh full reread of that worker's entire record.

The parent's statement-only C reconstruction was read in full:

- records/BLIND_GRAPH_IMAGE.md, 8,109 bytes.
- SHA-256 freshly computed: 1b443050bba779b63d79b04f369b311650a783fa99f3ef9f2750c125679b4152.

The source worker's SOURCE_AUDIT.md was read. For the two delicate A applicability points, this reviewer then opened the actual local primary texts as specified in section 7 below. Prior-review assertions were not used as substitutes for these readings.

## 2. Lemma 3.1: complete analytic-uniformization construction

### 2.1. The input stratum and the fixed collar

At target lines 358–394, the construction is on a fixed active stratum. Mondello's joint map of grafted conformal structure and lengths, including the fixed zero-length cusp flags, supplies the needed real-analytic inverse. That exact scope was independently verified during the blind phase. The target's collar coordinates satisfy
\[
g=\sec^2 y\,|d(u+iy)|^2\quad(y\leq0),\qquad
g=|d(u+iy)|^2\quad(y\geq0),
\]
with \(u\) of period \(2\pi\lambda_i\). The coordinate
\[
w=\exp((-y+iu)/\lambda_i)
\]
is holomorphic in \(u+iy\), since \((-y+iu)/\lambda_i=i(u+iy)/\lambda_i\). It extends through the seam. For \(\lambda_i'=b\lambda_i\), the map \((u,y)\mapsto(bu,by)\) preserves this \(w\) coordinate and has pulled-back densities \(b^2\sec^2(by)\) and \(b^2\). Thus the complex structure really is fixed on the chosen cap/collar chart. The cutoff extension over the compact remainder only needs spatial smoothness and parameter analyticity, which are preserved by fixed smooth cutoffs applied to the analytic local displacements. Inactive cusp charts are treated conformally.

The two logarithmic densities have matching first jets at \(y=0\) and bounded second derivatives on either side. The \(C^{1,1}\) assertion therefore follows directly. Differentiating the matching at the moving seam gives continuous traces for the first parameter variation, with one-sided smooth derivatives; a common second derivative across the seam is not claimed.

### 2.2. The exact Beltrami regularity hypothesis

The target's use of El Emam–Sagman at 396–407 is valid for this spatially smooth family. The actual Theorem A permits local smoothness on an open subset \(\Omega\subset\mathbb C\), together with a global \(L^\infty\) bound. Thus reflection across the universal-cover circle need not be spatially smooth on the circle: take \(\Omega=\mathbb D\), and use the smooth lifted coefficient on every compact subdisk.

For finite \(p\), the theorem includes \(\|\mu\|_\infty N_p<1\). This restriction cannot be discarded. The source's explicit smooth-case remark takes \(p=2\), \(N_2=1\), for every derivative order and obtains holomorphic dependence into \(C^\infty(\Omega)\) under \(\|\mu\|_\infty<1\). On any relatively compact coordinate chart, the continuous inclusions from \(C^\infty\) into each fixed finite-order, finite-\(p\) Sobolev space then give the finite local Sobolev assertions used in the target. This checks the precise implication supporting its wording, rather than treating every \(p\) as directly admissible in one application of Theorem A.

Reflection is a real-linear operation on coefficient data and is compatible with real-analytic parameter dependence. Its local complexification is what is used for the holomorphic-parameter theorem. The target explicitly distinguishes these operations at 401–407.

### 2.3. Circle preservation, deck groups, and normalization

The reflected coefficient is symmetric under circle reflection. The normalized solution therefore commutes with that reflection by uniqueness of the normalized Beltrami solution, hence maps the unit circle to itself and the disk to itself. For the reference deck transformation \(\gamma\), invariance of the coefficient makes
\[
\gamma_x=f_x\circ\gamma\circ f_x^{-1}
\]
holomorphic on the disk. Its inverse is holomorphic as well, so it is a disk Möbius transformation. It is determined by the images of three distinct interior points. The correspondences \(f_x(z_j)\mapsto f_x(\gamma z_j)\) give its coefficients real-analytically, as the target states at 408–413.

The stable punctured surface has a complete finite-area hyperbolic uniformization and a non-elementary deck group. In particular one can choose three hyperbolic elements with distinct attracting fixed points. The roots are simple, so their continuations are real analytic. Because the marked conformal class is fixed, the resulting marked representations are conjugate. The unique Möbius map sending the three chosen attracting points to the corresponding reference triple is precisely the conjugacy and depends real analytically. This supplies the explicit descent to the fixed \((X,P)\) in target lines 414–422.

Finally the marking eliminates an automorphism isotopic to the identity relative to the stable marked set. Near the seams and marks the identifications are holomorphic; Cauchy's formula differentiates their spatial derivatives. The nonzero derivative's modulus and its local phase normalization are real analytic. The analytic cap-coordinate and radius assertions therefore follow. No residual regularity or group-normalization gap was found.

## 3. Transmission and energy: exact agreement with the blind proof

Let \(t=\log|w|\) and \(f_{i,a}=-\operatorname{Re}(\delta_a\log w_i)\) be the blind proof's harmonic seam displacement. The exact conversion to the target's notation at 436–459 is
\[
h_a=U_a,\qquad
y=-\lambda_i t,\qquad
V_{i,a}=-\lambda_i f_{i,a},\qquad
ds=\lambda_i\,d\theta.
\]
Thus
\[
\int_{\Gamma_i}V_{i,a}\,ds
=-2\pi x_i(DF(x)a)_i,
\]
and the cap equation \(h_a=c_{i,a}-\partial_yV_{i,a}\) is the same as
\[
U_{a,b}=\frac{a_i}{2x_i}-Nf_{i,a},\qquad N=|D_\theta|.
\]
Since \(y\) points from core to cap, the target jump
\[
\partial_yh_a|_{\mathrm{cap}}-\partial_yh_a|_{\mathrm{core}}=V_{i,a}
\]
is exactly the blind jump after applying \(\partial_y=-\lambda_i^{-1}\partial_t\). The signs and scale factors agree.

The actual Proposition at 513–562 defines \(\mathcal E\) using the Dirichlet integral over the entire punctured surface, and defines a second cap Dirichlet form \(\mathcal D(V_a,V_b)\). Its identity is therefore not a core-only formula. Conformal invariance of the disk Dirichlet integral gives
\[
\int_{D_i}\nabla h_a\cdot\nabla h_b
=\langle N^{3/2}f_{i,a},N^{3/2}f_{i,b}\rangle,
\]
and
\[
\int_{D_i}\nabla V_{i,a}\cdot\nabla V_{i,b}
=x_i\langle N^{1/2}f_{i,a},N^{1/2}f_{i,b}\rangle.
\]
Accordingly its
\[
\pi\,b^{\mathsf T}DF(x)a
=\mathcal E(h_a,h_b)+\mathcal D(V_a,V_b)
\]
is precisely the frozen blind identity (E6). Both positive Fourier terms occur, with the correct coefficients.

The target's active-end expansions at 473–496 give constants plus exponentially decaying nonconstant terms. Its inactive-cusp expansion at 497–510 gives \(h=O(Y^{-1})\), \(\partial_Yh=O(Y^{-2})\), and exponentially decaying angular derivatives. Since the cusp density is comparable to \(Y^{-1}\), the unit-normal derivative is \(O(Y^{-1})\), and multiplication by the circle length \(O(Y^{-1})\) gives the claimed \(O(Y^{-3})\) polarized boundary term. The Dirichlet and core \(L^2\) integrals are finite. Both Green identities therefore pass to the complete ends.

Symmetry follows from the actual polarized identity. At zero quadratic energy the core \(L^2\) term and the positive-area core force \(h=0\); continuity and zero gradients force it to vanish on the caps, and its limit \(a_i/(2x_i)\) gives \(a=0\). This verifies positive definiteness. The potential and segment-integration proof of global injectivity at 564–583 are then correct.

**Disposition of the early suspicion:** the blind calculation warned against dropping seam energies. The original source includes them and passes this exact comparison. No omitted-term defect should be recorded against this manuscript.

## 4. Every remaining A step

| Target anchor | Fresh mathematical check |
|---|---|
| 590–641, peripheral cyclic cover | The finite-area hyperbolic punctured surface exists for every stable type. A primitive peripheral parabolic subgroup has quotient \(\mathbb D^*\). Its distinguished cusp lift has degree one, so the projection extends at zero with nonzero derivative. Lift the punctured disk first in that cusp neighborhood and continue by the subgroup lifting criterion. Schwarz's lemma gives the stated radius bound. This also covers the three-marked sphere and once-marked torus. |
| 617–640, normal families and kernels | The lifted maps fix zero and remain in \(\mathbb D\); a positive derivative lower bound gives a nonconstant univalent limit. The covering projection is locally biholomorphic, including at the filled center. Two alleged projected preimages yield overlapping nearby image neighborhoods by the argument principle, contradicting the original embeddings. The same argument proves disjoint limit interiors. Compact inverse neighborhoods give inclusion in the kernel; normal limits of inverse maps prove maximality. All claimed kernel and omission statements follow. |
| 643–677, support function | The nonnegative cost coordinates control every zero-weight face. The upper and lower semicontinuity arguments are valid also at zero. Compact-simplex slack proves openness of the strict support intersection. Convexity, homogeneity and coordinatewise downward closure are correctly derived. |
| 679–720, collar | The fresh primary collar statement has the exact width used. Doubling a geodesic boundary gives the even smooth metric \(dt^2+\cosh^2t\,du^2\). Restricting the disjoint double collars gives disjoint inward half-collars, also with cusps. The integral \(\int_0^w\operatorname{sech}t\,dt=\arctan(\sinh w)\) gives exactly the printed radius factor and its uniform small-length limit. Widths below \(w\), followed by a limit, justify any endpoint issue. |
| 729–746, peripheral length and area | The cylinder collapse is an explicit length-nonincreasing retraction. The boundary class in the hyperbolic double has translation length \(\ell_i\). The annulus Cauchy–Schwarz estimate has the correct modulus convention and factor \(\ell_i^2m\). |
| 748–778, arbitrary competing disks | The same small coordinate disks lie in their own competitor and canonical cap and hence in no other competitor. The Riemann map puts the inner curve between circles of radii \((\varepsilon/R_i)(1+o(1))\); annulus-modulus monotonicity requires no outer-boundary regularity. The canonical truncated area has exactly the same logarithmic divergences. Cancelling them yields the bound \(\kappa\), with inactive cusp area already included. |
| 781–813, properness and realization | Uniform collar collapse excludes all zero-coordinate escapes over compact subsets of \(K\). Normalized total squared length and the defect exclude unbounded escape. The image is open and closed in connected \(K\). Closed analytic disks admit simultaneous slight enlargement; canonical cap closures supply all points after surjectivity. Uniqueness is asserted for the canonical representative, not for arbitrary disk domains. |
| 815–834, recession corollary | From \(x_0\cdot F\leq x_0\cdot U\) and the defect, the printed lower bound is correct. Homogeneity and continuity supply its limit even when \(a\) has zero coordinates. The zero vector is handled directly; the Cesàro integration is valid on every ray from \(x_0>0\). |

The cyclic-cover argument is a different complete route to the radius bound than the genus-by-genus bounds in the blind proof. The explicit covering/lifting map above establishes why it works in all the same stable cases. No unsupported exclusion of a small topology is needed.

## 5. Nonauthor check of the parent's graph reconstruction

All six mathematical sections of BLIND_GRAPH_IMAGE.md pass.

1. The collar enlargement has the exact arclength-to-conformal-height conversion. The full collar constant is now freshly checked from McMullen. The fixed smaller-width estimate already suffices for uniform collapse.
2. The combined flag-incidence map is injective, including two distinct rows for a loop edge. Thus \(\sum_vB_v^{\mathsf T}DF_vB_v\) is symmetric positive definite. The pulled-back potential has gradient \(G\); the segment identity proves injectivity.
3. The support and summed-defect identities use the exact equality \(x\cdot G=\sum_v(B_vx)\cdot F_v\). No zero local weight contributes a false strict inequality; at least one local weight is nonzero for every nonzero global nonnegative weight. Vanishing edge coordinates make both incident radii vanish, while finite upper bounds also prevent compensation. The compactness and open/closed-image arguments are valid.
4. The explicit map \((x,c)\mapsto((e^{G_e(x)}c_e)_e,(e^{G_l(x)})_l)\) has the printed inverse. Dividing real twists by integral twists on both sides is the stated parameter convention; no further quotient is silently introduced.
5. The homotopy \((y,c)\mapsto((1-t)y+ty_*,c)\) stays in \(K_\Gamma\) by convexity and retracts both spaces onto the same phase torus. If a tangent frame changes by \(\alpha_h\in\mathbb C^*\), the local radius changes by \(|\alpha_h|^{-1}\); an edge log coordinate changes by \(-\log|\alpha_h\alpha_{h'}|\), and its phase by the inverse product of the two unit phases. The preferred \(y_*\) changes by the same translations. These exact transformations commute with the homotopy. Permutations preserve \(x_*=\mathbf1\); combining permutations with these frame maps gives equivariance for finite holomorphic automorphisms, with no freeness assumption. Therefore the homotopies descend to the stated quotients.
6. The proof of nonproperness using A alone is correct. Along \(x=t\mathbf1\), the defect bounds the sum of output logs from below, and individual upper bounds give lower bounds for every coordinate. A subsequential finite log limit exists and satisfies the support equality for \(\mathbf1\). Its exponential lies in the full nonzero fiber, and the escaping length sequence lies over a compact convergent target sequence. The limit lies outside \(K_\Gamma\).

Thus the parent's derivation does not require the large-length disk theorem B for its graph nonproperness conclusion. This is an actually verified alternative derivation of the exact conclusion, not a proposed conditional replacement theorem.

## 6. Actual Theorem C and Corollary 6.1

The actual C proof at 949–1062 agrees with that graph derivation. The Hessian, support, defect and properness steps at 955–1000 pass for loops and legs. The seam relation \(w_hw_{h'}=c_e\) is an orientation-reversing circle isometry because both arclength factors are the common \(\lambda_e\). The normalized inverse cap derivatives give the tensor \(c_er_hr_{h'}\), so the output modulus and phase recover exactly the length vector and twist.

The fixed upper coordinate bounds exhibit excluded points in the full fiber and prove that the image is proper as a subset. At 1016–1044, the shared phase-torus contraction and its intrinsic positive rescaling commute with the frame transformations just computed. This proves the claimed equivariance and finite-quotient homotopy equivalence. No assertion that a finite quotient still has fundamental group \(\mathbb Z^E\) is made. For the fixed labelled fiber, both source and target have contractible modulus factors and phase torus \(T^E\), giving the stated group.

For varying marked components, Mondello's joint analytic inverse and the local cap construction vary in the Teichmüller parameters. The total coordinate map is the identity on those parameters and on phases, with invertible length block \(DG\). Its local derivative is block triangular with invertible diagonal blocks. This justifies the local analytic inverse onto the open image over the base. The preferred modulus vector at \(x_*=\mathbf1\) varies continuously; the intrinsic ratio used in the positive rescaling is unchanged by frame transition functions. Therefore the fiberwise homotopy patches over the base and descends under the stated finite symmetries.

The actual nonproperness argument at 1046–1061 uses the positive-weight case of B for the distinguished differential whose characteristic regions are precisely the prescribed punctured disks. The parent's A-only argument independently verifies the same conclusion. In the actual application every active flag has positive normalized weight along \(t\mathbf1\), so the limiting disk-family hypothesis is met. A homeomorphism onto its image is proper to that image by continuity of its inverse; the convergent full-fiber sequence proves failure of properness to the unrestricted target. The separately identified M1 correction to the differential's uniqueness predicate is described below; the broader pole-data uniqueness assertion is not a dependency of this C verification.

Corollary 6.1 at 1064–1083 gives the correct additional check for prescribed full external domains. Necessity follows by recovering the unique length vector and phases from the tensor moduli and external radii. Its canonical external domains must then equal the prescribed ones. Conversely those exact equalities allow the recovered canonical cores and seam phases to perform the requested gluing. A scalar radius equality is used only to recover \(x\); the domain equality is retained explicitly. Both directions and the uniqueness clause pass.

## 7. Additional direct primary-source readings in this comparison

### El Emam–Sagman

Actual machine-readable source read:

    /tmp/paper2_source_audit/ElEmamSagman_src/extracted/main.tex

Freshly recomputed SHA-256:

    acbc6173784fb5fe9c749244ddc3474f1996b89a3ee4f6a0002681071e94ff61

Theorem A and its definitions were read at lines 199–215; the explicit \(C^\infty\) remark at 423–425 was read. This is arXiv 2410.06175v2, as recorded by the source worker's successful retrieval. The actual theorem allows local regularity on an arbitrary open \(\Omega\) and retains the global coefficient bound. Section 2 above supplies its exact application and accounts for reflection at the disk boundary.

### McMullen

Actual author PDF read:

    /tmp/paper2_source_audit/McMullen/source.pdf

Freshly recomputed SHA-256:

    aee144d8363fec9f134883cfe39af684eb12adc306ac0ecbc3405be9fdf90423

Printed pp. 22–24, one-based PDF pages 27–29, were read through freshly extracted text. Theorem 2.18 has width \(\operatorname{arsinh}(1/\sinh(\ell/2))\), embedded collars, and disjointness for disjoint geodesics. Theorem 2.20 supplies the cusp compatibility. No claim is made that this reviewer newly viewed these PDF pages visually; the source worker separately recorded that visual check.

Mondello's actual published Theorem 5.4 and cusp-stratum discussion were already independently read before the freeze, as documented in the frozen record. No additional target-independent source result was assumed from a prior audit.

## 8. The separately reported M1 correction and the C dependency

After the A/C comparison had been written, the parent reported the separately confirmed M1 finding: pole coefficients alone do not characterize a unique Jenkins–Strebel differential when characteristic annuli are allowed. The parent, source worker, and B reviewer checked the fixed-four-punctured-sphere counterexample obtained from Liu's height theorem. This reviewer does not relabel those other workers' primary-source checks as its own.

The exact five-change CORRECTION_PROPOSAL.json, timestamped 2026-12-07T01:02:15.111184+00:00 and explicitly still a proposal when read, was subsequently read in full. C01 and C02 place the disk-only characteristic-domain property inside the uniqueness predicate. C03 states the same restriction in the cited proof. C04 gives the fixed-surface annulus-height counterexample to the unrestricted predicate. C05 records the correction. These edits do not change Theorem A, the graph incidence argument, or Corollary 6.1.

For the scoped C check, the precise dependency is the convergence to the disk-only extremal family used in B's proof. The broader pole-data uniqueness sentence is unnecessary: the graph nonproperness conclusion already follows from the independently checked A-only argument in section 5, and the source's invocation of B along \(t\mathbf1\) uses only that distinguished disk family. The proposed uniqueness restriction therefore preserves the exact C conclusion and its required limiting object. This is not a whole-paper pass or a dismissal of M1; M1 is a mandatory statement correction in the separately assigned B/Proposition 5.1 scope.

## 9. Scope and final disposition

Theorem A has both the frozen statement-only reconstruction and this separate source comparison. Theorem C and Corollary 6.1 have a nonauthor check of the parent's reconstruction plus literal comparison to the target proof. These are same-model mathematical checks, not formal or different-model certification.

No manuscript file was edited. No build or target-PDF page inspection was performed by this worker in this comparison. The source worker's documentary McMullen URL finding and historical-credit review are separate tasks. The entire B extremal theorem is not recertified here merely because its target proof was visible during a contiguous read; the B worker owns that independent source-aware proof and its exposure record.

**Mandatory mathematical changes found in this scoped comparison: none.** An optional pinpoint citation to El Emam–Sagman's smooth-case remark would make the finite-\(p\) route easier for a reader to check, but the stated smooth application is already valid by the exact source result above and is not recorded as an unmet proof gate.
