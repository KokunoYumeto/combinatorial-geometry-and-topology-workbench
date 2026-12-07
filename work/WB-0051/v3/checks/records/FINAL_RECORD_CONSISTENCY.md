# Final record-consistency snapshot for paper 2

Worker: `/root/trace_failures_blind`. Narrow consistency check requested by `/root`; this is not a new mathematical review or a paper-closure record.

**Result: no substantive inconsistency or missing newly authored deliverable was found in the checked snapshot.** The artifact hashes, six changes, exact diffs, numbered review rows, event schema, finding counts, and this worker's referenced records agree. The final-referee and fresh-B acceptance gates remain with root. Historical pending sentences in frozen/checkpoint records are preserved deliberately.

- Main snapshot time: 2026-12-07T01:17:40.165528+00:00.
- Report written: 2026-12-07T01:19:45.650278+00:00.
- Source and frozen records were read only. This worker changed neither the manuscript nor any prior record.
- Parent confirmed the controlling event-type list during this check. No further mathematical tests, builds, or later-paper work were performed.

## 1. Actual artifacts and receipts

| Artifact | Bytes | SHA-256 |
|---|---:|---|
| Original deposited-v2 TeX | 65,369 | `3f725add21a45660a10fe645033b0147f7500296a41f3607ed8bef52fef7078a` |
| Actual `next_version/canonical_caps_conformal_radii.tex` | 66,932 | `dcb338322bbdaa79caf9971769015129542f56f82626d013c8f9075fc36706b0` |
| Actual `next_version/canonical_caps_conformal_radii.pdf` | 418,578 | `8681c358fcf74b8adc63d4c2247b4c3aebb837b61cdb4c58eedaf72e433d5d8f` |
| Corrected `records/SOURCES.tsv` | 1895 | `0fee892fb6c713c28e60da9c83dd7366101a52a4896b42f70e01cfa45d348a62` |

The original was read from `/tmp/complexity_joint_inputs/PART_A/AUDIT/papers/02_2612.00008v2/source/canonical_caps_conformal_radii.tex`. The actual final source and PDF were hashed directly. The PDF has 18 pages. The final source and PDF copies in the recorded build directory are byte-identical to the delivered versions.

`CORRECTION_INSERTION.json`, `BUILD_RESULT.json`, `PAGE_REVIEW.json`, and `FINAL_PAGE_RENDER_MANIFEST.json` all name the actual v3 source/PDF hashes where applicable. The insertion receipt has exactly six changes: five source replacements and one source-record change. Its source-record hash matches the actual corrected TSV.

The build receipt records three successful pdfLaTeX exits. The first-pass log has the ordinary initial unresolved-reference notice; passes two and three do not. None of the three logs contains an overfull-box or fatal-error report. The final build receipt's undefined-reference and overfull-box lists are empty. This agrees with a clean final build; this worker did not run another build.

The page-review and render-manifest page/hash pairs agree for all pages 1–18. Every referenced final PNG exists and matches its recorded hash. The nine pages marked byte-identical to the previously reviewed baseline match the baseline page-review hashes. The other nine are recorded as directly viewed by root. This check verifies the identity and coverage of those records; it does not claim another visual review of the pages.

## 2. Exact changes and diffs

`CHANGES.md` contains exactly C01–C06, in that order. For C01–C05, every old/new literal agrees with `CORRECTION_PROPOSAL.json`. Applying those five replacements in order to the original TeX reproduces the actual final TeX byte for byte. Every old literal occurs exactly once at its sequential replacement step.

| Change | Checked correspondence |
|---|---|
| C01 | Introductory uniqueness definition: exact old/new source replacement |
| C02 | Proposition 5.1 uniqueness predicate: exact old/new source replacement |
| C03 | Liu citation/application sentence: exact old/new source replacement |
| C04 | Fixed four-puncture counterexample: exact insertion before the B proof |
| C05 | Version-3 provenance paragraph: exact insertion after the retained version-2 note |
| C06 | McMullen source-record row: exact old/new TSV replacement |

`next_version.diff` was regenerated in memory from the actual original and final source, with its recorded relative path headers. The regenerated unified diff is byte-identical to the supplied diff. It has exactly five hunks, corresponding to the five source changes; there are no additional source changes outside the proposal.

The source-record comparison uses the retained original `records/SOURCES.tsv` from the paper's input directory. Both TSVs have the same header and eight bibliography rows. Exactly one data row changes, keyed `McMullen`. Within that row, only the citation-text field and the separate URL field change. Both now contain the complete address

<https://abel.math.harvard.edu/~ctm/papersbook.pdf>.

That address is present in the original TeX bibliography. Applying the C06 old/new literal reproduces the complete corrected source TSV. Regenerating its unified diff gives exactly `records/SOURCES.diff`. Thus the source-record correction is one row with two repaired fields, rather than a second unlisted source edit.

## 3. REVIEW: 39 units in actual printed order

The review table has exactly 39 substantive rows: 20 named statements and 19 displayed equations. I derived the unit order from the actual v3 TeX environments and their labels, using the final build's AUX file for printed numbers. It agrees exactly with the REVIEW table:

```text
(1), (2), (3), A, (4), B, (5), (6), C, (7),
3.1, (8), (9), (10), (11), 3.2, (12), 3.3, (13), 3.4,
4.1, 4.2, 4.3, (14), 4.4, (15), 4.5, 5.1, (16),
(17), (18), (19), 6.1, 7.1, 7.2, 7.3, 7.4, 7.5, 7.6.
```

The introductory definition is addressed as the separate M1 locus; it is not counted as another numbered unit. The added unnumbered counterexample does not alter the 39-unit count. The current REVIEW explicitly retains its pending final-referee/fresh-B state. Root has reserved updating that state until it reads those final reports, so no change is requested here.

## 4. CHECK_EVENTS: schema, types, and identifiers

The snapshot contains 80 event rows, each with exactly five columns, under the exact header:

```text
statement    date    who    type    outcome
```

The controlling six allowed type strings were confirmed by root. Their snapshot counts are:

| Exact type | Rows |
|---|---:|
| `targeted proof check` | 62 |
| `independent re-proof` | 2 |
| `computation or formal certificate` | 10 |
| `used and rechecked in this run` | 4 |
| `carried as background without fault found` | 0 |
| `refuted, with the refined statement's id` | 2 |
| **Total** | **80** |

Every event has a nonempty date, checker, type, and outcome. Dates are valid recorded session dates. Each statement identifier has paper identifier `2612.00008`, version 2 or 3, and one of the checked printed unit labels or the explicit `paper` identifier used for unnumbered material. No event names another paper. There are no identical duplicate rows; repeated statement identifiers represent distinct checks.

Both refutation rows explicitly give corrected version-3 identifiers. The Proposition 5.1 row names `2612.00008v3:5.1`. The introductory-definition row names `2612.00008v3:paper` and the corrected proposition identifier. Thus neither refutation lacks the required refined-statement identifier.

The original B reconstruction is conservatively recorded as a targeted check, consistent with its exposure record. The two independent-reproof events in this snapshot belong to A and C. No fresh-B acceptance is inferred merely from the presence of its new file.

## 5. RESULTS and FINDINGS counts

`RESULTS.tsv` has one row for identifier `2612.00008`, with version checked 2, the correct paper folder and working title, and the following counts:

| Quantity | RESULTS | Corresponding checked evidence |
|---|---:|---|
| Numbered units checked | 39 | Exactly 39 REVIEW rows in TeX/AUX order |
| New mathematics findings | 1 | M1 uniqueness predicate |
| New credit-and-citation findings | 0 | The older credit/locator findings are marked known |
| New presentation findings | 1 | P1 McMullen source-record repair |

The paper has exactly three FINDINGS rows: two marked new (one mathematics, one presentation) and one marked known (the grouped version-1 credit/locator issues already repaired in checked v2). Excluding that known row from new-error counts gives exactly the RESULTS totals. The six exact amendments are not counted as six independent findings.

The snapshot's RESULTS status remains `in review: v3 built/pages checked; final referee and fresh B independent proof pending`. Its correction description identifies six exact changes and the pending final gate. This is consistent with the requested snapshot stage. The global tables were checked for shape and the paper-2 row; no later-paper mathematical content was audited.

## 6. Referenced records and immutable provenance

All newly authored record references in REVIEW, CHANGES, DECISIVE_STEPS, and this worker's records resolve to actual files. The explicit current references include the statement packet, independent A/B/C records, their post-freeze comparisons, both example records, correction proposal/precheck, source audit, page review, supplementary search, and final diagnostics replay receipt.

The broad filename scan produced one apparent missing local name: `PROVENANCE.md`, occurring inside the unchanged provenance field of the quoted original/corrected SOURCES row. It is an original-input reference, not a newly authored audit record. The actual original exists at `/tmp/complexity_joint_inputs/PART_A/AUDIT/papers/02_2612.00008v2/records/PROVENANCE.md`, 2,963 bytes, SHA-256 `576db61a45000c2857dd45d47a9619929900927918e2270f82750b8c7b920b49`. The audit's stated policy retains original inputs outside newly issued audit outputs. This hit therefore identifies no missing own deliverable and does not justify duplicating or editing that original.

The frozen B proof and this worker's current records retain the following hashes:

| Own record | Bytes | SHA-256 |
|---|---:|---|
| `BLIND_RADIUS_LIMIT.md` | 39,893 | `5697137ada238c55e38b4a380f9fa4a0ed177be8bf092ceec418b42b8d65c991` |
| `BLIND_RADIUS_LIMIT_PROVENANCE.md` | 1,345 | `731d3572cc3c2d582ceff3af6156852e8f07a2ade15226a220e9a19c03231de4` |
| `POST_FREEZE_RADIUS_LIMIT_COMPARISON.md` | 14,080 | `8f6618f1ab0c2071b96bbeb01219b6dbe24f9f8ed8f903e5fe0ee9fecf2be37d` |
| `NONAUTHOR_CORRECTION_PRECHECK.md` | 6,854 | `8a676c0d8c95b524191cfa5cd2053228fdac9112eae1cf261977e917a835e9e1` |
| `NONAUTHOR_CORRECTION_PRECHECK.json` | 1,206 | `121ab1b0b48995a15328975ea9e6f67e3a14c1d264a16b7575f63021521aa784` |
| `NONAUTHOR_EXAMPLE_RECHECK.md` | 12,190 | `e6d1eedfa747eb25a13f9d37b4a9d8e0d436506bb4803bc9a242e210c4a020db` |

The correction insertion receipt matches the preserved proposal and nonauthor-precheck hashes. The precheck JSON matches its Markdown receipt. Historical statements that the proposal had not yet been inserted, that A was still under verification, or that source checks were then pending remain accurate accounts of those earlier stages; they are not current closure claims.

The fresh statement-only B file exists and matches its receipt: 23,109 bytes, SHA-256 `569b80c311e1edc10260239fba61472cbf37c30a752637bc610153a0a1a16231`, frozen at `2026-12-07T01:14:51.185034+00:00`. The separate final-referee file also exists. This consistency check verifies existence and the B receipt's byte identity only; it does not replace root's reading, the fresh worker's authorized comparison, or acceptance of those gates.

## 7. Check method and boundary

The read-only checker produced 51 named consistency checks. Fifty passed directly. Its one broad filename hit was the original-input PROVENANCE reference resolved above, rather than a missing new record. The exact controlling type list was then confirmed by root; the five types present are members of that six-type list.

The checks compared actual bytes, parsed TSV fields, reconstructed both unified diffs, applied the exact five source literals in memory, matched C01–C06 literals, compared current TeX/AUX numbering to REVIEW, verified source/PDF/build/render receipt hashes, counted new versus known findings, and resolved own record references. It did not rerun mathematics diagnostics, rebuild the paper, rereview source images, or inspect a later paper.

**No additional correction is requested by this snapshot.** Root will append its separately timed final closure snapshot after the fresh-B comparison and final-referee reading. This record leaves those gates open and makes no paper-closure assertion.
