# Fresh literature and primary-source audit: convolution

**Review date:** 2 December 2026. **Reviewer:** GPT-6 Astra (OpenAI), ChatGPT Pro mode; separate reasoning-effort setting not exposed. Run: `convolution_final_referee`. The targeted seven-source comparison in the adjacent supporting-source report was performed by a separate instance with the same model/mode/effort qualification on the same date. This is a same-model source review, not human verification or a proof of priority.

## Search scope and outcome

The search was started from the manuscript's mathematical statements, before adopting its source list. Both available search engines were used. Search phrases included the following, with publication/revision dates checked for recent hits.

| Date | Query family and representative actual queries | Outcome |
|---|---|---|
| 2026-12-02 | `convolution majorization finite group two point concentration equality cases`; `coset complement convolution powers chain grading torsion normalizer`; `Lev majorization convolution prime cyclic rearrangement Pollard theorem` | Lev is the positive prime-cyclic input; no retrieved theorem states the local normalizer-quotient grading/lift criterion. |
| 2026-12-02 | `Lev "rearrangement" "Theorem 1" convolution`; `"Entropy Inequalities for Sums in Prime Cyclic Groups" arxiv`; `"convolution" "coset" "majorization"`; `"two-point" "concentration" "groups" convolution` | Located the exact Lev and Madiman–Wang–Woo inputs; separated sorted-value majorization from orbit majorization. |
| 2026-12-02 | `"Majorization and additive tuples"`; `"Majorization and additive tuples" "Huczynska"`; the same title with `corrigendum error`; `convolution rearrangement finite groups "2026"` | Found Huczynska–Rakhmonov–Yip (September 2026), absent from the draft. Full primary source and proof were opened. This required a substantive addition, not merely a bibliography entry. |
| 2026-12-02 | `convolution two element set Cayley graph boundary critical pair finite groups majorization equality cases`; `"two-element" "Kemperman" subsets`; `"two-element" "majorization" convolution`; `"two point" "convolution" "extremal" group` | Checked the elementary orbit-boundary mechanism against critical-pair terminology. The weighted arbitrary-group statement is not a new general critical-pair theorem; its inverse description is the direct cycle/line decomposition. |
| 2026-12-02 | `"On extending Pollard" Grynkiewicz theorem sums`; `"Critical pairs in abelian groups and Kemperman" Lev 2006 arxiv`; `"Majorization and Rényi entropy inequalities via Sperner theory"` | Opened the main statement sections of the primary papers. Kneser/Pollard representation-count bounds and the integer Sperner theorem are relevant background, not the manuscript's grading/lift classification. |
| 2026-12-02 | `site:mathoverflow.net convolution rearrangement finite group majorization`; `site:eccc.weizmann.ac.il convolution majorization rearrangement group` | Returned Fourier/convolution identities, quasirandom mixing and majorization discussions. No direct competing classification was identified. Search absence is not evidence that no such work exists. |
| 2026-12-02 | `site:zenodo.org convolution majorization rearrangement groups`; `site:hexagonmath.org convolution rearrangement majorization`; `site:hexagonmath.org "convolution" "rearrangement"`; `"convolution" "Grothendieck" "majorization"` | Opened Lu's lattice cross-covariogram theorem and Pouly's connected-group profile comparison. Their variables being majorized and geometric hypotheses differ from arbitrary rearrangements of discrete input values. Hua's account was checked directly against the cited scans. |

The review reached papers posted on 1 December 2026 (Kuang–Wang), as well as the September and October 2026 papers cited in the revised introduction. It does not claim exhaustive coverage of every unindexed paper, a verified global priority result, or independent proofs of every neighboring source.

## Nearest proof comparisons

### Lev (2001)

The official author DVI was downloaded from `https://math.haifa.ac.il/seva/Papers/lineqs.dvi` and converted locally to PDF. Theorem 1, author-version pp. 4–5, and its complete proof in §3, pp. 9–11, were read. The proof correctly passes from capped representation sums to decreasing partial sums at equal total mass. The first indicator-majorization assertion does not require the separate balancing restriction used to describe the arranged output shape. Thus the manuscript's two-factor use is legitimate. Its integer conclusion follows from an injective embedding of the entire finite additive configuration into a sufficiently large prime cyclic group. The integer and prime-cyclic positive results are credited as established inputs.

### Madiman, Wang, and Woo (2021; author version v4)

The relevant arguments in §§6.1–6.4 and Lemma 6.9 were read in the primary TeX. Lemma 6.9's statement is correct, but its proof contains a false intermediate assertion at TeX line 1186: entrywise sorting need not make the sorted sum bounded by the sum of the separately sorted lists. The two vectors `(2,0)` and `(0,2)` give `(2,2)` after summation and sorting, while their separately sorted sum is `(4,0)`. The second-coordinate inequality fails.

The valid substitute is subadditivity of each top-k sum; common ordering of the target functions makes those target sums additive. Manuscript Lemma 6.2 supplies that argument explicitly. The source's conclusion is not refuted, and no claim is made that the same defective sentence occurs in the journal version of record, which was not opened. The checker includes this as an adverse control.

### Huczynska, Rakhmonov, and Yip (2026)

Theorem 1.3, p. 2, Proposition 4.6, p. 12, and the complete simultaneous-compression proof in Lemmas 3.2–3.5 and pp. 7–10 were read. The highest nonzero bit supplies a complementary subgroup for each two-point compression. The fiberwise zero-sum count does not decrease. A finite integer-valued potential decreases until every set is a binary initial segment. The majorization test-set argument and the adjacent-value consequence are valid. This closes the missing positive elementary-abelian case. The new manuscript corollary credits this input and proves its own indexing, reflection, covariance and exact-kernel assertions. No defect was found in the cited proof.

### Additional comparison papers

Grynkiewicz (2010), Theorems 1.1–1.2 in the author PDF, gives Kneser-type alternatives for sums of representation-level cardinalities in abelian groups. Lev (2006), §§1–3, places the small-sumset problem in the critical-pair structure theorem. Neither statement is a theorem about convolution-chain label orders or reflection lifts. These sections were read for comparison, not represented as a complete reproof of those papers.

Madiman, Wang, and Woo (2019), Definitions 1.1–1.3, Theorem 1.4 and Corollary 1.5, author-version pp. 2–3, uses a gap-removing arrangement preserving the sequence of values, under a log-concavity condition. Its indicator corollary confirms the established integer interval result. It does not make the arbitrary-group weighted two-point classification or the grading criterion obsolete.

Lu (2026), Theorem 3.4 and Corollary 3.5, pp. 11–12, compare the overlap at different translation vectors, majorizing the absolute coordinate vector while fixing its one-norm and imposing centered exchange fibers. The statement and its local fiber argument were opened. This is a different ordering problem from the paper's arbitrary permutations of input values. Pouly (2026), §1.3 and Lemma 2.3, PDF pp. 4 and 7, works with connected compact groups and Haar measure. Its source PDF was accessible through the web text viewer although a direct binary download returned HTTP 403; no binary-file SHA is claimed for that view.

## Historical checks

The original cote 68 PDF was downloaded afresh. Physical scans 15–17 and 19–22 were all visually inspected, and the corresponding transcription-of-record files were compared. These are folios 14–16 and 18–21. The manuscript's distinction between peak and full extremality is faithful to the leaves. On folio 21 the common-order step is expressly conditional; the paper does not attribute to Grothendieck an unconditional theorem that the notes do not prove. The optional-looking endpoint on folio 18 is left as a reading ambiguity; the paper explicitly includes the first partial sum and demonstrates what its omission would change.

Hua's modern account, §IV, was read directly. It explicitly owns the integer example `A={0,1,3,4}`; the manuscript credits it correctly. Its production record is not a substitute for mathematical checking. The two model names in the bibliography were flagged for removal because that sentence did not include the effort/date information required by the user's instructions. The record's effort settings are not supplied and should not be invented. Cote 68's English descriptive title is to be bracketed rather than presented as a verified formal title.

## Source addresses, hashes, and exact uses

The table below contains metadata only. Copies, extracted text and rendered pages of outside sources stay outside the deliverable tree.

| Work / downloaded object | Primary address | SHA-256 | Pages / use |
|---|---|---|---|
| Grothendieck, cote 68 PDF | https://grothendieck.umontpellier.fr/68.pdf | `7082a8064c87dd4e18d34821d1aa1f9885f8c49a33d7057cc567345c3b2b06d2` | Scans 15–17, 19–22; all inspected. |
| Hua, modern TeX | https://raw.githubusercontent.com/Commutator-IO/grothendieck-project/main/transcripts/68/68.modern.tex | `2eefebfe752e138de054f0e3d8be94593d359b867b9c7fd5de1836b6c62f9da8` | §IV, including explicit example credit and conditional chain discussion. |
| Lev (2001), author DVI | https://math.haifa.ac.il/seva/Papers/lineqs.dvi | `aeea70641a14dc6877d526af98cd53b20b114cc96adb904e9ab73effaf6acdd5` | Theorem 1, pp. 4–5; complete proof §3, pp. 9–11. |
| MWW (2021), arXiv v4 source archive | https://arxiv.org/src/1710.00812v4 | `c941bf66a5a6ef9125bcd1aa627a68095a35df3237c0524ba2fd9b772066b8c2` | §§6.1–6.4 and Lemma 6.9; invalid intermediate entrywise sentence identified and avoided. |
| HRY (2026), v1 source archive | https://arxiv.org/src/2609.07855v1 | `660a9279c284714edbb8ea3d55ea86c95c7d4f5cf542bb109c85512751d3723f` | Theorem 1.3, Lemmas 3.2–3.5, Proposition 4.6. |
| HRY (2026), v1 PDF | https://arxiv.org/pdf/2609.07855v1 | `a1f5d5feb80c785653dfab7022ab39889ae8acf5d103f6513a7fc570ed23d386` | pp. 2, 7–10, 12; functional comparison on pp. 13–14 also opened. |
| Grynkiewicz (2010), author PDF | https://www.diambri.org/Mathpdfs/pollard--vFIN.pdf | `9dfd5f36ea1539b8dad90cab961b2ef6c432409435a570091032ca191e0d1695` | pp. 1–5, exact main statements and scope. |
| Lev (2006), arXiv v2 PDF | https://arxiv.org/pdf/math/0508179v2 | `e387d56691f53e1044fcec9f3c008c74b09d64240da8b5a16f1beb5d45fa60ff` | pp. 1–4, critical-pair and period definitions and classical statement comparison. |
| MWW (2019), arXiv v3 PDF | https://arxiv.org/pdf/1712.00913 | `f87831cec4e02376ed4f8140a81a9374a8ca89bdbb91a500d983fe9b362d606b` | pp. 1–5; Theorem 1.4 and Corollary 1.5. |
| MWW (2019), source archive | https://arxiv.org/src/1712.00913 | `259a95f568c7cb4801f34210fd046d17600976f6620a6e1108237562ba0c95a0` | Version metadata; the mathematical comparison used the PDF. |
| Lu (2026), v1 PDF | https://zenodo.org/records/22178367/files/covariogram-balancing.pdf | `45999b5d22fcd9a94c052303486047e1d7b0b7771fdd7ac9515f04c9b8a2f83e` | pp. 1–3, 7, 11–12, statement/local-argument comparison only. |
| Pouly (2026), v2 web PDF view | https://hexagonmath.org/pdf/2611.00892v2 | Not downloaded as a binary file; no original-file hash asserted. | §1.3, Lemma 2.3; scope comparison only. |

Hashes and source locators for Fernando, MMX, Satomi, Pruss, Hermon and coauthors, Alqasem and coauthors, and Kuang–Wang are in `VOL_IV_B_COMBINATORIAL_papers_supporting_source_report.md`.

## Additional APA references used in this audit

Grynkiewicz, D. J. (2010). On extending Pollard's theorem for t-representable sums. *Israel Journal of Mathematics, 177*, 413–439. https://doi.org/10.1007/s11856-010-0053-6

Lev, V. F. (2006). Critical pairs in abelian groups and Kemperman's structure theorem. *International Journal of Number Theory, 2*(3), 379–396. https://doi.org/10.1142/S1793042106000620

Lu, S. (2026). *Exact coordinate-balancing calculus and sharp stability for symmetric lattice cross-covariograms* (Version 1) [Preprint]. Zenodo. https://doi.org/10.5281/zenodo.22178367

Madiman, M., Wang, L., & Woo, J. O. (2019). Majorization and Rényi entropy inequalities via Sperner theory. *Discrete Mathematics, 342*(10), 2911–2923. https://doi.org/10.1016/j.disc.2019.03.002

Pouly, B. (2026). *Sharp inequalities and stability for real profiles on arithmetic progressions* (Version 2) [Preprint]. Hexagon. https://hexagonmath.org/2611.00892v2

## Assessment of novelty and usefulness

The defensible contribution is the exact normalizer-quotient parity condition together with the separate torsion-lift obstruction, the complete weighted orbit description on arbitrary groups, and the precise boundary between compatibility and extremality. The two-point mechanism is elementary and closely related to standard small-boundary arguments; the paper should not present it as a new general theory of critical pairs. Its value is a complete sharp statement with every equality case and the ambient-group torsion qualification, integrated with the chain-system question.

The paper serves specialists comparing discrete concentration functions, additive-combinatorial extremizers and noncommutative convolution. It is a coherent local classification paper, not a solution of the global classification of cardinality-complete exact systems. The newly credited binary-group theorem is a genuine positive ambient class, but its majorization result belongs to Huczynska, Rakhmonov and Yip. The search did not identify a source containing Theorem A's full label-order/lift statement. This last sentence records the outcome of this search, not proof of originality.
