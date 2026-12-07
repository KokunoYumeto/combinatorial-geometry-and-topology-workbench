# Building the regular-figures paper

Run in this directory:

```sh
for pass in 1 2 3; do
  pdflatex -interaction=nonstopmode -halt-on-error VOL_IV_B_COMBINATORIAL_papers_regular_figures.tex
done
```

The main file uses six local inputs, all with prefix `VOL_IV_B_COMBINATORIAL_papers_`: `ring_normal_forms`, `ring_quadrics`, `ring_all_odd`, `ring_descent`, `ring_closing`, and `ring_references`. The last input contains the full editable APA author–year bibliography; no BibTeX pass, external image, downloaded source or custom style is needed.

Engine: pdfTeX 3.141592653-2.6-1.40.26, TeX Live 2025/dev/Debian; LaTeX2e 2024-11-01 patch level 2. The checkpoint-11 build was inspected by root and its referee on 2 December 2026. On 3 December 2026 the supplement reviewer ran three new final passes: all exited zero, producing 36 pages with zero warnings, unresolved references, overfull boxes or underfull boxes. The reviewer displayed every page of the revised paper, then displayed pages 34–36 again after restoring the historical review credit. The dated REVIEW_20261203 JSON records the final source and PDF hashes; the older FINAL_REVIEW JSON remains a historical record.

For this execution image's pre-existing format repair, select:

```sh
export VOL_IVB_TEX=runtime/tmp/vol_ivb_tex_local
export TEXMF='{runtime/usr/share/texlive/texmf-dist,runtime/usr/share/texmf,runtime/etc/texmf}'
export TEXMFVAR=$VOL_IVB_TEX TEXFORMATS=$VOL_IVB_TEX: TEXFONTMAPS=$VOL_IVB_TEX:
```

A normal complete TeX Live installation needs no override. The companion conformal-surgery BUILD file gives the full offline format/font-map construction if this image needs to be restored.

## Programs named in the paper

*Affine polyhedron certificates* comprises the original `audit/rings/` integral-model and adjoint-support programs, with independent reconstruction in `audit/rings_independent/` and fresh referee checks in `audit/rings_referee/`. *Faithful polygon parameter checks* is `audit/rings/VOL_IV_B_COMBINATORIAL_papers_polygon_functor.py`, with independently reconstructed closure/finite-ring controls in the referee program. These paths are relative to the top-level deliverable directory.

The individual program records identify Python dependencies, clean empty-directory replays, exact outputs, known-answer controls and false controls. The paper gives the uniform proofs and its finite certificates completely; its theorem validity is not delegated to code execution. The finite-ring, finite-field and finite-model checks are not a formal proof-assistant verification.
