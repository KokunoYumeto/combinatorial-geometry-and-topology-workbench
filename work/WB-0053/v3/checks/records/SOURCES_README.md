# Source metadata and current reading evidence

`SOURCES.tsv` is the metadata table for the prepared paper-5 v3 source, SHA256 `c6a9b8cdf57b3893f563ff4071f13d37187c2d919e1aa6a988a178601e245870`.

The starting table is the supplied input `05_2612.00028v2/records/SOURCES.tsv`. Seventeen original rows and the header remain byte-identical. The original RadiusDomain row changes only its citation and address, to use the actual v2 title, identifier and URL. The four added rows are Erbin, HuNorton, RadnellSchippers and Yamada. `METADATA_CHANGES.json` records every exact old/new row and changed field; `SOURCES.diff` is the corresponding unified difference.

## Historical provenance versus current checks

The unchanged `how_read` fields, including RadiusDomain's, are **historical input metadata**. Their reference to `PROVENANCE.md, Citations` means the supplied original `records/PROVENANCE.md`; it does not certify fresh reading by the current reviewer. Those fields were deliberately preserved instead of silently rewritten.

Current evidence is recorded separately:

- `SOURCE_AUDIT.md` and `SOURCE_AUDIT.json`: actual current checks of the original 18 bibliography keys, with source-file identities, exact passages, applications and access limits.
- `GROTHENDIECK_PRIMARY_PAGES.json`: the 23 cited manuscript pages actually viewed, their image hashes and physical-page/footer mapping.
- `NONAUTHOR_LITERATURE_CREDIT_CHECK.md/json`: the current primary reading and explicit maps for Radnell–Schippers and Yamada, performed by the separate fibers reviewer and adopted by the parent.
- `NOVELTY_SCOPE.md` and `NONAUTHOR_ERBIN_SPECIAL_CASE_CHECK.md/json`: the actual versioned Erbin passage and independently checked marked-coordinate specialization.
- `HU_NORTON_LEAD_DISPOSITION.md`, `NONAUTHOR_HU_NORTON_CHECK.md` and `FINAL_HU_NORTON_SOURCE_DELTA.md/json`: the versioned Hu–Norton construction, exact auxiliary-family relation, separately checked source cautions, and current literal/metadata delta.
- `FINAL_SOURCE_AND_HISTORY_CHECK.md/json`: literal check of the earlier candidate, bibliography and prior-history reconciliation; the current Hu–Norton delta is recorded separately below. This explicitly identifies which primary checks were performed by this reviewer and which separate records were adopted.

`SOURCE_USES.tsv` is the preserved original-v2 30-use crosswalk. `SOURCE_USES_FINAL.tsv` is the separate final-v3 table: 34 citation occurrences, 22 keys, final source lines, original-v2 line crosswalks, exact source locators, evidence records and limitations. The old table's SHA256 remains `f9b91ee8d2b9bf804f1bd60afa65b4085e5d3c6114a082736a1900f2a6ac064f`.

Primary PDFs, source archives, extracted external text and source-page images remain temporary. Metadata does not upgrade an inaccessible PDF, an author-preprint reading or an earlier PDF witness into a different edition. The explicit limits in the underlying records remain in force.

## Candidate history

The earlier `FINAL_SOURCE_AND_HISTORY_CHECK.md/json` remains an accurate snapshot of candidate `cb034b44c836cf7c56cbd07dd67797431f9ab36dbfa2e33fe350d02465fbe4ac`. Its five mutable metadata/use-table artifacts are preserved byte for byte in `pre_hu_norton_metadata/`. The current Hu–Norton supplement binds the updated 22-key metadata and 34-use table to candidate `c6a9b8cdf57b3893f563ff4071f13d37187c2d919e1aa6a988a178601e245870`. It groups Hu–Norton with Yamada in the existing expansion-method credit finding; it adds no target mathematical-error finding.
