# Referee report and answers: convolution chains

**Manuscript:** *Grothendieck's convolution programme: coset gradings, torsion lifts, and sharp two-point concentration*.

**Review date:** 2 December 2026. **Referee:** a separate instance of GPT-6 Astra (OpenAI), ChatGPT Pro mode; the runtime exposes no separate reasoning-effort setting. Run identifier: `convolution_final_referee`. This is a same-model mathematical referee review. It is not a human review, a journal acceptance, or a proof-assistant certification.

## Decision

**Accept the revised mathematical manuscript for this run's completed-paper collection. All substantive referee points below are answered.** The accepted object is the 25-page PDF with SHA-256

`a1bd0583990a8c17206c2b50ad6e35987baf9b4db098914e51db5a15c307e14a`.

Every mathematical proof in the main source and its seven inputs was read line by line. The final PDF was inspected visually on every page, 1–25. Theorems A, B and C, the exact-kernel assertions for the C4/C8 example and the interval systems, and the strengthened arbitrary-family generator proposition were independently reconstructed before the mathematical body proofs were opened. Their uniform proofs survive the boundary cases and deliberately false controls described below.

The important revision arising from this review is the addition of Huczynska–Rakhmonov–Yip's September 2026 theorem and its properly credited exact-kernel realization in Corollary 9.5. The majorization theorem is theirs. The manuscript's local label-order and torsion-lift classification is a different result. Publication metadata and several exact source descriptions were also corrected. No mathematical counterexample to a final manuscript assertion remains unresolved.

## 1. Independence, scope and record

The statement-only reconstruction was frozen as `audit/convolution_final_referee/VOL_IV_B_COMBINATORIAL_papers_statement_reproof.md`, SHA-256 `b5239ab89fd60af9bc50c2740ddc1dc3cf7da814f1f225af2872a332068f29ee`. At that boundary the referee had read the main introduction and theorem statements, the statement-only strengthened-generator addendum, and the interval definition and proposition statements extracted without their proofs. No mathematical body input, author checking program, earlier independent proof, or root reconstruction had been opened. The main introduction does explain the intended proof mechanisms; this exposure is explicit, so the freeze is a reconstruction from the complete stated problem and introductory context, not a claim of ignorance of all methodological hints.

After the freeze, all seven inputs were opened and all proofs checked. Only then were the earlier strict reconstruction and the root reconstruction read for comparison. Their conclusions agree with the referee's derivations. In particular, the root record expressly left the meaning of T(G) and its exact-kernel cases unverified; this report closes those cases separately from the definitions. The earlier checker does not replace that additional work.

The new binary-group corollary arose during this referee review. The referee supplied the source and a proposed mathematical realization; root wrote and checked the manuscript addition. Its source-proof check and subsequent full proof check are recorded as such, not retroactively called a blind reconstruction. The original main theorems are unchanged by this addition.

A typographical qualification to the frozen reconstruction is recorded without altering its hash: its phrase “some d>e” in the two-point discussion means **some d≠e**. No order on an arbitrary group is intended. The manuscript and the actual argument use the nonidentity condition correctly.

## 2. Referee points and answers

| ID | Place | Referee point | Answer and final disposition |
|---|---|---|---|
| R1 | Abstract, §1.5, Example 5.5, §9 and §10 | The draft omitted the September 2026 majorization theorem for elementary abelian two-groups. Its closing discussion therefore left a positive class unnecessarily unresolved. | **Closed.** The primary source was opened and its compression proof checked. Corollary 9.5 now credits Theorem 1.3 and Proposition 4.6 and proves the precise core, surjectivity, covariance and exact-kernel realization. The abstract, example, scope discussion and bibliography were updated. |
| SS1 | §1.5; Hermon bibliography entry | “Concentration of information on discrete groups” was listed as a 2024 preprint, although the journal version appeared online on 13 May 2026. | **Closed.** The reference is now Hermon et al. (2026), *Probability Theory and Related Fields, 196*(3), 2085–2102, DOI 10.1007/s00440-026-01498-6. The detailed theorem locator is expressly identified as Theorem 1, p. 5, of the opened author version. |
| SS2 | §1.5, Alqasem comparison | “Single-crossing” was not an exact description of the interval/complement sign hypothesis used by that source. | **Closed.** The text says “Whitt-type convex-majorization” and identifies Theorem 2.1, p. 5. Its comparison is not confused with arbitrary rearrangement of convolution inputs. |
| SS3 | §1.5, MMX comparison | The general extreme-point principle and its non-atomic group consequence have different theorem locators. | **Closed.** Theorems 1.5–1.6 are cited together; the text keeps the non-atomic hypothesis on the group consequence. |
| R2 | Hua bibliography entry | Two production models were named without the effort/date information required by the task instructions. The source does not supply their separate effort settings. | **Closed.** The unnecessary model-only sentence was removed. Source credit to Hua, §IV and the consulted version remains intact; no unavailable setting was invented. |
| R3 | Grothendieck bibliography entry | The English title was a descriptive label, not a verified formal title of cote 68. | **Closed.** It is now a bracketed manuscript description in APA form. The folio/physical-scan correspondence and archival address were checked directly. |
| R4 | Corollary 9.5 | The new statement unnecessarily excluded the rank-zero elementary abelian group. | **Closed.** It now states n≥0. The singleton group is disposed of directly before the positive-rank source input is used. |
| M1 | Definition 1.2 and following paragraph; Theorem C; Proposition 9.2 | “Exact two-torsion” must specify T(G), the whole kernel, and the covariance action; an injection into a larger kernel would not prove the claim. | **Closed by proof check.** T(G)={t:t²=e} is defined explicitly. For C4/C8, T(C4)={0,2}, ker ρ={0,4}, i(2)=4. For C2N→CN, exactness occurs precisely when N is even, with i(N/2)=N. The actions on families were verified, not inferred from equal group orders. |
| M2 | Proposition 6.3 | The author removed the nested-input hypothesis. Could arbitrary nonnegative generator families invalidate the reduction? | **Closed by independent reproof.** One coordinate permutation is applied to every summand of each equimeasurable input, and convex reduction then handles weak replacements. Only the target products need a common level order. The stronger statement is correct. |
| M3 | Theorem A and §4 | Check index two, label order one, nonnormal subgroups with normalizing representatives, and the distinction between quotient torsion and actual lifts. | **Closed.** All are covered by the proof. The index-two coefficient is zero, not negative. The C9 example disproves the shortcut that quotient parity suffices for a reflection homomorphism. |
| M4 | Theorem B and §5 | Fixed-displacement maximality can differ from global extremality; the noncommutative displacement and every equality case need checking. | **Closed.** The displacement is cb⁻¹. The theorem optimizes over the entire ambient group. Segment defects and the prime-torsion alternative give all equality cases. The C6 involution example correctly defeats the unqualified odd-cardinality claim. |
| M5 | Lemma 6.2 and its MWW credit | The opened author proof of MWW Lemma 6.9 contains an invalid entrywise sorted-sum inequality. | **Closed without importing the faulty step.** The manuscript proves top-k subadditivity and target additivity. The source lemma's conclusion is sound. The finding is restricted to the opened author version; the journal text was not checked for that sentence. |
| M6 | Theorem C, §6 and archive discussion | Do the original notes prove that compatible chains are always extremal? Does pair peak optimality suffice? | **Closed.** The cited archive leaf makes the common-order step conditional. The paper keeps the indicator-extremality condition and supplies a C4 exact-system counterexample to both pair majorization and triple peak extrapolations. |
| M7 | §8 | Noncommutative reversal and translations must preserve the correct sides and order. | **Closed.** Inversion reverses the two factors, and only the stated outer translations are automatic. The weighted S3 and indicator examples verify the distinction. |
| M8 | Proposition 9.4 | The prime result is established literature; a composite interval failure must not be presented as failure of all systems on that group. | **Closed.** Lev is credited with the positive input. The negative statement and §10 are expressly about the doubled-midpoint interval systems. |
| P1 | Entire final PDF | Verify final layout, links, citations, displayed formulas and tables after every source correction. | **Closed.** All 25 pages of the accepted hash were visually inspected. No visible defect requiring repair was found. The final log has zero warnings, unresolved references, missing-character notices, overfull boxes or underfull boxes. |
| P2 | Statement TSV, Lemma 3.1 | The `.aux` label anchor is on page 6, but the visible lemma starts on page 7. | **Metadata qualification.** This report uses the visible statement page 7. The discrepancy was sent to root for the aggregate inventory's page convention; it does not affect the mathematical PDF or theorem reference. |

No point in this table is deferred to an untried mathematical approach. P2 concerns how a generated inventory reports a page anchor, not an unresolved assertion.

## 3. Statement-by-statement proof review

The table covers all **36 current formal entries**. Page numbers refer to the visible statement; a range includes its proof where useful. “Pass” means the stated mathematical content survived the full proof check, not that finite tests constitute a formal proof.

| Permanent tag / printed item | Pages | Check and conclusion |
|---|---:|---|
| `def-convolution-pairs` — Definition 1.1 | 2 | Weak majorization includes every positive partial sum and does not impose equal mass. Peak and full extremality are distinct ordered-pair properties. Historical terminology agrees with the cited leaves. **Pass.** |
| `def-convolution-system` — Definition 1.2 | 2–3 | Chain cones allow zero and empty families; the grading is multiplicative, not a direct sum. Reflection, alignment, completeness and exact-kernel data are separated. T(G) and its isomorphism/covariance requirements are explicit. **Pass.** |
| `thm-convolution-cosets` — Theorem A | 3, 9–11 | Independent proof and full comparison. The normalizer quotient, alternating highest levels, even and odd constructions, alignment and the torsion-lift equivalence all hold. Index two and r=1 are included. **Pass.** |
| `thm-convolution-c3` — Corollary 1.3 | 3–4, 11 | Odd-order groups have no nonidentity involution. An injective homomorphism, not an injective set map, gives the indexing obstruction. Finite indexing gives an even kernel; exactness rules out arbitrary indexing as well. Odd cyclic doubled indexing attains kernel two. **Pass.** |
| `thm-convolution-two-point` — Theorem B | 4, 11–12 | Independent weighted profile, strict overlap ordering, orbit-defect identity, attained global maximum, all inverse cases, Cauchy reduction and weak-input extension. m=0, m=1, full support and β=0 were separately checked. **Pass.** |
| `thm-convolution-chain-boundary` — Theorem C | 4–5, 14–16 | Independent generator and many-factor reduction, three-factor converse, and the exact C4/C8 construction. Every generator-product type is verified in (6.3); the pair and cube comparisons are strict. **Pass.** |
| `lem-convolution-rearrangement` — Lemma 3.1 | 7 | Positive layer coefficients make equality equivalent to comparability of all relevant levels. Summation by parts proves the dual test. Finite permutations suffice even for uncountable G. **Pass.** |
| `lem-convolution-convex` — Lemma 3.2 | 7–8 | The compact convex hull of coordinate boxes has the asserted support function; nearest-point separation proves membership. Bilinearity, monotonicity and convexity of M_k justify reduction to equimeasurable inputs. **Pass.** |
| `prop-convolution-pair-tests` — Proposition 3.3 | 8 | Evaluation at s has the correct noncommutative reflection order. The equality case of Cauchy–Schwarz gives both self-reflection identities. Triple testing recovers all M_k; the zero function is harmless. **Pass.** |
| `ex-convolution-first-test` — Example 3.4 | 8 | The displayed lists pass all sums omitting the first term test and fail M₁. The example is correctly presented as the consequence of an interpretation, not a settled reading of an ambiguous glyph. **Pass.** |
| `lem-convolution-chain-levels` — Lemma 3.5 | 8–9 | After removing zero/repeated generators, strictly positive jumps identify the levels. A nonempty chain of nonempty finite sets has a least-cardinality member, proving its intersection assertion. **Pass.** |
| `ex-convolution-coset-lift` — Example 4.1 | 11 | The C9/C6 family table matches §4. Every candidate lift 2,5,8 has sixfold value 3, not 0. **Pass.** |
| `cor-convolution-involution` — Corollary 5.1 | 12–13 | Right-invariant E is a union of two-cycles. Adding one outside point produces defect one; the m=1 case is explicit. Full extremality requires the stated ambient torsion exclusion. **Pass.** |
| `ex-convolution-odd-involution` — Example 5.2 | 13 | C6 profiles (2,2,1,1) and (2,2,2) have the stated third partial sums 5 and 6. **Pass.** |
| `prop-convolution-complement-invariance` — Proposition 5.3 | 13 | The equal-mass identity M_k(cJ−u)=kc−M+M_(N−k)(u) preserves the comparison. Complementation bijects indicator competitors; convex reduction transfers the result to weak replacements. Empty/full sets cause no exception. **Pass.** |
| `prop-convolution-four-three` — Corollary 5.4 | 13 | Direct convolution gives (N−2)J+δ_ab. All rearranged supports have that profile; the trivial group yields zero. Credit to the original finite examples is retained. **Pass.** |
| `ex-convolution-eight-three-five` — Example 5.5 | 13–14 | A 3×3 product on C2³ has at most one coefficient 3: two would force invariance of an odd set under a nonzero involution. Total mass and coefficient bounds yield (3,2,2,2); complements yield the displayed 3×5 profile. The new general source is credited. **Pass.** |
| `prop-convolution-core` — Proposition 6.1 | 14 | Closure is bilinear. Reflection converts alignment into equality in the rearrangement pairing at tρ(b). Empty collections are treated separately in the intersection assertion. **Pass.** |
| `lem-convolution-common-order` — Lemma 6.2 | 14–15 | Targets share a decreasing order, hence their top-k sums add. Competitor top-k sums are subadditive. The proof does not use the false entrywise inequality. **Pass.** |
| `prop-convolution-generator` — Proposition 6.3 | 15 | Independently proved for arbitrary families before the final body was opened. Simultaneous permutations preserve every summand's value list; the common target order is sufficient. No nested input, reflection, or grading hypothesis is used in the local assertion. **Pass.** |
| `prop-convolution-many-factors` — Proposition 6.4 | 15–16 | Induction uses only convolution stability and pair extremality. A cardinality-k indicator placed on inverse top-k positions proves the triple-peak converse; the original triple peak only needs the universal upper bound. **Pass.** |
| `prop-convolution-level-closure` — Proposition 6.5 | 16 | An equal-size level and translated reflected indicator must coincide. The self-pair reflection and left translation then put the level indicator in S. Convolution stability is genuinely unused and omitted. **Pass.** |
| `ex-convolution-no-coverage` — Example 6.6 | 16–17 | q^n=δ₀+((4^n−1)/3)J. Rearrangements only move the exceptional value; products have the same sorted profile. J is a level indicator but is absent from S. **Pass.** |
| `prop-convolution-sparse` — Proposition 7.1 | 17 | T(G) is a subgroup exactly when its elements commute pairwise. The product construction G×H meets reflection, grading and covariance even when H is not central in G. The finite-group addition of G and the arbitrary-kernel construction are valid. **Pass.** |
| `ex-convolution-extensions` — Example 7.2 | 17–18 | Both C4 and C2×C2 extensions have the required kernel action and cardinality coverage. Every singleton and full-group product is in its specified cone. The extensions are nonisomorphic. **Pass.** |
| `ex-convolution-proper-kernel` — Example 7.3 | 18 | Pullback preserves every axiom and covariance but doubles the kernel. The inclusion of T(C2) is properly smaller than that kernel. **Pass.** |
| `prop-convolution-saturation` — Proposition 7.4 | 18 | Translation gives every singleton. Reflection and the homomorphism law force (gh)²=g²h²; cancellation gives gh=hg. Completeness is not assumed. **Pass.** |
| `thm-convolution-symmetry` — Theorem 8.1 | 18–19 | All possible collisions in the two weighted products were checked. The forward peak is 5, the reverse 4. S3 gives a fully extremal forward profile (5,4). Reversal and outer-translation statements have the correct sides. **Pass.** |
| `ex-convolution-s3-indicators` — Example 8.2 | 19 | The forward product is twice a two-point indicator; the reverse has four distinct points because the two order-two subgroups intersect trivially. Weak-input bounds prove full forward extremality. **Pass.** |
| `ex-convolution-wrong-translation` — Example 8.3 | 19–20 | The wrong-side translation yields four distinct supports with coefficients 1,2,2,4, so it loses the rearrangement peak 5. **Pass.** |
| `ex-convolution-hua` — Example 8.4 | 20 | Reflection about 2 proves the pair peak. The exact nine-term square and interval competitor have two-largest-value sums 6 and 7. Hua's ownership of the example was checked in the source. **Pass.** |
| `def-convolution-intervals` — Definition 9.1 | 20 | Parity makes endpoints integral; changing a cyclic representative by 2N changes the interval by N and hence preserves its image. The full-group generator is explicit. **Pass.** |
| `prop-convolution-interval-system` — Proposition 9.2 | 20–21 | Independent proof for all parities. The trapezoid's levels have the summed doubled midpoint; complementing long cyclic intervals fixes wraparound. Exactness, covariance and the N=2 families are all verified. **Pass.** |
| `cor-convolution-odd-families` — Corollary 9.3 | 21 | (s,ε)↦2s+Nε identifies the indicated indexing groups for odd N. The two manuscript families and all three convolution inclusions agree with the midpoint construction; the kernel has size two while T(CN) is trivial. **Pass.** |
| `prop-convolution-midpoint-boundary` — Proposition 9.4 | 21–22 | Lev's exact input was read with its proof. The integer embedding preserves every representation multiplicity. For composite N the least prime divisor d satisfies N≥d², giving nonwrapping square and cube witnesses with strict deficits. **Pass.** |
| `cor-convolution-binary-core` — Corollary 9.5 | 22–23 | Full primary-source comparison and direct axiom check. Every product with a nonzero first label has a constant factor; this includes two nonzero labels summing to zero. The target order, exact kernel, covariance, all finite-factor conclusions and n=0 case hold. **Pass.** |

## 4. Decisive steps and attacks

### Theorem A: same-label powers and actual lifts

The decisive calculation is

\[
 f^{*n}=\frac{(N-k)^n-(-k)^n}{N}J+(-1)^n k^{n-1}\mathbf1_{v^nK},
 \qquad f=J-\mathbf1_{vK}.
\]

Its highest proper level alternates between a coset and its complement. Same-label powers must have comparable levels. Equal-size complements force equality; opposite parity rules out an identical excluded coset. That is exactly the parity condition, including index two. Conversely the three coset/complement multiplication identities have nonnegative coefficients because N≥2k. No global normality of K is used. Reflection of the original complement forces h∈v²K, while the cyclic homomorphism requires h^r=e. These are separate requirements.

The independent checker constructs multiplication tables, computes actual convolution powers, extracts their levels and compares equal-label levels. It checks all proper subgroups and normalizing representatives in the stated small groups. It does not merely substitute parameters into the criterion. It rejects the deliberately false normalizer-free formula in 28 cases and the quotient-only lift assertion on C9. At index two, 300 tested positive label cases remain valid. The uniform proof is needed for arbitrary orders; the finite test does not search all possible chain systems.

### Theorem B: overlap controls the entire profile

The entire weighted profile comes from α1_Ab+β1_Ac, with overlap |A∩Acb⁻¹|. A one-unit overlap increase merges α and β into α+β and zero, producing a strict increase by β at the first changed partial sum. The exact defect counts connected occupied runs in the cyclic or infinite right-d orbits. This proves necessity and sufficiency of the equality descriptions and separates actual displacement from the ambient-group maximum.

The checker computes convolution and orbit segments independently. A noncommutative S3 control gives correct overlap zero but overlap two for the wrong b⁻¹c displacement. Complete orbits, a single proper segment, separated segments, m=1 and full support occur in the enumeration. The C6 comparison rejects a fixed-displacement optimum as a universal optimum when other torsion is available. The argument for infinite orbits and the convex extension to arbitrary real coefficients are proofs in the text, not extrapolations from those tests.

### Theorem C and Proposition 6.3: common targets, not common inputs

For finite sums f=Σa_i u_i and g=Σb_j v_j, one may write weak replacements as Df and Eg using doubly substochastic maps on a finite support set. Applying D and E to every summand produces individually weakly majorized generators. Generator extremality and top-k subadditivity give an upper bound by Σa_i b_j M_k(u_i*v_j). The common decreasing order of the targets makes this exactly M_k(f*g). The manuscript's simultaneous-permutation proof plus Lemma 3.2 is an equivalent valid route.

The positive control U={δ₀,δ₁}, V={J} has nonnested input levels and constant targets. It confirms that nested inputs are unnecessary. The false control U=V={δ₀,δ₁} on C4 has every generator pair extremal but no common target order; its cones contain 1_{0,1}, whose square loses at M₂ to 1_{0,2}. This is a counterexample to dropping the actual hypothesis.

For the complete C4/C8 system, the interval square is (1,2,1,0) and its cube is (1,3,3,1), while the order-two subgroup gives (2,0,2,0) and (4,0,4,0). Thus pair peaks alone miss a second-partial-sum gap, and the triple peak also fails. The entire label/kernel action was verified before reading the body's proof. This is stronger evidence than checking only the numerical counterexample.

### Interval parity and the new binary class

The interval test enumerates every generator-product type for N=2,…,12 and checks levels, reflections, alignment, translations and exact-kernel parity. The odd-N exactness assertion is an explicit negative control. The composite-order proof is uniform: for the least prime divisor d of N, the interval square has M₂=2d−1 whereas the subgroup square has M₂=2d; the interval cube misses at least one of the d² possible first-two-summand pairs at every target.

For Corollary 9.5, every pair of subsets of C2³ was compared with the relevant binary initial segments. The separate core construction test includes all grading labels for ranks 1–3, so it checks constant outputs when nonzero first labels cancel. The rank-zero endpoint is proved directly. HRY's uniform positive theorem, rather than finite enumeration, supplies arbitrary rank.

## 5. Computations and replay

The original referee checker is `audit/convolution_final_referee/VOL_IV_B_COMBINATORIAL_papers_referee_checks.py`. It requires only the Python standard library, takes no external data, and computes finite group products and convolutions from definitions. Its complete JSON output reports **PASS**, with these counts:

| Test family | Exact coverage |
|---|---:|
| Weighted support/displacement/weight cases on C2,…,C9, C2³, S3 and D8 | 38,028 |
| Independently counted orbit-defect cases | 11,076 |
| Coset/normalizer/label-order cases | 1,272 |
| Valid tested index-two cases | 300 |
| Rejections of the deliberately false normalizer-free formula | 28 |
| Cyclic-interval generator products, N=2,…,12 | 73,524 |
| Binary exact-core generator products, ranks 1–3 | 15,220 |
| All ordered pairs of subsets of C2³, including empty sets | 65,536 |
| Complement-invariance comparisons on C4 and S3 | 4,352 |

The program also checks the false sorted-entrywise bound, the omitted-target-order counterexample, nonnested inputs with constant targets, the C9 lift failure, the C4 pair/cube gap and the S3 directionality controls. These are adverse tests that would fail if the corresponding nearby false assertion were used.

It was run again in an initially empty directory containing **only the delivered script**. Exit status was zero, stderr empty, and stdout was byte-identical to the delivered JSON. Python was 3.12.16. Script SHA-256: `6e6437a45bed903cf73308ed35e54726d78e84390f850393e845e01c993f3651`; output SHA-256: `24ccd4e529d8925382e377d37786de4470fd1c91c95e5cf1e7158ce1ba5a215a`. The replay record is `VOL_IV_B_COMBINATORIAL_papers_isolated_replay.json`.

The author's larger counts printed in the manuscript—743,592 weighted ordered support-pair cases and 8,950 coset label-order cases—were matched to the author's output files. They are separate from the referee's counts. Their run and empty-directory replay are documented by the author; this report does not relabel those executions as the referee's own runs. None of the mathematical proofs depends on the finite checks as an unproved certificate.

The rendering program was also replayed in an initially empty directory containing only that delivered program and the accepted PDF. Its stdout, all 25 page images and manifest matched byte-for-byte. The renderer is PyMuPDF 1.26.6. Rendering itself is not a visual check; the referee separately viewed all resulting page images.

## 6. Literature, attribution and significance

The fresh source audit is `audit/convolution_final_referee/VOL_IV_B_COMBINATORIAL_papers_literature_referee.md`. It records the actual query families, dates, source addresses, downloaded-object hashes and precise scopes. The seven-source supporting comparison has its own report. Outside sources and their text extractions are not included in the deliverable tree.

The nearest positive interval input is Lev (2001), Theorem 1, author-version pp. 4–5. Its entire relevant proof in §3, pp. 9–11, was read. The capped-sum/majorization conversion is valid, and the manuscript does not incorrectly import the extra balancing condition belonging to a later shape assertion. Madiman et al. (2021), author-version §§6.1–6.4 and Lemma 6.9, supplies the common-order lineage; the invalid intermediate entrywise sentence is repaired by the manuscript's own explicit proof. Huczynska et al. (2026), Theorem 1.3 and Proposition 4.6, supplies the binary-group majorization and monotonicity. Its simultaneous-compression proof was checked, including the terminating potential and the two-point fiber count.

The remaining comparisons were checked at the level actually used. Fernando's theorem concerns orbit-majorization decrease on a real representation with Lebesgue convolution. MMX's group theorem uses non-atomic Haar measure. Satomi's support-volume threshold becomes one with counting measure and cannot admit two nonzero finite supports. Pruss rearranges spatial killing/survival parameters with fixed transition geometry. Hermon and coauthors study varentropy for reversible conjugacy-invariant continuous-time walks. Alqasem and coauthors use a shape-constrained convex comparison. Kuang–Wang, posted 1 December 2026, orders elements to make partial products distinct. None is silently treated as a theorem about arbitrary permutations of the values of both discrete convolution factors.

Additional searches used critical pairs, Kneser/Pollard representation counts, orbit/Cayley boundaries, Sperner majorization and cross-covariograms, as well as arXiv, journal and author sites, ECCC, MathOverflow, Zenodo and Hexagon. The audit records the primary statement comparisons with Grynkiewicz (2010), Lev (2006), Madiman et al. (2019), Lu (2026) and Pouly (2026). It distinguishes their different ordering variables and hypotheses; it does not purport to reprove every neighboring paper. No retrieved source contains Theorem A's complete local grading/lift criterion. This is the result of a scoped search, not a proof of global priority.

The main contribution is appropriately modest and precise. The two-point proof is elementary; its value is the fully weighted arbitrary-group statement with all equality cases and the ambient torsion qualification. The new local coset theorem has a complete necessary-and-sufficient answer and a genuine distinction between quotient data and lifts. The core theorem explains exactly where a proposed family of compatible extremizers stops short of universal concentration. Together these make a coherent specialist paper for readers in additive combinatorics and discrete probability who compare concentration functions and candidate arrangements. The paper does not need to be presented as a general classification of all finite groups or all extremizing systems.

The hypotheses have been challenged rather than simply restated. Global normality of K is unnecessary and absent. Index greater than two is unnecessary and absent. Nested input families are unnecessary in Proposition 6.3 and absent. Convolution closure is unnecessary in Proposition 6.5 and absent. Completeness is unnecessary in Proposition 7.4 once a singleton and translation stability are given and is absent. Rank positivity is unnecessary in Corollary 9.5 and has been removed. In contrast, the common target order, properness of K, the nonidentity displacement, the actual torsion lift, and the correct noncommutative order have explicit reasons or counterexamples supporting their presence.

Historical attribution is also correct. All seven cited physical archive scans were inspected. The notes distinguish peak from full extremality and end with a conditional common-order argument. The paper's false extrapolation is identified as an extrapolation, not falsely attributed to Grothendieck. Hua's reflected integer counterexample is explicitly credited. The final bibliography gives checked source roles and exact locators instead of using an abstract as a proof.

## 7. Reader and production review

The introduction defines the nonstandard objects before the three principal statements. Weak majorization and equimeasurability are distinguished, and the symbols ρ, i and T(G) have explicit meanings. The proof overview explains why labels and torsion enter and why peaks are weaker than partial sums. The C9 lift table and C4 square/cube table show the two main obstructions economically. The proof of the strengthened generator criterion is particularly useful because it states the weaker sufficient hypothesis directly.

The final source contains the proofs needed to read the paper independently of its workbench. Its external mathematical inputs are cited at exact locations. Section 10 gives the actual remaining global questions, while distinguishing them from the local theorems proved here. The method section states what the finite programs test and what they do not prove. It does not claim human checking or formal certification.

All final pages were inspected at rendered scale 1.4. The displayed equations, cases, sums, two small tables, mathematical symbols and bibliography URLs are legible. Page transitions do not lose text. The references run to page 25 with substantial white space after the last entry; this is ordinary end-of-document layout, not a content omission. The final log contains no typesetting diagnostics requiring a fix. No manuscript changes are requested for layout.

The formal inventory now has 36 entries, and all 32 earlier-item dispositions have been regenerated by the authoring workflow. The visible-page/anchor distinction for Lemma 3.1 is recorded above. The referee's own check-events table distinguishes targeted proof reading, prior-to-proof reconstruction, source comparison and computation. It does not merge them into an undifferentiated “verified” label.

## 8. Accepted source freeze

All eight TeX files were read; the accepted hashes are:

| Basename following `VOL_IV_B_COMBINATORIAL_papers_` | SHA-256 |
|---|---|
| `convolution_chains.tex` | `4b3d11b3c953d049b9ff39b5fad9f49551f4068942de34f6c786d8424971a63d` |
| `convolution_background.tex` | `a9a8176bb54d28d44182d18796251c00641126636d1dddfd17212204043aa857` |
| `convolution_cosets.tex` | `098998c3c4d7bba13d399409d6507c3a154962f7e0a067f9bd48d2053e9a7331` |
| `convolution_two_point.tex` | `b3f14b1d4caccb3c524ace5e5e3eb701265cfb0b60e567d71405abfa06d794d4` |
| `convolution_core.tex` | `22128ce4a73c08a4362b520434e31e4bc5a53dbdb59dadd46de12883ee2e7703` |
| `convolution_symmetry.tex` | `fc36d36328e2e7923005561bfe3dafe906a0e1bfc25a4d9a0459d4914d39615a` |
| `convolution_intervals.tex` | `45effc7cdd56cf3ded854205062392cd5ccd499ab26baab8f0a56cefcbf4caed` |
| `convolution_references.tex` | `4307ea598876e6402bbdb83556becedcb1dd781b5ce9eb56807d917e793cde2e` |
| `convolution_chains.pdf` | `a1bd0583990a8c17206c2b50ad6e35987baf9b4db098914e51db5a15c307e14a` |

The accepted version supersedes the earlier 23-page author freeze, PDF SHA-256 `c934b1e6d9f8877ab5789f2eb3e290a6a4449d3a657bb0433a7bfde100ff7613`. Acceptance applies to the mathematical content and production checks described here, with the disclosed limits of a same-model review and finite supporting computations. It does not certify unseen future edits or establish a universal novelty claim.

## References central to the referee decision

Grothendieck, A. (n.d.). [Notes on rearrangements and convolution on groups, manuscript, cote 68, folios 14–16 and 18–21]. Fonds Alexandre Grothendieck, Université de Montpellier. https://grothendieck.umontpellier.fr/68.pdf

Hermon, J., Huang, X., Pedrotti, F., & Salez, J. (2026). Concentration of information on discrete groups. *Probability Theory and Related Fields, 196*(3), 2085–2102. https://doi.org/10.1007/s00440-026-01498-6

Hua, M. (2026). *Modernised reading: Fonds Alexandre Grothendieck, shelfmark 68* [Modern interpretation, §IV; version consulted 2 December 2026]. Grothendieck Project. https://github.com/Commutator-IO/grothendieck-project/blob/main/transcripts/68/68.modern.tex

Huczynska, S., Rakhmonov, F., & Yip, C. H. (2026). *Majorization and additive tuples in Z₂ⁿ* (Version 1) [Preprint]. arXiv. https://arxiv.org/abs/2609.07855v1

Lev, V. F. (2001). Linear equations over Fₚ and moments of exponential sums. *Duke Mathematical Journal, 107*(2), 239–263. https://doi.org/10.1215/S0012-7094-01-10722-9

Madiman, M., Wang, L., & Woo, J. O. (2021). Entropy inequalities for sums in prime cyclic groups. *SIAM Journal on Discrete Mathematics, 35*(3), 1628–1649. https://doi.org/10.1137/18M1185570

The full manuscript bibliography and the two referee literature records provide the remaining APA entries and exact source locators used for their scope comparisons.


## Continuation response and final page reading — 3 December 2026

The complete mathematical text and all pages were read again. The continuation shortens the abstract and normalizes attribution/date; the complete coset, torsion-lift, weighted two-point and core-majorization proofs are unchanged. Strict reconstructions and the full referee report retain their original dates.

The current PDF has 25 pages. All 25 were visually inspected in this continuation, with no layout correction required; the final build reports no overfull box or unresolved reference. Current source and PDF hashes, the exact reading scope, and the page evidence are recorded in `VOL_IV_B_COMBINATORIAL_papers_CONTINUATION_REVIEW.json`. The historical report and proof freezes above retain their original dates and exposure status. No human has checked the paper.
