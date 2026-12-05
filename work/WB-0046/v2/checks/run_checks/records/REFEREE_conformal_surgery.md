# Fresh referee report: Grothendieck’s conformal surgery

**Referee:** GPT-6 Astra Pro. A separate reasoning-effort setting was not exposed. No human check.

**Date:** 2 December 2026. **Classification:** targeted referee reading, source comparison, and exact calculations after reading the proofs. This is **not** an independent statement-only reproof, and it is not formal verification.

**Independence:** This referee did not author the submitted manuscript, its new finite-jet proof, or its proof repairs. The initial mathematical reading was completed before consulting any previous audit. Earlier audit records have not been used as evidence in place of the checks reported here. Communication with the revising author concerned objections and proposed revisions; the author retained responsibility for the manuscript.

**Files reviewed:** `papers/conformal_surgery/VOL_IV_B_COMBINATORIAL_papers_conformal_surgery.tex` and its input `VOL_IV_B_COMBINATORIAL_papers_finite_cap_jets.tex`. The full first-pass snapshot had SHA-256 `a501d2fd91aeb42e444e78b080bbe5d66f922ca26c20d669474d03454c48e365` and `1bf341ef87365b5b06d9f8bde69a492025d7a9628bca33960fae8fc75ff33065`, respectively. The final frozen revision and PDF are recorded separately in `final_revision_check.json` when the final pass is complete. These hashes identify precisely what a check covers; an earlier check is not automatically transferred to a later file.

## 1. Recommendation and mathematical assessment

The mathematical material warrants one substantial paper. Its organizing object is the system of canonical caps obtained from infinite grafting on a fixed pointed conformal surface. The radius domain, finite local determination, unequal-length sewing fibers, failure of isotopy descent, and collar response ask different natural questions about that same construction. The combined treatment is considerably more useful than isolated short papers on each counterexample.

I found **no unresolved fatal mathematical gap** in the full first pass or in the substantive additions subsequently checked. The finite-jet argument, including the finite linear reconstruction, survives the detailed divisor, pole-order, coordinate-change, and low-order checks described below. The support function’s strict inequality, the stronger nonholomorphicity statement for every positive continuous strictly monotone radial coordinate, and the compact-torus Bergman-disk obstruction are also valid in the stated scopes.

Two precise gaps were found in the displayed arguments of an earlier published source, Fırat (2023a), rather than in the manuscript’s own proof. The revised manuscript explicitly limits the WKB attribution and explains those gaps. Its limiting theorem is supported by its own extremal argument and by correctly scoped classical inputs, so it does not depend on either deficient source inference.

**Final recommendation: acceptable in the revised form identified below.** The final text comparison, all-page PDF inspection, and final patch checks are complete. All numbered points in this report are resolved. This recommendation has the limitations stated in the attribution and source-audit sections; it is a same-model AI referee assessment, not human or formal verification.

## 2. Audience, contribution, and boundary with prior work

The principal audience is researchers in Teichmüller theory and complex projective structures, with a second audience in geometric function theory and the geometry of closed string field theory. Concrete uses include determining which systems of numerical local-coordinate radii occur, understanding the fibers left after keeping only sewing tensors, and knowing when finite local data determine a global boundary-length vector.

The closest prior inputs have distinct roles.

- **Mondello (2011, Theorem 5.4 and §5.5)** supplies canonical infinite grafting and the analytic inverse with prescribed boundary lengths, including mixed cusps. **Theorem 5.12**, numbered 5.13 in the attached preprint, already gives the differential form of the fixed-surface Jenkins–Strebel degeneration. The merged paper must not claim this differential limit as new. It now credits it explicitly.
- **Arbarello and Cornalba (2010, Theorem 33, Lemma 35, Theorem 36, and equation (9))** supply the classical weighted extremum and its equality statement. The support function is built from a classical extremal problem. The contribution is its relation to the canonical finite-length radii, the exact image and energy argument, and the stated consequences. The strict coupling follows efficiently from the classical equality case and the identity theorem; its proof does not constitute a new existence theorem for Strebel differentials.
- **Hadasz and Jaskólski (2004, §3)** and **Fırat (2023, Appendix B)** already identify a Liouville-action derivative with logarithmic mapping radii. The paper correctly avoids presenting the existence of an action interpretation as a discovery. It proves an arbitrary-genus positive polarized identity and uses this to obtain the global image.
- **Fırat (2021)** supplies the hypergeometric three-string vertex and Gamma-function radius. The useful new work in the two-cusp specialization is the global branch choice, strict radial behavior, exact inverse range, and the obstruction for the natural complex structure. A general branch formula in the original source does not by itself prove these global assertions.
- **Costello and Zwiebach (2019)** construct hyperbolic string vertices and discuss the long-boundary Strebel picture. Their vertex collar bound is not a bound on the existence of the canonical infinite grafting used here. **Yu (2026)** concerns geometric chains of vertices. Neither contextual source was treated as proving the present finite-jet or exact-image statements.
- **Ghosh and Gupta (2025, Theorem 1.1)** place grafting in broader signed spaces of meromorphic projective structures. **Monti (2024, Theorems A–B)** gives a geometric bordification of grafted closed surfaces of genus at least two by rescaled convergence to half-translation surfaces. The latter is a different geometric limit from the fixed-pointed-surface limit of individual cap domains considered here.
- **Radnell and Schippers (2006, §6, Theorem 6.7)** prove holomorphic sewing for varying quasisymmetric riggings. That does not make the hyperbolically selected radial tensor holomorphic in the natural finite-dimensional Teichmüller structure. **Kra (1990, Appendix III)** and **Hinich (2006, Corollary 1.1 and §§2.1–2.3)** likewise require the local/global scope of plumbing-coordinate assertions to be kept explicit.

The manuscript now credits the four prior component publications, including the stronger finite-jet replacement of the earlier entire-cap theorem. I opened the supplied public TeX and matched the inherited main statements; the current merged proofs were read directly, rather than accepted by citation to those publications.

Independent searches used the field’s terms “mapping radii,” “conformal radii,” “nonoverlapping domains,” “extremal decomposition,” “infinite grafting,” “finite jet,” “projective connection,” “Liouville action,” “hyperbolic string vertices,” and “sewing,” together with current 2025–2026 searches. The classical nonoverlapping-domain literature is a real proximity, not an irrelevant keyword match: for example, Fedorov’s author abstract describes an extremal product of conformal radii with moving poles (1981; English version 1984). This reinforces the need to credit the extremal problem as classical. No searched external source was found to state the present fixed-surface finite-jet recovery, full radius-image theorem, toric-fiber description, or cubic fixed-surface isotopy obstruction. That is a bounded literature assessment, not an exhaustive priority certificate. Sources found only through secondary search snippets were not used as mathematical authorities.

## 3. Mathematical checks

### 3.1 Analytic dependence, transmission, and the energy identity

I read the regularity proof and the subsequent transmission calculation in full. The seam metric has the required matching first derivatives: the hyperbolic expression is `sec²(y)|dζ|²` and the cap expression is flat. This is enough for the stated C¹,¹ transmission framework; the proof does not silently assume global smoothness across the seam.

The amended analytic-dependence proof chooses smooth real-analytic Fenchel–Nielsen representatives, fixes the collar scaling, and uses the normalized Beltrami theorem with `p>2` chosen so that `k N_p<1`. That inequality is a real hypothesis of El Emam and Sagman’s Theorem A. Interior regularity, the finite-point reconstruction of deck transformations, and Cauchy coefficient integrals around filled punctures justify the coefficient dependence actually used. The family clause is expressed in local marked-normalization charts; it is not asserted on a coarse quotient as a global coordinate chart.

In the polarized identity I checked the linear cap term, the relation between its circle mean and `DF`, and the orientations in Green’s formula. The factor `π` in `π bᵀDF(x)a` is consistent with the chosen squared-length variables. The core term contains `2∫_M h_a h_b`, and positivity uses the nonempty positive-area hyperbolic core. Stability is therefore a used hypothesis. The identity gives symmetry and positive definiteness; it does not imply a sign for every mixed partial derivative. The manuscript makes this distinction.

### 3.2 Exact radius domain and escape arguments

The peripheral-cover bound was checked at the puncture, not just on the punctured disk: the lift extends with degree one at the center, and Schwarz plus normal families provides the finite upper bound and compactness needed later. A nonconstant limiting disk map is injective by the argument principle. This excludes the unjustified use of arbitrary locally uniform limits as embedded disks.

The continuity proof for the support function includes zero-weight faces. The collar enlargement estimate makes collapse uniform when a coordinate length tends to zero. In the annular area estimate I checked the divergent terms and their cancellation before passing to the puncture limit. The strict positive defect follows from the core area, and the upper bound is consistent with Gauss–Bonnet.

The surjectivity argument treats both ways that a positive length vector can leave compact subsets: approach to a coordinate face and escape to infinity. The first is excluded by collapse, the second by the normalized support inequality. This is a genuine properness argument into the strict support domain. It does not confuse properness to the image with properness to the unrestricted tensor target.

For the disk characterization of the image, the distinction between radii and disk shapes is retained. The result says which numerical vectors are realized, not that any given embedded disk system is canonical.

### 3.3 Strebel boundary and strict support coupling

The positive-weight caps cannot collapse along an extremizing sequence because their weighted logarithmic cost would tend to minus infinity. A subsequential normal-family limit is a disjoint pointed disk system. Equality in the classical weighted extremum identifies it with the characteristic domains. For a zero-weight mark, a noncollapsed limiting disk would give an open set disjoint from all positive-weight characteristic domains, contradicting the empty interior of their complement. This proves the claimed collapse without asserting Hausdorff convergence of boundaries.

The additional strict inequality has a short valid proof. Put `c=a+b` and use the `c`-extremal domains. Equality in `H(a+b)≤H(a)+H(b)` forces each nonzero weighted subfamily to be extremal. On one shared positive domain, the corresponding quadratic differentials differ by a positive scalar; the meromorphic identity theorem extends that scalar relation globally. Comparison of all double-pole coefficients, including zeros, makes `a` and `b` proportional. This proves strict subadditivity off positive rays, hence strict convexity on the normalized nonnegative simplex. The product obstruction uses the individual coordinate suprema and the strict inequality for two distinct coordinate directions. It is valid across any nontrivial partition of active marks.

### 3.4 Graph image and toric fibers

I checked loop incidence: a loop has two distinct flags, so it contributes twice in the relevant vertex vector. The incidence map is injective on the edge/external-leg variables, making the graph Hessian positive definite. The support and escape arguments carry over with those multiplicities.

For unequal-length sewing, the minimization on each fixed signed-difference slice has bounded sublevels by the recession estimate. Lower semicontinuity supplies a minimizer, and the derivative tending to minus infinity at a coordinate face excludes a boundary minimizer. Strict convexity gives uniqueness, and the implicit function theorem gives the analytic inverse. The product description and contraction of signed differences then yield the fiber-preserving deformation retraction.

The statements distinguish a labelled fiber from a finite stabilizer quotient. A coarse quotient fiber need not be a vector space, and the quotient fundamental group is not automatically `Z^E`. This distinction is correctly preserved.

### 3.5 Finite cap data and linear reconstruction

This was the main target of the additional scrutiny. Write a normalized cap coordinate as `h`, its local squared logarithmic derivative as `q=(h'/h)²`, and the projective coefficient as

`P = S(h) + A(h'/h)²`, with `A=(1+x)/2≥1/2`.

If two normalized coordinates agree through degree `N`, their difference is `O(z^(N+1))`. The Schwarzian and squared logarithmic derivative differences are `O(z^(N−2))`. Thus, when the distinguished coefficients `A` agree, the global difference of the two connections is a section of `K²(2P)` whose vanishing order as a section is at least `N`. The degree is `2κ`; the stated stronger jet bound certainly forces it to vanish.

When the distinguished coefficients differ, the normalized connection difference gives a global quadratic differential `Q`. The local identity is converted to the sextic

`R = (q²P − q q''/2 + 5(q')²/8 − c q³) dz⁶`.

I checked its coordinate transformation directly with arbitrary functions in the accompanying symbolic calculation. The Schwarzian terms cancel, so it is a genuine section of `K⁶(6P)`, of degree `6κ`. Its local vanishing order is at least `N`; hence `N>6κ` annihilates it.

The remaining contradiction is not an unsupported assertion that the quadratic differential has no zeros. At a zero of order `m>0`, the reconstructed connection would have double-pole coefficient `−m(m+4)/8`. At a simple pole, the coefficient is `3/8`. Neither is compatible with a canonical marked coefficient at least `1/2`; an unmarked singularity is excluded because the projective connection is holomorphic there. Therefore `Q` has no zeros and has a double pole at every mark. Its divisor would force `κ=0`, contrary to stability.

The finite linear reconstruction deserves a separate check: a competing solution of the linear system need not itself be a canonical projective structure. The proof does not require that. One compares that algebraic solution with the one known canonical solution, forms the same global quadratic and sextic differentials, and uses only the canonical connection’s allowed coefficients for the local contradiction. This is enough for uniqueness of the linear solution. The data through degree `N` determine the Laurent coefficients needed through degree `N−3`; the claimed finite system is consequently available from the stated jet.

The exact seven-jet calculation on the three-marked sphere recovers all four linear unknowns with full rank. A separate two-jet negative control gives identical normalized second coefficients for different distinguished positive lengths. Thus the test is capable of rejecting a false low-order rigidity claim.

The unstable example has been correctly restricted to the logarithmic/projective model on the twice-punctured sphere. It is not described as an existing canonical negatively curved core. The least sufficient stable jet order remains open, as the paper says.

The later compact-torus proposition is also sound: in an affine coordinate on the universal cover, the canonical projective coefficient is lattice-periodic. A centered round cap forces it locally to be `A/(z−z0)²` with `A>0`; the meromorphic identity theorem extends this to all of `C`, contradicting periodicity. The compact-torus Bergman metric is a positive constant multiple of the flat affine metric, so its balls below the injectivity radius are exactly the excluded embedded round disks.

### 3.6 Explicit four-punctured capping and nonholomorphicity

I checked the two-cusp specialization of the hypergeometric formula, the Wronskian nonvanishing needed for the developing map, the continuous phase from the zero-length limit, and the choice of adjacent half-plane geodesics. The Gamma duplication formula has the stated normalization. The monotonicity proof via the digamma integral and the cosine transform has the correct sign: integration against the positive second derivative produces the positive `(1−cos)` expression. The endpoint radius and the exponential small-length asymptotic agree with the resulting range. The Jacobian of the tensor polar coordinates is `2r³r'`.

For nonholomorphicity, the normalized angle is `θ=2πτ/ell`. Rotation translates the unnormalized twist by `s ell/(2π)`. Wolpert’s symplectic formula makes this a symplectic flow, with Hamiltonian differential `−d(ell²/(4π))` in the convention used. If the capping coordinate were holomorphic, this circle of transformations would be holomorphic and symplectic, hence WP isometric. Brock–Margalit’s theorem makes the isometry group countable, including the four-punctured case; the nontrivial continuous circle is impossible.

The strengthening to every positive continuous strictly monotone `h(ell)e^(iθ)` is justified. Such a radial map is injective onto an open annulus. If it were holomorphic, it would be biholomorphic onto that annulus and would pull back the same rotations, giving the same contradiction. No differentiability of `h` has been smuggled into this argument.

### 3.7 Analytic plumbing, cubic coefficient, and fixed-surface isotopy

The analytic family is constructed before its formal expansion is used. On the central nodal curve, the line bundle of degree `(1,0)` has `h⁰=2` and `h¹=0`. Grauert’s theorem, with the correction checked, gives a local bundle of sections and the required normalized meromorphic coordinate. The node relation forces the announced pole orders of its Taylor coefficients. This supplies the analytic justification for comparing a formal series with the actual sewn four-point coordinate.

I regenerated the coefficient equations directly from the plumbing transition, rather than entering the paper’s triangular equations. The stated cubic coefficient is recovered, and arbitrary quartic input coefficients cancel. An exact Möbius-germ plumbing gives the control cross-ratio `t/(1+t/4)²`. A tensor-only cubic coefficient fails the negative control.

The isotopy obstruction is genuinely on one fixed Riemann surface. A balanced pair and an unbalanced pair are chosen with the same radius product; the cubic gap is nonzero. Their sewing families are analytic beyond the full cap circle, so there is a phase on that circle where the cross-ratios differ. Taking the unbalanced sewn surface as the fixed surface, equality of its raw-cut tensor with the tensor of its complete-hyperbolic geodesic representative would reconstruct the balanced sewn surface, contradicting the cross-ratio difference. Merely producing two different surfaces with one tensor would not suffice; the proof includes the needed additional argument.

The nontoric analytic cut, the full-cap groupoid equivalence, and the nonalgebraicity of the fixed cut-class component were checked separately. For the last, the slope and pure-group calculation produces a punctured disk; the finite-puncture compactification theorem for algebraic curves then rules it out as an algebraic curve in the claimed sense.

### 3.8 Welding scope and boundary regularity

The local rectifiable-bank argument uses finite radial length to localize a Jordan domain, and then the Hardy-space boundary theorem supplies positive finite derivatives and absolutely continuous arclength coordinates. The inverse absolute continuity is needed and is justified; composing the relevant monotone AC maps is legitimate here.

The Cantor example shows why graph rectifiability is insufficient. The power-fold example has one-bank quasisymmetry but fails the distinct common-tip ratio condition. Marshall–Rohde and Lind explicitly require both. The positive-area seam example uses Bishop’s existence theorem together with removability of a hypothetical rectifiable seam. It does not infer nonunique welding merely from nonremovability, the incorrect shortcut identified in the literature by Younsi.

### 3.9 Collar equation, signs, oscillation, and fixed constants

The outward-curvature convention was checked explicitly. Under `g'=e^(2u)g`, the geodesic-boundary requirement gives `∂_n u=k_g`; the interior equation is `Δ_g u=e^(2u)−1`. The uniqueness argument and the positive-curvature comparison have the correct maximum-principle sign. Constant inward-width cuts have positive outward acceleration in this convention, so they increase the metric.

The first boundary variation is `a−a''`, with derivatives in old arclength. The derivative of the identification does not affect the first variation because the initial conformal factor is zero. Rupflin’s coercive Neumann result applies with the convention reconciled.

Both every-surface oscillation arguments were read. The exact collar mode `e^(−kt)(k−tan t)` solves the linearized equation; the cutoff residual is exponentially small. Its negative value at the oscillation minimum beats the bounded base contribution, while the area identity supplies positivity somewhere. The energy/Fourier argument is consistent with the same conclusion.

For the fully specified `N=10000`, `epsilon=10^(−14)` example, I checked the disjoint collar bound, cutoff estimates, nonlinear comparison function, boundary errors, and final strict inequality. The exact rational budgets were independently recomputed. The main left error is `100000003/10000000000<0.011`, the remaining error is less than `10^(−12)`, the bulk margin is `−9971/25`, and the endpoint bound has coefficient `−2999`. This verifies the actual specified example, not merely an unspecified sufficiently small perturbation.

## 4. Points raised and author’s responses

| ID | Place and issue | Author’s answer / revised text | Referee disposition |
|---|---|---|---|
| R1 | Unstable finite-jet example could be read as a canonical hyperbolic cap on a twice-punctured sphere. | Restricted to a logarithmic/projective model; the scope section expressly disclaims a nonexistent negative-curvature core. | **Resolved.** Exact revised example/scope read. The divisor obstruction at `κ=0` remains a valid sharpness observation for the model. |
| R2 | Fırat (2023a), published pp.11–12, equations (2.18)–(2.19): double-pole dominance for each fixed length does not yield a uniform `O(lambda²)` accessory bound. | Added the explicit shrinking-neighborhood calculation and qualified the prior result as a WKB derivation; retained independent limiting inputs. | **Resolved.** For `c lambda^n/z`, `n>2`, a neighborhood of radius proportional to `lambda^(2−n)` still has double-pole dominance. The objection is to the inference, not to the limit theorem. |
| R3 | Fırat (2023a), equation (2.16): subtraction assumes the same nonzero solution of two different Fuchsian equations. Local monodromy conjugacy classes do not imply this. | Added the exact missing premise in the WKB-scope remark; canonical existence/uniqueness attributed to Mondello. | **Resolved.** Checked the published PDF as well as attached source before raising the point. |
| R4 | Analytic cap coefficients and family dependence need the quantitative Sobolev hypothesis and a filled-puncture argument. This was a targeted check of an author-identified clarification. | Chose `p>2` with `kN_p<1`; used interior normalization and Cauchy coefficient integrals; expressed family dependence in marked-normalization charts. | **Resolved.** The amended proof matches the primary theorem’s hypotheses. |
| R5 | Classical extremal result, zero weights, and the exceptional three-puncture type needed one reliable source with exact scope. | Replaced the previous split attribution by Arbarello–Cornalba, Theorem 33 p.150, Lemma 35/Theorem 36 p.155, equation (9) p.123. | **Resolved.** All listed statements and equality hypotheses read directly. The equation is on p.123, not p.122. |
| R6 | Published versus preprint Mondello numbering and energy expression. | Used published Theorems 5.4/5.12 and distinguished preprint 5.13. | **Resolved.** Published p.663 fixes the suspect preprint expression by retaining the tangential derivative whose circle mean vanishes. No published error is charged. |
| R7 | Ghosh–Gupta appeared in the bibliography without a clear contextual use. | Added a contextual sentence tied to Theorem 1.1; added Monti A/B with its closed-surface scope. | **Resolved.** Both cited statements read. Neither is used as an unverified proof premise. |
| R8 | The full main statements were scattered and the proof overview duplicated. This was a known issue already being repaired before this referee’s first pass. | Main statements moved to Section 1; one section titled “Proof overview.” | **Resolved.** Final Section 1 contains all eleven full statements A–K and Section 2 is the sole Proof overview. This is not claimed as a new referee discovery. |
| R9 | Primer Props 2.6–2.7 state the full mapping class group, while the manuscript uses its pure congruence subgroup. | Author asked to make the branch-point/reduction-modulo-2 inference explicit. | **Resolved.** The final proof on PDF p.51 states the branch-point/reduction-modulo-2 inference explicitly. |
| R10 | The four prior component papers require explicit credit; the cap paper’s main theorem is lettered A. | Added a prior-publication paragraph; author notified to use Theorem A rather than Theorem 1. | **Resolved.** Final PDF p.4 cites Theorem A of the cap paper and the lettered theorems of the other components. |
| R11 | New strict support coupling, generalized radial nonholomorphicity, and Bergman-torus obstruction are strengthenings and must not inherit checks automatically. | Full proofs supplied in the revised manuscript. | **Accepted after direct check**, as detailed in §§3.3, 3.5, 3.6. |
| R12 | Final PDF p.3 question table can imply uniqueness of arbitrary admissible embedded disk systems from radii. | Author requested to say “canonical cap system” explicitly. | **Resolved.** Final p.3 says “canonical cap system”; directly reinspected after the patch. Theorem A already had the correct qualification. |
| R13 | After the whole-cap theorem became Corollary 9.5, literal references on pp.33 and 62 still called it a theorem. | Author agreed to change the literal prefixes. | **Resolved.** Final pp.33 and 62 say Corollary 9.5, and p.62 separately says Theorem D; both pages directly reinspected. |

## 5. Source audit and its limitations

`primary_source_checks.tsv` and the equivalent JSON contain one row for **every bibliography entry** in the reviewed revision: 39 entries. They record the exact theorem/section/equation or source label, the use matched, the scope limitation, URL, local source path where one exists, and SHA-256. `source_manifest.json` also records the relevant supplied historical transcription hashes. No external source or source extraction is copied into this audit deliverable.

“Verified” in that table means **opened and matched for the cited use**. It does not mean that every theorem in the source was re-proved, or that a contextual 2026 paper received a full independent referee audit. In particular, Monti and Yu were checked for their contextual main statements, whereas the technical inputs from Arbarello–Cornalba, Mondello, Beltrami regularity, Grauert, Wolpert, Rupflin, and the welding sources received the additional hypothesis/proof checks indicated in their rows.

The historical citation has a distinct status: the supplied transcription was checked, but this referee has not claimed an independent reading of all handwritten scans. The author separately checked the Bergman convention against the primary supplied transcriptions of scans 064–066, together with the doubts and change log; this was not an independent fresh handwriting/image reading. Historical phrasing must retain that provenance distinction. The mathematics of the torus proposition is independent of it.

## 6. Reproducible calculations

The delivered `referee_calculations.py` was written after the proof reading. It is a targeted exact check, not an independent proof and not a certificate for the analytic/global arguments. It requires Python 3 and SymPy. The saved expected standard output is `referee_calculations_output.json`.

It was rerun in a new directory initially containing **only that script**, with the command:

```text
python referee_calculations.py
```

The exit status was 0, standard error was empty, and standard output matched the delivered JSON **byte for byte**. The script SHA-256 is `17ecace4a36d63e775733cf03ea634099bfdbbff21ce505e16eb6960a6a9e1f0`; the output SHA-256 is `021cbcb008692b97cbd56b3e784035ebf0e13c08eb373cb5139c7c2c47c3ffd5`. The exact run record is in `referee_rerun_record.json`.

| Check | Result | What it can and cannot establish |
|---|---|---|
| Local projective expansion through constant term | PASS | Checks the first cap-coefficient algebra. |
| Sextic covariance under arbitrary coordinate change | PASS | Checks the global tensor transformation identity; not the divisor theorem itself. |
| Genuine seven-jet linear recovery on the three-marked sphere | PASS; matrix rank 4 | Tests recovery from ODE-generated coefficients, including the unknown distinguished coefficient. |
| False universal two-jet rigidity | EXPECTED FAILURE | Same normalized second coefficient occurs for different positive lengths. |
| Cubic coefficient from generated plumbing equations | PASS | Checks the formal coefficient and cancellation of quartic germ data. |
| Exact Möbius-germ plumbing control | PASS | Compares against an independently available exact cross-ratio. |
| False tensor-only cubic coefficient | EXPECTED FAILURE | Detects dependence on higher cap-germ data. |
| Fixed nonlinear collar budgets | PASS | Checks exact rational margins used in the specified example. |

## 7. Reading coverage and final gate

The first-pass snapshot was read in full, including every statement, proof, example, remark, scope paragraph, and bibliography entry. The finite-cap-jet input was read separately in full. Coverage by contiguous source blocks is recorded in `proof_reading_coverage.tsv`; final labels/pages and file hashes are added once the author freezes the revision. The source checks, calculations, and written arguments above give the substance of the check rather than a bare “read” mark.

The additions checked after that pass are the strict support inequality and product obstruction, the full finite linear reconstruction, the revised analytic-regularity/family proof, the generalized radial-coordinate obstruction, the unstable-model qualification, the torus proposition, the WKB-scope remark, the updated literature distinctions, and the own-publication credit paragraph.

**Closed final gates:** the full frozen text diff, final main-statement placement and source locators, every-page visual inspection, and the final three changed-page checks. The final addendum and exact hashes identify the accepted version.

## References used for the referee’s conclusions

Full bibliographic metadata, links, locators, and checked-source hashes are in the per-entry source table. Central references are Arbarello and Cornalba (2010), *Jenkins–Strebel differentials*, pp.115–157; Mondello (2011), *Riemann surfaces with boundary and natural triangulations of the Teichmüller space*, pp.635–684; Fırat (2021), *Hyperbolic three-string vertex*; Fırat (2023a), *Bootstrapping closed string field theory*; Hadasz and Jaskólski (2004), *Classical Liouville action on the sphere with three hyperbolic singularities*; Grauert (1960, 1963); Wolpert (1983), *On the symplectic geometry of deformations of a hyperbolic surface*; Brock and Margalit (2007), *Weil–Petersson isometries via the pants complex*; and Rupflin (2021), *Hyperbolic metrics on surfaces with boundary*. Each assertion above points to its specific locator, rather than relying on these titles alone.

## Initial final-PDF pass (before the two minor patches)

The frozen PDF with SHA-256 `115948b45e48883539a4381efd74bb0f9fcfe2b757be6faa304cd93010efdee5` has **66 pages**. I looked at every rendered page, 1–66, and read the complete 748-line source diff against the first-pass snapshot, plus the finite-jet-input diff. All main statements A–K are complete in Section 1; there is one prose “Proof overview,” Section 2. The LaTeX log has no warnings, undefined references, or overfull boxes. No clipped equation, broken glyph, overlap, or illegible page was found. The page-by-page observations are in `pdf_page_inspection.tsv`. Only R12 and R13 require a final wording/type-reference patch; the final altered pages will be checked against this inspected version.

The exact-mode error in this inspected source is `O(k² exp(−kδ))`, both in its residual bound and its negative-point estimate. That bound is directly valid for the fixed cutoff and sufficient. No sharper-bound claim was used in this referee check.

## Final acceptance addendum

The author made exactly the three requested wording/type-reference edits and no mathematical change. I checked the complete final source diff. The accepted files are:

| File | SHA-256 |
|---|---|
| `VOL_IV_B_COMBINATORIAL_papers_conformal_surgery.tex` | `a4e7327ac523fc24bf7241bad54ad082b48cbaf3f59487b73abf2e766c3b85e2` |
| `VOL_IV_B_COMBINATORIAL_papers_finite_cap_jets.tex` | `da9d59f2da732e316d18c8503a58ec09541e717b65d8b3bb9c45e7489ec9b316` |
| `VOL_IV_B_COMBINATORIAL_papers_conformal_surgery.pdf` | `94e8d051a86a58c43b4bfab3a1630d64530c3a02f9a393a88c952b97b697fe23` |

The final PDF remains **66 pages**. A page-by-page comparison of extracted text and rendered pixels shows changes only on pages **3, 33, and 62**. I directly viewed all three changed final pages; the corrections are present and the pages remain clean. The other 63 final pages have identical rendered pixels to the pages already visually inspected. `final_patch_comparison.json` records every page’s before/after pixel hash, the rendering scale, and the exact changed-page list. The final build log again contains no LaTeX warnings, undefined references, or overfull boxes.

The eleven main statements, A–K, appear in full in Section 1. The sole Proof overview is Section 2. The label inventory covers 72 statement environments, and the proof inventory covers 57 explicit proof environments; arguments inside examples and prose are included in the contiguous full-reading record. All 39 bibliography entries have a checked-use row, with the historical transcription limitation clearly marked. The exact calculation rerun and its negative controls pass in the recorded sense.

**All referee points R1–R13 are resolved. I found no remaining mathematical objection or production defect in these exact files.** The manuscript is suitable to proceed under the user’s stated AI-publication model. This report does not certify exhaustive priority, numeric conditioning of jet recovery, or a fresh handwriting reading, and must not be relabelled as a statement-only independent reproof.
