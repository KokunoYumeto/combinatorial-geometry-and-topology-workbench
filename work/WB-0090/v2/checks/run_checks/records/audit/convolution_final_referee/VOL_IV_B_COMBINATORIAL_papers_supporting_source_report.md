# Supporting-source verification for the convolution referee

**Date:** 2 December 2026. **Reviewer:** a separate instance of GPT-6 Astra (OpenAI), ChatGPT Pro mode; the runtime exposes no separate reasoning-effort setting. This is a targeted source and citation check, not a human review, a complete reproof of these seven sources, or a priority determination. No manuscript file was edited.

**Material checked:** the convolution manuscript's introductory comparison of Fernando, Madiman–Melbourne–Xu, Satomi, Pruss, Hermon and coauthors, Alqasem and coauthors, and Kuang–Wang, together with the corresponding bibliography entries. Primary source statements and their local definitions were opened. LaTeX source was used for the arXiv papers; publisher/archival PDFs were used for Fernando and Pruss. Pruss's printed pp. 84–86 were also visually inspected because text extraction loses several formulas.

## Required and recommended changes

| ID | Place | Finding | Concrete answer / repair |
|---|---|---|---|
| SS1 | Bibliography entry `Hermon` and its author–year citation | The entry calls this a 2024 preprint, although the publisher's version of record was published on **13 May 2026**. The December 2026 issue information is later than the online publication date. | Replace the main reference by the 2026 journal citation below. The statement checked in full is Theorem 1 of arXiv:2409.16869v1, p. 5. Retain the author-version URL and identify that locator explicitly unless the journal theorem numbering is separately checked. |
| SS2 | Introduction, Alqasem comparison | “Single-crossing convex-majorization” is less precise than the actual cited theorem. Section 2 is explicitly headed *Convex majorization* and calls its method Whitt-type. Theorem 2.1 allows one interval on which the density difference has one sign and its complement the opposite sign, hence potentially two crossing endpoints. | Prefer “use a Whitt-type convex-majorization comparison for discrete α-concave laws,” citing Theorem 2.1 or Section 2. This is a terminology refinement, not a claim that the source is erroneous. |
| SS3 | Introduction, MMX comparison | The phrase “the general extreme-point principle there” is correct but leaves its exact locator implicit. | Optional precision: cite Theorems 1.5–1.6 instead of Theorem 1.6 alone, since 1.5 is the general principle and 1.6 is its non-atomic group consequence. |

No other repair is needed to the seven cited scope comparisons. In particular, none is being used as an input to a new mathematical proof in the convolution paper; their role is to distinguish neighboring results from its discrete sorted-value problem.

## Exact source checks

### Fernando (1997)

**Opened:** publisher PDF, Section 1, printed pp. 231–232; Theorem 4.11, printed pp. 244–245. All representations under discussion are finite-dimensional real representations, and a “linear group” is faithful. The order compares a point to the convex hull of another point's group orbit. The Convolution Theorem first concerns compact orbit-convex sets and Lebesgue convolution on the representation space; the text extends it to nonnegative orbit-decreasing functions when the convolution exists. Theorem 4.11 characterizes finite linear Coxeter/reflection groups and includes the canonical-plus-trivial decomposition.

**Assessment:** the manuscript's distinction between orbit majorization on a real representation and decreasing value lists on a discrete group is exact. The theorem is not a classification of finite groups equipped with the convolution-chain axioms. Bibliographic metadata and page range 229–249 agree with the publisher PDF.

### Madiman, Melbourne, and Xu (2017)

**Opened:** arXiv:1705.00642v1, 1 May 2017, LaTeX and PDF. Theorems 1.5 and 1.6 both occur on PDF p. 5. Theorem 1.5 treats coordinate-convex lower semicontinuous functionals of measures on Polish spaces and reduces their suprema to specified extremal measures. Theorem 1.6 assumes a Polish σ-locally compact group with **non-atomic left Haar measure** and compares the essential supremum of a product law with those of independent uniform laws having the same individual density maxima, with a Dirac convention at infinite maximum.

**Assessment:** the manuscript expressly distinguishes the general extreme-point principle from the non-atomic group statement, correctly. Theorem 1.6 is neither a counting-measure theorem on a discrete group nor a sorted-profile comparison for all permutations. The opened arXiv record remains a preprint record; the targeted current-title search did not identify a journal version.

### Satomi (2023)

**Opened:** the journal's complete HTML statement of Theorem 1.2 and arXiv:2204.00742v8, revised 15 January 2023, LaTeX. The candidate arXiv identifier was checked against its title and author and is correct. The journal publication date is 25 January 2023. Here m(G) is the infimum of Haar volumes of open subgroups, and the theorem requires the sum of the two support volumes to be at most m(G), in addition to its measurability and finiteness conditions.

**Assessment:** for a discrete group with counting measure the trivial subgroup is open and has measure one, so m(G)=1. Two nonzero finitely supported functions have support-size sum at least two. The manuscript's exclusion is therefore correct, including finite groups. The journal metadata, volume 29, Article 13, and DOI match.

### Pruss (1997)

**Opened:** the NUMDAM archival article and catalogue. The walk is specified on printed p. 84: a fixed nearest-neighbor transition parameter p and a reflecting left endpoint, with a spatial survival probability s_j attached to each visited site. Theorem 1, p. 85, compares survival up to reaching N+1 under decreasing rearrangement of the s_j for p∈[0,1]. Theorem 3, p. 86, compares survival times on the half-line for p∈[0,1/2].

**Assessment:** describing the result as rearranging spatial killing probabilities with a fixed transition geometry is accurate (the paper parametrizes their complementary survival probabilities). It does not rearrange independent increment distributions or prove the convolution paper's universal profile condition. Both theorem numbers and the bibliographic metadata agree. No broadening to all p is made in the manuscript.

### Hermon, Huang, Pedrotti, and Salez (2024 author version; 2026 journal publication)

**Opened:** arXiv:2409.16869v1, 25 September 2024, LaTeX and PDF; publisher metadata for DOI 10.1007/s00440-026-01498-6. Section 1.2 fixes a finitely supported probability vector μ on a discrete group and a continuous-time right-multiplication walk. Assumptions A1–A2 impose conjugacy invariance and reversibility. Theorem 1, author-version p. 5, bounds varentropy by a universal constant times the sum of V(μ_i t), with V(t)=t log²(1+t^(-1/2)); the free abelian walk gives the matching comparison.

**Assessment:** the manuscript's mathematical description is correct. Its bibliographic status is outdated: the publisher records acceptance on 1 May 2026 and publication/version of record on 13 May 2026, volume 196, pp. 2085–2102. This source is not merely an unpublished preprint as of the review date. The journal's full text was not opened through the subscription wall; the detailed statement check is explicitly of the available author version.

### Alqasem, Aravinda, and Marsiglietti (2026)

**Opened:** arXiv:2610.05439v1, 4 October 2026, LaTeX and PDF. The authors are Abdulmajeed Alqasem, Heshan Aravinda, and Arnaud Marsiglietti. Section 2 and Theorem 2.1 appear on p. 5. The theorem has equal total integrals, an ordered first moment, and an interval on which f−g has the opposite sign from outside; its conclusion concerns nondecreasing convex test functions. The introduction applies that principle to discrete α-concave laws and compares them with α-affine models.

**Assessment:** this is a convex stochastic comparison under a shape condition, not the convolution paper's all-rearrangements majorization. Names, initials, year and title match. Use “Whitt-type” for the exact mechanism, as specified in SS2. The opened record is a 2026 preprint; no journal version was found in the targeted current-title search.

### Kuang and Wang (2026)

**Opened:** arXiv:2612.02209v1, 1 December 2026, LaTeX and PDF. Theorem 1.4, p. 3, supplies an absolute threshold n₀ such that every subset of at least n₀ nonidentity elements in a finite group has an ordering with pairwise distinct nonempty partial products. The definition of valid ordering is on p. 1. The source's p. 28 includes an acknowledgment of development through discussion with an unnamed AI assistant; no model or effort is specified there.

**Assessment:** the manuscript describes the correct object being rearranged and does not erase the large-set hypothesis by claiming the theorem for every subset. This result is about ordering a set of group elements, not rearranging the values of a convolution factor. Author names, title, version, date, and theorem number match.

## Corrected APA reference for SS1

Hermon, J., Huang, X., Pedrotti, F., & Salez, J. (2026). Concentration of information on discrete groups. *Probability Theory and Related Fields, 196*(3), 2085–2102. https://doi.org/10.1007/s00440-026-01498-6

For the detailed locator used in this review, add: “Author version, Theorem 1, p. 5: https://arxiv.org/abs/2409.16869v1.” The publisher HTML metadata also verifies volume 196, issue 3, issue date December 2026, and online date 13 May 2026.

## Source addresses and hashes

The source copies, extracted text, and rendered source pages remain outside the deliverable tree in `external/convolution_final_referee`. Only this original audit report is deliverable.

| Source | Primary address | SHA-256 of downloaded source |
|---|---|---|
| Fernando publisher PDF | https://msp.org/pjm/1997/180-2/pjm-v180-n2-p03-p.pdf | `0f177eab54e2eee015fb32313b681999e07558550e36872f32ffcfbdef507e99` |
| MMX source archive, v1 | https://arxiv.org/src/1705.00642 | `f016da3a69fd2b77920f03b69afe4a023a8df0f9105e22c898b2ffdd164b8ce7` |
| MMX PDF, v1 | https://arxiv.org/pdf/1705.00642 | `979797ca0beef0c8ef1b2d1b444840adfb7cc3f7d1831ddd1af58c1d4248ba2c` |
| Satomi source archive, v8 | https://arxiv.org/src/2204.00742 | `f077f1828c69e144490d9e2e2357efd5dc8689bc624de7b800cc381ab9da6240` |
| Satomi journal HTML | https://link.springer.com/article/10.1007/s00041-023-09991-5 | `23b3a2a2f4c44d9ca5c3a2fd485b890b7cc1fdc49c84c32863b768cc93e23558` |
| Pruss archival PDF | https://www.numdam.org/item/AIHPB_1997__33_1_83_0.pdf | `64507ebe32456086b1ce6405a6ad83f63996d574978810ef3f37f1c5ea973fe7` |
| Hermon et al. source archive, v1 | https://arxiv.org/src/2409.16869 | `ee685f567e479f723b28d06c8a8c82d345dfb87ca377865414b411891e86c4e2` |
| Hermon et al. PDF, v1 | https://arxiv.org/pdf/2409.16869 | `724e0af0a8fc7b54157653008a00d498ebdf6ce29fe382e1a56b5434db034852` |
| Hermon et al. publisher metadata | https://link.springer.com/article/10.1007/s00440-026-01498-6 | `f5fd6408b5a39c0080bf59b8fdc2963847d8e88254010b03129b45ccb6569868` |
| Alqasem et al. source archive, v1 | https://arxiv.org/src/2610.05439 | `67c56c1391956c6e6c0d430bb6f52d8a599fc7da72081ec142057ed3ee6b6c71` |
| Alqasem et al. PDF, v1 | https://arxiv.org/pdf/2610.05439 | `522351748479cc040f1b0f4cd875bbea050f8d586ac7827ef3d4ba5f376b5000` |
| Kuang–Wang source archive, v1 | https://arxiv.org/src/2612.02209v1 | `dcc8971ffedc0383bd060912055d20a92aebc9cfc05996cad8136251de996ba3` |
| Kuang–Wang PDF, v1 | https://arxiv.org/pdf/2612.02209v1 | `123767e9f8624383b7a6a78fc0d1a1452d53cc85b1f3665345e8b91bed20acd5` |

## Check classification

All seven entries receive **targeted source/statement comparison** events. None receives an independent-reproof or formal-certification event from this task. Published status is confirmed for Fernando, Pruss, Satomi, and Hermon et al.; the cited arXiv versions are the verified records for MMX, Alqasem et al., and Kuang–Wang. The source comparisons support the manuscript's distinctions, subject to SS1 and the precision refinements SS2–SS3 above.
