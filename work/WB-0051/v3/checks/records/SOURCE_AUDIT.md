# Source audit — paper02, hexagon:2612.00008v2

**Assigned source/credit audit and original-program replay completed. All eight bibliography sources have fresh passage checks. A newly confirmed mathematical scope finding, S02-M01, is submitted for the parent’s separate correction/referee check. This record does not close the paper.** Reviewer: `/root/trace_source_audit`. Only paper02 is in scope. No manuscript edit has been made, and no manuscript proof content has been sent to the blind A/B workers. External source files and unchanged repository program source remain in `/tmp`; output contains own notes, metadata and newly generated run results.

## Exact current source and intake completed

Source: `canonical_caps_conformal_radii.tex`,65,369bytes,1,405lines,SHA256 `3f725add21a45660a10fe645033b0147f7500296a41f3607ed8bef52fef7078a`. The entire source was read in bounded contiguous chunks1–240,241–480,481–720,721–960,961–1200,1201–1405.

The actual title already states the finding: **Canonical caps are determined by their conformal radii, which fill the strict support domain**. The older title in CHECK_HISTORY is historical metadata, not the title of the checked source.

Freshly read input records: CHECK_HISTORY, SOURCES, PROVENANCE and README; the complete prior1December REVIEW, CHANGES and next_version.diff; the complete prior research REVIEW, CHANGES and SOURCE_CHECKS. A direct diff of the prior1December corrected TeX against currentv2 was read in full. The event-table and relevant merged-diff reconciliation is completed below. No prior verdict is relabelled as a new primary-source check.

## Confirmed documentary finding

**S02-D01, source-record citation and URL defects:** the current SOURCES.tsv McMullen row truncates its address to `https://abel.math.harvard.edu/`; its citation text also corrupts the embedded URL to `https://abel.math.harvard.edu/ ctm/papersbook.pdf`, dropping the tilde and path components. The current TeX bibliography correctly gives `https://abel.math.harvard.edu/~ctm/papersbook.pdf`. This is a confirmed metadata mismatch between two freshly read supplied files. The primary collar theorem is freshly verified below.

## Prior-review reconciliation

The1December prior audit reported six documentary edits, without mathematical changes. Currentv2 visibly contains the Hadasz–Jaskólski Section3 correction, Fırat AppendixB/B.1 p49 correction, credit for Mondello's seam/Green-identity mechanism, and credit for earlier large-boundary/Strebel limits in Mondello/Fırat/Costello–Zwiebach. These are literal current-source checks; their source accuracy is freshly verified below.

The current source differs from the prior audit's corrected text in title/date, the explicit v2 history, removal of Hua's working-file citations and bibliography entry, two proof-opening explanatory passages, and a section label. The credit to Hua's obstruction and its full explicit argument remain. Currentv2 says removal was at Hua's request; this worker has not independently witnessed that request.

The3December research review concerns a66page merged successor, not a purported independent reread of this standalone paper. Its inherited checkpoint11 work is explicitly distinguished from fresh continuation checks. Its relevant leads are: Mondello's earlier differential limit; Liu's standing complexity restriction; an alternative Arbarello–Cornalba all-stable-types citation; El Emam–Sagman's k*N_p<1 bound; the two individual radius projections plus their coupled product obstruction; and external disk-domain equality beyond radius equality. Currentv2 already has its own four-puncture double-cover proof for the exceptional three-punctured case. Liu’s exact hypotheses and the applicability boundary are freshly checked below; the prior review alone supplies no fresh verdict.

The prior research review's workbench URL hold arose from that run's explicit controlling destination. It is recorded as a historical documentary conflict, not a mathematical defect or an instruction to rewrite the current paper's links. The merged successor's additional papers/results are not being audited by this worker.

## Complete WB-0051 computational inventory and fresh replay

Both recursive GitHub trees were freshly fetched and untruncated: v1 tree `f1189e8b12aa7846fa929349088b47e1e35a01cd`; v2 tree `286347c85516b1e7952434457c4f73adb50b96b8`. They share the identical checks tree `2b8a4cd24433ed75d066377c9fa1eb38703eb708`.

Exactly one executable program occurs in either WB-0051 tree: `checks/code/VOL_IV_B_COMBINATORIAL_radius_examples.py`,2,865bytes,Git blob `4a12c0944e99ffe8a3c96e788f968d9c090a61c8`,SHA256 `9ef98ec3a039a46bf44529a08cc45b1376db8a9214efa9565958cf75ed2c5a47`. It and its historical result were read fully before rerun. It uses SymPy and Fraction for the one-/two-weight pullbacks and derivatives, symmetric three-weight trajectories and uniformizing derivative, and rational pi/orange comparisons. Its output also records the stated tensor endpoints. The program does not prove the universal analytic or graph theorems.

Other checks-tree files are a175byte README,923byte build manifest,719byte example result and6,452byte earlier paper-audit note. These are records, not additional executable programs.

Parent authorized the exact replay after the inventory report. Fresh unchanged replay:2026-12-07T00:45:53.327728–00:45:53.849771UTC,exit0,empty stderr,SymPy1.14.0. The719byte generated JSON and stdout both have SHA256 `088c861016326691d42b4f5fd0d0b505278a00ae2b52bf498498c48502bae082`, exactly matching the historical result bytes. Source and historical output are only in `/tmp/paper2_original_radius_8vdgmdfq/`.

Output records under the paper's `checks/`: `ORIGINAL_RADIUS_EXAMPLES_RUN.json`, `ORIGINAL_RADIUS_EXAMPLES.stdout.txt`, `ORIGINAL_RADIUS_EXAMPLES.stderr.txt`, and newly generated `ORIGINAL_RADIUS_EXAMPLES_RESULT.json`. The receipt gives exact command, source/blob hashes, timestamps and comparison. Unchanged source code is excluded from output.

The prior audit reports a separately authored235-assertion/73group suite. Targeted `rg --files` searches for p20/radius audit-script names in supplied inputs found no corresponding script; the copied prior-audit directory and WB-0051 trees likewise omit it. Its result is **prior-reported, unavailable for rerun**, and is not inherited as this audit's check. The prior research review's five replays concern its merged component scope; only the exact radius program inventoried above has presently been identified for this standalone paper.

## Fresh primary-source passage checks (7 December 2026)

Every bibliography key has now been checked against an actual primary text at the passages used below. Versioned arXiv TeX was obtained **before** its PDF wherever available. All external text, source archives, PDFs and rendered images remain in `/tmp/paper2_source_audit/`; `PRIMARY_SOURCE_ACCESS.json` and `PRIMARY_SOURCE_IMAGES.json` contain this worker's access metadata and actual-viewing ledger. Retrieval alone is never counted as reading. This is a source/credit audit, not a second full proof audit of the manuscript's Theorems A–C.

### Mondello — three current citation occurrences; passes at the stated scope

Actual arXiv `0804.0605v2`, `Triang-submitted.tex`, read at 3494–3590, 4070–4312 and 4460–4526; publisher PDF read and viewed at printed 660–664 and 666–667 (one-based PDF 26–30, 32–33). Published Theorem 5.4 gives a mapping-class-equivariant homeomorphism whose restrictions to finite topological strata are real-analytic diffeomorphisms. Section 5.5 explicitly permits the first k perimeters to be zero. The fixed-perimeter variation there uses harmonic cylinder displacement, the seam derivative jump, and two Green identities (published (1), p. 663; (2), p. 664). The manuscript's added credit is accurate.

Published Theorem 5.12 (arXiv label `thm:mydumas`, numbered 5.13 there) fixes the punctured conformal surface, takes positive finite-stage perimeter vectors tending projectively to the closed simplex, and gives multi-arc, normalized Hopf and Schwarzian limits. This confirms the v2 antecedent paragraph, including zero limiting perimeter weights. The exact support domain and cap-map conclusions are proved in the audited manuscript; this source check does not substitute an unproved implication between their formulations.

For parent’s parameter-naturality gate: the joint finite-stratum real-analytic inverse in 5.4 supplies the varying marked-core/length family. Its equivariance supplies compatibility with mapping-class changes. The manuscript separately constructs normalized cap coordinates and frame changes; those operations are not asserted to be an additional conclusion verbatim in Mondello.

### El Emam–Sagman — two current citation occurrences; smooth application supported

Actual `2410.06175v2`, `main.tex` 198–215 and 423–425; PDF pp. 1 and 9 actually viewed. Theorem A assumes the global coefficient bound `||mu||_infinity N_p < 1` and local `W^{l,infinity}` regularity; its target is local `W^{l+1,p}`. Remark 2.10 explicitly takes p=2, with N_2=1, for every derivative order and obtains holomorphic dependence into C-infinity under the bound `||mu||_infinity < 1`.

Thus the manuscript’s family, spatially smooth on the covering disk and globally bounded below one after reflection, has the needed local smooth analytic dependence on that disk after local complexification in the parameter. Here the theorem’s open set Omega is the disk; spatial smoothness across the reflection circle is not a hypothesis of this application. On a relatively compact chart, the continuous maps from C-infinity into every finite-order, finite-p Sobolev space give the stated finite local Sobolev conclusions. This spells out the relation instead of discarding the admissible-p restriction. The prior research review’s p-close-to-2 route and the source’s own smooth p=2 route both supply the needed regularity. Neither source theorem alone asserts the particular deck conjugacy; the manuscript gives that construction.

### McMullen — one occurrence; exact collar normalization supported

Author PDF printed pp. 22–24 = one-based PDF 27–29 all read and viewed. Theorem 2.18 uses width `asinh(1/sinh(ell/2))`, gives an embedded annulus, and gives disjoint collars for disjoint simple geodesics. Its proof includes a cusp pair of pants; Theorem 2.20 on p. 24 also states disjointness of cusp collars from geodesic collars. Credit to Buser is explicit immediately before 2.18.

The manuscript’s doubling operation preserves the needed geometry: in normal distance t and boundary arclength u, `dt^2 + cosh(t)^2 du^2` is even in t and extends smoothly across the seam; the original cusp ends remain complete. Each original boundary becomes a disjoint interior geodesic of the double. Restricting its embedded collar to one half gives the claimed inward half-collar. The derivative identity `d/dt arctan(sinh t) = 1/cosh t` converts its width to the stated conformal height. The quantitative use is therefore applicable, including inactive cusps. Documentary issue S02-D01 remains the damaged citation text and truncated SOURCES.tsv URL; the manuscript URL is correct and downloaded successfully.

### Liu — four occurrences; exact normalization checked; literal uniqueness scope finding below

Publisher PDF read and viewed at printed pp. 212, 215, 218–219 and 226 = PDF 2, 5, 8–9, 16. Additional fresh check: Theorem 3.1, printed p. 223 = PDF 13, was also read and viewed for S02-M01 below. The standing restriction is `3g+n-3>0`. Theorem 3.4 treats any selected q punctures and no annular characteristic regions. Page 218 defines Jenkins–Strebel by a measure-zero set of nonclosed trajectories and allows simple or double poles. Lemma 1.7 gives weighted reduced-modulus maximization, with equality precisely when the characteristic domains coincide. Lemma 1.2 gives reduced modulus `(1/(2pi)) log R` in the fixed local parameter.

For the manuscript’s coefficients `-a_i`, the positive circumferences are `c_i=2pi sqrt(a_i)`. Hence each source objective term is `c_i^2 M_i = 2pi a_i log R_i`; division by the common positive factor 2pi yields the exact manuscript objective and preserves the equality condition. Only positive-weight punctures are selected. The `(0,3)` exception is real and is not included in Liu by changing terminology: current v2 prints its own four-puncture double-cover descent. Parent’s proof audit, not this source reading, closes that descent. No new Arbarello–Cornalba citation is required solely because the merged prior review used a different route.

### Hadasz–Jaskólski — one occurrence; Section 3 correction confirmed on author original

Actual `hep-th/0309267v1`, `3Hfin.tex`: Section 3 begins at line 327; the derivative calculation occupies 487–549. Author PDF printed p. 3 = PDF 4 begins Section 3; equations (22)–(23) are printed p. 5 = PDF 6, and (24) printed p. 6 = PDF 7. These three PDF pages were actually viewed. The author original directly verifies the corrected section and equation locator. The publisher DOI could not be opened by the search service in this run; no published page number is invented.

The action derivative in (24) is `-8 beta (theta_j-pi(l_j+1/2))`. With the source’s local coordinate derivative `rho'_j(z_j)=exp(theta_j/lambda_j)` and boundary modulus `exp(pi(l_j+1/2)/lambda_j)`, its conformal radius satisfies `lambda_j log R_j=pi(l_j+1/2)-theta_j`. Thus `dS_L/dlambda_j=8 beta lambda_j log R_j`. Dividing the action by `4 beta` gives the normalization used in Fırat’s derivative. This verifies the actual relation behind the credit rather than asserting identical conventions without a map.

### Fırat, Bootstrapping closed string field theory — two occurrences; exact printed locator and credit supported

Actual `2302.12843v2`, `WKB-short.tex`, read at 640–729 and 2128–2150; publisher JHEP PDF pp. 11–14 and 49 = PDF 12–15 and 50 actually viewed. Appendix B equation (B.1) is exactly `dS_HJ/dlambda_i=2 lambda_i log r_i`. The coordinate map `x_i=lambda_i^2` is a diffeomorphism of positive orthants and `dx_i=2lambda_i dlambda_i`, so `dS_HJ=sum log r_i dx_i`. This confirms the v2 p. 49 locator and the stated gradient credit.

Section 2.2 uses `lambda_i=alpha_i lambda` with fixed positive ratios, genus zero, and WKB local coordinates. The manuscript accurately describes this as a WKB analysis. It does not import that passage as the proof of its global, zero-weight cap-domain limit. The earlier research review’s warning about the source’s pointwise accessory-parameter argument is retained below; this audit does not certify every intermediate source argument merely because the cited historical description is accurate.

### Costello–Zwiebach — two occurrences; exact sections and scope supported

Actual `1909.00033v1`, `hyper_vertices.tex`, read at 990–1128 and 1587–1640. PDF printed pp. 12–14 and 22 = PDF 13–15 and 23 actually viewed. Section 3 defines grafting flat semi-infinite cylinders onto equal-length boundaries, obtains punctures and local coordinates, and invokes Mondello 5.4 for the equivariant homeomorphism. Section 3.2 gives the collar relation and the threshold `L_*=2asinh(1)` used for quantum vertices. Section 6 item 3 expressly permits arbitrary common L in genus zero and describes the common-length ribbon-graph/Strebel limit after rescaling. The current two citations match those passages; the finite-length cap theorem’s proof remains the manuscript’s own proof.

### Grothendieck cote 67 — two occurrences; original scan evidence and exact mapping

Original PDF SHA256 `69be60f7fe3f3456992dd71a60bce03b99dbc7ebc4c0a9497183e605b33586b8`, 54,021,657 bytes, 101 PDF pages including cover. The following original one-based PDF pages were actually viewed: 1, 16, 18–20, 65–69, 75–82. For every cited leaf in these ranges, archive footer = one-based PDF page minus one.

| Current written range | One-based PDF reading | Archive-footer reading additionally inspected |
|---|---|---|
| scans 018–019 | PDF 18–19, footers 17–18 | footers 18–19, PDF 19–20 |
| scans 65–68 | PDF 65–68, footers 64–67 | footers 65–68, PDF 66–69 |
| scans 75–81 | PDF 75–81, footers 74–80 | footers 75–81, PDF 76–82 |

PDF 16/footer 15 dates the Bers letter 15.4.1984. PDF 18/footer 17 defines admissibility by matching circle actions. PDF 19/footer 18 states both determination from radii and the fixed bounds `r_i<rho_i`; PDF 20/footer 19 develops independent concentric shrinking. PDF 65/footer 64 begins the boundary comparison; 66–68 continue the admissibility/parameter question. PDF 75–81 contain the tangent tensor, gluing and variation discussion. Thus all current claims have support in their written ranges under the one-based PDF convention. A preliminary suggestion to extend 65–68 arose from assuming footer numbering; after parent’s crosscheck and inspection of both conventions, that suggestion was withdrawn. **No scan-locator defect is found.** A statement of convention would be explanatory only.

## Prior-record reconciliation: completed documentary scope

All 183 rows of `prior_audit_20261201/CHECK_EVENTS.tsv` were read in bounded complete ranges 1–46, 47–92, 93–138, 139–183. All 37 current `records/CHECK_EVENTS.tsv` outcome rows, all 21 `STATEMENTS.tsv` rows, all 38 prior research event rows, and all 19 prior research verdict rows were read. Both REVIEW/CHANGES files and the first audit’s complete proposed diff had already been read. The later merged diff was searched and the radius/citation/regularity hunks inspected; unrelated merged-paper proofs are outside this worker’s task and were not audited.

- The first audit’s six edits are reconciled with current v2: the mathematical locators and antecedent credits are present and now freshly confirmed; old audit date/version and closing-review prose were replaced by the current deposit’s history. The first audit’s 1 December label “v2” belongs to its proposed successor, not a new assertion that it read the 6 December deposit.
- The first audit’s original example replay is now independently reproduced. Its 235-assertion extra suite is unavailable in the supplied inventory and is not relabelled as rerun. Its source, proof, image and novelty events remain historical.
- The research review’s H1 URL hold applied to its own prompt; H2–H3 and H5–H9a are merged-document provenance/format decisions. They do not direct a rewrite of the current standalone. H4’s two-expectation distinction is freshly confirmed from the letter and is already present in current text.
- H9b / bibliography-Liu’s scope concern is real, but current standalone has the explicit exceptional-type descent. The merged reviewer’s Arbarello–Cornalba replacement is an alternative proof route; it is not silently imposed here.
- Bibliography-Mondello’s credit request is satisfied by the current 5.12 paragraph and the freshly checked finite-stratum/seam antecedent. Bibliography-ElEmamSagman’s admissible-p concern is resolved for the current smooth application by source Remark 2.10 as explained above.
- The older research source rows for Hua’s editorial files establish what that reviewer checked, not a new verification or authority to restore a removed manuscript citation. The present credit/withdrawal provenance is separately recorded below.
- The inherited 23 research events, its 66-page page check, its extra toric/full-cap/phase results, and its five-program merged replays remain attached to that merged scope. No later audit paper has been started.

## Source applicability safeguard from the prior Fırat review

The cited JHEP p. 12 argument around equation (2.19) is now freshly read. It writes a pointwise pole-dominance condition with a neighborhood permitted to depend on lambda and infers a uniform growth restriction. The implication displayed there is insufficient: take exponent n=3, coefficient `c_i^(3)=1`, `alpha_i=1`, and choose `delta(lambda)=1/(4lambda)`. For every lambda>0 and every `0<|z-xi_i|<delta(lambda)`, its displayed ratio `1/(2|z-xi_i|lambda)` is greater than 2, hence greater than 1. Thus the stated dominance condition is satisfied despite the nonzero n=3 coefficient. This checks the precise quantifier issue described by the prior research review; it makes no claim that this example satisfies the separate global monodromy problem. Current v2 credits a WKB calculation and proves its limit from its own support defect and extremal theorem, so no change to a current mathematical statement follows from this source-scope observation.


## Current citation-occurrence inventory

Every occurrence below is from the freshly read current TeX; primary-source applicability is checked in the source-specific sections above.

| TeX line | Key | Locator as written |
|---:|---|---|
| 67 | Grothendieck67 | cote~67, scans~65--68 and 75--81 |
| 71 | Grothendieck67 | cote~67, scans~018--019 |
| 104 | Mondello | Theorem~5.4, p.~660 |
| 244 | Mondello | Theorem~5.4 and Section~5.5, pp.~660--664 |
| 255 | HadaszJaskolski | Section~3, equations~(22)--(24) |
| 257 | Firat2023 | Appendix~B, equation~(B.1), p.~49 |
| 266 | CostelloZwiebach | Section~3 |
| 272 | Liu | Theorem~3.4, p.~226; Lemma~1.7, pp.~218--219; Lemma~1.2, p.~215 |
| 283 | Mondello | Theorem~5.12, pp.~666--667 |
| 286 | Firat2023 | Section~2.2, pp.~11--14 |
| 288 | CostelloZwiebach | Section~6, item~3, p.~22 |
| 363 | ElEmamSagman | Theorem~A |
| 398 | ElEmamSagman | Theorem~A |
| 700 | McMullen | Theorem~2.18, pp.~22--24 |
| 853 | Liu | Theorem~3.4, p.~226 |
| 858 | Liu | Lemma~1.7, pp.~218--219 |
| 860 | Liu | Lemma~1.2, p.~215 |

Current count: 17 citation occurrences and8bibliography keys.



## S02-M01 — the literal uniqueness predicate must include disk exhaustion

**Kind: mathematical scope / omitted defining condition. Newly raised by the B reviewer and independently checked against the primary source by this worker.** This is separate from the documentary McMullen record correction. Current source locations are the introductory definition, TeX 151–158, and Proposition 5.1, TeX 842–846. The proposition’s first sentence specifies a unique Jenkins–Strebel differential from its double-pole coefficients and at-most-simple remaining marked poles. The next sentence states that its characteristic disks have complement with empty interior. The introductory definition likewise asserts uniqueness from the pole data before giving the critical-graph exhaustion in the next sentence. The source does not globally redefine the term “Jenkins–Strebel differential” to exclude annular characteristic regions.

**Actual source support.** Liu’s definition, printed p. 218 / PDF 8, includes differentials whose nonclosed trajectories have measure zero; their characteristic regions may be annuli or punctured disks. Theorem 3.1 is stated in the introduction on printed p. 212 / PDF 2 and in the main text on printed p. 223 / PDF 13. It fixes a punctured surface S, an admissible simple-closed-curve system, positive annular heights, and positive circumferences at selected punctures. Its differential has the specified annuli and punctured disks; the pole coefficient for circumference c is `-(c/(2pi))^2`. Theorem 3.4, printed p. 226 / PDF 16, instead specifies that all characteristic domains are the selected punctured disks. All four source pages have been actually viewed; the new PDF 13 image is in the image receipt.

**Concrete proof of the excess scope.** Fix the single Riemann surface `S=P^1 minus {0,1,2,infinity}`. Take all four manuscript weights equal to 1, so that all four circumferences in Liu’s notation are `2pi`. Let gamma be a simple closed curve separating `{0,1}` from `{2,infinity}`. This one-curve system is admissible: its curve is essential and the disjointness and pairwise-nonhomotopy conditions for distinct curves are vacuous. The source’s complexity condition holds because `3*0+4-3=1>0`. Applying Theorem 3.1 with the two concrete height data `h=1` and `h=2` produces differentials Q_1 and Q_2 on this fixed S. Each is Jenkins–Strebel and has double-pole coefficient -1 at each of the four marks. There are no remaining marked points. They differ because the height of the characteristic annulus in the homotopy class gamma is an intrinsic quantity of the differential and has the two different values. Theorem 3.4 additionally supplies the disk-exhausting differential Q_0 for these same four circumferences. Its characteristic domains contain no annulus, so it differs from Q_1 and Q_2. The open annulus in Q_1 or Q_2 is disjoint from their four punctured characteristic disks, so those disks do not have complement with empty interior.

This proves that the pole-data/JS predicate in the first uniqueness sentence admits more than one object. It does not refute uniqueness within the disk-exhausting class required by the next sentence and by the proof.

**Source-grounded correction submitted to parent; no edit made here.** Put the exhaustion condition inside the uniqueness predicate in both places: the selected differential is the unique Jenkins–Strebel differential with the stated poles **whose characteristic domains consist exactly of the punctured disks centered at the positive-weight marks**. Liu Theorem 3.4 gives this corrected characterization for `3g+n-3>0`; its prescribed circumferences `2pi sqrt(a_i)` give exactly the coefficients `-a_i`. The existing separate three-puncture descent in the manuscript is the proof route for its exceptional stable type and remains subject to parent/B proof verification. Lemma 1.7 then supplies precisely the weighted extremum/equality used in the proposition, with the factor `c_i^2 M_i=2pi a_i log R_i` already computed above. No stronger uniqueness predicate is imported from Liu. Parent has received the exact source locations and this concrete construction for the required separate correction check.

## Additional credit crosschecks

### Editorial orange obstruction and the retained Hua credit

The immutable working file was freshly retrieved from `https://raw.githubusercontent.com/Commutator-IO/grothendieck-project/fb5f002006fcb00bbdcf0b836ea97bd43ffbad24/transcripts/67/67.modern.tex` (129,599 bytes; SHA256 `c78b1edd22db37ea7c8e96467dd9b9e5035770ef3cdc16d5fd4daabaf79860c3`). Its header 1–150 and orange-model passage 734–792 were actually read. The editorial footnote supplies the finite-length obstruction with two degenerate disks: inclusion of the active disk in the fixed orange sector bounds an essential curve family’s extremal length by a constant c, while the hyperbolic pair of pants of area 2pi bounds it below by `L^2/(2pi)`. Large L contradicts the inclusion. This is the same mathematical antecedent the manuscript credits before giving its own full argument.

The file’s header identifies an interpretive edition and records automated editorial passes. The obstruction footnote uses a collective editorial attribution; it does not name one individual as its author. A different footnote names Michel Hua for a facsimile date check. Thus this fresh reading verifies the editorial argument’s presence at the immutable revision, while it alone does not independently establish the personal authorship of that argument or the later private removal request. Those attribution/request statements remain the manuscript’s explicit provenance, also recorded in prior reviews. No contrary authorship claim is inferred. The eight-item bibliography is preserved, and no removed working-file citation is proposed for restoration.

### Fırat, Hyperbolic string tadpole — extra action antecedent from the prior review

Actual versioned TeX was obtained first: `https://arxiv.org/src/2306.08599v2`; the archive SHA256 is `5d95bbfcb76ec6cf3a47f08b9f4ef1350e8ded5c9785bbe227fe7e6c49c3af2b`, and `lame.tex` is 143,976 bytes with SHA256 `8ed8155ec7ff29ad7832c340997ac482ddb89aa18e308a98bd8d81716144bd6d`. Lines 1114–1153 were actually read. The subsequent arXiv PDF `https://arxiv.org/pdf/2306.08599v2` is 3,629,076 bytes, 40 pages, SHA256 `5002bf35775781a7b7dda1bb87015d6f98e0e03eb8b098e04929c9c11990e8a7`; printed pp. 23–24 / PDF 24–25 were actually viewed.

Section 5.2, equation (5.7), states the action derivative `dS_HJ^(g,n)/dlambda_i=2lambda_i log r_i(u)` in a coordinate u on the sphere with paired holes used to represent the higher-genus surface. The text explains cancellation of patch-boundary terms under sewing. For the once-punctured torus, equations (5.6), (5.10) give the explicit frame relation: `u=exp(2pi i z)` has derivative modulus 2pi at the puncture, hence `r_i(u)=2pi r(z)` and the derivative is `2lambda log(2pi r(z))`. This freshly corroborates the prior review’s extra general-genus action antecedent. The current manuscript already credits the action interpretation as known; this reading supplies no reason to assert it as a new contribution. It is an additional credit check, not a new manuscript citation requirement or an audit of every argument in that paper.

## Bounded fresh novelty search and its limits

Two fresh search-engine-1 batches used these queries: `"infinite grafting" "conformal radii"`; `"mapping radii" "convex" "Liouville"`; `"canonical caps" "strict support domain"`; `"conformal radii" "Grothendieck" "Bers"`; the first two repeated with `-site:hexagonmath.org`; and `"Hyperbolic string tadpole" Firat 2306.08599`. The returned evidence led to the extra primary Fırat check above and otherwise mostly to the target or its project’s subsequent merged records. The negative-domain filter did not reliably remove all project hits. No later audit paper was opened for a mathematical audit.

Within the primary passages actually inspected, the recorded antecedents are Mondello’s inverse grafting, seam/Green-identity mechanism and differential large-length limit; the classical Jenkins–Strebel existence/extremum; the action derivative; the common-length string-vertex limit; and the editorial finite-length orange obstruction. This bounded search did not identify an earlier exact strict-support-domain statement in inspected primary passages. It does not establish an exhaustive novelty or priority theorem. Prior reviews’ reported search counts remain historical and are not added to this run’s count.

## Completion and remaining explicit limits

This worker completed the eight-source / seventeen-occurrence audit, the relevant prior-review reconciliation, the immutable-source credit crosschecks, the original-program inventory and exact replay, and the bounded fresh search. S02-D01 is a source-record citation/address repair. S02-M01 is a literal mathematical scope correction submitted for separate checking. The Fırat quantifier observation concerns the cited source’s displayed inference; it is not asserted as a failure of the current manuscript’s independently proved limit.

The primary author TeX/PDF directly checks Hadasz–Jaskólski’s section/equation locators; its publisher full text was not opened in this run. The older 235-assertion extra program is absent from the supplied/repository inventory and was not rerun. Personal attribution and the private Hua removal request are not independently established by the public editorial file. The whole target proof/build/final-page gates remain owned by the parent and its other workers. No manuscript edit, no external write, and no later-paper audit was performed by this worker.

Reviewer: `/root/trace_source_audit`; exposed model: GPT-6 Astra Pro; separate mode and effort settings were not exposed. The source-access receipt gives exact URLs, byte hashes and extraction metadata; the image receipt contains only pages actually opened. All external pages/text and unchanged computational source remain under `/tmp`.

Final source-worker record update: 2026-12-07T01:02:15.106426+00:00.
