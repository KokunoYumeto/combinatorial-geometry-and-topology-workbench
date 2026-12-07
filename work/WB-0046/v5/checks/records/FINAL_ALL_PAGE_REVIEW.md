# Final all-page visual review

## Verdict

**PASS — all 26 pages of the exact final PDF were individually rendered and opened with view_image.** The review found no clipped text, equation collisions, unreadable or missing glyphs, broken table continuations, or footer overlaps. The review completed at **2026-12-07 09:37:06 UTC**; this record was prepared at **2026-12-07 09:40:45 UTC**.

This is a visual layout gate for the exact PDF identified below. The source-aware finite-cap proof comparison is recorded separately in FRESH_FINITE_CAP_SOURCE_COMPARISON.md/json.

## Exact source, PDF, and build identity

| Artifact | SHA256 |
|---|---|
| Final source, grothendiecks_conformal_surgery_finite_cap_data_one_cut.tex | 9feaa8e02cb6450e07dfb5521d25ccc9f96163dc4b29f08332c37429d9677587 |
| Final PDF, same basename | ee16393c7ac02f7c7af19ddcfc5cabe95c6b66f232e66afa849a1f3cbb4cd9f3 |
| BUILD_RESULT.json | 742ab5ef5959fea40d78e2c87118e5fdce8034a0cb62bdc0cc5a575d05d0b59d |

Source and PDF directory: /workspace/scratch/c80dffcaa5c0/COMPLEXITY_JOINT/PART_A/AUDIT/papers/88_2612.00005v3/next_version/.

Build receipt: /workspace/scratch/c80dffcaa5c0/COMPLEXITY_JOINT/PART_A/AUDIT/papers/88_2612.00005v3/records/BUILD_RESULT.json.

The build receipt's timestamp is **2026-12-07T09:32:26.022412+00:00**. It records three passes, each with exit code zero; no undefined-reference warnings; no overfull hboxes or vboxes; and 26 PDF pages. Those are the build receipt's verified contents. No rebuild was performed for this review.

The final PDF is **463702 bytes**, PDF **1.7**, with **26 A4 pages**, size **595.276 × 841.89 pt**, and zero page rotation, as confirmed by pdfinfo. Its hash was checked before rendering, after rendering, and again after all individual page inspections; it remained the exact value above. The source and build receipt hashes also remained unchanged at the post-inspection check.

## Final-candidate boundary

The originally assigned earlier PDF had SHA256 f1ad0ead1f9943dd10241ba45f495e0a80a613dc9e21f191e5e741c97944ec41. Before any rendering or image viewing began, the root paused the review to correct the warning about reduced and unreduced gamma phases and its closing provenance note.

**No page of that earlier PDF was rendered or viewed.** Every image and observation in this record belongs to the new final PDF with SHA256 ee16393c7ac02f7c7af19ddcfc5cabe95c6b66f232e66afa849a1f3cbb4cd9f3. The corrected warning is visibly present on page 5; the closing correction note is visible on page 25.

## Rendering and direct viewing

The renderer was **pdftoppm 26.05.0**, using **150 dpi PNG** output. A fresh directory was created specifically for this final PDF:

/tmp/paper88_final_pdf_view_3yo1ivm6

The exact command was:

    pdftoppm -r 150 -png /workspace/scratch/c80dffcaa5c0/COMPLEXITY_JOINT/PART_A/AUDIT/papers/88_2612.00005v3/next_version/grothendiecks_conformal_surgery_finite_cap_data_one_cut.pdf /tmp/paper88_final_pdf_view_3yo1ivm6/page

Rendering started at **2026-12-07T09:34:12.003623+00:00** and completed at **2026-12-07T09:34:23.498392+00:00**. All 26 images are **1241 × 1754 pixels**. Their paths are /tmp/paper88_final_pdf_view_3yo1ivm6/page-01.png through page-26.png.

Each of the 26 PNG files was passed separately to the actual view_image tool and displayed. Calls were grouped in pairs for transport only: there were **26 individual view_image calls**, covering pages 1 through 26 exactly once. No contact sheet substituted for a page view, and no extracted-text-only layout decision was used.

The page observations below were made after the corresponding images were viewed. They include the visible page numbers and content transitions, along with checks of legibility, margins, equation placement, references, tables, headings, and footers.

## Per-page hashes and observations

| Page | Rendered PNG SHA256 | Result | Observation |
|---:|---|---|---|
| 1 | f0d1c7a09af863429a7bf11de88892ca64245723d86f41096feff089466b2bd5 | PASS | Title, date, abstract, first contents entries, and authorship footnote are legible. The contents continues onto page 2; the footnote rule and page number are clear, with no collision or clipping. |
| 2 | b9837865a9e4a73b9bf88729165033c4a0588376df35b09133604b5a4565cfba | PASS | Contents continuation and Section 1 heading fit cleanly. The three-column question/answer/location table has readable wrapped entries and consistent column alignment; its continuation runs to page 3 without clipped text. |
| 3 | ccb3eb8a106ce6373e43a3dbbc5750a2ad1b3aeca048054faaa2b813a970b791 | PASS | The continued question/answer table repeats its header, closes with a rule, and keeps references inside the third column. The following prose and Section 1.1 transition are legible, with an unobstructed page number. |
| 4 | 08bc91c355ad266722361c84ff05988f584ae8d52a4bb54719b39cd797802ac9 | PASS | Literature discussion and Section 1.2 are cleanly set. Theorem A, its main display, both jet orders, and the linear-recovery clause all fit on the page with clear symbols and no clipped bottom lines. |
| 5 | e7b97a8b494887092b45a35f9669c72eaad729b1de6172c7c3d9144eb93ee544 | PASS | Section 1.3, the cap/tensor definitions, and equations (1.1)–(1.4) are legible. The corrected reduced-quotient versus unreduced-phase paragraph is present and fits within the margins. Theorem B starts with its defining display and continues normally on page 6. |
| 6 | 3e0bced1847eedc43ddbd33df82e0c184f184d98ebd9436253d9662846e50a60 | PASS | Theorem B continuation, endpoint formulas, tensor map, and Theorem C are clear. Long displayed domains and Fenchel–Nielsen formulas fit without overlap; Section 1.3.2 begins with accompanying text. |
| 7 | 67dc0cdf04640cb311fc5c9ca4797c84c8817ddf14a2f52015b98178567f8019 | PASS | Attribution paragraphs, Section 1.4, and the finite-data proof overview are legible with consistent text width. Section and subsection headings have sufficient following text; no citation or formula crosses the margins. |
| 8 | e176d163fc0a6178ffcb332913c5e6513f206e4916c107a017c7984b82561337 | PASS | The four-puncture overview, Part I divider, Section 3, and Definition 3.1 have clear hierarchy. The Schwarzian and local power-model displays render correctly; Lemma 3.2 continues onto page 9 without loss. |
| 9 | 592f4295340f5d1f2c723b3c1aafefc3918afd5a7ae0d6fb2b29a565798fc2f7 | PASS | Lemma 3.2 continuation, end-residue formula, seam-coordinate proof, and the opening of Section 4 are clearly rendered. The sextic display and equation (4.1) fit within the page; proof-ending squares are visible. |
| 10 | a42b90c1a855cf720eac756a7415a4c61bf0845d947f608e77140613fa7f245c | PASS | The sextic proof, stable divisor obstruction, and opening of Theorem A's proof have readable fractions, derivatives, bundle powers, and inequalities. Dense mathematical text and the last display remain within the margins. |
| 11 | 67e720578240b77574239f3f2633e88b709b1a359ad190ef535f487347667510 | PASS | The unknown-length proof and linear reconstruction equation (4.4) are legible, followed by the unstable example and cap-rigidity corollaries. The final corollary statement fits before its proof continues on page 12; no text is cut off. |
| 12 | f23f336e853ebb801b031bc4a3f2820208e73ee5af259af2772cdb798d9556f7 | PASS | The forgetting-end proof and interpretation, Proposition 4.7 with its affine-periodicity display, and Section 5 with equation (5.1) are readable. The lower-page prose continuation is intentional and stays clear of the footer. |
| 13 | 82dde1f2ceff307386a72a40b9f66a5b79f7e0c91e335382b1047942446756a2 | PASS | Proposition 5.1 and the aligned formulas for b and c are clear, as are the two coefficient expansions and inverse series. The fixed-circumference example is readable; Corollary 5.3's statement ends cleanly before its proof on page 14. |
| 14 | fecdb94e4755e8250bf5a9fd2d27182548bc7d7d68a6d7d0e95839318b98e08a | PASS | Corollary 5.3's proof, the Part II title, and Section 6 transition are well separated. The cap-map display and Koebe/tensor proposition fit, with legible derivative-vector and dual-coordinate notation. |
| 15 | 028db730fe59e6c81e2e1f3b5c455d4c19c8b6779908606fda810329c036bde8 | PASS | Section 7, Proposition 7.1, the hypergeometric solution pair, quotient, and gamma-phase definition all render clearly. The long equation (7.5) and Lemma 7.2's phase derivative remain inside the text block. |
| 16 | 70e7329b73f159fa0a720d55f55560b32fa14b2105c2787b976c78e82d88f740 | PASS | Wronskian and cusp-limit arguments are legible, with readable special-function notation and citations. Section 7.3 and the exponential seam/radius formulas have clear fraction bars and parentheses; the proof continues normally. |
| 17 | 1e9f27cba76d0bdd12861c24cfc9104e1389637e8eedd0bc5f1537851768e3d6 | PASS | The metric pullback, radius expansion, Fırat specialization, duplication formula, and continuous-phase equality are fully visible. Nested gamma-function fractions and exponents are clear; proof-end markers and footer do not overlap content. |
| 18 | 2729ac6d1adbc09140454b7c130fb28987b4fce1efa9dd17595e4d58633766d3 | PASS | Section 8 and Lemma 8.1 render cleanly. The cosine integral, positive-kernel formula, integration-by-parts displays, and Stirling expression have readable limits and superscripts and fit within the margins. |
| 19 | bd35c12f7b19805e3317a8a9d7ec7731d4e344cb927bef93e1691f59c6ae3351 | PASS | The second positivity argument and Proposition 8.3 have clearly rendered integrals and endpoint expansions. Section 9 begins with sufficient proof text; no heading, equation number, or bottom line is clipped. |
| 20 | bca7c47ff4c7ba9c081eb721749965c8fb988e5a5d5b3abe8d9a9a66e1192664 | PASS | The tensor inverse, Jacobian matrix, fundamental-group paragraph, and small-length display are readable. The long Section 10 title and Weil–Petersson input proposition fit cleanly, including equation (10.1). |
| 21 | f2815866789e942f13e94c5f4269116a81aa065a1327dbf3a22f5f2c7a6de50d | PASS | Theorem C's proof is legible throughout, including the lifted twist flow, contraction, Lie derivative, and pullback identities. Part III and Section 11 start with clear spacing and following text. |
| 22 | ab362bd7dd7cef42b834fa795294d3540677b4dbab026a391638c351472bd34f | PASS | The active-mark setup, radius-domain display, Proposition 11.1, and its proof are readable. The inline sums, tensor powers, and support-function formulas are not clipped; the final paragraph continues on page 23. |
| 23 | 46bc9273ae6121735a84f97d65cf7d0b51d20e6dca385caf457f8007aef2ae1b | PASS | Proposition 11.1 closes cleanly, and Section 11.2 with Proposition 11.2 is readable. The long equivalence statement, morphism discussion, and numerical-data display stay within the text block; the final sentence continues on page 24. |
| 24 | 6614756132a708f80b747a2dd27bf00f72f4fd72c12ce8219886426c7061c4c6 | PASS | The continuation of Section 11.2, Scope divider, Sections 12.1–12.2, and Method/checks heading are clearly separated. Long prose lines, mathematical intervals, and references are legible, with no footer collision. |
| 25 | f994e84246ca74470534de4f67024c5ed215615e32953b570a09d839db2c6ed6 | PASS | The provenance continuation includes the new reduced/unreduced gamma-phase correction note. The workbench URL wraps visibly within the line width, and the first reference entries and DOI/arXiv links are legible, with no overflow. |
| 26 | e12cd458e26d1685620c6f769b185c804e25fff625fe609840e891d3b4152a57 | PASS | The final bibliography is readable from the first to last entry. Long archive/GitHub/DOI URLs wrap within the margins, the Mondello JEMS title is correctly rendered, and the final page number is clear; no clipped or missing glyphs are visible. |

## Preserved independent records

The independent finite-cap proof and receipt were checked again at the end and remain unchanged:

| Frozen artifact | SHA256 |
|---|---|
| FRESH_FINITE_CAP_REPROOF.md | fa1c6df4228c20eabca6df22b2eec2da149ba1b92c8486fac4920b5c7db6196e |
| FRESH_FINITE_CAP_REPROOF.json | a67df17786c49c3d57dd782b7ff68ac502924fdd086806c407efe8d14f80f956 |

The PDF skill supplied the render-and-view workflow. The only generated images were the 26 page PNGs in the fresh temporary directory. The only persistent files written by this follow-up task are the four requested comparison/review records. No shared source, PDF, build, REVIEW, event, or independent-freeze file was modified.

## Remaining findings

There are **no outstanding visual defects** in the inspected final PDF and no unresolved artifact-identity mismatch. The ordinary page-spanning theorem/proof passages and repeated-header table continuation are readable and complete. Long URLs in the closing provenance and bibliography wrap within the text block. The all-page layout gate passes for the recorded final hashes.
