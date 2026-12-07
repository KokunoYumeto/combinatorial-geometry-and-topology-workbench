# Primary-source, citation and prior-history audit — 2612.00028v2

Reviewer: `/root/trace_source_audit`, GPT-6 Astra Pro. Separate mode and reasoning-effort settings are not exposed by the runtime. Date: 7 December 2026 UTC. This record concerns paper 5 only and makes no paper-closure claim.

## Exact input and completed work

The actual source is `source/isotopic_cuts_canonical_tangent_tensors.tex`, 60,181 bytes, 692 lines, SHA256 `1c3a949058d3e527989d4dea9a7b2c11389f452ee982964af44511a460c9434f`. I read all 692 lines, including every proof, closing history and all 18 bibliography entries. The 30 citation-key occurrences are individually crosswalked in `SOURCE_USES.tsv`. Independent theorem reconstructions and the final candidate referee are separate workers' records; this record certifies the source readings and applicability checks actually described below.

All 18 existing references have been checked at the used mathematical passages. No mathematical citation defect was established. There is one bibliographic title/version precision recommendation, S01 below. Kra was checked through an author-uploaded full-text representation; the published-page image for Marshall–Rohde remains an edition-verification limit. These limits are retained rather than upgraded to PDF inspections.

Versioned TeX was obtained before PDF for Hinich, Hubbard–Koch, Liontou–Nestoridis and Younsi; Mondello's versioned TeX and published PDF from the closed paper-2 work were freshly reread at the present locators. The CapRigidity versioned TeX was actually opened through the web service. PDFs, TeX archives, extracted external text and source-page images remain in `/tmp`. `SOURCE_AUDIT.json`, `PRIMARY_RETRIEVAL_METADATA.json` and `GROTHENDIECK_PRIMARY_PAGES.json` retain identities, hashes, page mappings and the exact access limits.

## Finding S01: RadiusDomain title and version

The current bibliography and supplied `records/SOURCES.tsv` print **The radius domain and geodesic-gluing image in Grothendieck's conformal surgery**, with unversioned `https://hexagonmath.org/2612.00008`. The actual v2 source title is **Canonical caps are determined by their conformal radii, which fill the strict support domain**.

Recommendation: use that actual title, explicitly identify `hexagon:2612.00008v2`, and use `https://hexagonmath.org/2612.00008v2`. Retain Theorems A–C, Lemmas 3.1 and 4.3, Section 6 and Example 7.1. Those mathematical locators are correct. This is a presentation/source-precision correction, with no change to the invoked results. Under the parent review taxonomy, S01 is classified as **credit and citation**, because it corrects the identity and version of the cited work; it is not a mathematics finding. No manuscript edit was made by this reviewer.

The supplied v2 radius source is 65,369 bytes, SHA256 `3f725add21a45660a10fe645033b0147f7500296a41f3607ed8bef52fef7078a`. The closed paper-2 corrected candidate freshly reread here is 66,932 bytes, SHA256 `dcb338322bbdaa79caf9971769015129542f56f82626d013c8f9075fc36706b0`. The JSON crosswalk records the actual cited statement environments in both sources. Reading that closed candidate as an input did not reopen or modify paper 2.

## Source-by-source checks

### Grothendieck67

Primary: <https://grothendieck.umontpellier.fr/67.pdf>. Original PDF: 54,021,657 bytes, 101 physical pages, SHA256 `69be60f7fe3f3456992dd71a60bce03b99dbc7ebc4c0a9497183e605b33586b8`.

I rendered and directly viewed **every cited physical page: 55–61, 65–68 and 71–82**, 23 pages in total. The printed archive footer is physical page minus one. The complete per-image hashes and my own page observations are in `GROTHENDIECK_PRIMARY_PAGES.json`. Pages 74–80 contain the canonical metrics of the cut components, the nonzero tangent tensor, reciprocal conormal data and questions about replacing cuts by geodesics and isotopy dependence. Earlier pages revise the proposed boundary regularity and cutting/welding statements. The target attributes these questions and explicitly specifies the graph interpretation used for its boundary examples. One handwritten dimension digit on physical page 77 remains uncertain and is unused; the tensor and isotopy passages are readable.

### Mondello

Primary published PDF: <https://ems.press/content/serial-article-files/31778>. Versioned source: <https://arxiv.org/src/0804.0605v2>. Freshly checked **Theorem 5.4, printed p.660 / physical PDF 26**, the adjoining construction and start of §5.5, printed p.661 / PDF 27; TeX label `thm:grafting`, lines 3495–3543. The grafting homeomorphism is real analytic on each finite topological stratum, and the construction keeps zero-length ends cuspidal. Restricting to the target's fixed stable normalization and positive active lengths gives precisely the canonical core input. This theorem and its role are credited. Web evidence: `turn463960024view2`, `turn636446266view2`.

### RadiusDomain

Primary v2 and corrected-candidate sources are identified above. Freshly reread the theorem statements, Lemma 3.1, the **complete Lemma 4.3 collar enlargement argument**, §6 including parameter dependence and naturality, and Example 7.1. Corrected-source ranges read: 109–235, 335–357, 675–735 and 975–1165.

The uses match: analytic gradient diffeomorphism and positive Hessian; recession for every nonnegative direction including zeros; uniform small-length radius collapse; the geodesic graph image; joint normalization dependence and equivariance; and the one-cap radius range `(0,4)`. The collar construction continues the **original cap coordinate** beyond its full radius while keeping enlarged disks disjoint and avoiding the remaining marks. This is the input needed for the full phase-circle identity-theorem argument. S01 concerns only the title/version anchor.

### CapRigidity

Actual primary versioned TeX: <https://hexagonmath.org/api/v1/works/2612.00005v1/source?path=one_cap_determines_every_boundary_length.tex>. Read **version 1, §5, Proposition 5.1 and its proof**, source lines 345–408. Web evidence: `turn129413858view3`, `turn944572028view0`; source listing `turn922018144view2`.

Substitution of `A1=A∞=1/2` and `A0=(1+λ²)/2` into the printed formulas gives the quadratic coefficient `1/2` and cubic coefficient `(5λ²+21)/(16(λ²+4)) = 5/16 + 1/(16(λ²+4))`. Dividing by the nonzero linear coefficient gives exactly the target's derivative-one germ. The cited source credits Fırat for its projective-connection formula. The target's explicit **version 1** anchor is the correct known repair. Direct binary download returned 403; actual TeX was read through the web service, and no full source hash is claimed. The versioned landing page can display later title metadata; the actual v1 source header controls this check.

### Grauert and GrauertCorrection

Primaries: <https://www.numdam.org/item/PMIHES_1960__5__5_0.pdf> and <https://www.numdam.org/item/PMIHES_1963__16__35_0.pdf>.

Read **§7, subsections 4–6, Satz 5, printed pp.62–64 / PDF 61–63**, and the **entire correction, printed pp.35–36 / PDF 2–3**. The target has a reduced disk base, a proper flat nodal family, a relative line bundle, and constant `h⁰=2`, `h¹=0` on smooth and central fibers. These verify the hypotheses for local freeness and base change used to normalize the section. Satz 5 is in subsection 6, now included by the citation. The correction changes estimates in §3 and the exceptional-set formulation of §7 Satz 2; it does not retract the constant-cohomology consequence used here.

### HubbardKoch

Primary: <https://arxiv.org/abs/1301.0062v1>; actual versioned source and PDF downloaded. Read **§4, §8, Theorem 9.11 (PDF p.36), Theorem 10.1 (pp.36–38), and the complete Appendix (pp.41–42)**. TeX ranges: 460–610, 1022–1092, 1400–1474 and 1608–1646.

The local model `xy=t`, proper flat marked family and local moduli construction support the analytic plumbing input. Theorem 9.11 is used near the nodal parameter. The Appendix identifies the Earle–Marden family through the universal property. No global injectivity of arbitrary plumbing coordinates is inferred in the target.

### Hinich

Primary: <https://arxiv.org/abs/math/0606240v2>; actual versioned source and PDF downloaded. Read **Corollary 1.1 and §§2.1–2.3**, TeX lines 130–400. The near-node coordinate assertion and the later arbitrary-coordinate ramification example have the scope assigned to them in the target. The target explicitly reserves its canonical geodesic construction from that unproved specialization.

### Kra

Primary representation: the complete article uploaded by Irwin Kra on 28 July 2016, <https://www.researchgate.net/publication/275415921_Horocyclic_coordinates_for_Riemann_surfaces_and_moduli_spaces_I_Teichmuller_and_Riemann_spaces_of_Kleinian_groups>. Read **all of Appendix III, §§14.1–14.5, printed pp.574–576**. Web evidence: `turn129413858view2`, `turn955603510view0`, `turn955603510view1`, `turn955603510view2`, `turn776712435view1`.

The appendix expressly credits Wolpert. Its comparison fixes embedded coordinate disks and parameter, sews by `zw=t`, and extends a coordinate by `t/w` to identify different overlapping annuli. This is the exact relation used in Proposition 3.1. Its specialized horocyclic invariance is not applied to changing arbitrary canonical germs. AMS and author-upload PDF requests returned 403. The complete appendix text and formulas were read in the author-uploaded web representation; no original PDF image or PDF hash is asserted.

### FarbMargalit

Primary published book copy: <https://euclid.nmu.edu/~joshthom/teaching/ma589/farbmarg.pdf>, SHA256 `c1d20309290cdcb3f8c0d22edc511b3abe0b8e6bb648d72e316e02a57fed0d93`, 2,799,621 bytes, 489 PDF pages. A version-5 author draft was checked first, followed by this actual published PDF.

Read **Proposition 1.3, printed pp.24–25 / PDF 41–42; Proposition 1.6, pp.27–28 / PDF 44–45; Proposition 1.10, p.34 / PDF 51; Propositions 2.6–2.7, pp.55–57 / PDF 72–74**. Published pp.55–57 were also directly viewed as rendered pages. Thus the page locator is checked against the edition cited, not inferred from draft pagination. The geodesic representative, simplicity, isotopy, slope correspondence and four-punctured-sphere group statements match. The target prints the additional pure-subgroup and parabolic-stabilizer calculation that gives its punctured-disk quotient. The earlier capitalized URL attempt returned 404; the case-correct path succeeded.

### Stacks

Official primary: <https://stacks.math.columbia.edu/tag/0H1F>, **Remark 33.43.9**, actually opened (`turn977670638view0`). The regular finite-type curve has a nonsingular projective compactification with finite complement, smooth over `C`. The target's smooth separated finite-type connected curve satisfies this input. The target then gives its genus/puncture and universal-cover argument explicitly.

### LiontouNestoridis

Primary: <https://arxiv.org/abs/1705.02254v4>; actual versioned TeX and PDF. Read **Theorem 1.1, Lemma 2.2, Theorem 3.1 and Corollary 3.1.1(2)–(4)**, TeX lines 35–190; Theorem 1.1 is on PDF p.1 and the corollary on pp.7–8.

The target constructs a genuine rectifiable Jordan sector before using the `H¹` derivative criterion and the local boundary-arc results. The nonzero almost-everywhere boundary derivative supports its separate inverse-absolute-continuity argument. Its conclusion remains local away from slit endpoints; no endpoint or converse existence claim is imported.

### Hamilton

Primary: <https://www.math.stonybrook.edu/~bishop/classes/math627.S25/Hamilton_ConfWeld.pdf>, **§5, printed p.145 / PDF 9**, directly viewed (`turn733964433view0`). The chapter attributes the absolute-continuity necessity for rectifiable Jordan welding to Privalov and discusses removability. The target uses this as classical context and does not infer a converse construction.

### MarshallRohde and Lind

Primaries: author preprint <https://sites.math.washington.edu/~marshall/preprints/loewner/loewner9.pdf>, **Lemma 2.2, preprint p.5**, and <https://acadsci.fi/mathematica/Vol30/lind.pdf>, **Lemma 6, printed p.156 / PDF 14** (`turn776712435view0`). Both exact statements were read.

The criterion requires same-bank quasisymmetry and comparability across the fold. The target's `t²` calculation tests those two conditions separately; its full-fold ratio diverges, while the same-bank ratio stays between 1 and 3. The conclusion is the stated quasiconformal-slit obstruction. The **published Marshall–Rohde p.767 image remains unverified**: the author PDF has placeholder journal pagination, and the discovered CiteSeer route returned 404. The exact lemma is checked in the author preprint and repeated in Lind's published lemma. No locator-error finding is made from the preprint's pagination.

### Bishop1990

Primary: <https://journals.msp.org/mscand/article/download/1359/1358>, **unnumbered Theorem, printed pp.61–62 / PDF 1–2**, including Corollary 1. Both pages were directly viewed. The source supplies equal-arclength rectifiable inputs with a positive-area welded seam. The target combines this with removability of a proposed rectifiable seam: the two realizations would compare by a Möbius map, which preserves area-nullness, contradicting the positive-area realization. This verifies the actual no-rectifiable-output claim without deriving it from nonremovability alone.

### Bishop2007

Primary: <https://annals.math.princeton.edu/wp-content/uploads/annals-v166-n3-p01.pdf>, **§4, printed pp.630–632 / PDF 18–20**, read in full at that passage. The quasisymmetric welding construction through quasiconformal extension, with its classical attribution, supports the controlled sewing class used in the closing discussion. It is not expanded into an unrestricted rectifiable-welding theorem.

### Younsi

Primary: <https://www.acadsci.fi/mathematica/Vol43/vol43pp0463-0473.pdf>; versioned TeX <https://arxiv.org/src/1703.00974v1> obtained first. Read **§1, printed pp.463–464 / PDF 1–2**, and **Theorem 4.1, printed p.471 / PDF 9**.

The comparison map between two weldings is conformal off the seam, and finite/σ-finite-length sets are removable. The positive-area theorem and adjoining discussion distinguish a non-Möbius comparison map from distinct Möbius classes of curves. The target expressly respects this point and uses its area argument to obtain the stronger conclusion needed.

## Reconciliation of supplied histories

I read both prior `REVIEW.md` files, the prior-audit `CHANGES.md`, all its `CHECK_EVENTS.tsv` and `next_version.diff`, and the research-review `CHANGES.md`, `SOURCE_CHECKS.tsv`, `VERDICTS.tsv`, `CHECK_EVENTS.tsv` and `INPUT_SHA256.json`. The current `CHECK_HISTORY.md`, `PROVENANCE.md`, `README.md`, `SOURCES.tsv`, `STATEMENTS.tsv` and `CHECK_EVENTS.tsv` were read. Their actual hashes and reading scope are recorded in the JSON inventory. Historical check claims remain attributed to their original reviewers and dates; they are not counted as present primary reading.

The actual prior-audit corrected TeX was compared byte for byte with current v2. The changed blocks are title/disclosure placement/date, closing version history, and the explicit CapRigidity v1 bibliography qualification. The mathematical body is unchanged. Current v2 contains the Grauert subsection 4–6 repair and explicit physical-PDF convention; this turn independently rechecked their underlying primary passages. It also contains the exact RadiusDomain joint-regularity locator (Lemma 3.1 and §6) and one-cap range locator (Theorem A and Example 7.1), with Lemma 4.3 separately supplying enlargement. The present title already states the finding; no title rewrite is needed.

The other supplied research review addresses a **66-page merged successor** and explicitly labels much of its proof coverage as inherited from checkpoint 11. Its enlarged full-cap equivalence allows active external boundaries; the current Proposition 5.2 instead expressly assumes no active external boundary. I did not import the merged assertion into this source. The complete 3,305-line `POSTED_TO_MERGED.diff` was inventoried, not represented as a fresh audit of the later merged manuscript. The supplied research review's source hashes refer to its own retrieved representations; the present audit records its own newly used files.

## Original computation replay

The complete WB-0053/v2 checker inventory has **three original programs**: two in `checks/code/` and the Claude checker in `checks/fork2/`. I read each, fetched its exact bytes and Git blob identity, and ran it unchanged in a separate fresh directory. All three exited 0 with empty stderr. The coefficient checker reported 32 true checks; the independent checker verified the cubic, higher-jet cancellation and strict rational gap; the fork-2 checker printed zero differences for the general and canonical cubic formulas.

`checks/ORIGINAL_COMPUTATION_REPLAY.json` contains exact commands, hashes, stdout/stderr identities and preparation. The original programs are delivered once under `checks/original/`, as expressly requested. Their stdout/stderr and the two generated JSON files are delivered; the JSON outputs are byte-identical to their respective stdout files. These are finite symbolic checks. The analytic family, pole bounds, full-domain continuation and fixed-surface isotopy argument retain their mathematical proofs. The merged-review program inventory spans other components; its additional programs were not presented as missing current-paper originals.

## Bounded novelty and credit reading

See `NOVELTY_SCOPE.md`. Fresh searches returned the target v1/v2 and same-series merged successor, whose metadata expressly says it reproduced these arguments before later replacing them by citations. That is a bounded provenance relation, not evidence of an independent earlier theorem. A further exact Möbius special case in Erbin's arXiv:2611.14670v1 was read and related by explicit component coordinates and marked cross-ratio; the separate note contains that proof and its scope. Root and the fibers worker are separately checking Radnell–Schippers and Yamada. Their proposed additions are not silently incorporated into this existing-18-key record.

## Remaining limits and disposition

The concrete mathematical uses of the 18 existing keys are supported by the actual passages described above. Remaining representation limits are Kra's inaccessible PDF binary, Marshall–Rohde's unviewed published p.767 image, and the absence of a local original-file hash for the web-opened CapRigidity v1 source. The unused Grothendieck page-77 digit is also retained as an ink uncertainty. These limits do not become claims of a bad theorem, bad locator or broad historical absence. S01 is the sole new correction recommendation from this existing-reference audit. Final source insertion checks, whole-candidate referee, build and page gates remain with the parent and designated reviewers.
