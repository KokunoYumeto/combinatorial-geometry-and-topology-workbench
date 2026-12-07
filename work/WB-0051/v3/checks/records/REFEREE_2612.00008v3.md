# Separate whole-paper referee report — hexagon:2612.00008, corrected version 3

## Result and exact scope

**The complete corrected mathematical manuscript passes this separate whole-paper read. No additional manuscript correction is required by this referee.** The mandatory uniqueness-scope correction M1 / S02-M01 is now correctly present in both defining predicates, its proof citation, and an explicit fixed-surface counterexample. The documentary McMullen repair P1 / S02-D01 is exact in both affected record fields. This is a whole-source mathematical referee disposition for the identified candidate, not an administrative declaration that the parent’s paper-level record, independent-proof, build or page gates are closed.

Reviewer: `/root/trace_source_audit`, a separate GPT-6 Astra Pro worker. The reviewer did not author or insert the five proposed manuscript literals. This is an informed nonauthor referee read: the reviewer had earlier read v2 for the source audit and had independently verified the Liu scope defect. It is not described as a blind proof reconstruction. Exact mode and effort selectors are not separately exposed to this worker.

Checked candidate:

- File: `next_version/canonical_caps_conformal_radii.tex`.
- Size: **66,932 bytes, 1,433 lines**.
- SHA256: **`dcb338322bbdaa79caf9971769015129542f56f82626d013c8f9075fc36706b0`**.
- Title: **Canonical caps are determined by their conformal radii, which fill the strict support domain**.
- Source read in full, in contiguous displayed ranges **1–200, 201–400, 401–600, 601–800, 801–1000, 1001–1200, 1201–1433**. Every proof was read before opening the completed A/C comparison, correction precheck and explicit-example comparison records for this referee pass.
- Exactly **20 named mathematical units and 19 numbered equations**, checked below in their source/printed order. The new explanatory counterexample is separately checked after that table. There are now **18 citation occurrences and 8 bibliography entries**; the eighteenth occurrence is Liu Theorem 3.1 in the new counterexample.

The full-source read includes all hypotheses, the three announced theorems, proof overview, supporting lemmas, full proofs of A–C, examples, naturality/quotient statements, scope paragraphs, historical provenance and bibliography. No later paper was opened for an audit, and no manuscript edit was made by this reviewer.

## Thirty-nine units, interleaved in printed order

Line numbers below refer to the exact corrected candidate, not to the deposited v2. “Pass” records an actual mathematical check of the stated unit and its dependencies in this manuscript.

| Order | Printed unit | Current TeX location | Points checked | Disposition |
|---:|---|---|---|---|
| 1 | Equation (1), squared-length variables | 96–98 | `lambda_i=sqrt(x_i)` and `ell_i=2pi lambda_i` give the circumference and all subsequent factors of `2pi` and `x_i`. The domain is the positive orthant. | Pass |
| 2 | Equation (2), support function | 111–118 | Competitors are embedded pointed open disks, mutually disjoint and avoiding every other marked point. Zero weights and `H(0)=0` are compatible with the later positive-support extremum by shrinking and inserting disks. | Pass |
| 3 | Equation (3), strict support domain | 119–122 | The quantifier includes nonzero weights on every boundary face of the nonnegative cone. Openness is proved later by compact-simplex slack, rather than presumed from an infinite intersection. | Pass |
| 4 | Theorem A, exact radius domain | 124–143; proof 782–814 | Finiteness and continuity of H, nonempty convex open K, analytic positive-definite Jacobian, potential, injectivity, properness, surjectivity and closed-analytic-disk realization all follow from the checked lemmas. Uniqueness concerns the canonical representative. | Pass |
| 5 | Equation (4), main defect bound | 135–137; proof 723–780 | The constant is `kappa=2g-2+n`, obtained by dividing the core area `2pi kappa` by the common `2pi` in the annular comparison. Positivity comes from simultaneous collar enlargement. | Pass |
| 6 | Theorem B, every large-length limit | 162–179; proof 924–968 | Normalization is by total squared length, with positive support J. The bounded nonnegative cost gives positive-radius lower bounds on J; extremal equality identifies the limit. Empty-interior complement forces all zero-weight disks to collapse. The recession conclusion includes `a=0`. The corrected distinguished differential is precisely the one used. | Pass |
| 7 | Equation (5), graph data | 195–202 | Every edge variable occurs at both flags, including two distinct flags of a loop; each leg occurs once. `x dot G=sum_v(B_v x) dot F_v` follows exactly, and zero-active contributions are zero. | Pass |
| 8 | Equation (6), tangent tensor | 209–213; proof 1023–1031 | Boundary relation `w_h w_h'=c_e` and the normalized inverse coordinate derivatives give the scalar tensor `q_e=c_e r_h r_h'`. Both modulus and phase transformations are checked. | Pass |
| 9 | Theorem C, exact graph image | 215–232; proof 983–1083 | Hessian pullback, injectivity of the combined incidence map, support/defect properness, phase inverse, strict image bounds, natural deformation retraction, finite quotients, varying normalization, and both properness statements are proved. The labelled-fiber fundamental group and finite-quotient qualification are consistent. | Pass |
| 10 | Equation (7), flat cap metric | 344–347 | The punctured unit disk coordinate has flat cylindrical metric `x_i |dw_i/w_i|^2` and circumference `2pi sqrt(x_i)`. The puncture is an infinite cylindrical end in this metric. | Pass |
| 11 | Lemma 3.1, analytic variation and seams | 349–435 | The collar rescaling preserves the complex coordinate; smooth cutoffs give local smooth parameter representatives. The exact local/global hypotheses of El Emam–Sagman apply. Reflection, local complexification, deck normalization and Cauchy differentiation supply the fixed-surface cap maps. Matching first jets imply `C^{1,1}`, with the asserted one-sided derivatives. | Pass |
| 12 | Equation (8), seam model | 370–375 | For `zeta=u+iy`, `w=exp(i zeta/lambda)` is holomorphic, the core density is `sec^2 y`, and the cap density is 1. Their log densities have equal value and first derivative at zero; their second normal derivatives are 1 and 0. | Pass |
| 13 | Equation (9), variation functions | 442–446 | `c=a/(2x)`, `V=lambda Re(delta log w)` and `y=-lambda log|w|` use fixed conformal coordinates for the parameter derivative. The logarithmic variation extends through the common simple zero. | Pass |
| 14 | Equation (10), cap variation and center | 451–454 | Differentiating the cylindrical metric gives `h=c-partial_y V`; the derivative of the inverse coordinate at the center gives `V(p)=-lambda DF a`. The signs agree with the specified normal direction. | Pass |
| 15 | Equation (11), seam mean | 458–460 | Harmonic mean value and `ds=lambda dtheta` give `2pi lambda V(p)=-2pi x DF a`. | Pass |
| 16 | Lemma 3.2, transmission equations | 462–512 | Differentiating the curvature equations gives `(Delta-2)h=0` on the core and `Delta h=0` on caps. Active Fourier expansions and inactive cusp expansions make all stated integrals finite and eliminate the truncated end terms. | Pass |
| 17 | Equation (12), normal jump | 470–473 | Differentiation of matching first derivatives along the moving seam gives `partial_y h_cap-partial_y h_core=V`. The jump of second normal derivatives is exactly the required 1; metric velocity/normal factors cancel. | Pass |
| 18 | Proposition 3.3, positive energy identity | 514–563 | Both cap Dirichlet contributions are present. The two polarized Green identities cancel the seam pairing and give the Jacobian. Zero total energy forces h to vanish using the positive-area core, then forces every length variation to vanish. | Pass |
| 19 | Equation (13), polarized identity | 527–530 | The coefficient is exactly pi: `pi b^T DF a = E(h_a,h_b)+D(V_a,V_b)`. The first Dirichlet integral is over core and caps; the mass integral is only over the core. Symmetry and strict positivity follow without deleting a boundary/shape term. | Pass |
| 20 | Corollary 3.4, potential and injectivity | 565–584 | Closedness on the convex orthant gives a potential. Its Hessian is DF. Integrating the positive quadratic form along the segment between two points proves global injectivity, and the analytic inverse theorem gives the local inverse. | Pass |
| 21 | Lemma 4.1, peripheral cover | 591–642 | The primitive peripheral parabolic cover is a punctured disk, with degree-one extension at its cusp. Schwarz gives the exact upper bound. Nonconstant univalent limits project injectively by the overlap/argument-principle contradiction. The inverse-map argument proves the full pointed-kernel assertion and disjoint limit interiors. | Pass |
| 22 | Lemma 4.2, continuity on faces | 644–678 | The nonnegative cost infimum gives both semicontinuity inequalities, including at a=0. Finiteness, convexity and homogeneity follow from the disk bounds. Compact-simplex positive slack gives openness of K. | Pass |
| 23 | Lemma 4.3, collar enlargement | 680–721 | Doubling uses the even smooth Fermi metric and preserves cusps. Disjoint inward collars enlarge every cap. Their exact conformal height gives the uniform own-length collapse, independently of other coordinates. | Pass |
| 24 | Equation (14), quantitative collar bound | 684–687 | `integral_0^w sech(t)dt=atan(sinh w)` and `sinh w=csch(pi sqrt(x_i))`; division by lambda gives the stated exponent. Smaller widths and a limit justify the maximal-width endpoint. | Pass |
| 25 | Proposition 4.4, area defect | 723–780 | Cylinder collapse is length nonincreasing and preserves peripheral classes. The boundary geodesic supplies their length lower bound. Arbitrary competitor disk boundaries require no extra regularity. Their annular logarithmic terms cancel the actual truncated cap areas, leaving kappa. | Pass |
| 26 | Equation (15), annulus area | 743–746 | In the unit-period cylinder of height m, Cauchy–Schwarz gives `area>=integral(length of horizontal loop)^2 ds>=ell^2 m`. This uses the same modulus convention as the reduced-modulus comparison. | Pass |
| 27 | Corollary 4.5, recession | 816–835 | The support inequality gives the upper bound. The defect and `F_i<=U_i` give the displayed lower bound. Homogeneity and face continuity give the limit, and integration/Cesaro means give the potential quotient. | Pass |
| 28 | Proposition 5.1, weighted extremum | 842–904 | Corrected exhaustive punctured-disk predicate matches Liu 3.4. Circumference/reduced-modulus scaling is exact. The four-puncture double cover treats (0,3), including zero weights, radius factors and strict equality. Inserting zero-weight disks after shrinking gives equality with H. | Pass after M1 correction |
| 29 | Equation (16), asymptotic cost | 930–932 | With `b_i=U_i-F_i>=0`, subtracting `J(a)=a dot U-H(a)` gives exactly `H(a)-a dot F`; homogeneity scales the defect by T. The sign and upper constant are correct. | Pass |
| 30 | Equation (17), graph Hessian | 987–989 | Applying the chain rule to the sum of pulled-back potentials gives `sum B_v^T DF_v B_v`. Every nonzero vector has a nonzero flag image, so the quadratic form is positive. | Pass |
| 31 | Equation (18), graph defect | 1007–1009 | Summation of component defects uses the exact dual incidence identity. At least one active contribution gives strict positivity; `sum kappa_v` is a valid upper bound. | Pass |
| 32 | Equation (19), fiber retraction | 1039–1042 | The segment to `y_*=G(1)` stays in K by convexity and fixes phases. It retracts the image and unrestricted fiber to the same phase torus; the intrinsic positive rescaling commutes with frame changes and finite label symmetries. | Pass |
| 33 | Corollary 6.1, external domains | 1085–1104 | Recovering x and phases from the numerical data proves necessity. Equality of each recovered canonical external domain with its prescribed embedded domain proves sufficiency. The domain equality is retained explicitly. | Pass |
| 34 | Example 7.1, one weight | 1112–1132 | The explicit slit map is univalent, has derivative 4, and pulls Q back to `-du^2/u^2`. Its disk/graph decomposition meets the corrected Proposition 5.1; the radius interval and monotonicity use A and B correctly. | Pass |
| 35 | Example 7.2, two weights | 1134–1157 | The Möbius map gives the two half-planes, each radius 1. Infinity is an excluded regular marked point on their separating trajectory. The support value 0 gives the strict product bound; varying one length with the other fixed gives each projection (0,4). | Pass |
| 36 | Example 7.3, orange limit | 1159–1218 | Both trajectory evaluations have the stated positive signs. The integrated square root gives a degree-one coordinate on each region. The sector power, branch, center value and derivative yield radius `4/(3 sqrt(3))`. Mark permutations preserve derivative moduli in the stated frames. | Pass |
| 37 | Proposition 7.4, finite obstruction | 1220–1257 | The containing-circle estimate leaves the stated annulus in the core. Its curves represent the boundary class. Extremal-length monotonicity and the area quotient have the correct directions; every rational/logarithmic bound giving the strict contradiction is correct. | Pass |
| 38 | Corollary 7.5, two tensor fibers | 1259–1275 | The separating supports add to `a log16`; the loop repeats the two equal weights and has support 0. C supplies exactly the punctured disks with endpoints 16 and 1, phase freedom and uniqueness. | Pass |
| 39 | Corollary 7.6, algebraic-curve obstruction | 1277–1295 | The surface classification forces a smooth finite-type algebraic curve with this fundamental group to be C*. Bounded holomorphic functions extend across both missing points there, whereas the punctured-disk coordinate is bounded and nonconstant. This proves the claimed absence of a biholomorphism. | Pass |

## Delicate proof steps checked independently in this read

### Analytic regularity, ends, and the full energy

The smooth-family application of El Emam–Sagman uses its actual local open set Omega equal to the covering disk, together with the reflected coefficient’s global bound below one. It does not need spatial smoothness on the reflection circle. The source’s smooth remark uses p=2 and N_2=1 for every derivative order. Continuous restriction from C-infinity to each finite Sobolev order on compact subcharts gives the manuscript’s local Sobolev conclusions. Reflection is real analytic in the real parameters; local complexification supplies the holomorphic-parameter input.

The deck maps are recovered analytically from three interior-point correspondences. The reference stable punctured surface has a non-elementary group, so three hyperbolic attracting points can be chosen distinct. They remain simple roots, and their normalization gives the analytic conjugacy when the conformal class is fixed. At the punctures the holomorphic identifications extend and their coefficients are obtained by Cauchy integrals. These points justify the specific objects later differentiated, rather than only an abstract Teichmüller parameter.

For the seam calculation, write `f=-Re(delta log w)`. The exact conversion is `V=-lambda f`, `partial_y=-(r/lambda)partial_r`, and `h=c-r partial_r f` on a cap. Consequently the manuscript’s E contains the cap h-energy, and D contains the cap shape-energy. With the prescribed outward normals, the first Green formula is `E=-sum integral V_a h_b`; the second is `D=sum integral V_a(h_b-c_b)`. The mean identity then gives `pi b^T DF a`. No core-only replacement has been made.

At an inactive cusp, h is `O(1/Y)`, its Y derivative is `O(1/Y^2)`, and its unit-normal derivative is `O(1/Y)`. Multiplying by the other variation and the truncation-circle length gives `O(1/Y^3)`. At active ends the nonconstant terms decay exponentially. Thus the complete-end integrations really converge. The cap mass of a nonzero constant would be infinite, and the manuscript correctly includes the mass term only on the finite-area core.

### Properness and the full large-length conclusion

The cyclic cover supplies one coordinate upper bound valid for every admissible disk. The collar supplies the opposite escape control: any own length tending to zero forces that radius to zero uniformly in the other lengths. An unbounded length sequence over a compact subset of K would, after normalization by its total squared length, produce an equality in a strict support inequality. This is the exact compactness argument required for global surjectivity; no coercivity assumption is left unstated.

For B, bounded total nonnegative cost gives lower radius bounds at every positive limiting weight. Normality then supplies embedded, mutually disjoint limiting disks. Dropping nonnegative zero-weight terms gives their weighted value at least H; shrinking and adding the missing active disks gives the reverse inequality. The strict equality case in the corrected Proposition 5.1 identifies these particular domains. An additional nonempty zero-weight limiting disk cannot fit into their empty-interior complement. This geometric exclusion, beyond the scalar cost estimate, proves collapse and the constant normalized-map limits. The whole sequence converges because every subsequential nonconstant limit is the same normalized map.

### Exceptional three-puncture descent and the new counterexample

For `z=w^2`, the positive double-pole weights at the branch marks multiply by four; the two preimages of 1 carry the original weight. The involution preserves the specified four-puncture data and hence the unique exhaustive disk system. At an unselected branch point its invariance removes the odd simple-pole term; a holomorphic invariant term descends to at most a simple pole. An invariant pointed disk quotients by its order-two rotation to a disk; paired disks over 1 descend to one disk. Pullback of a second exhaustive candidate contradicts the four-puncture uniqueness.

The radius relation at a branch point follows from normalized maps: squaring an odd upstairs normalized map factors through the squared disk variable, so `R_up^2=R_down`. At the unbranched preimages of 1, the coordinate derivative has modulus 2, giving `R_up=R_down/2`. With the actual weights, the upstairs objective is `2 sum a_i log R_i-2a_1 log2`. The last term is constant over competitors; both the maximum and strict equality therefore descend. This also covers zero branch weights.

The added unnumbered paragraph, lines 906–922, is correct independently of the precheck. The circle centered at 1/2 of radius 3/4 encloses 0 and 1, and excludes 2 and infinity. It is an admissible nonperipheral singleton on the fixed four-punctured sphere, whose complexity is 1. Liu 3.1 on p. 223 with all four circumferences 2pi and height 1 or 2 gives the two differentials with coefficients -1. Their intrinsic annular heights differ. Both have an open annular region beyond the prescribed punctured disks. This proves the need to place exhaustive disk domains inside the uniqueness predicate. It does not challenge the corrected predicate or its extremal equality theorem.

### Graph topology and naturality

Every variable has its own nonempty set of flag occurrences; different variables have disjoint flag-coordinate supports. Thus the combined B is injective, including loops. The phase relation is an actual orientation-reversing circle isometry because both flags have the same arclength coefficient lambda. G inverse recovers the length vector and the tensor phase recovers the toric twist.

For a tangent-frame change `e_h -> alpha_h e_h`, a radius scalar changes to `r_h/|alpha_h|`, and an edge tensor scalar to `q_e/(alpha_h alpha_h')`. Both y and the reference y_* undergo the same log translation, while the phase undergoes the corresponding fixed rotation. The interpolation commutes with these transformations. Label permutations preserve the all-ones length vector. The deformation therefore descends under the stated finite automorphisms, without a freeness assumption. It gives the claimed fundamental-group isomorphism on a finite quotient; it does not assert the quotient group is still Z^E.

Mondello’s joint analytic inverse supports varying marked normalizations, and the cap construction carries that parameter through the same local charts. The total map has identity base block, invertible length block DG and identity phase block. Its local inverse and the continuously varying intrinsic rescaling patch over the base. This checks both the fiberwise and the total-space claims actually printed.

Along `x=t*1`, every active flag has positive limiting normalized weight. B supplies positive finite limiting radii. The summed defect gives a support equality at the resulting finite log limit, outside K_Gamma. The convergent image sequence plus its limit is a compact subset of the unrestricted fiber with an escaping inverse sequence. Properness to the image and failure of properness to the unrestricted fiber are therefore both proved through their actual maps.

The external-domain condition has concrete content. In a local coordinate disk avoiding the other marks, the maps `f_0(zeta)=zeta/4` and `f_1(zeta)=zeta/4+zeta^2/16` are univalent on the unit disk, lie in the coordinate disk and have the same positive derivative 1/4. Univalence of f_1 follows by factoring its value difference: the additional factor cannot vanish because `|(zeta_1+zeta_2)/4|<1/2`. Their normalized maps differ, so their images differ by uniqueness of the normalized Riemann map. This supplies an explicit relation behind the manuscript’s statement that an arbitrary prescribed domain carries information beyond its one radius. Corollary 6.1 retains the exact domain equality needed after numerical inversion.

### Explicit examples and finite-type statement

I recomputed the two rational pullbacks and the sector derivative directly while reading the source, before consulting EXAMPLE_RECHECK.md. In the symmetric example, `m(0)=exp(2pi i/3)`, `m'(0)/m(0)=i sqrt(3)`, `v(0)=i`, `v'(0)=-3sqrt(3)/2`, and `U'(0)=3i sqrt(3)/4`. The square-root coordinate has one zero and no interior critical point, with common unit boundary modulus, so it is proper of degree one. The marked-surface convention includes an inactive regular puncture on the graph, as needed in the two-weight example.

For the obstruction, `16/9-7/4=1/36>0`, `3/2-7/5=1/10>0`, and `1024/21-4(22/7)^2=1360/147>0`. The lower logarithm bound follows by integration. The elementary strict bound pi<22/7 can be checked by integrating the positive function `x^4(1-x)^4/(1+x^2)` from 0 to 1; polynomial division gives that integral as `22/7-pi`. Thus all constants in the displayed contradiction have exact support.

For the algebraic-curve statement, the noncompact genus-g surface with k punctures has free fundamental group of rank `2g+k-1`; rank one gives g=0,k=2. Compact positive-genus possibilities do not have fundamental group Z. Hence the only finite-type algebraic candidate is C*, which cannot carry the pullback of the bounded nonconstant punctured-disk coordinate. The proof establishes the specific claimed absence of a biholomorphism, rather than merely naming two categories.

## Literal insertion and repaired-record check

After the full independent candidate read, I read CORRECTION_PROPOSAL.json, NONAUTHOR_CORRECTION_PRECHECK.md/.json and CORRECTION_INSERTION.json in full. I independently applied the five proposed replacements **in memory only** to the immutable v2 input. Every old literal occurred exactly once at its sequential replacement step. The result was byte-for-byte identical to the actual v3 candidate above. No sixth manuscript change is present.

| Change | Actual candidate location | Separate final disposition |
|---|---|---|
| C01 | 151–160 | Exhaustive characteristic punctured disks are inside the introductory uniqueness predicate; coefficients and simple-pole allowance are retained. Pass. |
| C02 | 843–850 | The same restriction is inside Proposition 5.1’s uniqueness statement. Pass. |
| C03 | 854–857 | The proof now says all characteristic domains are the selected punctured disks, exactly matching Liu 3.4. Pass. |
| C04 | 906–922 | The actual fixed surface, explicit circle, identical pole coefficients, different heights and source locator are all correct. Pass. |
| C05 | 1372–1377 | The version-3 note accurately describes the mathematical correction and the accompanying record repair, preserving the historical version-2 note. Pass. |
| C06 / record only | records/SOURCES.tsv, McMullen row | Both `citation` and `address` have the exact complete manuscript URL. All other fields and all other seven source rows are unchanged. Pass. |

Exact repaired URL:

`https://abel.math.harvard.edu/~ctm/papersbook.pdf`

The repaired `records/SOURCES.tsv` is 1,895 bytes, SHA256 `0fee892fb6c713c28e60da9c83dd7366101a52a4896b42f70e01cfa45d348a62`. A CSV-field comparison found exactly one changed row and exactly its two intended fields. The URL agrees with v3 line 1422 and the primary author PDF already retrieved and visually checked by this reviewer.

## Prior findings and credit reconciliation

The comprehensive source/credit record remains `records/SOURCE_AUDIT.md`. It distinguishes fresh primary checks from historical review claims and gives URLs, exact page mappings and source hashes. This final referee retains those boundaries.

| Recorded point | Final candidate disposition |
|---|---|
| M1 / S02-M01, unrestricted pole-data uniqueness | Corrected by C01–C04. The primary-source scope, fixed-surface counterexample, exceptional descent and all downstream uses have now been separately checked in the complete candidate. |
| P1 / S02-D01, damaged McMullen citation/address | Corrected in both intended record fields and freshly compared byte-for-byte with the manuscript URL. No collateral record edit. |
| Early suspicion of a missing moving-seam contribution | Resolved by the actual source: E includes the cap h-energy and D the cap shape-energy. The exact two Green identities agree with the completed A comparison. No omitted-term defect remains. |
| Liu’s standing restriction excluding (0,3) | Retained as a genuine source scope restriction; the manuscript’s explicit four-puncture descent supplies this case. No unsupported extension of Liu is used. |
| El Emam–Sagman admissible-p restriction | Accounted for by the source’s own smooth p=2 result on the disk, with the global reflected bound. No extra manuscript correction is needed for the stated smooth family. |
| Hadasz–Jaskólski Section 3 and Fırat p. 49 repairs from the earlier audit | Already present in v2 and retained; both have fresh primary-source checks. |
| Mondello seam/Green-identity and large-length antecedent credits | Already present and retained; exact cited theorem/section passages were freshly checked. The current text accurately states which image and pointed-domain conclusions it proves. |
| Cote 67 scan numbering | One-based PDF pages give the cited ranges; archive footers are one lower. Both readings were inspected. The preliminary range-extension suggestion was withdrawn. No locator correction is needed. |
| Hua editorial obstruction and removed working-file references | The objection remains credited and is proved explicitly here. The immutable editorial file confirms the argument’s presence. It alone does not establish individual authorship or the private removal request; neither historical claim is promoted to a new independently witnessed fact. The bibliography remains eight entries. |
| Prior research concern about Fırat’s pointwise-neighborhood growth inference | The exact quantifier issue is proved in SOURCE_AUDIT.md; the target credits a WKB analysis and proves its own limit. It does not depend on the questioned inference. Other historical source criticisms are not silently upgraded to fresh complete-source verdicts. |
| Full external domains versus their radii | The actual criterion preserves domain equality. The explicit local disk-map example above demonstrates why the single radius alone does not supply that equality. |
| Prior merged-review workbench URL hold and its additional-paper results | Their historical controlling prompt and merged scope remain recorded. They do not direct a rewrite of the current standalone or count as a fresh audit of a later paper. |
| Prior 235-assertion extra suite | Script unavailable in supplied/repository inventory; not rerun and not counted as current evidence. |
| Prior novelty/search counts | Historical only. The bounded new search and exact primary antecedents are documented without an exhaustive priority claim. |

The source title already gives the actual principal conclusion, so no title change is needed. The known-results paragraphs correctly credit inverse grafting, the fixed-boundary energy mechanism, action/radius differentiation, classical extremal disks and prior differential/common-length limits. The scope section limits the proved convergence to pointed kernels and radius collapse, without asserting a Hausdorff-boundary limit or a rescaling rate. The equal-length/toric-twist setup and the extra prescribed-domain condition remain explicit.

After the own full-source read I read the complete POST_FREEZE_A_C_COMPARISON.md (198 lines), complete NONAUTHOR_CORRECTION_PRECHECK.md, complete EXAMPLE_RECHECK.md, current CHANGES.md and the current working REVIEW.md. Their completed scoped mathematical findings agree with this read. The working REVIEW.md still contained its earlier in-progress table when opened; that is an administrative update for the parent, not evidence that these completed checks failed. This report does not relabel another worker’s reconstruction as this worker’s independent blind proof.

## Review of the new independent finite diagnostics

I read **all 140 lines** of `checks/independent_radius_diagnostics.py`, its run receipt, and all 46 result entries. I verified the actual script/result/stdout hashes against the run receipt. I did not perform a redundant new execution in this referee pass; the separately recorded execution is identified precisely below.

The diagnostics use actual definitions in several finite cases:

1. `disk_integral` differentiates and integrates Cartesian polynomial gradient products. For an even monomial `u^(2a)v^(2b)`, polar integration gives `Gamma(a+1/2)Gamma(b+1/2)/((a+b+1)Gamma(a+b+1))`, exactly the implemented moment. Odd moments vanish by symmetry. Its area and linear-energy controls both give pi.
2. The three explicitly listed harmonic polynomials independently have the listed Fourier coefficients. The code checks their Laplacians, forms `h=-r partial_r f` and `V=-lambda f`, and computes their nine polarized energy pairs directly. These are compared with `pi sum n^3` for h and `lambda^2 pi sum n` for V at lambda 1 and 2. Thus the expected Fourier coefficients are compared with differentiated Cartesian integrals, not with a second copy of the expected formula.
3. The first-mode contribution at lambda 2 is `pi+4pi=5pi`. Omitting the shape term or reversing its sign gives the two explicitly rejected false values.
4. Graph potentials are built from the actual flag lists before differentiation. A repeated loop flag gives Hessian 7 for the displayed local matrix, while discarding its second occurrence gives 2. The edge/leg example yields `[[5,1],[1,2]]` with determinant 9. These check the incidence multiplicities and chain rule in concrete positive-definite quadratic potentials.
5. The deliberately noninjective map `(edge,leg)->edge+leg` produces the null vector `(1,-1)` and zero determinant. This is a concrete diagnostic of why the actual proof needs injective B. The scalar zero-weight example has constant radius 1 and zero weighted logarithm, so it rejects the unsupported inference from scalar cost alone to collapse.

These are meaningful **finite algebraic diagnostics**, not computations of the actual hyperbolic cores. The polynomial cap variations are test data for the cap energy relations; the quadratic graph potentials are finite test potentials, not numerically reconstructed radius potentials. The code does not test the curvature PDE on an arbitrary core, analytic dependence, the universal support function, the Jenkins–Strebel existence theorem, whole-sequence convergence or a global image. The last scalar false control is deliberately not a geometric cap family. The manuscript’s full proof supplies the disjointness/empty-interior argument absent from that scalar control.

Recorded run: exit 0, empty stderr, SymPy 1.14.0, **46 checks comprising 41 exact identities and 5 rejected false controls**. Script SHA256: `3161614e3b87be61cb28b223e82a055849052434b9c47f530bb6b79c0e8b9ad9`. Result and stdout SHA256: `7d312f96c7bfd2c3dff0aac59211c9c5621d729f029ec8cb30096510a8f245a8`. Receipt SHA256: `85d55fe69452c5d7653f17fd6158918e9913ef5fdd6bd4cace60ad9f54407890`.

The original WB-0051 program’s separate unchanged fresh replay is already in this reviewer’s source-audit records and is not conflated with these new diagnostics. Its generated result exactly matched the historical 719-byte output. Neither program is credited as a proof of the global theorems.

## Evidence identities and boundaries

| Record read or compared | SHA256 |
|---|---|
| CORRECTION_PROPOSAL.json | `78f676e2907de3b69c5b0bdbefd5cf07612e22df837ebbff735613aef6e8c64a` |
| NONAUTHOR_CORRECTION_PRECHECK.md | `8a676c0d8c95b524191cfa5cd2053228fdac9112eae1cf261977e917a835e9e1` |
| NONAUTHOR_CORRECTION_PRECHECK.json | `121ab1b0b48995a15328975ea9e6f67e3a14c1d264a16b7575f63021521aa784` |
| CORRECTION_INSERTION.json | `51ff7774c62f50572a5391f579d4610f0d862859eeac0c8394ed33e38518bedb` |
| POST_FREEZE_A_C_COMPARISON.md | `12d9aff1e56963045999667ea74794d103dcca91ee1101575155fbd87cf81c4a` |
| EXAMPLE_RECHECK.md | `5fa040fdff74d76c70a36a57aa0413cc8c77725476e86c3f612aed3324946e50` |
| CHANGES.md | `117bb0b251ad3523ee98c3ac58b114ae46e7e35b1308848d336aec43641d45b3` |
| next_version.diff | `75f5c3aa35060206b639649803cc7fae252655a7888e481df14ba01c6d54e11b` |
| BUILD_RESULT.json | `1e1688ff234a60985819fa1f295a80d5584ef12f98734b7d2b47fbe1a1426d65` |

The build receipt names this exact source hash, three exit-zero passes, no overfull boxes and no undefined-reference warnings, and an 18-page PDF with SHA256 `8681c358fcf74b8adc63d4c2247b4c3aebb837b61cdb4c58eedaf72e433d5d8f`. This referee read the receipt; it did not itself build the candidate or visually inspect all of its PDF pages in this pass. Parent’s actual build and page-review records supply those separate gates.

Primary sources were directly checked earlier in this same worker’s source audit, with fresh versioned TeX before PDF where available and original cote 67 images. Hadasz–Jaskólski’s publisher full text remains unopened; the exact primary author-version section/equation check is explicitly recorded. The bounded novelty search does not certify exhaustive priority. The attribution/private-request limits and missing older extra suite remain documented. These limits are preserved, not converted into claims of completed checks that did not occur.

**Final referee disposition:** every proof and numbered unit in the exact corrected source has been read and checked; all five manuscript changes and the one source-record repair pass this separate final read. No new mathematical or literal defect requiring a manuscript change was found. Parent retains responsibility for completing the remaining audit records and declaring paper-level closure.

Report written UTC: 2026-12-07T01:13:54.086836+00:00.
