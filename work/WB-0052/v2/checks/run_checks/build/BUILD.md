# Building the triangulated-surfaces paper — historical checkpoint11 and continuation

Run the following command three times in this directory:

```sh
pdflatex -interaction=nonstopmode -halt-on-error VOL_IV_B_COMBINATORIAL_papers_triangulated_surfaces.tex
```

The main file uses seven local TeX inputs: `tri_groups`, `tri_geometry`, `tri_arithmetic`, `tri_auxiliary`, `tri_distance`, `tri_closing`, and `tri_references`, each with the common prefix `VOL_IV_B_COMBINATORIAL_papers_`. The bibliography is typeset from the last input, with explicit APA author-year entries. The separate `.bib` file contains the same editable bibliographical metadata for reuse; BibTeX is not required for the accepted build. No external images, downloaded text, or custom styles are needed.

Engine: pdfTeX 3.141592653-2.6-1.40.26, TeX Live 2025/dev/Debian; LaTeX2e 2024-11-01 patch level 2. The final accepted build has22pages and no warnings, unresolved references, overfull boxes or underfull boxes. Exact current and historical referee hashes are in the dated final-review JSON.

If the execution image has packages but lacks its format and font maps, the existing local repair can be selected with:

```sh
export VOL_IVB_TEX=runtime/tmp/vol_ivb_tex_local
export TEXMF='{runtime/usr/share/texlive/texmf-dist,runtime/usr/share/texmf,runtime/etc/texmf}'
export TEXMFVAR=$VOL_IVB_TEX TEXFORMATS=$VOL_IVB_TEX: TEXFONTMAPS=$VOL_IVB_TEX:
```

The format can be rebuilt without network access if absent:

```sh
mkdir -p "$VOL_IVB_TEX"
(cd "$VOL_IVB_TEX" && pdftex -ini -etex -interaction=nonstopmode -halt-on-error -jobname=pdflatex -progname=pdflatex pdflatex.ini)
```

The font map used for this build combines the installed Latin Modern map and the installed AMS symbol maps; the preparation is the same as the companion conformal-surgery build.

## Exact finite checks

The paper cites the programs once under the collective name *Simultaneous-triangulation certificates*. Their original implementations are:

| Scope | Implementation | Checks |
|---|---|---|
| Uniform family controls | `../../audit/triangulations/VOL_IV_B_COMBINATORIAL_papers_triangulation_family_check.py` | Moduli 1, 5, 7, 25; groups, links, triangles, endpoint exchange, subgroup products; negative controls 2, 3 and identity twist |
| Independent main-family controls | `../../audit/triangulations_root/` | Root reconstruction program from the displayed definitions; moduli 1, 5, 7 and negative controls |
| Auxiliary surfaces | `code/VOL_IV_B_COMBINATORIAL_papers_triangulations_auxiliary_checks.py` | Exact PSL2(F13) matrices, all 156 cosets, all links and triangles, displacement seven, all 24 orbit rows, twist without triangles; torus moduli 3 and 4 |

Run the auxiliary program with Python 3; it uses only the standard library and writes its JSON output beside itself. Its proof certificate is also printed in full in the manuscript. These programs are corroborating finite checks; the uniform family and full automorphism-group statements have proofs in the paper.

## Final review

Main A–D were independently reconstructed by root before candidate proof access. The fresh referee read all29formalstatements and19proofs, checked primary literature and the distance-seven certificate, and resolved R1–R5. Root read the entire assembled source as the second reader with both mathematical and expository attention. Root displayed and inspected all22pages after the final editorial attribution update. After the referee accepted the mathematical source and all22pages, root added the explicit production date, organization, and unavailable-effort disclosure to the abstract and method paragraph. No mathematical statement, proof, formula, or citation changed in this editorial update. The dated final-review record identifies the exact current PDF. No human check is claimed.

## 3 December 2026 letter continuation

The preceding final-review descriptions refer to the preserved2December checkpoint11 state. The fresh letter successor restores the title footnote, keeps the required series and record links, makes the abstract theorem-first and concise, and adds a dated review sentence with historical credit separated. No mathematical body statement or proof changed in this letter continuation. Three new build passes returned0; the resulting PDF has 22pages and no warnings, unresolved references, overfull boxes or underfull boxes. All pages were rendered, displayed and visually inspected by the letter reviewer. The current PDF SHA-256 is `ab8d639abf1e5475e1d24a91eb6f671596b18a5ec9ff0d3c8a910878404c3da8`. Fresh evidence is in `../../audit/continuation_operations_tri/`; the historical final-review JSON is intentionally retained as historical evidence.
