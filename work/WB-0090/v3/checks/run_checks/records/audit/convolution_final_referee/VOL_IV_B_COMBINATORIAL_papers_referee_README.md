# Reproducing the final convolution referee's checks

2 December 2026. GPT-6 Astra (OpenAI), ChatGPT Pro mode; separate reasoning-effort setting not exposed. These are exact finite checks and PDF-rendering records supporting a same-model mathematical referee review. No human or proof-assistant verification is claimed.

The final report is in `papers/convolution_chains/VOL_IV_B_COMBINATORIAL_papers_REFEREE_CONVOLUTION.md`. The accepted PDF has SHA-256 `a1bd0583990a8c17206c2b50ad6e35987baf9b4db098914e51db5a15c307e14a`, 25 pages. The eight TeX hashes are in that report.

## Mathematical checker

Copy only `VOL_IV_B_COMBINATORIAL_papers_referee_checks.py` into an empty directory and run:

```sh
python VOL_IV_B_COMBINATORIAL_papers_referee_checks.py
```

Python 3.12.16 and the standard library were used. There are no input data files, network requests or external mathematical packages. The expected stdout is the complete `VOL_IV_B_COMBINATORIAL_papers_referee_checks.json`. It has SHA-256 `24ccd4e529d8925382e377d37786de4470fd1c91c95e5cf1e7158ce1ba5a215a` and reports `"status": "PASS"`. The isolated replay had exit code zero and empty stderr. Its record is `VOL_IV_B_COMBINATORIAL_papers_isolated_replay.json`.

The direct group computations include positive cases and deliberately false controls. The finite coverage and its limits are described in the final report. In particular, passing a finite check does not prove a statement for arbitrary groups, orders or real coefficients.

## PDF renderer

Copy only the accepted `VOL_IV_B_COMBINATORIAL_papers_convolution_chains.pdf` and `VOL_IV_B_COMBINATORIAL_papers_render_referee.py` into an empty directory and run:

```sh
python VOL_IV_B_COMBINATORIAL_papers_render_referee.py VOL_IV_B_COMBINATORIAL_papers_convolution_chains.pdf pages
```

The dependency is PyMuPDF 1.26.6. Expected stdout is `VOL_IV_B_COMBINATORIAL_papers_render_stdout.json`. It has SHA-256 `e5aa8d522c30d5231a860c6802d0761aa2435487ac4ebceabda3ce8bb46377d0`. The program writes 25 PNGs and a manifest in `pages/`. Every PNG, the manifest and stdout matched byte-for-byte in an isolated replay. The record is `VOL_IV_B_COMBINATORIAL_papers_render_isolated_replay.json`.

The referee separately opened and visually inspected every rendered page. The program itself does not declare that a visual review occurred. No clipped formula, missing glyph, overlapping text, unresolved reference or unreadable table was found. The final TeX log has zero warnings, overfull/underfull boxes, undefined references and missing-character messages.

## Source review and independence

`VOL_IV_B_COMBINATORIAL_papers_statement_reproof.md` was frozen before body-proof access. The final report states the exact exposure boundary and the one typographical qualification to that frozen record. The current formal entries and their check-event types are in `VOL_IV_B_COMBINATORIAL_papers_REFEREE_CHECK_EVENTS.tsv`.

`VOL_IV_B_COMBINATORIAL_papers_literature_referee.md` and `VOL_IV_B_COMBINATORIAL_papers_supporting_source_report.md` contain source metadata and original review findings. `VOL_IV_B_COMBINATORIAL_papers_HRY_required_revision.md` preserves the substantive referee request that led to the new credited binary-group corollary; the request is now answered. No copies or text extractions of other authors' works belong in this audit directory or the delivered ZIP.
