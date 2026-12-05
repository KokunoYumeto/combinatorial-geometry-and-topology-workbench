# Building the basis-triangle paper

The delivered single main TeX file contains its bibliography. It requires the standard packages named in its preamble, no external image, downloaded source, custom style, or BibTeX pass. From this directory run three times:

```sh
export VOL_IVB_TEX=runtime/tmp/vol_ivb_tex_local
export TEXMF='{runtime/usr/share/texlive/texmf-dist,runtime/usr/share/texmf,runtime/etc/texmf}'
export TEXMFVAR=$VOL_IVB_TEX TEXFORMATS=$VOL_IVB_TEX: TEXFONTMAPS=$VOL_IVB_TEX:
pdflatex -interaction=nonstopmode -halt-on-error VOL_IV_B_COMBINATORIAL_papers_basis_triangles.tex
pdflatex -interaction=nonstopmode -halt-on-error VOL_IV_B_COMBINATORIAL_papers_basis_triangles.tex
pdflatex -interaction=nonstopmode -halt-on-error VOL_IV_B_COMBINATORIAL_papers_basis_triangles.tex
```

Engine: pdfTeX 3.141592653-2.6-1.40.26, TeX Live 2025/dev/Debian; LaTeX2e 2024-11-01 patch level 2. A populated local format/font-map directory is assumed, as described in the collection build instructions. The reviewed PDF has 14 pages; all pages have been visually inspected. The final log has zero warnings, unresolved references, overfull boxes and underfull boxes. PDF metadata can change when built at a different time; the final delivered hashes are in FINAL_REVIEW.json.

## Programs and replay

The author definition checker is `../../audit/nets_bases/VOL_IV_B_COMBINATORIAL_papers_definition_checks.py`; its built-in inputs and result include the H-loop and signed-lift checks as well as the basis tests. The referee read it completely and reran it in an empty directory containing only that script. The independent basis checker and its isolated replay are in `../../audit/basis_independent/`, with its declared SymPy dependency. See the reproduction program and requirements file there for exact commands. Both records distinguish finite experiments from the general proofs.

The independent reconstruction was frozen before body-proof exposure. The answered full referee report is delivered beside this file; it covers all main theorems, all 12 old claims, the cited arithmetic companion proof, source scope, current literature, and every rendered page.


## Current continuation build

Three pdfLaTeX passes on 3 December 2026 produced the current 14-page PDF. Every page was visually inspected again. Use `VOL_IV_B_COMBINATORIAL_papers_CONTINUATION_REVIEW.json` for the current hashes; earlier FINAL_REVIEW files identify their historical versions. The current log has no overfull box or unresolved reference.
