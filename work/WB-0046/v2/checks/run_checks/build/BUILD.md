# Building the conformal-surgery paper

Run these commands in this directory:

```sh
for pass in 1 2 3; do
  pdflatex -interaction=nonstopmode -halt-on-error VOL_IV_B_COMBINATORIAL_papers_conformal_surgery.tex
done
```

Engine used: pdfTeX 3.141592653-2.6-1.40.26, TeX Live 2025/dev/Debian; LaTeX2e 2024-11-01 patch level 2. The bibliography is contained in the main TeX file. The only local input is `VOL_IV_B_COMBINATORIAL_papers_finite_cap_jets.tex`. There are no external images, custom styles, or downloaded source dependencies. The final accepted build has 66 pages, zero warnings, zero unresolved references, and zero overfull boxes.

If this execution image has TeX Live packages but lacks its format/font maps, the following local repair was used. It installs nothing and requires no network:

```sh
export VOL_IVB_TEX=runtime/tmp/vol_ivb_tex_local
export TEXMF='{runtime/usr/share/texlive/texmf-dist,runtime/usr/share/texmf,runtime/etc/texmf}'
export TEXMFVAR=$VOL_IVB_TEX TEXFORMATS=$VOL_IVB_TEX: TEXFONTMAPS=$VOL_IVB_TEX:
mkdir -p "$VOL_IVB_TEX"
(cd "$VOL_IVB_TEX" && pdftex -ini -etex -interaction=nonstopmode -halt-on-error -jobname=pdflatex -progname=pdflatex pdflatex.ini)
python - <<'MAP'
from pathlib import Path
paths=[Path('runtime/usr/share/texmf/fonts/map/dvips/lm/lm.map')]
paths += sorted(Path('runtime/usr/share/texlive/texmf-dist/fonts/map/dvips/amsfonts').glob('*.map'))
seen=set(); rows=[]
for path in paths:
    for line in path.read_text().splitlines():
        if line.strip() and not line.startswith('%'):
            key=line.split()[0]
            if key not in seen:
                seen.add(key); rows.append(line)
Path('runtime/tmp/vol_ivb_tex_local/pdftex.map').write_text('\n'.join(rows)+'\n')
MAP
```

After this repair, run the three compilation passes above with those environment variables still set.

## Programs named in the paper

| Program name in the paper | Delivered implementation | Check type |
|---|---|---|
| Finite cap jets | `../../code/VOL_IV_B_COMBINATORIAL_papers_finite_jets.py` | Exact symbolic identities and ODE-generated reconstruction controls |
| Radius examples | `../../code/VOL_IV_B_COMBINATORIAL_papers_radius_examples.py` | Exact rational-map pullbacks, radius derivatives, and false product control |
| Capping phase | `../../audit/rings/BLIND_CAPPING_CHECKS.py` | High-precision special-function branch and derivative checks |
| Plumbing coefficients | `../../code/VOL_IV_B_COMBINATORIAL_papers_plumbing_coefficients.py` | Exact series and an independently solved rational plumbing |
| Collar bounds | `../../code/VOL_IV_B_COMBINATORIAL_papers_collar_bounds.py` | Exact rational budgets and mode controls |

Each script runs as `python filename.py` with Python 3; the symbolic scripts require SymPy and Capping phase requires mpmath. Their clean-directory outputs and records distinguish numerical evidence from exact calculations. The separate referee and reconstruction programs are additional checks, described in their audit records.


## Continuation build and review, 3 December 2026

The four supplement letters are substantively answered in this complete merged source. Three pdfLaTeX passes succeeded using the shared local format/map repair (`TEXMF={runtime/usr/share/texlive/texmf-dist,runtime/usr/share/texmf,runtime/etc/texmf}`, `TEXMFVAR=runtime/tmp/vol_ivb_tex_local`, `TEXFORMATS=runtime/tmp/vol_ivb_tex_local:`, `TEXFONTMAPS=runtime/tmp/vol_ivb_tex_local:`). The repair concerns this host's TeX installation; the delivered sources use standard pdfLaTeX packages. The final PDF has 66 pages, zero warnings, zero overfull boxes and zero undefined references/citations. All 66 pages were rendered and visually inspected. The metadata-only final rebuild changed pages 4,63,64, which were individually reinspected; every other page is pixel-identical to the inspected image. No visual defect was found.

Final source SHA-256: `b4a463c9df9097758fb4c141a360b5dead07700875db2c3e0ebecd271f146717`.

Included finite-cap source SHA-256: `da9d59f2da732e316d18c8503a58ec09541e717b65d8b3bb9c45e7489ec9b316`.

Final PDF SHA-256: `44f63cf629391c201ad3bea241580a6c10ff6e12200e82f2f38ebbf44712e575`.

The fresh record is `../../audit/continuation_conformal/CONTINUATION_REVIEW.json`; individual page records are in `PDF_PAGE_INSPECTION.tsv` in that directory. The old 2 December referee/build statements above remain historical records. The five finite-check scripts were rerun in initially empty directories and all exited0; their complete replay record is in `../../audit/continuation_conformal/VOL_IV_B_COMBINATORIAL_papers_computation_replay.json`.
