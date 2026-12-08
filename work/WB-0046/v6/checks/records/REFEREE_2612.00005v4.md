# Source-aware whole-paper referee: 2612.00005v4 candidate

**Verdict:** accept the final mathematical source after the recorded corrections. Every named unit, numbered equation and complete proof has been checked; no unresolved mathematical proof gap remains in this review's assigned scope. This is a whole-source mathematical referee report. Final PDF visual inspection and paper closure are separately owned gates.

Reviewer: **GPT-6 Astra Pro**, **ChatGPT Work**; reasoning-effort selector **not exposed**. Agent `/root/paper88_blind_one_cut`. Frozen at `2026-12-07T09:46:12.668379+00:00`.

## 1. Exact candidate and reading coverage

The source is `next_version/grothendiecks_conformal_surgery_finite_cap_data_one_cut.tex`, SHA-256 `9feaa8e02cb6450e07dfb5521d25ccc9f96163dc4b29f08332c37429d9677587`. It has **1430 actual lines**, including a final newline; `end{document}` is on line 1430. The supplied original has 1423 lines. The associated PDF bytes were hashed at `ee16393c7ac02f7c7af19ddcfc5cabe95c6b66f232e66afa849a1f3cbb4cd9f3`.

The entire actual source was read in contiguous ranges **1–265, 265–648, 648–982, 982–1224 and 1224–1430**, including proofs, overviews, definitions, examples, remarks, scope and bibliography. Earlier ranges were read on the corresponding preceding candidate; every later replacement was directly read and exact literal replay binds the reading to the final source. One attempted oversized final-range tool result was truncated before useful content; that range was subsequently actually read in the two smaller ranges listed above and is not credited from the failed request.

The review covers **27 named units, 36 labelled equations and all 20 proof environments**. The 63-unit table uses the root inventory's stable IDs and printed numbers, with this reviewer's own checks. Final line ranges were recalculated from actual source rather than copied from original-source metadata.

The independent B/C derivation was completed and frozen at `2026-12-07T09:06:08.817185Z`, before any target proof or prior-review exposure. Its Markdown SHA-256 remains `293df44ebe465bc5799483c81fe5eca9accbe15d5f1e8adf2ebe5001fa23b6f4`; JSON remains `47ed9a24bdd463cf69404b031bed79209665a2d5b400fad359440a03e853623f`. Before that freeze the sole target input was the statement packet with SHA-256 `a350527068aae568f0edffbe2f449e393122b3c7c02de3653d5b3993f9b054fc`. Later paper5 and current-paper work was explicitly source-aware. I have not read the fresh finite-cap worker's current blind proof, and my present A/additions check is not relabelled blind.

## 2. Findings, exact corrections and final delta

The **known K1** correction specifies that all characteristic domains of the intended Jenkins–Strebel differential are the positive-weight punctured disks, with complementary critical graph; its bibliography identifies the actual corrected public Radius v3. This known correction is separate from the newly discovered findings.

**M1, external reconstruction:** the original paragraph denied that the complete marked numerical data recover the full external-cap groupoid. The explicit inverse `s(y,0)` and the morphism maps in section 6 below refute that denial. The current88 repair and bounded paper5 successor repair were separately checked before insertion. My paper5 supplementary report verified its exact C18/C19 delta and visually inspected all 18 final pages. The original paper5 closure/source/PDF/review remain archived. That report's Markdown SHA-256 is `c0a3b5628f9bf9b1d7714099eec9536d0e7cafae02ebd3c9e35af81d14236d17`; JSON SHA-256 is `51c9263e959623b646ff9d364b2afb78068cf1321b7d93e1d5e25dc98744cddd`.

**M2, gamma-phase scope:** the original warning at line 180 immediately followed the reduced quotient, whose principal argument equals its proved continuous phase. The replacement identifies the reduced and unreduced quotients and their exact phase-to-radius map. Its complete proof and old/new literal are frozen in `GAMMA_PHASE_SCOPE_CORRECTION_ANALYSIS.md` and `GAMMA_PHASE_SCOPE_CORRECTION_PROPOSAL.json`. Root separately checked them before insertion at `2026-12-07T09:32:14.943165+00:00`. Every later phase formula already used the correct lift; no theorem or proof formula required alteration.

The two new citation repairs are the Fırat2021 published page range and fixed-v1 OwnCap locator. The historical Hua attribution remains present: the optional deletion proposal was declined and is not an applied change. The title/date/provenance precheck was frozen before insertion. The finding-stating title is warranted by actual Theorem A with its stated stability and selected-positive-cap hypotheses. The abstract, all theorem conditions, complete disclosure footnote, both CC0 statements, series wording and unrelated links survive. C11 adds the factual scope of M2 to the already checked single closing check sentence.

I reversed **all 11 accepted edits**, each new literal occurring once. Reversing C11 produces `be59c87a0ae83930ed5e10c0265132f998c52dfafe2edb5643d8175397ed8305`; reversing C10 as well produces `8e1b62d2ed8d88f56f642fd2ba32e02d0297b1d280b2c565dcc7e968eef24d35`. Reversing C04–C09 produces `afd01665a768041a829a7eebc0482a05dd77c2adb2cf65e95e263524552d7278`. Finally reversing C03 and accepted K1 C01/C02 reproduces the actual supplied source **byte for byte**, SHA-256 `1040da32f18a808ecf5101d212f8b530d6530137513028b92e68dfba03859f8f`. No unlisted source change is accepted from a summary.

## 3. Finite cap data: actual complete proof

For `κ=2g−2+n>0`, the actual collar develops as `i exp ζ`, with arclength deck translation ζ↦ζ+ℓ. The cap coordinate `w=exp(2πiζ/ℓ)` gives `i w^(−iℓ/(2π))`. The opposite exponent in my B derivation is related by the explicit Möbius map `f↦−1/f`; the Schwarzian and pulled-back hyperbolic metric agree. Thus

\[
 A_i=\tfrac12(1+\ell_i^2/(4\pi^2)),\qquad
 P=S(w)+A_i(w'/w)^2.
\]

The logarithmic cusp model gives `A_i=1/2`. The connection continues over the attached cylinders with the actual core holonomy; completing positive ends by funnels realizes the same Fuchsian quotient.

For `Q=q dz²`, a primitive of `sqrt(q) dz`, unique up to `±u+b`, has Schwarzian `q″/(2q)−5(q′/q)²/8`. Therefore

\[
 \mathcal R_c=(q^2P-qq''/2+5(q')^2/8-cq^3)dz^6
\]

is a sixth differential. The polynomial extends through zeros and has poles at most six, so lies in `K_X^6(6P)` of degree `6κ`. If it vanishes identically, an order-m zero or simple pole of q produces Schwarzian double coefficient `−m(m+4)/8`. At an unmarked zero this contradicts holomorphy; at a mark, m=−1 gives3/8, m=0 gives0 and m>0 gives a negative value, all incompatible with `A_i≥1/2`. The `cq` term cannot supply a double pole in these cases. Hence q would have only double poles at every mark and no zeros, giving `−2n=4g−4`, contrary to κ>0. This includes other cusp ends and complex comparison coefficients.

An `O(z^(N+1))` difference of derivative-one germs gives `O(z^(N−2))` differences in both differential expressions. With equal distinguished A, the connection difference belongs to `K_X²(2P)`, degree2κ, and has twisted zero order N. Thus N=2κ+1 suffices. With unequal A, divide the connection difference by their difference to obtain Q agreeing locally with `(h_1'/h_1)²` up to `O(z^(N−2))`. Substitution into the sextic gives `O(z^(N−6))`, hence twisted zero order N. At N=6κ+1 it vanishes identically and contradicts the stable obstruction. The distinguished coefficients therefore agree and the quadratic argument finishes.

For linear recovery, choose a reference connection and a basis of `H^0(K_X²(2P))`. Matching through `z^(N−3)` in `P−S(h)−A(h'/h)²=O(z^(N−2))` is linear in its coefficients and A. The actual canonical connection supplies a solution. Comparing any second complex solution with that one applies the same obstruction using inequalities only for the actual canonical connection; uniqueness is proved among all complex solutions, not assumed for a canonical subset. Recover each length as `2πsqrt(2A_i−1)` with the nonnegative root. Mondello's equivariant inverse-grafting theorem then fixes the marked core and every cap.

The scalar-germ/full-cap/forgetting corollaries use the actual coordinate maps: derivative normalization removes scalar factors, unit coordinates on the same pointed disk differ by rotation, and changing a positive length to zero contradicts equality of any retained positive full cap. The unstable example is expressly a projective control. On a torus, a round cap forces the lifted meromorphic connection to equal `A/(z−z0)²` globally by identity, contradicting lattice periodicity; small Bergman balls are those round disks.

The normalized jet and all active radii have explicit comparison maps. On a fixed active stratum, the jet recovers the lengths and hence all radii. Conversely the Radius diffeomorphism inverts all log-radii to squared lengths, reconstructing the cap and its jet. This supplies their mathematical relationship and avoids an unsupported claim that the presentations are unrelated.

## 4. One-cut radius: frozen-proof comparison and actual normalization

The marked coordinate sends centre/cusps to0,1,∞, with `z=rw+O(w²)`. For λ=ℓ/(2π), the actual cap-side developing extension gives

\[
 ds^2=\frac{\lambda^2|dw|^2}{|w|^2\cos^2(\lambda\log|w|)}.
\]

Its seam is |w|=1 of circumference2πλ. The unique rational three-pole connection has coefficients `(1+λ²)/2,1/2,1/2`; a candidate difference would be a quadratic differential with only three simple poles on the sphere and therefore zero. Direct Gauss-equation substitution gives the displayed solutions `y_±=z^a(1−z)^(1/2)F(a,a;2a;z)`, `a=(1±iλ)/2`. Conjugacy and nonzero Wronskian exclude real-interval zeros. The source Wronskian order gives iλ; my opposite order gives−iλ, both yielding the ratio-phase derivative `Θ′=λ/|y_+|²`.

The zero-balanced continuation has coefficient `g_λ=Γ(1+iλ)/Γ((1+iλ)/2)²`. Local uniformity in λ and positivity at λ=0 fix the lifted cusp limit `Θ→2A`, with `A=Im log g_λ`. The local-uniform logarithmic expansion is also the DLMF15.8.10 expansion actually read in my blind work; no pointwise-limit exchange is assumed.

Reflection is conjugation in the marked coordinate. The real segment adjacent to the cusp reaches its first peripheral axis at lifted phase `2A−π/2`. Therefore

\[
 w=\exp((\log D-i(2A-\pi/2))/(i\lambda)),\qquad D=y_+/y_-
\]

has unit seam and foot w=1. The source's lower-half-plane coordinate `U=e^(−2iA)D` is related to my upper-half-plane development by `f=−U`. Setting `ρ=U^(1/(iλ))` gives the adjacent band `e^(−π/λ)<|ρ|<1`; its unique axis is `|ρ|=e^(−π/(2λ))`. Thus `ρ=e^(−π/(2λ))w`. This proves the actual coordinate map to the published cylinder scale for every positive λ. The derivative gives `log r=(2A−π/2)/λ`.

The actual Fırat2021 printed3.30–3.34 use the same flat unit disk and selected geodesic scale; they are on printed22–24. Tadpole43 specializes to

\[
 e^{-\pi/(2\lambda)}
 [\Gamma(1-i\lambda)^2\Gamma(1+i\lambda)^{-2}
 \gamma((1+i\lambda)/2)^4]^{i/(2\lambda)}.
\]

Its continuous bracket logarithm is−4iA. The seam chooses its branch. Tadpole86 defines the derivative `|dz/dw|`; its torus `2πr` is transported by `u=exp(2πiz)`, whose derivative has modulus2π at the marked point. No name-based normalization is imported.

Duplication gives `g_λ=2^(iλ)G(λ/2)/sqrtπ` for `G(ξ)=Γ(1+iξ)/Γ(1/2+iξ)`, so `A=λlog2+φ(λ/2)` and `r=4exp((φ−π/4)/ξ)`. Subtracting digamma integrals gives `φ′=∫k(t)cos(ξt)dt`, `k=(exp(t/2)+1)^(−1)`. Twice integrating by parts, retaining `k′(0)=−1/8`, gives `φ′=ξ^(−2)∫k″(1−cos ξt)>0`. The analytic-log Stirling expansion on the allowed fixed sector gives limitπ/4. The sine-transform remark is also correct: pairing successive half-periods against the strictly decreasing kernel gives positive terms, with absolute convergence. Consequently

\[
 0<\phi<\pi/4,\qquad
 (\log r(4\pi\xi))'=(\xi\phi'+\pi/4-\phi)/\xi^2>0.
\]

The odd Taylor expansion gives the exact small constant16 and `O(ℓ²)` exponent error; the large endpoint is4. The derivative and endpoints yield the global real-analytic inverse.

M2 records the necessary precision: `Arg G=φ` exactly. The unreduced phase A is unbounded; changing it by2πm multiplies r by `exp(4πm/λ)`. At λ=2π/log2, principal replacement subtracts2π and divides r by4. This exact control was suggested by root and separately checked here; it is not labelled blind. The reduced quotient is not falsely said to wind.

The circle relation `w_+w_−=e^(iθ)` and actual derivative pushforwards give `q=r²e^(iθ)`, image `0<|q|<16`, inverse `ℓ=r^(−1)(sqrt|q|)` and circle-valued arg. The Cartesian determinant is2r³r′; logarithmic polar differential entries are2r′/r and1. The positive angle loop winds once; both target spaces retract to the same circle, proving the π1 assertion. Koebe uses the normalized map omitting1/h′(0) and gives the general weak bounds4 and16. The exact theorem makes them strict; the dual tensor is obtained by the explicit reciprocal map p=1/q. Squaring the radius gives the stated tensor cusp scale.

## 5. The source's complete generalized h argument

A continuous strictly monotone positive h has open interval image, so `h(ℓ)e^(iθ)` is injective onto an open round annulus, including allowed zero/infinite radial endpoints. Under the assumed holomorphicity, injectivity gives nonzero holomorphic derivative and holomorphic inverse. No derivative of h is assumed. Conjugate rotations and lift their isotopy from identity to obtain exactly

\[
 H_s(\ell,\tau)=(\ell,\tau+s\ell/(2\pi)).
\]

Changing the zero-twist section by a function of ℓ leaves this formula unchanged. The maps are global, mutually distinct upstairs for distinct real s, commute with the deck twist and are holomorphic in covering charts under that assumption.

The actual Wolpert source fixes unit hyperbolic arclength twist. It has `g=2Re h` and `ω(X,Y)=g(JX,Y)`; Lemma4.1 proves `ω(t_α,·)=−dℓ_α`. Thus `V=(ℓ/(2π))t_α` satisfies `ι_Vω=−d(ℓ²/(4π))`. Cartan's identity, equivalently direct pullback of `dℓ∧dτ`, proves global symplectic invariance. Holomorphicity plus symplectic invariance gives metric invariance because J and ω recover g.

The actual Brock–Margalit Main Theorem defines S_(g,n) with n punctures and includes S_(0,4): the extended mapping class group surjects onto the WP isometry group with kernel Z2⊕Z2. That group is countable. The uncountably many distinct H_s give the contradiction. Increasing and decreasing h and all specified endpoint types are covered.

My frozen independent proof reaches the same conclusion without that isometry-classification theorem. Its torus-cover coordinate, pure mapping-class transformations and explicit annulus force the incompatible inequalities `ℓ(y)²=4K/y`, K>0, and `ℓ(y)≤2π/y` for large y. These two source routes agree; post-exposure comparison is not counted as another blind reconstruction.

An étale morphism between smooth complex curves analytifies to a holomorphic local biholomorphism. Through identifications carrying the specified natural complex structures, it would make this same Q holomorphic and contradict the theorem. Transporting another complex structure by the real diffeomorphism is an explicit different identification and does not satisfy those hypotheses.

## 6. Strict support, external boundary and numerical reconstruction

The corrected Radius Proposition5.1 was actually read, including zero weights and the three-puncture descent. Its positive-weight disks attain the positive-weight maximum. Shrinking them and inserting small disks at zero-weight active marks proves equality of that value with the all-active supremum; it does not assert an all-active maximizer when no open complement remains.

For c=a+b, equality in support subadditivity makes the positive-a and positive-b subfamilies of the c-extremal disks extremal. Choose a_i>0. Uniqueness identifies the actual disk of Q_c with that of Q_a. Their pointed unit coordinates differ by rotation, so `(dw/w)²` agrees. Hence `Q_c=(c_i/a_i)Q_a` on an open set and globally by meromorphic identity on connected X. Pole coefficients give `c=(c_i/a_i)a` at every mark, including zero-a marks where Q_a has at most simple poles. Thus b=ta with t>0; homogeneity proves the converse. Shrinking the one-weight extremal disk and inserting others gives `sup_K y_i=H(e_i)`. A product across two nonempty coordinate sets could approach both individual suprema simultaneously, contradicting strict inequality for e_i+e_j. The single-active-mark case has no nontrivial partition.

Cutting actual geodesics gives equal-length banks. Canonical capping records full domains and the arclength boundary relation `w_hw_h'=c_e`. Conversely remove full cap interiors and sew paired boundaries. The signed Fermi metrics `dt²+cosh²(t)ds²` join smoothly. External boundaries remain geodesic, cusps remain complete, and the surface including its boundary is complete. Stable finite-type cores have finite area, preserved by finite sewing. Doubling across retained boundary proves uniqueness in the bordered conformal class. Labelled conformal morphisms restrict to core isometries, extend across canonical cylinders/caps, and compatible component maps glue. These restrictions/extensions are inverse on Hom sets and preserve identities/composition. Loops use distinct flags, empty edge sets require no sewing, and no-active components retain their complete cusped metrics.

Here are the exact numerical functors. Write `s_h=(ℓ_h/(2π))²`; P sums paired log-radii and retains external ones, D takes signed differences. The actual toric theorem is the diffeomorphism `(s,c)↦(PF(s),c,Ds)`. For complete marked numerical data in its admissible image, set

\[
 y_e=\log|q_e|,\quad y_l=\log r_l,\quad c_e=q_e/|q_e|.
\]

Equal lengths impose d=0. The inverse returns s(y,0), all canonical domains D_h(s(y,0)), lengths2πsqrt(s_h) and pairings `w_hw_h'=c_e`. Forgetting then reconstructing, or reconstructing then forgetting, gives the original object by uniqueness.

For a frame change `e'_h=a_he_h`, the actual maps are

\[
 r'_h=r_h/|a_h|,\quad w'_h=(|a_h|/a_h)w_h,\quad
 q'_e=q_e/(a_ha_{h'}),\quad
 c'_e=c_e|a_ha_{h'}|/(a_ha_{h'}),\quad y'=y-P\log|a|.
\]

Lengths and d stay fixed. For a labelled conformal map with `f_*e_h=A_he_h^{target}`, the formulas are

\[
 r_h^{target}=|A_h|r_h,\quad q_e^{target}=A_hA_{h'}q_e,\quad
 w_h^{target}\circ f=(A_h/|A_h|)w_h.
\]

The product of unit factors transports the phase. Inverse uniqueness and canonical-core uniqueness force exactly these reconstructed objects to be transported. The two functors keep the same underlying component map and are inverse on Hom sets. This proves their groupoid relationship.

Prescribed external domains impose `D_l(s(y,0))=D_l*`, or `D_l(s(y,d))=D_l*` on the full product. An isolated radius after other data are forgotten is a different projection: when another active coordinate is available, vary it in the open radius image, invert F and apply one-full-cap rigidity to obtain changed domains with that one radius fixed. With only one active coordinate its radius already determines the length. The corrected paragraph makes no universal numerical-insufficiency claim.

## 7. Primaries, citation coverage and documentary limits

The companion JSON binds exact files, hashes, versions and actual passages personally read. These include the actual Mondello cylinder/cusp definitions and inverse-grafting theorem; Radius A/B/C and Proposition5.1; the toric inverse/equivariance; original Wolpert printed207–209,212–218,228–229; Brock–Margalit actual pp1–4; Fırat2021 printed14,16,22–24; Tadpole printed11,22–24; and actual historical OwnCap v1 Theorem A. Those proof inputs were read from actual sources, not accepted from another reviewer's conclusion.

The two exact independent-stage queries and primary version information remain in blind-record section10. DLMF was version1.2.8, released2026-09-15. This source-aware stage made no new literature search. It directly opened [15.4.21](https://dlmf.nist.gov/15.4.E21), [5.9.16](https://dlmf.nist.gov/5.9.E16), [5.11.1](https://dlmf.nist.gov/5.11.E1), [5.11.13](https://dlmf.nist.gov/5.11.E13), then read their actual retrieved formula passages. The digamma arguments have positive real part; Stirling uses an allowed fixed sector. Earlier independent reading included ordinary/Olver hypergeometric normalization, Euler integral, differential equation, zero-balanced logarithmic expansion and duplication.

The separate source/history reviewer inspected all20 bibliography keys and68 key-use rows in66 citation commands. I read its complete frozen narrative and full20-key table, and checked per-use counts/keys/verdict classes. Its hashes are bound here. Historical archive questions, broader literature, publication metadata and recovered-program provenance belong to that separately assigned primary-source review. I do not relabel every one of its primary passages as personally reread. The direct-source checks above cover the actual inputs needed by the complete proofs assessed here.

The original mathematical programs were recovered and replayed by root in empty directories; the source/history report binds their originals and new receipts. I did not execute those programs or create a new mathematical helper. The report-construction commands only serialized text, counted units, hashed bytes and replayed literal edits; they are not mathematical certificates. One initial serialization attempt stopped before creating either referee file because an obsolete align-environment candidate was selected; choosing the nearest actual containing environment fixed that bookkeeping error. It did not alter source or mathematical checks.

The final build record at `2026-12-07T09:32:26.022412+00:00` records three zero-exit passes, no undefined references, no overfull boxes and26 pages. I read it and hashed the PDF, but did not build or view current88's final PDF. Root assigned all26 actual page views to the separate finite-cap worker. No exhaustive novelty claim, numerical conditioning estimate, formal-verification claim or personal final-PDF visual certification is made here.

## 8. Complete inventory

Every row is checked against the actual source and complete proofs above. Printed numbers/stable IDs come from the shared inventory; explanations are my own and final line ranges are recalculated.

| Unit | Kind | Final source lines | Check |
|---|---|---:|---|
| A | maintheorem | 109–130 | The local connection identity, quadratic/sextic degree bounds and stable divisor obstruction prove both jet orders and unique complex linear reconstruction; inverse grafting identifies the cores and caps. |
| (1.1) | equation | 154–156 | The actual unit-cap map has derivative r from w to z in the marked sphere coordinate. |
| (1.2) | equation | 162–166 | Each unit tangent pushes forward to r times the marked tangent; their product carries the specified circle phase. |
| (1.3) | equation | 175–179 | The analytic gamma logarithms on the right half-plane, real on the positive axis, define the specified continuous phase. |
| B | maintheorem | 182–208 | The frozen independent B proof matches the seam, gamma lift, scale, strict derivative, endpoints, tensor image, inverse, determinant and positive generator. |
| (1.4) | equation | 184–187 | Geometric log r=(2A−π/2)/λ and duplication A=λ log2+φ(λ/2) give the formula with ξ=λ/2. |
| (1.5) | equation | 190–195 | The odd Taylor expansion φ=2 log2 ξ+O(ξ³) gives constant16 and O(ℓ²); the phase limit gives r→4. |
| (1.6) | equation | 197–199 | The circle relation w+ w−=exp(iθ) and the two derivative pushforwards give q=r²exp(iθ). |
| (1.7) | equation | 217–219 | The selected Dehn twist acts freely and properly; its quotient inherits the stated natural complex structure. |
| (1.8) | equation | 221–224 | A positive full arclength twist changes τ by ℓ; θ=2πτ/ℓ consequently has period2π. |
| C | maintheorem | 228–237 | The global lifted-rotation proof applies to increasing or decreasing continuous strictly monotone h without differentiating h; actual S0,4 isometry countability supplies the contradiction. |
| 3.1 | definition | 319–332 | The Schwarzian chain rule gives the transformation law; differences are quadratic differentials, with the corresponding development and holonomy. |
| 3.2 | lemma | 334–356 | The actual collar/cap exponent is ±iℓ/(2π), the signs related by f↦−1/f. Its Schwarzian, cusp limit and unchanged core holonomy give the lemma. |
| (3.1) | equation | 340–344 | The arclength deck translation and cap exponential give f=i w^(−iℓ/(2π)) and its actual peripheral monodromy. |
| (3.2) | equation | 348–350 | The power Schwarzian gives A_i=(1+(ℓ_i/(2π))²)/2; the logarithmic cusp gives A_i=1/2. |
| (3.3) | equation | 352–354 | The Schwarzian chain rule gives the full local identity, including lower Laurent coefficients. |
| 4.1 | lemma | 399–414 | A primitive of sqrt(q) gives S=q″/(2q)−5(q′/q)²/8; multiplication by Q² yields a sixth differential extending through zeros with poles at most6. |
| (4.1) | equation | 411–413 | Direct differentiation fixes the coefficient5/8 and the exact projective relation. |
| 4.2 | lemma | 432–437 | Orders m≥−1 give coefficient−m(m+4)/8, incompatible with regularity or A_i≥1/2. Only double poles and no zeros remain, forcing κ=0. |
| (4.2) | equation | 463–466 | Derivative normalization preserves both Schwarzian and squared logarithmic derivative while fixing derivative one. |
| (4.3) | equation | 470–473 | An O(z^(N+1)) germ difference yields O(z^(N−2)) in both differential expressions, exactly the required order. |
| (4.4) | equation | 518–520 | Matching through z^(N−3) is linear in P and A; comparison with the actual canonical solution proves uniqueness among all complex solutions. |
| 4.3 | example | 533–542 | P=A dz²/z² and h=z work for every A when κ=0; the text does not assert an unstable canonical hyperbolic core. |
| 4.4 | corollary | 544–550 | Equal normalized germs give equal finite jets and therefore the same recovered lengths and connection. |
| 4.5 | corollary | 560–574 | Pointed unit coordinates on the same embedded disk differ by rotation; derivative normalization removes it and reduces to A. |
| 4.6 | corollary | 579–585 | Changing a positive end to a cusp changes a recovered length; equality of any retained positive full cap contradicts A. |
| 4.7 | proposition | 606–613 | A round cap forces the lifted connection to equal A/(z−z0)² globally by meromorphic identity, contradicting nonzero lattice translation. Small Bergman balls are exactly those round disks. |
| (5.1) | equation | 650–653 | The rational expression has the prescribed three double coefficients; a difference has at most three simple poles and must vanish. |
| 5.1 | proposition | 671–688 | Expansion gives simple coefficient2A0b and constant(4A0+6)c−(A0+6)b²; comparison proves both formulas and inverse-map coefficients. |
| (5.2) | equation | 679–684 | The simple-pole comparison gives (A0+A1−A∞)/(2A0), with nonzero denominator. |
| (5.3) | equation | 679–684 | The constant comparison gives the stated numerator over4A0+6>0. |
| 5.2 | example | 718–731 | The two actual triples give A=(1,1,1) and(1,5/2,1), hence b=1/2 and5/4 at the same first circumference. |
| 5.3 | corollary | 733–739 | Pointed concentric uniformizers are u/ρ; derivative normalization cancelsρ, forcing constant b contrary to the actual examples. |
| 6.1 | definition | 764–771 | The derivative pushforward and pairing phase fix the tangent tensor; the dual coefficient is its explicit reciprocal. |
| 6.2 | proposition | 773–777 | The normalized univalent map omits1/h′(0); Koebe quarter gives cap radius≤4 and tensor modulus≤16. The exact canonical theorem proves strictness. |
| (7.1) | equation | 802–804 | The seam circumference is2πλ; hence λ=ℓ/(2π), ξ=λ/2 with no hidden rescaling. |
| 7.1 | proposition | 808–829 | The unique rational Schwarzian and direct Gauss-equation substitution yield the independent solutions and ratio; the primary formulas specialize correctly. |
| (7.2) | equation | 810–814 | The double coefficients are(1+λ²)/2,1/2,1/2 in the marked coordinate. |
| (7.3) | equation | 816–821 | Substitution of z^a(1−z)^(1/2)F(a,a;2a;z) gives the displayed ODE and nonzero Wronskian. |
| (7.4) | equation | 823–827 | The solution ratio has Schwarzian P and peripheral multiplier exp(−2πλ); the seam proof supplies its actual metric normalization. |
| (7.5) | equation | 840–846 | The specified continuous logarithm defines the lift A of the unreduced coefficient; no principal phase is silently substituted. |
| 7.2 | lemma | 849–859 | Conjugacy and Wronskian exclude zeros on(0,1); the positive ratio-phase derivative and locally uniform continuation fix the endpoint lift throughλ=0. |
| (7.6) | equation | 853–857 | For Θ=2arg y+, the Wronskian gives Θ′=λ/|y+|², with the exact factor. |
| (7.7) | equation | 873–876 | The connection coefficient and continuation fromλ=0 give Θ→2A as a lifted real equality. |
| 7.3 | lemma | 890–903 | Reflection and the cusp-adjacent segment fix the first axis intersection at phase2A−π/2; the actual w has unit seam and circumference2πλ. |
| (7.8) | equation | 894–897 | The logarithmic power is single-valued, has seam modulus one and chosen foot w=1. |
| (7.9) | equation | 900–902 | The pointed w derivative is exp(−(2A−π/2)/λ); its reciprocal is the requested r. |
| (7.10) | equation | 931–934 | Direct pullback inρ gives the sine-squared metric; the adjacent band has its unique axis at radius exp(−π/(2λ)). |
| 7.4 | proposition | 948–950 | Published43 specializes to the exact bracket with continuous logarithm−4iA; seam selection and duplication give precisely the requested formula. |
| 8.1 | lemma | 986–1000 | The digamma kernel and two integrations by parts, retaining endpoint terms, give strict positivity; analytic-log Stirling gives limitπ/4. |
| (8.1) | equation | 988–991 | Subtracting the positive-real-part digamma integrals gives kernel1/(exp(t/2)+1). |
| (8.2) | equation | 993–997 | The second derivative kernel is positive and1−cos is positive on an interval; the endpoint term is retained. |
| (8.3) | equation | 1040–1044 | The analytic logarithms use the fixed sector containing the positive imaginary ray, giving(1/2)log(iξ)+O(1/ξ). |
| 8.2 | remark | 1049–1064 | Pair consecutive sine half-periods against the strictly decreasing sech² kernel; exponential decay justifies summation and strict positivity. |
| 8.3 | proposition | 1066–1069 | The derivative numerator ξφ′+π/4−φ is positive; endpoints and the real-analytic inverse theorem give exactly(0,4). |
| (8.4) | equation | 1076–1079 | Differentiation gives the exact numerator and denominator ξ²; dξ/dℓ=1/(4π)>0. |
| (9.1) | equation | 1119–1122 | On0<|q|<16, r inverse of sqrt|q| and the circle-valued argument give the unique real-analytic inverse. |
| 10.1 | proposition | 1156–1164 | Actual Wolpert pp215,228–229 give sign/factor; actual Brock–Margalit pp1–2 include punctured S0,4 and kernel Z2⊕Z2. |
| (10.1) | equation | 1159–1161 | The primary equality is ω(tα,·)=−dℓα for unit arclength twist and ω=g(J·,·). |
| (10.2) | equation | 1182–1184 | Rotations lift continuously from identity to τ↦τ+sℓ/(2π); distinct real s give distinct global upstairs maps. |
| (10.3) | equation | 1197–1201 | Contraction with V=(ℓ/(2π))∂τ gives−d(ℓ²/(4π)); Cartan and the global flow prove symplectic invariance. |
| 11.1 | proposition | 1255–1263 | The corrected positive-weight extremum supplies a common actual pointed disk; proportionality extends globally and handles zero weights. Coordinate suprema prove the nonproduct conclusion. |
| 11.2 | proposition | 1312–1314 | Cut/cap and remove/sew are inverse on objects and Hom sets; even Fermi collars, complete cusps, finite area and doubling handle retained external boundary. |

### All20 proof environments actually read

358–393, 416–430, 439–457, 459–531, 552–557, 575–577, 587–591, 615–638, 690–707, 741–747, 779–789, 861–886, 905–946, 952–979, 1002–1047, 1071–1096, 1102–1140, 1170–1222, 1275–1305, 1315–1319.

## 9. Final scope of acceptance

The full mathematical source, all63 inventoried units, all20 proofs, unnumbered M1/M2 assertions, exact11-edit delta and title/provenance are accepted at the recorded final source hash. The fresh A reconstruction, current88 final-page review and closure remain separately owned gates. No shared source, REVIEW, CHANGES, event stream or ledger was edited. The original blind record, paper5 supplementary record and prior precheck freezes remain unchanged.
