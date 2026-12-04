# Convolution author handoff, 2 December 2026

## Frozen manuscript

The standalone author manuscript is **Grothendieck's convolution programme: coset gradings, torsion lifts, and sharp two-point concentration**, 23 pages. It is in `../../papers/convolution_chains/`, with eight TeX source files, a compiled PDF, build and deposit notes, exact statement tables, and an inventory extractor. Every filename has the required prefix. The author field is empty; the manuscript records GPT-6 Astra, OpenAI, ChatGPT Pro, the date, the runtime's unexposed separate effort setting, no human verification, and CC0 1.0.

Frozen PDF SHA-256: `c934b1e6d9f8877ab5789f2eb3e290a6a4449d3a657bb0433a7bfde100ff7613`.

Frozen main TeX SHA-256: `a8be99291236af45ff710d67ca59453b1ef03f8fc002f5ded1e98b300a6fbb02`.

Frozen core-section TeX SHA-256: `22128ce4a73c08a4362b520434e31e4bc5a53dbdb59dadd46de12883ee2e7703`.

No author TeX changes are planned until the full referee identifies concrete corrections. This is a reviewable author submission, not a declaration that all final gates have passed.

## Mathematical and source decisions

The paper proves the exact normalizer-coset-complement parity criterion, the additional and necessary torsion-lift condition for reflection homomorphisms, and the sharp weighted two-point concentration theorem with equality classification by right-translation orbits. It includes the odd-order obstruction, complement duality, the elementary-abelian eight-element example, the precise core/concentration boundary, exact-kernel examples, symmetry and translation results, and the prime/composite boundary for the specified interval systems. General core classification and general composite-group extremizers are not asserted.

All three full main statements are in Section 1. There is one proof overview followed by complete proofs. The weighted and coset statements have the fresh strict statement-only reconstruction frozen at 16:57:03, SHA-256 `b398c838e364d3a7c1a09a5451bfe985567711dfcabf1c8d42d41c208d10fcfc`. The root reconstruction's more limited exposure boundary is preserved in its own record. Its earlier undefined `T(G)` concern is now addressed by the manuscript's explicit definition and submitted to the full referee, rather than retroactively represented as already independently checked.

Proposition 6.3 was strengthened during final author review: the input families may consist of arbitrary nonnegative finitely supported functions, without nested input levels. Only the common order of the target products is required. Its statement-only addendum has SHA-256 `d61ba62255619af8bf26a06a8743dc4decb90c35bd495760afb3c0becebabd91`. The full referee reports an independent reconstruction from that addendum before opening the proof body, using a single doubly substochastic map for each input cone decomposition. The author proof uses one common finite coordinate permutation for equimeasurable replacements followed by convex reduction. This is presented as the common-order mechanism, without a priority claim.

The author source and proof handoffs contain the exact opened-primary-source locators, the qualified MWW proof comparison, Lev/Pollard attribution, all 32 old formal-item judgments, 22 note-item inventory groups, and 110 ledger comparisons. No downloaded primary source or source extract was copied into the deliverable. The exact Lev result is credited for positive prime/integer interval concentration. The MWW intermediate entrywise bound is identified only in the inspected arXiv version, and the valid common-order partial-sum argument is supplied.

## Author reading, visual review, and replay

The author read the complete source in an expert proof-checking pass and the complete built text in a separate newcomer/notation pass. Revisions included explicit admissibility, doubled-midpoint terminology, corrected Hermon and MMX theorem locators, exact manuscript-folio credit, and the Proposition 6.3 hypothesis improvement. All 23 pages of the first built draft were rendered and visually inspected. All 15 pages whose image hashes changed in the final author revision were reopened and inspected; the other eight matched the previously inspected images. The page-review manifest records the image hashes and completion. No clipping, overlap, missing glyph, unreadable table, or broken mathematical layout was observed.

Three build passes in the paper directory and three in an initially empty directory containing only the eight TeX inputs completed successfully. The PDFs are byte identical, with 23 pages, no unresolved references, no warnings, and no overfull or underfull boxes. Exact engine, environment, commands, and input hashes are in the build note and clean-build JSON.

Both delivered mathematical programs were rerun in initially empty directories containing only the stated delivered Python inputs. Their stdout was byte identical to the expected JSON. The main program covers 743,592 weighted ordered support-pair cases; the coset program covers 8,950 local cases and 2,771,166 constructed generator products. Genuine positive controls are paired with false controls for peak versus majorization, entrywise sorted-sum bounds, omitted common order, and parity without a torsion lift. These finite computations support, but do not replace, the proofs.

The delivered extractor was run after the final TeX revision and replayed from eleven delivered inputs in an empty directory. It reproduces 35 current formal items and all 32 old dispositions. Both TSV files and stdout are byte identical. The current statement TSV hash is `ff3e85268550424c76d01167c22483bc3c7efa8e962dcc5c376640d9989427cc`; the old-disposition TSV hash is `f49daa9f057ede3156a2a3e3bf4055b0941259b0abcbed4605089a4de27830da`.

## Pending final gate

The full referee has identified Sophie Huczynska, Firdavs Rakhmonov, and Chi Hoi Yip's September 2026 preprint *Majorization and additive tuples in Z_2^n*, arXiv:2609.07855. The referee is opening the primary text and determining exact theorem/proof locators and scope. The author has not yet read that source and makes no final judgment about its overlap. Its apparent relevance to the eight-element example requires a concrete literature and scope check before acceptance. No manuscript edit has been made from the abstract alone. The parent and referee will return the precise required correction, and the author can then be reactivated for the minimal revision, rebuild, updated inventories, and changed-page visual review.

The final full-manuscript referee verdict, this new literature comparison, and the parent's global integration/deposit remain open. No human or proof-assistant verification is claimed.
