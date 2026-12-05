# Relative-position paper: author review and release record

2 December 2026. GPT-6 Astra Pro (OpenAI). A separate reasoning-effort setting was not exposed. This is the author's proof, source, computation, and page review, not the commissioned uninvolved referee report.

## Released candidate

The standalone manuscript is *Contact enumeration in alternating arrangements: Boolean intervals and Grothendieck's relative-position surfaces*. The author field is blank, the date is 2 December 2026, and the text is dedicated to the public domain under CC0 1.0. The mathematical manuscript is complete at 28 pages. The PDF has no author metadata. Every local TeX input has the required `VOL_IV_B_COMBINATORIAL_papers_` prefix; all eight inputs are included alongside the main TeX. No external publication, source transcript, or copied source-code file is included in the paper directory.

Accepted compilation is pass 7, after the reference passes. The log contains no warnings, undefined references, overfull boxes, or underfull boxes. The final PDF is 443901 bytes and has SHA-256 `1dbe3f2b50271b48ebcfba20f0b8297129d688984be293923934bd8a3cb2fd2f`. The main TeX has SHA-256 `5ee507bef95c02b1366746902ab9f5de19289893cc01e03925035a4074c053f7`. BUILD, editable BibTeX metadata, explicit APA-style typeset references, deposit metadata, and the original certificate program are included. The artifact manifest records the remaining hashes.

## Main statements and proof audit

All six main results, with the necessary definitions, are stated in Section 1. The single Proof overview follows these statements and the source/priority discussion. The local statement register has 30 entries, including main results, definitions, auxiliary results, and examples.

| Main result | Label | Author proof checks and boundaries |
|---|---|---|
| A: full contact polynomial | `thm-relpos-contact` | The ternary-row condition requires both resolutions of a zero to be valid. This excludes the invalid endpoint-zero pattern. The constant-row recurrence retains the zero corner. The rectangular case retains the zero bridge. The distinguished-line double count is divided only when `n-2j` is nonzero. The odd top coefficient and even saturated coefficient are established separately. Negative powers in the displayed formula are interpreted in the rationals; the complete coefficient is integral. |
| B: Boolean intervals by rank | `thm-relpos-boolean` | The matching/facial structure is credited to Poliakova. The new assertion is its exact enumeration in every rank. In the converse proof, two incident variable edges and a third row position force a forbidden three-term alternating row. This is why the hypothesis `n >= 4` matters. The `n=3` Boolean rank-three interval is explicitly excluded and tested. The factor two records two distinct orientations, not two copies of an unoriented interval. |
| C: saturated contact compatibility | `thm-relpos-saturated` | Blocks are full rank-two flats, not arbitrary subsets. The proposed localization is checked to be well defined on old cocircuits, including multiple points. The signs form a switching problem on a complete multipartite graph. Triangles suffice with at least three blocks; four-cycles are used for two blocks. The six-line reduction is restricted to uniform matroids. The cyclic matching classification supplies the even top coefficient of A. |
| D: boundary identities and cell structure | `thm-relpos-boundary` | The Sturmfels–Ziegler contraction map is used with its actual point-fiber and upper-slice hypotheses. Restriction to a full inverse image is justified by those unchanged hypotheses, not by an invalid blanket restriction rule for homotopy equivalences. The vertex-contact subspace is the full inverse image of a circle model. Principal-ideal cones establish the regular cubical/polygonal structure. A fixed nonzero localization coordinate prevents antipodal identifications inside a closed cell. |
| E: completed reflection surface | `thm-relpos-surface` | Definition 1.1 fixes the empty-fan, empty-corridor, side, and endpoint conventions before the topology is claimed. The local order proofs treat multiple points. The lens proof uses a specified Euclidean rank-three program, rather than assuming an arbitrary directed graph is acyclic. Ordinary corner circuits and exceptional four-cycles are treated separately. Truncation identifies each old-line completion as a Möbius band. Closedness of the finite gluing relation, four distinct face labels around a corner, connectedness, and embedded characteristic disks are proved before applying the classification of surfaces. |
| F: marked comparison and selected squares | `thm-relpos-comparison` | The appendix preserves the marked boundary circles at the actual parallel points. Contractible sectors and meridian pieces are obtained from the contraction map; local disk links and the separation argument justify the punctures. Equivariant homotopy gluing gives the marked punctured-projective-plane comparison. Selected diamonds are tied to adjacent boundary-event ports, so the inclusion has the actual attaching maps. It contains the full one-skeleton and every band rectangle. The normal kernel is generated by the unselected square boundaries, and all missing cells are counted. The equality criterion and the explicit band blow-down are proved. |

The six-line table gives an accepted sign vector or a negative triangle for each of the fifteen matchings in each of two explicit realizable arrangements. Their different contact counts give crosscap numbers 23 and 47. The seven-line example keeps the old contact-support phenomenon while showing explicitly that inclusion of contact supports does not determine specialization: a nonzero sign can be reversed. The straight-line parameter surface is separately identified, so it is not silently equated with the full pseudoline surface.

## Independent reconstruction and exposure boundary

Root completed a statements-first reconstruction of R1–R5, covering A–C, before opening the candidate proof. That independent memo has SHA-256 `7ac96f5365381b29be4fa0b43f61bd3d726f22e0237a451cc51b994e47ddffc1`; its exposure-freeze JSON has SHA-256 `f1635bed13f3238db25e96d703fc4a8367738762fedf9985710c6cba4fcc0bd8`. I read that memo only after my own preparation had been frozen. The root records have not been edited.

A separate self-contained A–F statements-only packet, including the full geometric definitions for D–F, is frozen at SHA-256 `5808359ef3c709a33fe375db7ad86e77ceca4f90fa7ecf7ef3761ff2cd3beca5`. It is separate from all proof inputs. The fresh referee must receive this packet before opening the candidate geometric proofs if the remaining statements-first reconstruction is to retain its intended exposure boundary.

This is same-model independence between proof attempts using the same statements and declared literature. It is not different-model verification or formal proof. The commissioned fresh whole-paper referee and the root's final acceptance remain pending. The manuscript, deposit record, and BUILD state this accurately.

## Exact original computations

The delivered Python program is original authoring code with clean integer-vector and combinatorial inputs. It imports no source-tree or audit module and reads no supplied answer table. It reconstructs chirotopes, rank-two localization rows, compatible ordinary extensions, signed basis-exchange conditions, perfect matchings, and inclusion-poset intervals. Arithmetic is exact.

The completed default run verifies every alternating contact coefficient for `3 <= n <= 10`, including the contact-free distinguished-line count and the two boundary identities; direct Boolean-interval cardinalities through six labels; and every perfect matching through fourteen labels. The latter includes 135135 matchings at fourteen labels and exactly the eight predicted accepted matchings there. The all-rank Boolean count at six labels is `(148, 264, 114, 8)`.

The second six-line fixture has coefficients `(80, 150, 75, 10)`. Three further fixtures contain old multiple points. The derivative identity is tested at each old vertex, rather than only after summing over vertices. Signed basis exchange is checked in 2419719 conditions: 1043067 for the alternating arrangements through six labels, 1351050 for the second six-line and multiple-point fixtures, and 25602 for the three seven-line signatures. Negative controls cover the endpoint-zero error, equal signs around a zero, an inadmissible six-line matching, the exceptional three-label Boolean interval, and the distinction between contact-support inclusion and specialization.

Program SHA-256: `4b7d9333769b29ab4c520195a7bbf20ccd1c431d664a91cf75ee3f4655e99421`.

Completed JSON SHA-256: `28c67681bbdc8374c1640789139c9d0c1751938fecf4abebc81c43f92ef08101`.

The program does not construct polygon side gluings. Its surface counts are explicitly labelled predictions of the proved formulas. These finite checks corroborate the stated proof steps and examples; they do not prove the uniform family or the surface theorem by exhaustion. Earlier reproduction of supplied gluing code is not relabelled as a new independent implementation.

## Literature and historical coverage

The exact opened primary representations, locators, and hashes are recorded in `VOL_IV_B_COMBINATORIAL_papers_AUTHORING_PRIMARY_SOURCES.json`, with the frozen preparation manifest preserved. The authoring discussion separates the following prior results from the new enumeration:

- Ziegler's uniform-extension dictionary, inclusion theorem, and zero-contact count; Chau's two-case contraction proof, which is refined by retaining zero signs.
- Poliakova's 2026 facial-interval structure and matching/Boolean correspondence, read in the full nine-page primary text. That correspondence is not claimed as new. The present paper counts those intervals by rank.
- Las Vergnas's localization theorem, using the checked published Backman–Santos–Yuen Lemma 2.4 on page 978. The arXiv version has different numbering and is not substituted for that locator.
- Sturmfels–Ziegler's Euclidean rank-three extension-space argument and its concrete contraction map, with exact author-version page and proposition references.
- Felsner–Weil's arrangement sweep input and Welker–Ziegler–Živaljević's homotopy gluing lemma, with their primary author-version locators.
- The stated Hatcher and Putman topological results. Only the cited scopes are claimed read, not the entirety of either book or notes.

The earlier 41-page manuscript is identified as an unpublished manuscript dated 30 November 2026; no public identifier is invented. Grothendieck's changing conventions and the distinction between the note's `1-chi` convention and crosscap number `2-chi` are stated. Hua's register is not treated as a proof of the global gluing theorem. The source-transcription evidence is distinguished from direct ink inspection; no direct scan-image reading was performed for this authoring version.

The companion disposition file covers all 31 formal claims of the controlling earlier manuscript, its additional three-line example, and the 374 scoped cote-154 note items. The marked-puncture and selected-square results are retained because they explain exactly how the surface changes the extension complex and where its genus correction comes from. The signed-polygon recognition family is an alternative encoding: it does not add a contact count, interval count, or surface comparison invariant, and its uniqueness component has a separate established Bohne–Dress route. The disposition records that reason and the relevant prior source rather than silently dropping the family. Principal/critical-position, full dihedral-monodromy, tether/transport, and weighted-realization claims retain their exact missing hypotheses or proof gates; none is silently promoted to an unconditional theorem.

The primary-literature searches support the scoped priority discussion, not a proof that no other publication contains the result. No exhaustive novelty claim is made from negative search results.

## Newcomer-facing read

The first section defines ordinary positions, retained orientations, full vertex supports, contact number, the polynomial, and the relevant Bruhat order before using them. It distinguishes projective pseudoline extensions from straight-line extensions. The six main statements are complete in that section; in particular, the endpoint conventions needed to formulate E and the cell replacement needed to formulate F are not deferred to their proofs.

The proof order reflects logical dependence: signed compatibility supplies the missing even coefficient; the ternary-row model and weighted contraction give all other coefficients; the interval proof explains the same coefficients combinatorially; the extension-space and local surface arguments explain the topological values. The marked comparison appears in a complete appendix because it explains what is retained and omitted by the surface construction. Tables display exact coefficients and all fifteen six-line matching certificates. No implementation details are inserted into the mathematical definitions or claimed as substitutes for proof.

The paper remains intended for readers familiar with rank-three oriented matroids, higher Bruhat orders, and basic CW topology. It provides the exact localization and extension-space forms used; it does not attempt to reprove the full classical localization or extension-space theorems.

## Page-by-page visual inspection

All 28 pages of the accepted PDF were rendered after the final compilation completed, then inspected in seven four-page contact sheets at readable resolution. The individual page images remain in `render/`. Earlier attempts made during an active compilation were discarded; they are not the inspected final render.

| Pages | Contents inspected | Outcome |
|---|---|---|
| 1–4 | Title, blank author area, abstract, definitions, A–D, beginning of quotient definition | Legible title and body; displayed formulas and theorem labels are complete; no clipped material. |
| 5–8 | Completion of quotient definition, E–F, exact source discussion, sole proof overview, start of saturation proof | Dense but readable; no overlap or out-of-margin content; the proof overview's continuation onto page 7 is clear. |
| 9–12 | Cyclic matching argument, ternary model, recurrences, rectangular decomposition, double count | Equations and lists fit. The final two lines of Lemma 3.1 continue at the top of page 10; this is a conventional theorem-page continuation, with the proof beginning immediately below. |
| 13–16 | Coefficient extraction, interval proof, contraction map, cell structure, derivative identity | No unresolved references, truncated equations, or malformed theorem endings; proof boxes and page numbers are clear. |
| 17–20 | Corridor/lens analysis, ordinary four-cycles, exceptional strips, cell embedding/count proof | Case prose and the small corner table are readable; all long formulas remain within margins. |
| 21–24 | Coefficient table, explicit six-line examples and all matching certificates, seven-line matrix, marked comparison | Table columns and signs are legible, matrices fit, captions are complete, appendix heading and transitions are clear. |
| 25–28 | Marked puncture comparison, selected squares/blow-down, method disclosure, APA references | No broken equations or missing reference text. Long URLs wrap within the text block. Final references occupy a natural partial last page. |

No layout repair is required for this authoring release. Root's final expert/newcomer/page review and the new referee may require further mathematical or editorial changes; their reports must be kept distinct from this record.

## Remaining release gate

Release this candidate to the uninvolved referee, preserving the statements-first boundary for D–F. Resolve any objections in the manuscript and update the status and method disclosure only after the actual review. This authoring record does not declare the external/public deposit authorized or performed.
