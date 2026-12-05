# Building the cartographic flags paper

Current revision: 3 December 2026; 23 pages. Authors are blank; our text is CC0 1.0. The main theorem gates, complete referee review and every-page inspection are closed. The current source/PDF hashes and the exact continuation review scope are in `VOL_IV_B_COMBINATORIAL_papers_CONTINUATION_REVIEW.json`. Earlier dated records remain historical evidence.

## Exact build

Engine: pdfTeX 3.141592653-2.6-1.40.26 (TeX Live 2025/dev/Debian), LaTeX2e 2024-11-01 patch level 2. Standard packages are named in the preamble. The bibliography is an explicit author-year TeX input; no BibTeX pass, external image or custom style is needed.

From this directory, with a working TeX installation:

```sh
pdflatex -interaction=nonstopmode -halt-on-error VOL_IV_B_COMBINATORIAL_papers_cartographic_flags.tex
pdflatex -interaction=nonstopmode -halt-on-error VOL_IV_B_COMBINATORIAL_papers_cartographic_flags.tex
pdflatex -interaction=nonstopmode -halt-on-error VOL_IV_B_COMBINATORIAL_papers_cartographic_flags.tex
```

For the repaired runtime used for this build, set before those commands:

```sh
export VOL_IVB_TEX=runtime/tmp/vol_ivb_tex_local
export TEXMF='{runtime/usr/share/texlive/texmf-dist,runtime/usr/share/texmf,runtime/etc/texmf}'
export TEXMFVAR=$VOL_IVB_TEX TEXFORMATS=$VOL_IVB_TEX: TEXFONTMAPS=$VOL_IVB_TEX:
```

The final log has no unresolved reference or overfull box. All 23 rendered pages were inspected. The complete local inputs are:

- `VOL_IV_B_COMBINATORIAL_papers_flags_references.tex`

## Checks and reproducibility

The answered referee report beside this file records mathematical checks, source scope, corrections and exposure boundaries. The root continuation review records the current page readings. The global code catalogue supplies the exact empty-directory replay commands, delivered inputs, outputs and dependencies; finite experiments corroborate the proofs and are not represented as general or formal proofs.
